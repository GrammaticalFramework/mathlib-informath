#!/usr/bin/env python3
"""Assemble the revised layer and its table of differences.

    python3 scripts/layer-diff.py

reads out/layer-work/batches/batch-NN.{dkgf,-notes.tsv,-words.tsv} and
out/layer-work/from-to.dkgf, writes
  layers/revised.dkgf         the new entries (overriding definitions.dkgf;
                               not yet in build-index.py's TABLES)
  layers/wanted-words.tsv     words the grammar lacks, for a lexicon round
  layers/revised-notes.tsv    the decision and comment for every target constant
  doc/revised-layer-diff.md   old and new entry of every target constant,
                               by frequency in Mathlib statements
"""
import csv, glob, json, os, re, collections
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
W = 'out/layer-work/'
targets = {}
for l in open(W + 'targets.jsonl'):
    r = json.loads(l); targets[r['dk']] = r
def entries(path):
    out, comment = collections.OrderedDict(), {}
    last = None
    for l in open(path, encoding='utf-8'):
        l = l.rstrip('\n')
        m = re.match(r"^([A-Za-z_][\w']*) : (.*)", l)
        if m: out[m.group(1)] = m.group(2); comment[m.group(1)] = last; last = None
        elif l.startswith('#'): last = l.lstrip('# ').strip()
    return out, comment
new, why, notes, words, batch_of = {}, {}, {}, [], {}
for p in sorted(glob.glob(W + 'batches/batch-[0-9][0-9].dkgf')):
    b = re.search(r'batch-(\d+)', p).group(1)
    e, c = entries(p)
    for k in e: new[k] = e[k]; why[k] = c.get(k); batch_of[k] = b
    n = p.replace('.dkgf', '-notes.tsv')
    if os.path.exists(n):
        for r in csv.DictReader(open(n, encoding='utf-8'), delimiter='\t'):
            if r.get('dk'): notes[r['dk']] = (r.get('decision', ''), r.get('comment', ''))
    w = p.replace('.dkgf', '-words.tsv')
    if os.path.exists(w):
        words += list(csv.DictReader(open(w, encoding='utf-8'), delimiter='\t'))
# round 2 (after the grammar round of 16 December): the wanted entries that now
# pass (keeping the symbolic variants of the round-1 entry), then the agents'
# rewordings of the rest; its words replace round 1's, which it covers
R2 = W + 'round2/'
if os.path.exists(R2 + 'ok.json'):
    wanted, _ = entries(R2 + 'wanted.dkgf')
    for k in json.load(open(R2 + 'ok.json')):
        syms = [v.strip() for v in new.get(k, '').split(' | ') if v.strip().startswith('$')]
        own = [v.strip() for v in wanted[k].split(' | ')]
        new[k] = ' | '.join(own + [v for v in syms if v not in own])
        why[k] = 'the wanted entry of round 1, parsing after the grammar round'
        notes[k] = ('new', why[k])
    r2 = sorted(glob.glob(R2 + 'batch-[A-Z].dkgf'))
    if r2: words = []
    for p in r2:
        e, c = entries(p)
        n = list(csv.DictReader(open(p.replace('.dkgf', '-notes.tsv'), encoding='utf-8'), delimiter='\t'))
        for r in n:
            if r.get('dk'):
                notes[r['dk']] = (r.get('decision', ''), r.get('comment', ''))
                # list3: kept with its round-1 workaround until lists of three are decided
                if r['dk'] not in e and r.get('decision') != 'list3': new.pop(r['dk'], None)
        for k in e: new[k] = e[k]; why[k] = c.get(k)
        w = p.replace('.dkgf', '-words.tsv')
        if os.path.exists(w): words += list(csv.DictReader(open(w, encoding='utf-8'), delimiter='\t'))
rule, _ = entries(W + 'from-to.dkgf')
os.makedirs('layers', exist_ok=True)
with open('layers/revised.dkgf', 'w', encoding='utf-8') as f:
    f.write('# Revised entries for frequently used Mathlib definitions (15-16 December 2026),\n'
            '# written from docstrings and Lean types and checked by scripts/check-layer.py;\n'
            '# they override definitions.dkgf.  See doc/revised-layer-diff.md.  To be reviewed.\n\n')
    for k in sorted(new, key=lambda k: -targets.get(k, {}).get('uses', 0)):
        f.write('# %s (%d)%s\n%s : %s\n' % (targets[k]['lean'] if k in targets else k, targets.get(k, {}).get('uses', 0),
                                           ': ' + why[k] if why.get(k) else '', k, new[k]))
    f.write('\n# "X of #i and #j" -> "X from #i to #j" for morphism types (scripts/from-to-rule.py)\n')
    for k, v in rule.items():
        if k not in new: f.write('%s : %s\n' % (k, v))
with open('layers/wanted-words.tsv', 'w', encoding='utf-8') as f:
    cols = ['dk', 'wanted entry', 'word', 'gf category', 'note']
    f.write('\t'.join(cols) + '\n')
    for r in words: f.write('\t'.join((r.get(c) or '').replace('\t', ' ') for c in cols) + '\n')
with open('layers/revised-notes.tsv', 'w', encoding='utf-8') as f:
    f.write('dk\tlean\tuses\tdecision\tcomment\n')
    for k, r in sorted(targets.items(), key=lambda kv: -kv[1]['uses']):
        d, c = notes.get(k, ('', ''))
        f.write('%s\t%s\t%d\t%s\t%s\n' % (k, r['lean'], r['uses'], 'new' if k in new else d, (c or '').replace('\t', ' ')))
def link(r):
    return 'https://leanprover-community.github.io/mathlib4_docs/%s.html#%s' % (r['module'].replace('.', '/'), r['lean'])
def cell(s): return (s or '').replace('|', '\\|')
dec = collections.Counter()
rows = []
for k, r in sorted(targets.items(), key=lambda kv: -kv[1]['uses']):
    d = notes.get(k, ('', ''))[0] or ('new' if k in new else '?')
    if k in new: d = 'list3 (round-1 entry kept)' if d == 'list3' else 'new'
    dec[d] += 1
    rows.append('| [%s](%s) | %d | %s | %s | %s | %s |' % (r['lean'], link(r), r['uses'], r['category'],
                cell(r['current'] and '`' + r['current'] + '`' or '—'),
                cell('`' + new[k] + '`' if k in new else ''), d))
with open('doc/revised-layer-diff.md', 'w', encoding='utf-8') as f:
    f.write('# The revised layer: old and new entries\n\n')
    f.write('*Generated by scripts/layer-diff.py.* `layers/revised.dkgf` revises the entries of the %d Mathlib '
            'definitions used in at least 100 statements whose entry was made from the name or missing '
            '(out/layer-work/targets.jsonl). Decisions: %s. Every new entry parses and agrees with the Lean type '
            '(scripts/check-layer.py). Words the grammar lacks: %d (layers/wanted-words.tsv).\n\n'
            % (len(targets), ', '.join('%s %d' % kv for kv in dec.most_common()), len(words)))
    f.write('Columns: the Lean constant (linked to the Mathlib docs), the number of statements using it, '
            'its category, the old entry, the new entry (empty: kept or not done).\n\n')
    f.write('| constant | uses | cat | old | new | decision |\n|---|---:|---|---|---|---|\n')
    f.write('\n'.join(rows) + '\n')
    f.write('\n## Rule-based: "from #i to #j"\n\n| constant | old | new |\n|---|---|---|\n')
    old = {}
    # definitions.dkgf as it was before the layer was merged into it
    for l in open(W + 'definitions-before.dkgf' if os.path.exists(W + 'definitions-before.dkgf') else 'definitions.dkgf'):
        m = re.match(r"^([A-Za-z_][\w']*) : (.*)", l)
        if m: old[m.group(1)] = m.group(2)
    for k, v in rule.items():
        if k not in new: f.write('| %s | `%s` | `%s` |\n' % (k.replace('__', '.'), cell(old.get(k)), cell(v)))
print(dict(dec), 'new entries', len(new), 'rule', len(rule), 'words', len(words))
