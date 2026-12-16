#!/usr/bin/env python3
"""Better wordings for the map family: the entries "the map of #i and #j" and
"the map of #i", generated from Lean names ending in .map, made by the Dedukti
types (out/definitions.jsonl) either

  "the image of #j under #i"   when #i is a function (a function type, a
                               homomorphism, a functor; a morphism moved only
                               along a functor) and the result is of the kind
                               of #j, as ConjClasses.map f x;
  "the <map> induced by #i"    when the one argument is a function and the
                               result a map, a morphism or a functor, as
                               CategoryTheory.CostructuredArrow.map f.

Two arguments of one kind (a composition, a tensor product) and entries whose
argument is not a function are left alone. Prints the counts and writes the
new entries, as JSON, to OUT; they went into layers/revised.dkgf (16 Dec 2026).

    python3 scripts/map-family.py OUT.json
"""
import json, re, sys, importlib.util, collections
sys.path.insert(0, '.')
spec = importlib.util.spec_from_file_location('o', 'scripts/overloading.py'); o = importlib.util.module_from_spec(spec); spec.loader.exec_module(o)
entries, macros = o.read_tables(o.TABLES)

def top_split(t, sep=' -> '):
    out, d, cur, i = [], 0, '', 0
    while i < len(t):
        c = t[i]; d += c == '('; d -= c == ')'
        if d == 0 and t.startswith(sep, i): out.append(cur.strip()); cur = ''; i += len(sep); continue
        cur += c; i += 1
    return out + [cur.strip()]

def unparen(t):
    t = t.strip()
    while t.startswith('(') and t.endswith(')'):
        d = 0; ok = True
        for k, c in enumerate(t):
            d += c == '('; d -= c == ')'
            if d == 0 and k < len(t) - 1: ok = False; break
        if not ok: break
        t = t[1:-1].strip()
    return t

def args_and_result(ty):
    parts = top_split(unparen(ty))
    args = []
    for p in parts[:-1]:
        m = re.match(r'\((\S+) : (.*)\)$', p.strip())
        args.append(unparen(m.group(2)) if m else unparen(p))
    return args, unparen(parts[-1])

def head(t):
    t = unparen(t)
    if ' -> ' in t and len(top_split(t)) > 1: return '->'
    m = re.match(r'Elem \(?([\w\']+)', t)
    return m.group(1) if m else t.split()[0] if t.split() else ''

FUN3 = re.compile(r'Functor$')
FUN2 = re.compile(r'(Hom|Equiv|Iso|Map|Embedding|Emb)$|^(LinearMap|ContinuousLinearMap|RingHom|MonoidHom|AddMonoidHom|AlgHom|LinearEquiv|RingEquiv|MulEquiv|AddEquiv|AlgEquiv|ContinuousMap|Homeomorph|OrderHom|OrderIso|LatticeHom)')
MAPRESULT = FUN2
KIND = {'Quiver__Hom': 'morphism', 'LinearMap': 'linear map', 'RingHom': 'ring homomorphism',
        'MonoidHom': 'monoid homomorphism', 'AlgHom': 'algebra homomorphism', 'ContinuousLinearMap': 'continuous linear map'}
def rank(h):
    if h == '->': return 2
    if FUN3.search(h): return 3
    if h == 'Quiver__Hom': return 1
    if FUN2.search(h): return 2
    return 0

info = {}
for l in open('out/definitions.jsonl'):
    d = json.loads(l); info[d['dk']] = d

out, why = {}, collections.Counter()
for c, e in entries.items():
    alts = o.split_alternatives(e)
    first = alts[0]
    m2 = re.fullmatch(r'"the map of #(\d) and #(\d)"', first)
    m1 = re.fullmatch(r'"the map of #(\d)"', first)
    if not (m1 or m2) or c not in info: continue
    args, res = args_and_result(info[c]['type'])
    rh = head(res)
    if m2:
        i, j = int(m2.group(1)), int(m2.group(2))
        if max(i, j) > len(args): why['args'] += 1; continue
        hi, hj = head(args[i-1]), head(args[j-1])
        new = None
        # the object, moved along the function (a morphism only along a functor)
        ok = lambda obj, fun: rank(fun) > 0 and (obj != 'Quiver__Hom' or rank(fun) == 3)
        if hj == rh and hi != rh and ok(hj, hi): new = '"the image of #%d under #%d"' % (j, i)
        elif hi == rh and hj != rh and ok(hi, hj): new = '"the image of #%d under #%d"' % (i, j)
        elif hi == rh and hj == rh and rank(hi) == rank(hj): why['same kind'] += 1
        else: why['other'] += 1
    else:
        i = int(m1.group(1))
        if i > len(args): why['args'] += 1; continue
        hi = head(args[i-1])
        noun = KIND.get(rh, 'functor' if FUN3.search(rh) else 'map')
        new = '"the %s induced by #%d"' % (noun, i) if rank(hi) > 0 and (MAPRESULT.search(rh) or rh in ('->', 'Quiver__Hom') or FUN3.search(rh)) else None
        if not new: why['one arg, not a map'] += 1
    if new:
        out[c] = ' | '.join([new] + alts[1:])
        why['changed ' + re.sub(r'#\\d', '#', new)] += 1
json.dump(out, open(sys.argv[1], 'w'), indent=0, ensure_ascii=False)
print(why)
