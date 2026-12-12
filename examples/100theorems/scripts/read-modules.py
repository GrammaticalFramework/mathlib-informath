"""Informath's readings of exported Mathlib, Archive and external modules, with
mathlib-informath's build-index.py and its symbol tables (English and French).

    python3 scripts/read-modules.py [--proofs] <index.json> <Module> ...

Informath is $INFORMATH_ROOT, by default ../informath beside mathlib-informath.
The proof texts of the term proofs are made only with --proofs.
"""
import importlib.util, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
MI = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
EXPORT = os.path.join(HERE, '..', 'exporter', 'out')
os.environ.setdefault('INFORMATH_ROOT', os.path.abspath(os.path.join(MI, '..', 'informath')))
os.environ['LANGUAGES'] = 'Eng,Fre'
proofs = '--proofs' in sys.argv[1:]
args = [a for a in sys.argv[1:] if a != '--proofs']
index, mods = os.path.abspath(args[0]), args[1:]
work = os.path.abspath(os.path.join(HERE, '..', 'work'))
os.makedirs(work, exist_ok=True)
spec = importlib.util.spec_from_file_location('build_index', os.path.join(MI, 'build-index.py'))
bi = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bi)
bi.OUT, bi.TMP, bi.INDEX = os.path.abspath(EXPORT), os.path.join(work, '.index-'), index
# this example's table after Mathlib's (it overrides them)
extra = [os.path.abspath(os.path.join(HERE, '..', t)) for t in ['100theorems.dkgf']]
bi.TABLES = [os.path.join(MI, t) for t in bi.TABLES] + [t for t in extra if os.path.exists(t)]
bi.read_modules = lambda: mods
# the table's own #HIDE lines replace those that the export wrote
own = {l.split()[1] for t in extra if os.path.exists(t) for l in open(t) if l.startswith('#HIDE ')}
for m in [m + t for m in mods for t in ('-tactics', '')]:
    f = os.path.join(bi.OUT, m + '-hide.dkgf')
    if os.path.exists(f):
        ls = open(f).readlines()
        open(f, 'w').writelines(l for l in ls if not (l.startswith('#HIDE ') and l.split()[1] in own))
# Euclid's algorithm is exported as the compiler's recursion on pairs, which says
# nothing to a reader: the constant is read without its definiens
for m in mods:
    f = os.path.join(bi.OUT, m + '.dk')
    s = open(f).read()
    for c in ('EuclideanDomain__gcd',):
        t = re.sub(r'(?m)^def (%s : .*?) :=\n  .*\.$' % c, r'\1.', s)
        if t != s:
            open(f, 'w').write(t)
# Informath leaves out an argument that a constant gets beyond those of its type:
# cover m z, with cover m : Region and Region := Point -> Prop.  Such terms are
# read as "z is an element of cover m"; the page shows the export.
REGION = 'FourColor__RealPlane__'
OVER = re.compile(r'\((%s(?:cover|inRectangle|closure) (?:\w+|\([^()]*\))) (\w+)\)' % REGION)
original = {}
if 'Thm32b' in mods:
    f = os.path.join(bi.OUT, 'Thm32b.dk')
    original[f] = open(f).read()
    open(f, 'w').write(OVER.sub(r'(Membership__mem %sPoint %sRegion (\1) \2)' % (REGION, REGION), original[f]))
AGAIN = re.compile(r'\(Membership__mem %sPoint %sRegion \((.*?)\) (\w+)\)(?=[ ).])' % (REGION, REGION))
if not proofs:
    bi.proof_texts = lambda base, ps, langs: ([None] * len(ps), [])
sys.argv = [sys.argv[0]]
os.chdir(MI)
try:
    bi.main()
finally:
    for f, s in original.items():
        open(f, 'w').write(s)

# Informath leaves out the last argument of a function that is not applied to
# it (the n'th derivative of f, the family S in the union over s): a macro with
# fewer arguments than it has parameters gets the bound variable or a dot.
BIG = ('FinsetUnion', 'FinsetInter')
ix = json.load(open(index))
arity = {k: v[1] for k, v in ix['macros'].items() if isinstance(v, list)}

def braces(s, i):
    """the ends of the {..} arguments from s[i]"""
    ends = []
    while True:
        j = i
        while j < len(s) and s[j] == ' ':
            j += 1
        if j >= len(s) or s[j] != '{':
            return ends
        depth = 0
        while True:
            depth += {'{': 1, '}': -1}.get(s[j], 0)
            j += 1
            if depth == 0:
                break
        ends.append(j)
        i = j

# a comparison that is a whole argument of a macro is left in prefix form
COMPARE = {'Lt': '<', 'Gt': '>', 'Eq': '='}

def infix(s):
    while True:
        m = re.search(r'\\mathrm\{(Lt|Gt|Eq)\} \(', s)
        if not m:
            return s
        depth, j, comma = 1, m.end(), None
        while depth:
            c = s[j]
            depth += {'(': 1, '{': 1, ')': -1, '}': -1}.get(c, 0)
            if c == ',' and depth == 1 and comma is None:
                comma = j
            j += 1
        s = s[:m.start()] + s[m.end():comma].strip() + ' %s ' % COMPARE[m.group(1)] + s[comma + 1:j - 1].strip() + s[j:]

def complete(s):
    s = infix(s)
    for m in reversed(list(re.finditer(r'\\([A-Za-z]+) ?', s))):
        n = arity.get(m.group(1), 0)
        ends = braces(s, m.end()) if n else []
        if len(ends) >= n:
            continue
        if m.group(1) in BIG and len(ends) == 2:
            f = s[ends[0]:ends[1]].strip()[1:-1]
            s = s[:ends[0]] + '{i}{%s(i)}' % f + s[ends[1]:]
        else:
            e = ends[-1] if ends else m.end()
            s = s[:e] + r'{\cdot}' * (n - len(ends)) + s[e:]
    return s

def everywhere(x):
    if isinstance(x, str):
        return complete(x)
    if isinstance(x, list):
        return [everywhere(y) for y in x]
    if isinstance(x, dict):
        return {k: everywhere(y) for k, y in x.items()}
    return x

for d in ix['declarations']:
    if d['module'] == 'Thm32b':
        d['dedukti'] = AGAIN.sub(r'(\1 \2)', d['dedukti'])
    for f in ('readings', 'proof'):
        d[f] = everywhere(d.get(f))
json.dump(ix, open(index, 'w'), ensure_ascii=False, indent=1)
