#!/usr/bin/env python3
"""The constants whose entries the revised layer (layers/revised.dkgf) is to
write: Mathlib definitions used in at least MIN statements (out/counts.tsv)
whose entry in definitions.dkgf was made from the name (or that have no entry),
not covered by mathlib.dkgf, structures.dkgf or mapping.tsv.

    python3 scripts/layer-targets.py [MIN] > out/layer-work/targets.jsonl
"""
import csv, importlib.util, json, os, re, sys
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(HERE)
spec = importlib.util.spec_from_file_location('dt', 'definition-table.py')
dt = importlib.util.module_from_spec(spec); spec.loader.exec_module(dt)
suggest = dt.suggest
MIN = int(sys.argv[1]) if len(sys.argv) > 1 else 100

counts = {}
for l in open('out/counts.tsv'):
    n, t, v, k, m = l.rstrip('\n').split('\t'); counts[n] = (int(t), int(v))
entries = {}
for f in ('definitions.dkgf', 'mathlib.dkgf', 'structures.dkgf'):
    for l in open(f):
        m = re.match(r"^([A-Za-z_][\w'.]*) : (.*)", l)
        if m: entries[m.group(1)] = (f, m.group(2))
source = {r['constant']: r['source'] for r in csv.DictReader(open('out/definition-table.tsv'), delimiter='\t')}
mapped = {dt.suggest_mangle(l.split('\t')[0].strip()) for l in open('mapping.tsv') if l.strip() and not l.startswith('#')}
for l in open('definitions.jsonl' if False else 'out/definitions.jsonl'):
    d = json.loads(l)
    c = d['dk']
    uses = counts.get(d['lean'], (0, 0))[0]
    if uses < MIN or c in mapped or not dt.wanted(d):
        continue
    f, e = entries.get(c, (None, None))
    if f in ('mathlib.dkgf', 'structures.dkgf'):
        continue
    if f == 'definitions.dkgf' and source.get(c) == 'doc':
        continue
    last = d['lean'].split('.')[-1]
    if d.get('field') and re.match(r'to[A-Z]', last):
        continue
    names, nargs, cat = suggest.signature(d['type'])
    if cat == 'Proof':
        continue
    print(json.dumps({'lean': d['lean'], 'dk': c, 'uses': uses, 'module': d['module'], 'kind': d['kind'],
                      'class': d['class'], 'structure': d['structure'], 'category': cat, 'nargs': nargs,
                      'argnames': names, 'type': d['type'], 'doc': d['doc'], 'notation': d.get('notation'),
                      'current': e, 'current_source': (source.get(c) or 'none') if e else 'none'},
                     ensure_ascii=False))
