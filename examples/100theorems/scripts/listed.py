"""The declarations of 100.yaml (docs/100.yaml of Mathlib, from which
https://leanprover-community.github.io/100.html is made): theorem number ->
the names of Mathlib's and the Archive's declarations (their modules are listed
in scripts/modules.txt).

    python3 scripts/listed.py      # -> work/decls.txt
"""
import os, re, yaml
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..'))
MATHLIB = os.environ.get('MATHLIB', os.path.abspath(os.path.join(ROOT, '..', '..', '..', 'mathlib4')))

# names that the checkout of Mathlib does not have yet (renamed since)
OLDER = {'AddCircle.fourierCoeff': 'fourierCoeff',
         'AddCircle.hasSum_fourier_series_L2': 'hasSum_fourier_series_L2'}
# definitions that the statements of the Archive use, shown with them
DEFINITIONS = {30: ['Ballot.countedSequence', 'Ballot.staysPositive'],
               54: ['Konigsberg.Verts', 'Konigsberg.edges', 'Konigsberg.adj', 'Konigsberg.graph'],
               82: ['Theorems100.«82».Cube', 'Theorems100.«82».Cube.side', 'Theorems100.«82».Cube.toSet',
                    'Theorems100.«82».Cube.unitCube'],
               99: ['BuffonsNeedle.needleProjX', 'BuffonsNeedle.needleCrossesIndicator', 'BuffonsNeedle.N']}
# Nat is listed for induction: Nat.rec, stated in exporter/external/Thm74.lean
ELSEWHERE = {'Nat': []}


def theorems():
    return yaml.safe_load(open(os.path.join(ROOT, '100.yaml')))


def listed(e):
    ds = e.get('decls') or ([e['decl']] if e.get('decl') else [])
    ds = ds + ([e['statement']] if e.get('statement') else [])
    return [OLDER.get(d, d) for d in ds if d not in ELSEWHERE]


if __name__ == '__main__':
    names = [d for n, e in theorems().items() for d in DEFINITIONS.get(int(n), []) + listed(e)]
    os.makedirs(os.path.join(ROOT, 'work'), exist_ok=True)
    open(os.path.join(ROOT, 'work', 'decls.txt'), 'w').write('\n'.join(n for n in names) + '\n')
    print(len(names), 'declarations')
