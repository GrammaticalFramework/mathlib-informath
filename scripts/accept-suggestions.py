#!/usr/bin/env python3
"""Move checked suggestions (layers/suggestions/*.dkgf) into the revised layer.

    python3 scripts/accept-suggestions.py [files]     # default: all suggestions

Checks the suggestions with scripts/check-layer.py first and stops if any is
bad. For each Mathlib constant, its entry in layers/revised.dkgf is replaced
by the suggested one (or added, at the end, with the suggestion's comments),
and the suggestion's file is removed. Suggestions for constants of Lean's core
are left in place, to be copied to mathlib.dkgf by hand. Afterwards run
definition-table.py, which copies the layer into definitions.dkgf.
"""
import glob, os, re, subprocess, sys
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(HERE)
LAYER = 'layers/revised.dkgf'


def main():
    files = sys.argv[1:] or sorted(glob.glob('layers/suggestions/*.dkgf'))
    if not files:
        print('no suggestions'); return
    r = subprocess.run([sys.executable, 'scripts/check-layer.py'] + files)
    if r.returncode:
        sys.exit('some suggestions are bad: nothing accepted')
    # the constants of Lean's core: the rows of layers/signatures.tsv marked core
    core_consts = {l.split('\t')[0] for l in open('layers/signatures.tsv', encoding='utf-8')
                   if l.rstrip('\n').endswith('\tcore')}
    layer = open(LAYER, encoding='utf-8').read().split('\n')
    accepted, core = 0, []
    for path in files:
        lines = open(path, encoding='utf-8').read().strip().split('\n')
        entries = [l for l in lines if re.match(r"^[A-Za-z_][\w'?!]* : ", l)]
        comments = [l for l in lines if l.startswith('#')]
        for e in entries:
            c = e.split(' : ')[0]
            if c in core_consts:
                core.append(path); continue
            i = next((k for k, l in enumerate(layer) if l.startswith(c + ' : ')), None)
            if i is None:
                layer += comments + [e]
            else:
                layer[i] = e
            accepted += 1
        if path not in core:
            os.remove(path)
    open(LAYER, 'w', encoding='utf-8').write('\n'.join(layer).rstrip('\n') + '\n')
    print('%d entries accepted into %s' % (accepted, LAYER))
    if core:
        print('for mathlib.dkgf by hand (constants of Lean\'s core): ' + ' '.join(core))


if __name__ == '__main__':
    main()
