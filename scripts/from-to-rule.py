#!/usr/bin/env python3
"""Rule-based revision: an entry of definitions.dkgf made from the name that
says "X of #i and #j" where both #i and #j are type arguments (Type, Sort)
becomes "X from #i to #j" (morphisms, maps, equivalences), when the
constant is type-valued (a kind); terms such as Equiv.sigmaEquivProd are not; and when the last part of its
name is a morphism word (Hom, Equiv, Iso, Map, Functor, ...).  Constants in
out/layer-work/targets.jsonl are left to the revised entries.

    python3 scripts/from-to-rule.py > out/layer-work/from-to.dkgf
"""
import csv, json, re
targets = {json.loads(l)['dk'] for l in open('out/layer-work/targets.jsonl')}
source = {r['constant']: r['source'] for r in csv.DictReader(open('out/definition-table.tsv'), delimiter='\t')}
defs = {}
for l in open('out/definitions.jsonl'):
    d = json.loads(l); defs[d['dk']] = d
def binders(ty):
    out, depth, cur = [], 0, ''
    for ch in ty:
        if ch == '(': depth += 1
        elif ch == ')': depth -= 1
        cur += ch
        if depth == 0 and cur.endswith('->'):
            out.append(cur[:-2].strip()); cur = ''
    return out
MORPHISM = re.compile(r'(Hom|Equiv|Iso|Map|Functor|Embedding|Morphism|Dilation|Isometry|Homeomorph|Diffeomorph|Arrow)$')
print('# "X of #i and #j" -> "X from #i to #j" for type arguments (scripts/from-to-rule.py)')
for l in open('definitions.dkgf'):
    m = re.match(r'^([A-Za-z_][\w\']*) : "(.*) of #(\d) and #(\d)"(.*)$', l.rstrip('\n'))
    if not m: continue
    c, x, i, j, rest = m.group(1), m.group(2), int(m.group(3)), int(m.group(4)), m.group(5)
    if c in targets or source.get(c) not in ('name', 'lexicon') or c not in defs: continue
    bs = binders(defs[c]['type'])
    if not re.search(r'->\s*Set\s*$', defs[c]['type']): continue
    if not MORPHISM.search(defs[c]['lean'].split('.')[-1]): continue
    def is_type(k):
        if k > len(bs): return False
        t = re.sub(r'^\(\w+ : ', '', bs[k - 1]).rstrip(')').strip()
        return re.match(r'(Type|Sort|Set)\b', t) is not None
    if is_type(i) and is_type(j):
        print('%s : "%s from #%d to #%d"%s' % (c, x, i, j, rest))
