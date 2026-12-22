#!/usr/bin/env python3
"""Export the Informath symbol tables of Mathlib to Felix vocabulary (experiment).

Each exported Mathlib constant c becomes, in Felix,
  - an opaque typed constant  \\begin{signature} $\\mlC : \\Set\\to...\\to\\Prop$ \\end{signature}
    (Prop for predicates, \\Set for terms and for types, which become sets), and
  - an abbreviation that gives it the Informath wording as a Felix pattern:
      $x$ is prime iff $\\Apply{\\mlNatPrime}{x}$.                 (adjective)
      $x$ is a subgroup of $y$ iff $\\Apply{\\mlSubgroup}{y,x}$.    (noun, Prop)
      $x$ is a prime number iff $x\\in\\mlNatPrimes$.               (noun, type)
      $\\NatMinFac{x} = \\Apply{\\mlNatMinFac}{x}$.                  (operator)
  - a row of Felix's lexicon.tsv (MathML render hint) for each operator,
    from the symbolic $...$ alternative of the table entry where simple.

Felix has no opaque declarations for verbal patterns, hence the signature +
abbreviation pairs.  Felix variables are untyped sets, so a wording used by
several Mathlib constants (overloading by type) can name only one of them: the
most used one is kept.

Usage: python3 scripts/to-felix.py [-min-uses N] [-felix-vocab vocab.jsonl] OUTDIR
Writes OUTDIR/vocabulary.tex (importing vocabulary-NN.tex), OUTDIR/lexicon-mathlib.tsv, OUTDIR/report.tsv
"""
import re, sys, json, os, collections

HERE = os.path.dirname(os.path.abspath(__file__))
MI = os.path.dirname(HERE)
TABLES = ['definitions.dkgf', 'layers/revised.dkgf', 'mathlib.dkgf']   # later wins

args = sys.argv[1:]
min_uses = 0
felix_vocab = None
while args and args[0].startswith('-'):
    a = args.pop(0)
    if a == '-min-uses': min_uses = int(args.pop(0))
    elif a == '-felix-vocab': felix_vocab = args.pop(0)
    else: sys.exit(__doc__)
if len(args) != 1: sys.exit(__doc__)
outdir = args[0]
os.makedirs(outdir, exist_ok=True)

# --- the tables: constant -> (wordings, latex forms)
entries = {}
for fn in TABLES:
    for line in open(os.path.join(MI, fn)):
        if line.startswith('#') or ':' not in line: continue
        m = re.match(r'^([^\s:]+)\s*:\s*(.*)$', line.rstrip('\n'))
        if not m: continue
        c, rhs = m.groups()
        words = re.findall(r'"([^"]*)"', rhs)
        latex = re.findall(r'\$([^$]*)\$', rhs)
        if words or latex:
            entries[c] = (words, latex)

# --- Lean data: kind of value and explicit arguments; uses in statements
sigs, uses, module = {}, {}, {}
for line in open(os.path.join(MI, 'out/signatures.tsv')):
    f = line.rstrip('\n').split('\t')
    if len(f) >= 8:
        sigs[f[0].replace('.', '__')] = (f[6], [x for x in f[5].split(',') if x], f[7])
for line in open(os.path.join(MI, 'out/counts.tsv')):
    f = line.rstrip('\n').split('\t')
    k = f[0].replace('.', '__')
    uses[k] = int(f[1]); module[k] = f[4]

def macro(c):
    """\\mlNatPrime style command name from a mangled constant, None if impossible"""
    c = re.sub(r'_u([0-9a-f]{4})_', lambda m: SUBST.get(m.group(1), '?'), c)
    parts = [p for p in re.split(r'__|_|\.', c) if p]
    name = ''.join(p[:1].upper() + p[1:] for p in parts)
    name = name.replace("'", 'Prime')
    return name if re.fullmatch(r'[A-Za-z]+', name) else None

SUBST = {'2080': 'Zero', '2081': 'One', '2082': 'Two', '2083': 'Three',
         '209b': 'S', '2099': 'N', '1d62': 'I'}

VARS = ['x', 'y', 'z', 'u', 'v', 'w', 'r', 's', 't']

def holes(s):
    return [int(h) for h in re.findall(r'#(\d+)', s)]

# --- MathML from simple LaTeX; None if not simple
SYM = {'\\cup': '∪', '\\cap': '∩', '\\to': '→', '\\circ': '∘', '\\le': '≤',
       '\\leq': '≤', '\\ge': '≥', '\\geq': '≥', '\\perp': '⊥', '\\mid': '∣',
       '\\cdot': '·', '\\times': '×', '\\setminus': '∖', '\\infty': '∞',
       '\\subseteq': '⊆', '\\in': '∈', '\\otimes': '⊗', '\\oplus': '⊕',
       '\\star': '⋆', '\\bullet': '•', '\\ast': '∗', '\\prime': '′',
       '\\lfloor': '⌊', '\\rfloor': '⌋', '\\lceil': '⌈', '\\rceil': '⌉',
       '\\langle': '⟨', '\\rangle': '⟩', '\\{': '{', '\\}': '}', '\\|': '‖'}
GREEK = {g: chr(0x3b1 + i) for i, g in enumerate(
    'alpha beta gamma delta epsilon zeta eta theta iota kappa lambda mu nu xi omicron pi rho varsigma sigma tau upsilon phi chi psi omega'.split())}

def mathml(tex):
    out = []
    toks = re.findall(r'#\d+|\\operatorname\{[^{}]*\}|\\mathrm\{[^{}]*\}|\\mathbb\{[A-Z]\}|\\[A-Za-z]+|\\[{}|]|[A-Za-z]|[0-9]+|[()\[\],+\-=<>|/!:;.\']|\s+|.', tex)
    for t in toks:
        if t.isspace() or t in ('\\,', '\\;', '\\left', '\\right', '\\!'): continue
        if t.startswith('#'): out.append('<x%s/>' % t[1:])
        elif t.startswith(('\\operatorname{', '\\mathrm{')):
            out.append('<mi>%s</mi>' % t[t.index('{') + 1:-1])
        elif t.startswith('\\mathbb{'): out.append('<mi mathvariant="double-struck">%s</mi>' % t[8])
        elif t in SYM: out.append('<mo>%s</mo>' % SYM[t])
        elif t[1:] in GREEK and t.startswith('\\'): out.append('<mi>%s</mi>' % GREEK[t[1:]])
        elif re.fullmatch(r'[A-Za-z]', t): out.append('<mi>%s</mi>' % t)
        elif re.fullmatch(r'[0-9]+', t): out.append('<mn>%s</mn>' % t)
        elif re.fullmatch(r"[()\[\],+\-=<>|/!:;.']", t):
            out.append('<mo>%s</mo>' % {'<': '&lt;', '>': '&gt;'}.get(t, t))
        else: return None          # ^, _, {, unknown commands: not simple
    return ''.join(out)

def fallback_mathml(name, n):
    s = '<mi>%s</mi>' % name
    if n: s += '<mo>(</mo>' + '<mo>,</mo>'.join('<x%d/>' % i for i in range(1, n + 1)) + '<mo>)</mo>'
    return s

def article(w):
    return 'an' if w[:1].lower() in 'aeiou' else 'a'

# --- Felix's own patterns, to avoid clashes (normalized)
def norm(p):
    p = re.sub(r'\$[^$]*\$|#\d+', '#', p.lower())
    p = re.sub(r'\b(a|an|the)\b ', '', p)
    return ' '.join(p.split())
felix_patterns = {}
if felix_vocab:
    for line in open(felix_vocab):
        o = json.loads(line)
        if o['pattern'] and o['kind'] in ('noun', 'adj', 'verb'):
            felix_patterns[norm(o['pattern'])] = o['label']

# --- classification
report = []          # (constant, uses, status, detail)
decls = []           # (constant, uses, module, tex)
lexicon = []
seen_patterns = {}
seen_macros = set()

def var(k): return VARS[k - 1] if k <= len(VARS) else None

def app(m, n):
    if n == 0: return '\\%s' % m
    return '\\Apply{\\%s}{%s}' % (m, ','.join(VARS[:n]))

def type_of(n, result):
    return '\\to'.join(['\\Set'] * n + [result])

order = sorted(entries, key=lambda c: -uses.get(c, 0))
for c in order:
    words, latex = entries[c]
    u = uses.get(c, 0)
    if u < min_uses: continue
    sig = sigs.get(c)
    if not sig:
        report.append((c, u, 'skip', 'no Lean signature')); continue
    kind, explicit, leansig = sig
    m = macro(c)
    if not m:
        report.append((c, u, 'skip', 'no command name')); continue
    ml = 'ml' + m
    forms = [w for w in words if '$' not in w and re.fullmatch(r"[#0-9A-Za-z \-']+", w)]
    n = max([0] + [max(holes(x), default=0) for x in words + latex])
    if n > len(VARS):
        report.append((c, u, 'skip', 'too many arguments')); continue
    if n != len(explicit) and kind != 'Sort':
        detail = 'arity %d in the table, %d explicit in Lean' % (n, len(explicit))
    else: detail = ''
    implicit_struct = bool(re.search(r'\[[A-Z][A-Za-z]*\s+[^\]]*\]', leansig.split(':')[0] if ':' in leansig else leansig))
    out = []
    status = None
    if kind == 'Prop':
        for w in forms:
            hs = holes(w)
            if sorted(set(hs)) != list(range(1, n + 1)):
                status = status or 'not all arguments in the wording'; continue
            mm = re.match(r'^#(\d+) (is|are) (.*)$', w)
            mv = re.match(r'^#(\d+) ([a-z]+s) (.*)$', w)
            if re.match(r'^#\d+ and #\d+', w):
                status = status or 'collective subject (#i and #j are ...)'; continue
            if not (mm or mv):
                status = status or 'wording not of the form "#i is/verbs ..."'; continue
            lhs = re.sub(r'#(\d+)', lambda h: '$%s$' % var(int(h.group(1))), w)
            p = norm(w)
            if p in felix_patterns:
                status = 'already in Felix as ' + felix_patterns[p]; continue
            if p in seen_patterns:
                status = 'overloaded: wording taken by ' + seen_patterns[p]; continue
            seen_patterns[p] = c
            out.append('    %s iff $%s$.' % (lhs, app(ml, n)))
            break
        if not out:
            report.append((c, u, 'skip', status or 'no verbal wording')); continue
        sigtype = type_of(n, '\\Prop')
    elif kind == 'Sort':
        # a type: a noun "x is a NOUN [of #1]"
        nouns = [w for w in forms if not re.match(r'^(the |#)', w) and sorted(set(holes(w))) == list(range(1, n + 1))]
        if not nouns:
            report.append((c, u, 'skip', 'no noun wording for the type')); continue
        w = nouns[0]
        lhs = '$e$ is %s %s' % (article(w), re.sub(r'#(\d+)', lambda h: '$%s$' % var(int(h.group(1))), w))
        p = norm('#0 is ' + w)
        if p in felix_patterns:
            report.append((c, u, 'skip', 'already in Felix as ' + felix_patterns[p])); continue
        if p in seen_patterns:
            report.append((c, u, 'skip', 'overloaded: wording taken by ' + seen_patterns[p])); continue
        seen_patterns[p] = c
        out.append('    %s iff $e\\in %s$.' % (lhs, app(ml, n)))
        sigtype = type_of(n, '\\Set')
    elif kind == 'Term':
        # symbolic operator \Name{x}{y}; Felix has no verbal term patterns
        if m in seen_macros:
            report.append((c, u, 'skip', 'command name clash')); continue
        seen_macros.add(m)
        call = '\\' + m + ''.join('{%s}' % v for v in VARS[:n])
        out.append('    $%s = %s$.' % (call, app(ml, n)))
        tex = next((l for l in latex if sorted(set(holes(l))) == list(range(1, n + 1))), None)
        hint = mathml(tex) if tex else None
        lexicon.append('operator\t%s\t%d\t%s' % (re.sub(r'(?<!^)([A-Z])', r'_\1', m).lower() + '_ml', n,
                                                 hint or fallback_mathml(m, n)))
        sigtype = type_of(n, '\\Set')
        detail = (detail + '; ' if detail else '') + ('render from table' if hint else 'render by name')
    else:
        report.append((c, u, 'skip', 'kind ' + kind)); continue
    label = re.sub(r'(?<!^)([A-Z])', r'_\1', m).lower()
    if kind != 'Term':
        if m in seen_macros:
            report.append((c, u, 'skip', 'command name clash')); continue
        seen_macros.add(m)
    if implicit_struct:
        detail = (detail + '; ' if detail else '') + 'structure argument implicit in Lean, absent here'
    tex = ('%% %s (%d uses) %s\n' % (c.replace('__', '.'), u, leansig[:150]) +
           '\\begin{signature}\\label{%s_ml_const}\n    $\\%s : %s$.\n\\end{signature}\n' % (label, ml, sigtype) +
           '\\begin{abbreviation}\\label{%s_ml}\n%s\n\\end{abbreviation}\n' % (label, '\n'.join(out)))
    decls.append((c, u, module.get(c, ''), tex))
    report.append((c, u, 'exported', detail))

# Felix's store limits the size of one module: 200 constants per file
CHUNK = 200
parts = []
for i in range(0, len(decls), CHUNK):
    name = 'vocabulary-%02d.tex' % (i // CHUNK + 1)
    parts.append(name)
    with open(os.path.join(outdir, name), 'w') as f:
        f.write('% Mathlib vocabulary exported from the Informath symbol tables by\n'
                '% mathlib-informath/scripts/to-felix.py: opaque constants with their wordings.\n\n')
        for c, u, mod, tex in decls[i:i + CHUNK]:
            f.write(tex + '\n')
with open(os.path.join(outdir, 'vocabulary.tex'), 'w') as f:
    for name in parts: f.write('\\import{mathlib/%s}\n' % name)
with open(os.path.join(outdir, 'lexicon-mathlib.tsv'), 'w') as f:
    for l in lexicon: f.write(l + '\n')
with open(os.path.join(outdir, 'report.tsv'), 'w') as f:
    for r in report: f.write('%s\t%d\t%s\t%s\n' % r)

cnt = collections.Counter(r[2] for r in report)
why = collections.Counter(re.sub(r' (as|by) .*', '', r[3]) for r in report if r[2] == 'skip')
print('entries considered', len(report), dict(cnt), file=sys.stderr)
for k, v in why.most_common(): print('  skip: %-55s %d' % (k, v), file=sys.stderr)
