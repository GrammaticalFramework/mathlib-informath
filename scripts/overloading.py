#!/usr/bin/env python3
"""Overloading in the symbol table: doc/overloading.md.

    python3 scripts/overloading.py

A component of an entry is one of its alternatives, separated by "|": a
wording in quotes, a formula in dollars, a LaTeX macro (taken as its
formula), or a GF function. A component is overloaded if the entries of more
than one constant have it. Components are compared after normalizing spaces,
dropping the argument profile of a GF function ([2,3]), and renumbering the
arguments #1, #2, ... in the order in which they appear, since that is how a
reading shows them: "#2 is a group" and "#1 is a group" both read "X is a
group".
"""
import collections, json, os, re

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(HERE)
TABLES = ['definitions.dkgf', 'mathlib.dkgf', 'structures.dkgf']   # as build-index.py: the later ones win
DOCS = 'https://leanprover-community.github.io/mathlib4_docs/'
ENTRY = re.compile(r"^([A-Za-z_][\w']*) *: *(.*)$")
MACRO = re.compile(r'#MACRO \\newcommand\{(\\\w+)\}(?:\[(\d)\])?\{(.*)\}\s*$')
TOP = 20


def split_alternatives(e):
    out, depth, cur = [], 0, ''
    i = 0
    while i < len(e):
        c = e[i]
        depth += c in '([{'; depth -= c in ')]}'
        if depth == 0 and e.startswith(' | ', i):
            out.append(cur); cur = ''; i += 3; continue
        cur += c; i += 1
    return [x.strip() for x in out + [cur] if x.strip()]


def normalize(c, macros):
    c = re.sub(r'\s+', ' ', c.strip())
    if c in macros:
        c = '$%s$' % macros[c]
    if not c.startswith(('"', '$')):
        c = re.sub(r'\s*\[[\d,\s]*\]$', '', c)          # a GF function: without its profile
    order = {}
    return re.sub(r'#(\d)', lambda m: '#%d' % order.setdefault(m.group(1), len(order) + 1), c)


def kinds(over):
    """the overloaded components: wordings, formulas, GF functions."""
    return [sum(1 for k in over if k.startswith('"')), sum(1 for k in over if k.startswith('$')),
            sum(1 for k in over if not k.startswith(('"', '$')))]

def read_tables(paths):
    entries, macros = {}, {}
    for p in paths:
        for l in open(p, encoding='utf-8'):
            m = MACRO.match(l)
            if m:
                macros[m.group(1)] = m.group(3)
                continue
            m = ENTRY.match(l)
            if m and not l.startswith('#'):
                entries[m.group(1)] = m.group(2).split('(;')[0].strip()
    return entries, macros


def overloading(entries, macros):
    users = collections.defaultdict(set)
    for c, e in entries.items():
        for a in split_alternatives(e):
            users[normalize(a, macros)].add(c)
    return users


def report(users, link, title, intro):
    sizes = [len(cs) for cs in users.values()]
    over = {k: cs for k, cs in users.items() if len(cs) > 1}
    osizes = [len(cs) for cs in over.values()]
    top = sorted(over.items(), key=lambda kv: (-len(kv[1]), kv[0]))[:TOP]
    lines = ['# %s' % title, '', intro, '',
             '| | |', '|---|---|',
             '| constants with an entry | %s |' % '{:,}'.format(len({c for cs in users.values() for c in cs})),
             '| distinct components | %s |' % '{:,}'.format(len(users)),
             '| overloaded components (used by two constants or more) | %s (%.1f%%) |'
             % ('{:,}'.format(len(over)), 100.0 * len(over) / max(1, len(users))),
             '| constants that share a component with another | %s |'
             % '{:,}'.format(len({c for cs in over.values() for c in cs})),
             '| of which wordings / formulas / GF functions | %s |' % ' / '.join('{:,}'.format(n) for n in kinds(over)),
             '| maximum: constants of one component | %d |' % max(sizes),
             '| average constants per overloaded component | %.2f |' % (sum(osizes) / max(1, len(osizes))),
             '| average constants per component (all) | %.2f |' % (sum(sizes) / max(1, len(sizes))),
             '', '## The %d most overloaded components' % TOP, '',
             '| # | component | constants | the constants |', '|---|---|---|---|']
    for i, (k, cs) in enumerate(top, 1):
        shown = sorted(cs)
        names = ', '.join(link(c) for c in shown[:12]) + (', ... (%d more)' % (len(shown) - 12) if len(shown) > 12 else '')
        lines.append('| %d | `%s` | %d | %s |' % (i, k.replace('|', '\\|'), len(cs), names))
    return '\n'.join(lines) + '\n'


def main():
    entries, macros = read_tables(TABLES)
    info = {}
    for l in open('out/definitions.jsonl', encoding='utf-8'):
        d = json.loads(l)
        info[d['dk']] = (d['lean'], d['module'])
    if os.path.exists('synopsis-data.js'):          # Lean's core constants, with their modules
        for l in open('synopsis-data.js', encoding='utf-8'):
            if l.startswith('['):
                r = json.loads(l.rstrip(',\n'))
                info.setdefault(r[2], (r[1], r[3]))

    def link(c):
        lean, module = info.get(c, (None, None))
        if not lean:
            return '`%s`' % c
        return '[`%s`](%s%s.html#%s)' % (lean, DOCS, (module or 'Mathlib').replace('.', '/'), lean)

    intro = ('Overloading in the symbol table that the index reads (`%s`, the later ones overriding '
             'the earlier ones). %s' % ('`, `'.join(TABLES), __doc__.split('\n\n', 2)[2].strip().replace('\n', ' ')))
    intro += ('\n\nOverloading is not wrong in itself: Lean has one constant per type where a mathematician has '
              'one word ("the sum of #1 and #2" for `HAdd.hAdd`, `Finset.sum`, ...). But a reading with an '
              'overloaded wording does not say which constant it means, and a wording made from the name of '
              'a constant (`definitions.dkgf`) is often shared by its variants (`Add`/`Mul`, `Left`/`Right`). '
              'Made by `scripts/overloading.py`; the links go to Mathlib\'s documentation.')
    md = report(overloading(entries, macros), link, 'Overloading in the symbol table', intro)
    os.makedirs('doc', exist_ok=True)
    open('doc/overloading.md', 'w', encoding='utf-8').write(md)
    print(md.split('## ')[0])


if __name__ == '__main__':
    main()
