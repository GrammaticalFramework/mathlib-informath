#!/usr/bin/env python3
"""Follow Mathlib's renamings in the files written by hand: the symbol tables
(layers/revised.dkgf, mathlib.dkgf, structures.dkgf), mapping.tsv, binders.txt,
structures.txt, and the alignments of mathlex if it is beside this directory.

    lake env lean --run scripts/Renames.lean > out/renames.tsv
    python3 scripts/rename-constants.py            # only tells what it would do
    python3 scripts/rename-constants.py -write     # does it

A constant is renamed if Mathlib has the old name as deprecated, with a new one
that has the same arguments, and the file does not have the new one already.
Everything else is listed as unclear and left as it is.  The renamings done are
added to layers/renamed.tsv.  Generated files (definitions.dkgf) are not
touched: definition-table.py makes them again.
"""
import argparse, collections, datetime, os, re, sys
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DERIVED = re.compile(r'__(structure|on|app\d*|in(?:_\d+)?)$')
ENTRY = re.compile(r'^([^#\s]\S*) : ')


def dkname(n):
    """Export's Dedukti name of a Lean constant: Nat.Prime -> Nat__Prime."""
    if n in ('Set', 'Elem', 'Prop', 'Proof', 'Type', 'Num', 'Circle'):
        return 'Lean_' + n
    n = n.replace('«', '').replace('»', '')
    enc = lambda p: ''.join(c if c.isascii() and (c.isalnum() or c in "_'?!") else '_u%x_' % ord(c) for c in p)
    return '__'.join(enc(p) for p in n.split('.'))


def read_renames(path):
    """old -> (final new name, same arguments all the way)"""
    step = {}
    for l in open(path, encoding='utf-8'):
        old, new, _, same = l.rstrip('\n').split('\t')
        step[old] = (new, same == '1')
    out = {}
    for old in step:
        n, ok, seen = old, True, set()
        while n in step and n not in seen:
            seen.add(n)
            n, s = step[n]
            ok = ok and s
        out[old] = (n, ok and n not in seen)
    return out


class Renamer:
    def __init__(self, renames):
        self.lean = renames
        self.dk = {dkname(o): (dkname(n), ok, o, n) for o, (n, ok) in renames.items()}
        self.done, self.unclear = [], []

    def lookup_lean(self, n):
        return (*self.lean[n], n, self.lean[n][0]) if n in self.lean else None

    def lookup_dk(self, c):
        """with the constants derived from a class or a function: C__structure"""
        if c in self.dk:
            return self.dk[c]
        m = DERIVED.search(c)
        if m and c[:m.start()] in self.dk:
            new, ok, o, n = self.dk[c[:m.start()]]
            return new + m[0], ok, o, n
        return None

    def new_name(self, file, name, found, present):
        """the new name, or None if the constant is not renamed or the case is unclear"""
        if not found:
            return None
        new, ok, old_lean, new_lean = found
        why = ('the new one has other arguments, or does not exist' if not ok else
               'the file has the new one already' if new in present else None)
        if why:
            self.unclear.append((file, name, new, why))
            return None
        self.done.append((file, name, new, old_lean, new_lean))
        return new

    def table(self, file, lines):
        present = {m[1] for m in map(ENTRY.match, lines) if m}
        out = []
        for l in lines:
            m = ENTRY.match(l)
            new = m and self.new_name(file, m[1], self.lookup_dk(m[1]), present)
            if new:
                l = new + l[m.end(1):]
                # the Lean name in the comment above the entry
                _, _, _, o, n = self.done[-1]
                if out and out[-1].startswith('# '):
                    out[-1] = re.sub(r"(?<![\w.'])%s(?![\w'])(?!\.\w)" % re.escape(o), lambda _: n, out[-1])
            out.append(l)
        return out

    def columns(self, file, lines, lookup):
        """a table with the constant in the first column, which may be repeated"""
        present = {l.split('\t')[0] for l in lines if not l.startswith('#')}
        memo, out = {}, []
        for l in lines:
            first, tab, rest = l.partition('\t')
            if first.strip() and not l.startswith('#'):
                if first not in memo:
                    memo[first] = self.new_name(file, first, lookup(first), present)
                first = memo[first] or first
                l = first + tab + rest
            out.append(l)
        return out

    def words(self, file, lines):
        """lines of Lean names separated by spaces, after a page and a module"""
        out = []
        for l in lines:
            if not l.startswith('#'):
                ws = l.split(' ')
                l = ' '.join(ws[:2] + [self.new_name(file, w, self.lookup_lean(w), set(ws)) or w for w in ws[2:]])
            out.append(l)
        return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('-write', action='store_true', help='change the files')
    ap.add_argument('-renames', default=os.path.join(HERE, 'out/renames.tsv'))
    ap.add_argument('-root', default=HERE, help='the directory of the files')
    ap.add_argument('-mathlex', default=os.path.join(HERE, '../mathlex'))
    opt = ap.parse_args()
    r = Renamer(read_renames(opt.renames))
    p = lambda f: os.path.join(opt.root, f)
    jobs = [(p(f), f, r.table) for f in ('layers/revised.dkgf', 'mathlib.dkgf', 'structures.dkgf')]
    jobs += [(p(f), f, lambda n, ls: r.columns(n, ls, r.lookup_lean)) for f in ('mapping.tsv', 'binders.txt')]
    jobs += [(p('structures.txt'), 'structures.txt', r.words),
             (os.path.join(opt.mathlex, 'from-mathlib/alignments.tsv'), 'mathlex alignments.tsv',
              lambda n, ls: r.columns(n, ls, r.lookup_dk))]
    changed = {}
    for path, name, change in jobs:
        if not os.path.exists(path):
            print('not found, skipped: ' + path, file=sys.stderr)
            continue
        old = open(path, encoding='utf-8').read()
        new = '\n'.join(change(name, old.split('\n')))
        if new != old:
            changed[path] = new
    for f, o, n, _, _ in r.done:
        print('%s  %s: %s -> %s' % ('renamed' if opt.write else 'to rename', f, o, n))
    for f, o, n, why in r.unclear:
        print('UNCLEAR  %s: %s -> %s (%s)' % (f, o, n, why))
    if opt.write:
        for path, text in changed.items():
            with open(path + '.tmp', 'w', encoding='utf-8') as f:
                f.write(text)
            os.replace(path + '.tmp', path)
        if r.done:
            log, today = p('layers/renamed.tsv'), datetime.date.today().isoformat()
            first = not os.path.exists(log)
            with open(log, 'a', encoding='utf-8') as f:
                if first:
                    f.write('# The constants renamed in the files written by hand, by scripts/rename-constants.py: old, new, date\n')
                for o, n in dict.fromkeys((d[3], d[4]) for d in r.done):
                    f.write('%s\t%s\t%s\n' % (o, n, today))
    print('%d renamings%s, %d unclear' % (len(r.done), '' if opt.write else ' to do (-write does them)', len(r.unclear)))


if __name__ == '__main__':
    main()
