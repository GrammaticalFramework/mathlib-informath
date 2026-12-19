#!/usr/bin/env python3
"""Check a symbol-table layer against the grammar and the Lean types.

    python3 scripts/check-layer.py layers/revised.dkgf [-v]
    python3 scripts/check-layer.py layers/suggestions/*.dkgf     # several files

For each entry `c : ...` of the layer:
  * every variant parses (RunInformath -try-symboltable);
  * c is a Mathlib definition (out/definitions.jsonl), and the first verbal
    variant has the category of its value (Prop: predicate, Set: kind, other:
    term) and uses its explicit arguments as definition-table.py requires
    (all of them if it has two or fewer, none twice, none beyond its number);
  * symbolic variants use no #k beyond the number of arguments.
Prints `OK c` or `BAD c: reason` per entry and a summary; exit status 1 if any is bad.
For suggestions, it also prints `NOTE c: ...`, without counting them as bad, if
  * the entry changes nothing: its GF trees and formulas are those of the present
    entry (as when only "a" is changed to "an", which GF does by itself);
  * mathlib.dkgf has an entry for c, which overrides the layer: to be edited there.
"""
import importlib.util, json, os, re, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location('dt', os.path.join(HERE, 'definition-table.py'))
dt = importlib.util.module_from_spec(spec); spec.loader.exec_module(dt)
RUN, suggest = dt.RUN, dt.suggest

def signatures(entries):
    """dk -> (number of explicit arguments, category) of the constants of the
    entries: from out/definitions.jsonl (the export), and where that is missing,
    as in a clone of the repository, or for constants of Lean's core, from
    layers/signatures.tsv."""
    defs = {}
    jsonl = os.path.join(HERE, 'out/definitions.jsonl')
    if os.path.exists(jsonl):
        for l in open(jsonl):
            d = json.loads(l)
            if d['dk'] in entries:
                _, nargs, cat = suggest.signature(d['type'])
                defs[d['dk']] = (nargs, cat)
    # and the constants of Lean's core, whose entries are suggested too
    for l in open(os.path.join(HERE, 'layers/signatures.tsv'), encoding='utf-8'):
        if l.startswith('#'): continue
        p = l.rstrip('\n').split('\t')
        if p[0] in entries and p[0] not in defs:
            defs[p[0]] = (int(p[3]), p[2])
    return defs

def table_trees(entries):
    """c -> its variants as RunInformath reads them: GF trees with profiles, and formulas"""
    with tempfile.NamedTemporaryFile('w', suffix='.dkgf', delete=False) as tmp:
        tmp.write(''.join('%s : %s\n' % e for e in entries.items()))
    pr = subprocess.run([RUN, tmp.name], capture_output=True, text=True).stdout
    os.unlink(tmp.name)
    return {m.group(1): m.group(2) for m in re.finditer(r"^([A-Za-z_][\w']*) : (.*)", pr, re.M)}

def notes(entries):
    """c -> a remark on an entry that parses but would have no effect"""
    present, where = {}, {}
    for f in ('definitions.dkgf', 'mathlib.dkgf', 'structures.dkgf'):      # the later override the earlier
        for l in open(os.path.join(HERE, f), encoding='utf-8'):
            m = re.match(r"^([A-Za-z_][\w']*) : (.*)", l)
            if m and m.group(1) in entries:
                present[m.group(1)], where[m.group(1)] = m.group(2), f
    old, new = table_trees(present), table_trees({c: entries[c] for c in present})
    formulas = lambda e: re.findall(r'\$[^$]*\$', e)       # printed under generated names
    verbal = lambda t: [v for v in t.split(' | ') if not v.strip().startswith("'")]
    out = {}
    for c in present:
        if where[c] != 'definitions.dkgf':
            out[c] = 'overridden by %s: edit the entry there' % where[c]
        elif c in old and c in new and verbal(old[c]) == verbal(new[c]) and formulas(present[c]) == formulas(entries[c]):
            out[c] = 'changes nothing: the same GF tree as the present entry %s' % present[c]
    return out

def check(path, verbose=False, suggestions=False):
    text = open(path, encoding='utf-8').read()
    lines = text.split('\n')
    entries = {}
    for l in lines:
        m = re.match(r"^([A-Za-z_][\w']*) : (.*)", l)
        if m: entries[m.group(1)] = m.group(2)
    defs = signatures(entries)
    bad = {}
    # parsing, variant by variant
    tr = subprocess.run([RUN, '-try-symboltable', path], capture_output=True, text=True).stdout
    for l in tr.split('\n'):
        m = re.match(r"#line \d+ BAD: ([A-Za-z_][\w']*) : .*ERROR:(.*)", l)
        if m: bad[m.group(1)] = 'does not parse:' + m.group(2)[:200]
    # the entries that parse, printed as trees (one bad entry stops the printing)
    ok = [l for l in lines if not (re.match(r"^([A-Za-z_][\w']*) : ", l) and re.match(r"^([A-Za-z_][\w']*)", l).group(1) in bad)]
    with tempfile.NamedTemporaryFile('w', suffix='.dkgf', delete=False) as tmp:
        tmp.write('\n'.join(ok) + '\n')
    pr = subprocess.run([RUN, tmp.name], capture_output=True, text=True).stdout
    os.unlink(tmp.name)
    trees = {}
    for l in pr.split('\n'):
        m = re.match(r"^([A-Za-z_][\w']*) : (.*)", l)
        if m: trees[m.group(1)] = [v.strip() for v in m.group(2).split(' | ')]
    cats = dt.fun_cats()
    for c, rhs in entries.items():
        if c in bad: continue
        d = defs.get(c)
        if not d:
            bad[c] = 'not a constant of the view (layers/signatures.tsv)'; continue
        nargs, cat = d
        ks = [int(k) for k in re.findall(r'#(\d+)', rhs)]
        if any(k > nargs or k < 1 for k in ks):
            bad[c] = 'an argument beyond #%d' % nargs; continue
        vs = trees.get(c)
        if not vs:
            bad[c] = 'no parse printed'; continue
        verbal = [v for v in vs if not v.startswith("'")]
        if not verbal: continue          # symbolic only
        m = re.match(r'(.*?)\s*(\[[\d,]*\])$', verbal[0])
        tree, prof = (m.group(1), m.group(2)) if m else (verbal[0], '[]')
        head = tree.lstrip('(').split()[0]
        used = [int(i) for i in re.findall(r'\d+', prof)]
        if cats.get(head) not in dt.CATS[cat]:
            bad[c] = 'category %s, but the Lean value is %s (%s)' % (cats.get(head), cat, head); continue
        if len(set(used)) < len(used):
            bad[c] = 'an argument twice'; continue
        if not (len(used) == nargs or (nargs > 2 and used) or (nargs == 2 and len(used) == 1 and cat == 'Prop')):
            bad[c] = 'uses arguments %s of %d' % (used, nargs); continue
    for c in entries:
        if c in bad: print('BAD %s: %s' % (c, bad[c]))
        elif verbose: print('OK', c)
    remarks = notes({c: e for c, e in entries.items() if c not in bad}) if suggestions else {}
    for c in entries:
        if c in remarks: print('NOTE %s: %s' % (c, remarks[c]))
    print('# %d entries, %d OK, %d bad' % (len(entries), len(entries) - len(bad), len(bad)) +
          (', %d OK without effect' % len(remarks) if remarks else ''))
    return bad

if __name__ == '__main__':
    os.environ.setdefault('INFORMATH_ROOT', os.path.expanduser('~/claude/informath'))
    paths = [a for a in sys.argv[1:] if not a.startswith('-')]
    # a table of the repository is not compared with the tables made from it
    suggestions = not all(os.path.basename(p) in ('revised.dkgf', 'mathlib.dkgf', 'definitions.dkgf') for p in paths)
    if len(paths) > 1:           # several files (suggestions): checked as one table
        with tempfile.NamedTemporaryFile('w', suffix='.dkgf', delete=False) as tmp:
            for p in paths: tmp.write(open(p, encoding='utf-8').read() + '\n')
        paths = [tmp.name]
    sys.exit(1 if check(paths[0], '-v' in sys.argv, suggestions) else 0)
