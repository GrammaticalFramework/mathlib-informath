#!/usr/bin/env python3
"""The synoptic view of the symbol table: every constant that Mathlib's
statements use (not theorems, instances or technical ones), by the number of
statements that use it, with its Lean signature, a link to Mathlib's
documentation, its entry in the symbol table and where that comes from, or a
mock-up of an entry of the right category and arity where there is none.
Each row can be edited: "suggest" opens GitHub's editor with a new file
layers/suggestions/<constant>.dkgf, which becomes a pull request, checked by
scripts/check-layer.py (parsing with RunInformath, category and arguments
against the Lean type) in .github/workflows/check-suggestions.yml.

    lake env lean --run scripts/Counts.lean > out/counts.tsv
    awk -F'\\t' '$2>0 && $4!="theorem" && $4!="recursor"' out/counts.tsv | cut -f1 \\
      | lake env lean --run scripts/Signatures.lean > out/signatures.tsv
    python3 definition-table.py          # definitions.dkgf, out/definition-table.tsv
    python3 scripts/synopsis.py          # -> synopsis.html, synopsis-data.js,
                                         #    layers/signatures.tsv (for the checks)
"""
import collections, csv, importlib.util, json, os, re, sys
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(HERE)
spec = importlib.util.spec_from_file_location('dt', 'definition-table.py')
dt = importlib.util.module_from_spec(spec); spec.loader.exec_module(dt)
suggest = dt.suggest

REPO = 'GrammaticalFramework/mathlib-informath'
DOCS = 'https://leanprover-community.github.io/mathlib4_docs/'


def dkname(n):
    """Export's Dedukti name of a Lean constant: Nat.Prime -> Nat__Prime."""
    n = n.replace('«', '').replace('»', '')
    enc = lambda p: ''.join(c if c.isascii() and (c.isalnum() or c in "_'?!") else '_u%x_' % ord(c) for c in p)
    return '__'.join(enc(p) for p in n.split('.'))


def table(path):
    out = {}
    if os.path.exists(path):
        for l in open(path, encoding='utf-8'):
            m = re.match(r"^([A-Za-z_][\w'?!]*) : (.*)", l.rstrip('\n'))
            if m:
                out[m.group(1)] = m.group(2)
    return out


def words(lean):
    """IsFooBar -> 'foo bar': the last part of a name in words."""
    last = re.sub(r'^(Is|Has)(?=[A-Z])', '', lean.split('.')[-1])
    ws = re.findall(r'[A-Z]+(?![a-z])|[A-Z]?[a-z]+|\d+', last)
    return ' '.join(w.lower() if not w.isupper() or len(w) == 1 else w for w in ws) or last


def mockup(lean, cat, nargs):
    """An entry of the right category and arity, words in <...> to be replaced."""
    w = '<%s>' % words(lean)
    rest = lambda ks: ''.join(' %s #%d' % (p, k) for p, k in zip(['over', 'with respect to', 'at', 'in', 'on', 'for'] * 3, ks))
    ks = list(range(1, nargs + 1))
    if cat == 'Prop':
        if not ks: return '"%s holds"' % w
        if len(ks) == 1: return '"#1 is %s"' % w
        return '"#1 is %s to #2%s"' % (w, rest(ks[2:]))
    if cat == 'Kind':
        if not ks: return '"%s"' % w
        if len(ks) == 2: return '"%s from #1 to #2"' % w
        return '"%s of #1%s"' % (w, rest(ks[1:]))
    if not ks: return '"the %s"' % w
    if len(ks) == 2: return '"the %s of #1 and #2"' % w
    return '"the %s of #1%s"' % (w, rest(ks[1:]))


def export_rules():
    """What Export.lean handles itself: the constants it names (``Exists,
    ``OfNat.ofNat) and the technical classes it drops from statements."""
    text = open('Export.lean', encoding='utf-8').read()
    builtin = set(re.findall(r'``([A-Za-z][\w.]*)', text))
    m = re.search(r'technicalClasses : List String :=\s*\[(.*?)\]', text, re.S)
    exact = set(re.findall(r'"([^"]+)"', m.group(1))) if m else set()
    m = re.search(r'\[("PosMul".*?)\]\.any \(s\.startsWith', text, re.S)
    starts = re.findall(r'"([^"]+)"', m.group(1)) if m else []
    m = re.search(r'\[("LeftMono".*?)\]\.any \(s\.endsWith', text, re.S)
    ends = re.findall(r'"([^"]+)"', m.group(1)) if m else []
    technical = lambda c: c.startswith('Decidable') or c in exact or \
        any(c.startswith(x) for x in starts) or any(c.endswith(x) for x in ends)
    return builtin, technical


CORE = {'CoreIffProp': '"#1 if and only if #2"', 'CoreAndProp': '"#1 and #2"', 'CoreOrProp': '"#1 or #2"',
        'CoreNotProp': '"not #1"'}
EXAMPLE = {'Adj': 'AdjExample %s X_Argument', 'Adj2': 'Adj2Example %s X_Argument Y_Argument',
           'AdjC': 'AdjCExample %s X_Argument Y_Argument', 'AdjE': 'AdjEExample %s X_Argument Y_Argument',
           'Noun': 'NounExample %s', 'Fun': 'FunExample %s X_Argument', 'Fun2': 'Fun2Example %s X_Argument Y_Argument',
           'FunC': 'FunCExample %s X_Argument Y_Argument', 'Fam': 'FamExample %s A_KindArgument',
           'Verb': 'VerbExample %s X_Argument', 'Verb2': 'Verb2Example %s X_Argument Y_Argument',
           'Noun1': 'Noun1Example %s X_Argument', 'Noun2': 'Noun2Example %s X_Argument Y_Argument',
           'Name': 'NameExample %s'}


SYMBOLIC = {'Compar': 'BinaryEquation %s (IdentTerm (StrIdent "X")) (IdentTerm (StrIdent "Y"))',
            'Oper2': 'Oper2Term %s (IdentTerm (StrIdent "X")) (IdentTerm (StrIdent "Y"))',
            'Oper': 'OperTerm %s (IdentTerm (StrIdent "X"))',
            'Const': 'ConstTerm %s'}


def base_english(entries):
    """Informath's base entries (GF functions: Eq_Adj2 | Eq_Compar, plus_FunC |
    plus_Oper2, natural_Noun | \\Natural) in English and LaTeX, by linearizing
    an example of the first verbal function and the symbolic ones:
    Eq_Adj2 | Eq_Compar -> "#1 is equal to #2" | $#1 = #2$."""
    cats = dt.fun_cats()
    trees = {}
    for e in entries:
        for v in (x.strip() for x in e.split(' | ')):
            c = cats.get(v)
            if v not in CORE and EXAMPLE.get(c):
                trees[v] = EXAMPLE[c] % v
            elif SYMBOLIC.get(c):
                trees[v] = SYMBOLIC[c] % v
    pgf = os.path.join(os.environ.get('INFORMATH_ROOT', os.path.expanduser('~/claude/informath')), 'share', 'InformathEng.pgf')
    import subprocess
    keys = sorted(trees)
    r = subprocess.run(['gf', '-run', pgf], input=''.join('l -lang=InformathEng %s\n' % trees[k] for k in keys),
                       capture_output=True, text=True).stdout.split('\n')
    lins = [x.strip() for x in r if x.strip()]
    lin = {}
    for k, l in zip(keys, lins):
        l = re.sub(r'\bAs?\b', '#1', re.sub(r'\bX\b', '#1', re.sub(r'\bY\b', '#2', l)))
        lin[k] = l
    # the macros of the base table: \\divides -> #1 \\mid #2
    macros = {}
    for l in open(os.path.join(os.path.dirname(pgf), 'baseconstants.dkgf'), encoding='utf-8'):
        m = re.match(r'#MACRO \\newcommand\{(\\\w+)\}(?:\[(\d)\])?\{(.*)\}\s*$', l)
        if m:
            macros[m.group(1)] = m.group(3)
    out = {}
    for e in entries:
        verbal, symbolic = [], []
        for v in (x.strip() for x in e.split(' | ')):
            c = cats.get(v)
            if v.startswith('"'):
                verbal.append(re.sub(r'\bAs?\b', '#1', v))     # "list of As": A is the kind argument
            elif v.startswith('$'):
                symbolic.append(v)
            elif v in CORE:
                verbal.append(CORE[v])
            elif v.startswith('\\'):
                symbolic.append('$%s$' % macros.get(v, v))
            elif v in lin and EXAMPLE.get(c):
                verbal.append('"%s"' % lin[v])
            elif v in lin:
                symbolic.append('$%s$' % lin[v].replace('$', '').strip())
        if verbal or symbolic:
            out[e] = ' | '.join(verbal[:1] + symbolic)
    return out


def main():
    counts = {}
    for l in open('out/counts.tsv', encoding='utf-8'):
        p = l.rstrip('\n').split('\t')
        counts[p[0]] = (int(p[1]), int(p[2]))
    defs = {}
    for l in open('out/definitions.jsonl', encoding='utf-8'):
        d = json.loads(l)
        defs[d['lean']] = d
    # the signatures for the checks of suggestions: every Mathlib definition
    os.makedirs('layers/suggestions', exist_ok=True)
    with open('layers/signatures.tsv', 'w', encoding='utf-8') as f:
        f.write('# dk\tlean\tcategory\tnumber of explicit arguments\ttheir names  (made by scripts/synopsis.py from out/definitions.jsonl;\n'
                '# used by scripts/check-layer.py where out/definitions.jsonl is missing)\n')
        for d in defs.values():
            names, nargs, cat = suggest.signature(d['type'])
            if cat != 'Proof':
                f.write('%s\t%s\t%s\t%d\t%s\n' % (d['dk'], d['lean'], cat, nargs, ','.join(names)))
    core_sigs = []      # the constants of Lean's core that the view shows, for the checks too
    # the tables, later overriding earlier, as in build-index.py
    revised = table('layers/revised.dkgf')
    generated = table('definitions.dkgf')
    hand = table('mathlib.dkgf')
    structs = table('structures.dkgf')
    root = os.environ.get('INFORMATH_ROOT', os.path.expanduser('~/claude/informath'))
    # Informath's base constants: their entries in test/profileconstants.dkgf, which
    # has English and formulas ("#1 is equal to #2" | $#1 = #2$), else share/baseconstants.dkgf
    base = table(os.path.join(root, 'share', 'baseconstants.dkgf'))
    base.update(table(os.path.join(root, 'test', 'profileconstants.dkgf')))
    mapping = {}
    for l in open('mapping.tsv', encoding='utf-8'):
        if not l.startswith('#') and '\t' in l:
            a, b = l.rstrip('\n').split('\t')[:2]
            mapping[a] = b
    builtin, technical = export_rules()
    gsource = {}
    if os.path.exists('out/definition-table.tsv'):
        for r in csv.DictReader(open('out/definition-table.tsv', encoding='utf-8'), delimiter='\t'):
            gsource[r['constant']] = (r['source'], r['not parsing (unknown words)'])
    rows = []
    for l in open('out/signatures.tsv', encoding='utf-8'):
        p = l.rstrip('\n').split('\t')
        if len(p) < 8:
            continue
        lean, kind, inst, cls, struct, args, value, sig = p[:8]
        stmts, vals = counts.get(lean, (0, 0))
        if stmts == 0 or inst == '1' or kind in ('theorem', 'recursor'):
            continue
        d = defs.get(lean)
        mathlib = d is not None
        if mathlib:
            if not dt.wanted(d):
                continue
            dk = d['dk']
            _, nargs, cat = suggest.signature(d['type'])
            if cat == 'Proof':
                continue
        else:
            last = lean.split('.')[-1]
            if re.match(r'(inst|to[A-Z]|_)', last) or re.match(r'(Lean|Std|Mathlib\.Tactic)\.', lean):
                continue
            dk = dkname(lean)
            nargs = len([a for a in args.split(',') if a])
            cat = {'Prop': 'Prop', 'Sort': 'Kind', 'Set': 'Kind'}.get(value, 'Exp')
            core_sigs.append((dk, lean, cat, nargs, args))
        entry, source = None, 'none'
        for name, t in (('generated', generated), ('hand', hand), ('structure', structs)):
            if dk in t:
                entry, source = t[dk], name
        if source == 'generated':
            source = 'revised' if dk in revised else (gsource.get(dk, ('', ''))[0] or 'generated')
        if entry is None and lean in mapping:
            b = mapping[lean]
            entry, source = (base.get(b) or b), 'base'
        if entry is None and dk in base:
            entry, source = base[dk], 'base'
        if technical(lean):
            source = 'technical'
        elif entry is None and lean in builtin:
            source = 'builtin'
        mock = None
        if entry is None and source == 'none':
            cands = gsource.get(dk, ('', ''))[1]
            first = cands.split(' | ')[0] if cands else ''
            m = re.match(r'(.*?) \((?:name|doc|lexicon)\)', first)
            mock = '"%s"' % m.group(1) if m else mockup(lean, cat, nargs)
        doc = re.sub(r'\s+', ' ', (d or {}).get('doc', '') or '').strip()
        doc = re.split(r'(?<=[.!?])\s', doc)[0][:220] if doc else ''
        module = (d or {}).get('module') or ''
        sig = re.sub(r'\.\{[^{}]*\}', '', sig, count=1)     # no universe levels
        rows.append([lean, dk, module, stmts, vals, sig, cat, nargs, entry or '', source, mock or '', doc])
    english = base_english({r[8] for r in rows if r[9] == 'base'})
    for r in rows:
        if r[9] == 'base' and r[8] in english:
            r[11] = ('Informath base: ' + r[8] + '. ' + r[11]).strip()
            r[8] = english[r[8]]
    rows.sort(key=lambda r: (-r[3], r[0]))
    for i, r in enumerate(rows):
        r.insert(0, i + 1)
    # modules of non-Mathlib constants, for their links: from counts.tsv
    mods = {}
    for l in open('out/counts.tsv', encoding='utf-8'):
        p = l.rstrip('\n').split('\t')
        if len(p) > 4:
            mods[p[0]] = p[4]
    for r in rows:
        if not r[3]:
            r[3] = mods.get(r[1], '')
    with open('layers/signatures.tsv', 'a', encoding='utf-8') as f:
        for r in core_sigs:
            f.write('%s\t%s\t%s\t%d\t%s\tcore\n' % r)
    # the entry as shown: bare macros of the tables (\\SubtypeSet) as their formulas
    macros = {}
    for t in ('mathlib.dkgf', 'definitions.dkgf'):
        if os.path.exists(t):
            for l in open(t, encoding='utf-8'):
                m = re.match(r'#MACRO \\newcommand\{(\\\w+)\}(?:\[(\d)\])?\{(.*)\}\s*$', l)
                if m:
                    macros[m.group(1)] = m.group(3)
    for r in rows:
        parts = [x.strip() for x in r[9].split(' | ')] if r[9] else []
        r.append(' | '.join('$%s$' % macros[x] if x in macros else x for x in parts))
    with open('synopsis-data.js', 'w', encoding='utf-8') as f:
        f.write('// made by scripts/synopsis.py: rank, lean, dk, module, statement uses, value uses,\n'
                '// signature, category, arguments, entry, source, mock-up, docstring, entry as shown\n')
        f.write('const REPO = %s;\nconst ROWS = [\n' % json.dumps(REPO))
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + ',\n')
        f.write('];\n')
    total = sum(r[4] for r in rows)
    bysrc = collections.Counter()
    for r in rows:
        bysrc[r[10]] += r[4]
    stats = ', '.join('%s %.1f%%' % (s, 100.0 * n / total) for s, n in bysrc.most_common())
    html = open(os.path.join(HERE, 'scripts', 'synopsis-template.html'), encoding='utf-8').read()
    html = html.replace('@ROWS@', '{:,}'.format(len(rows))).replace('@STATS@', stats) \
               .replace('@NONE@', '{:,}'.format(sum(1 for r in rows if r[10] == 'none')))
    open('synopsis.html', 'w', encoding='utf-8').write(html)
    print('%d constants -> synopsis.html, synopsis-data.js; uses by source of entry: %s' % (len(rows), stats))


if __name__ == '__main__':
    main()
