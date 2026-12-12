"""exporter/external/Thm<n>.lean: the statements of the theorems proved outside
Mathlib, with the definitions that they use, copied from their repositories at
the commits that 100.yaml links. Each piece follows a line
    -- from: <url>#L<line>
A theorem keeps its statement only: its proof is replaced by `sorry`. The files
are elaborated with this example's Mathlib, not with that of their projects.

    python3 scripts/extract.py <dir of the repositories>   # each in <owner>_<repo>
"""
import os, re, sys
REPOS = sys.argv[1]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'exporter', 'external')
START = r'(?:@\[[^\]]*\]\s*)?(?:noncomputable )?(?:def|abbrev|structure|inductive|theorem|lemma|instance)\s+'


def after_assign(text):
    depth = 0
    for k, ch in enumerate(text):
        depth += {'(': 1, '[': 1, '{': 1, '⟨': 1, ')': -1, ']': -1, '}': -1, '⟩': -1}.get(ch, 0)
        if depth == 0 and text[k:k + 2] == ':=':
            return k
    return None


def piece(repo, commit, path, name):
    """(url of the line, text) of a declaration with its docstring"""
    L = open(os.path.join(REPOS, repo.replace('/', '_'), path)).read().split('\n')
    i = next(k for k, l in enumerate(L) if re.match(START + re.escape(name) + r'(?![\w.\'])', l))
    d = i
    while d > 0 and re.match(r'@\[', L[d - 1]):
        d -= 1
    if L[d - 1].rstrip().endswith('-/'):
        c = d - 1
        while '/-' not in L[c]:
            c -= 1
        if '/--' in L[c]:         # a docstring, not a comment /- ... -/
            d = c
    e = i + 1                      # up to the next blank line outside, or line of a new command
    while e < len(L) and not (L[e - 1].strip() == '' and L[e][:1].strip() != '' and not L[e].startswith('|')) \
            and not re.match(r'(end|namespace|section|variable|open|/--|instance|@\[|lemma|theorem|def|mutual|attribute)\b', L[e]):
        if re.match(r'/--', L[e]) and not (e + 1 < len(L) and any(l.startswith('|') for l in L[e:e + 8])):
            break
        e += 1
    text = '\n'.join(L[d:e]).rstrip()
    text = '\n'.join(l for l in text.split('\n') if not l.startswith('@[expose]'))
    if re.match(START.replace('(?:def|abbrev|structure|inductive|theorem|lemma|instance)', '(?:theorem|lemma|instance)'), L[i]):
        k = text.index(L[i])
        text = text[:k + after_assign(text[k:])].rstrip() + ' := by sorry'
    return 'https://github.com/%s/blob/%s/%s#L%d' % (repo, commit, path, i + 1), text


def write(n, *parts):
    out = ['import Mathlib', '/-! Extracted by scripts/extract.py: the statement and its definitions; the proof is in the linked repository. -/', '']
    for p in parts:
        if isinstance(p, str):
            out += [p, '']
        else:
            url, text = piece(*p)
            out += ['-- from: ' + url, text, '']
    open(os.path.join(OUT, 'Thm%s.lean' % n), 'w').write('\n'.join(out))


def of(repo, commit, path):
    return lambda name, path=path: (repo, commit, path, name)


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    p = of('AlexKontorovich/PrimeNumberTheoremAnd', 'a5040887e6bb24f7c201db8568e7755c138b3878', 'PrimeNumberTheoremAnd/Wiener.lean')
    M = 'PrimeNumberTheoremAnd/MediumPNT.lean'
    write('05', 'open Real BigOperators ArithmeticFunction MeasureTheory Filter Set Asymptotics\nopen scoped Topology',
          'namespace PNT', p('cumsum'), p('WeakPNT'), p('ChebyshevPsi', M), 'local notation "ψ" => ChebyshevPsi', p('MediumPNT', M), 'end PNT')
    p = of('wwylele/Compass', '738da583822a43ffa8e6356b9f5629678cf700d7', 'Compass/Wiedijk8.lean')
    C = 'Compass/ConstructiblePoint.lean'
    plane = ('variable {V P : Type*}\n  [NormedAddCommGroup V] [InnerProductSpace ℝ V] [hrank : Fact (Module.finrank ℝ V = 2)]\n'
             '  [MetricSpace P] [NormedAddTorsor V P]')
    write('08', 'namespace EuclideanGeometry\n\n' + plane, 'mutual', p('ConstructiblePoint', C), p('ConstructibleLine', C),
          p('ConstructibleCircle', C), 'end', p('not_exist_angle_trisection'), p('not_exist_doubling_cube'), 'end EuclideanGeometry')
    p = of('Richiesutie/ParallelPostulate', '8ee502804263194ae40babeca9773127f1e0a085', 'ParallelPostulate/Hilbert/Defs.lean')
    write('12', 'namespace Hilbert\n\nvariable {P L : Type*}', p('Collinear'), p('OnRay'), p('SameSide'), p('HilbertPlane'),
          'namespace HilbertPlane\n\nvariable (H : HilbertPlane P L)', p('Parallel'), p('Playfair'), p('Archimedes'), p('Dedekind'),
          'end HilbertPlane', p('playfair_independent_continuous', 'ParallelPostulate/Hilbert/Independence.lean'), 'end Hilbert')
    p = of('tangentproofs/eulers-gem', 'a8155ae8a2e58e4dee838ae5841580a7c1488ff3', 'lean/EulersGem/Polytope.lean')
    write('13', 'open Set AffineSubspace', 'namespace EulersGem\n\nvariable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]',
          p('affDim', 'lean/EulersGem/AffDim.lean'), p('IsPolytope'), p('IsFaceOf'), 'end EulersGem',
          p('results_euler_polyhedron', 'lean/Results.lean'))
    c = 'c7c4564a2d2b8569c6b0b754ab2de02515355909'
    p = of('TauCetiProject/TauCeti', c, 'TauCeti/Analysis/Green/IndexOne.lean')
    G = 'TauCeti/Analysis/Green/Basic.lean'
    write('21', 'open MeasureTheory Set Filter Topology Bornology', 'noncomputable section',
          'variable {E : Type*} [TopologicalSpace E] [Bornology E] {K L S : Set E} {x : E}',
          'namespace TauCeti', p('filledHull', 'TauCeti/Topology/FilledHull.lean'), 'end TauCeti', 'namespace TauCeti.Contour',
          p('cauchyPVAt', 'TauCeti/Analysis/Contour/Cauchy/PrincipalValue/Basic.lean'),
          p('windingNumber', 'TauCeti/Analysis/Contour/Winding/Number/Basic.lean'), 'end TauCeti.Contour', 'namespace TauCeti.Green',
          p('circulationFun', G), p('curl', G), p('green_ac_index_one'), 'end TauCeti.Green')
    p = of('plby/lean-proofs', '8822f7ddef30fadbd92e1c6ab4ed897af356af5e', 'src/latest/HundredTheorems/Theorem28.lean')
    write('28', 'namespace Theorem28\n\nopen scoped Real\nopen EuclideanGeometry', p('pascal_hexagon'), 'end Theorem28')
    p = of('plby/lean-proofs', '8822f7ddef30fadbd92e1c6ab4ed897af356af5e', 'src/latest/HundredTheorems/Theorem87.lean')
    write('87', 'namespace Theorem87\n\nopen scoped EuclideanGeometry', p('Plane'), p('IntersectsIn'), p('UniqueIntersection'),
          p('desargues_plane'), 'end Theorem87')
    p = of('wwylele/Feuerbach', 'bdd66fa4be2db41e1ac5f1e2dd8c99ffb1b23a1b', 'Feuerbach/Basic.lean')
    v = 'variable {V : Type*} {P : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V] [MetricSpace P]\n  [NormedAddTorsor V P]'
    write('29a', 'open Affine Simplex Real EuclideanGeometry RealInnerProductSpace\n\n' + v, 'namespace Affine.Triangle',
          p('isExtTangent_exsphere_ninePointCircle'), p('isIntTangent_insphere_ninePointCircle'), 'end Affine.Triangle')
    p = of('Solarys431/unico-lean-proofs', '794568d279e377c34e3ab93a5e0626467f7d9e0d', 'UnicoProofs/Feuerbach/Main.lean')
    write('29b', 'namespace FeuerbachMain\n\nopen EuclideanGeometry Affine Module', v + ' [Fact (finrank ℝ V = 2)]',
          p('feuerbach_insphere'), p('feuerbach_exsphere'), 'end FeuerbachMain')
    p = of('corun1024/4ct', '3db71e0a786a1f19be04c5266fe3d06fed216885', 'FourColor/RealPlane.lean')
    write('32a', 'namespace FourColor', *[p(x) for x in ['Point', 'Region', 'PlaneMap', 'Rect', 'Rect.toRegion']],
          'instance : CoeFun Rect (fun _ => Point → Prop) := ⟨fun r z => z ∈ r.toRegion⟩',
          *[p(x) for x in ['IsOpenRegion', 'regionClosure', 'IsConnectedRegion', 'PlainMap', 'cover', 'Submap', 'AtMostRegions',
                           'SimpleMap', 'border', 'cornerMap', 'notCorner', 'Adjacent', 'Coloring', 'ColorableWith',
                           'FourColorTheorem']], p('fourColorTheorem', 'FourColor/Complete.lean'), 'end FourColor')
    p = of('RBarish-UTokyo/FourColorTheorem-Lean4', '20fa34599f5189dd569d96dd22f306c94ab1c446', 'Challenge.lean')
    write('32b', 'namespace FourColor.RealPlane',
          *[p(x) for x in ['Point', 'Region', 'Map', 'Interval', 'Rectangle', 'inInterval', 'inRectangle', 'union', 'intersect',
                           'NonemptyRegion', 'Subregion', 'Meet', 'PlainMap', 'cover', 'Submap', 'AtMostRegions', 'Open', 'closure',
                           'Connected', 'SimpleMap', 'border', 'cornerMap', 'notCorner', 'Adjacent', 'Coloring', 'ColorableWith']],
          p('four_color', 'Solution.lean'), 'end FourColor.RealPlane')
    # Puiseux/Basic.lean as a whole, as the instances of the statement need its lemmas
    repo = ('deancureton/Puiseux', '73e78681d7bb78ddb202e29cb92ab3c16b723126')
    L = open(os.path.join(REPOS, 'deancureton_Puiseux', 'Puiseux/Basic.lean')).read().split('\n')
    a = next(k for k, l in enumerate(L) if l.startswith('noncomputable section'))
    body = []
    for k in range(a, len(L)):
        if re.match(START, L[k]):      # the line with the name, above its docstring
            j = len(body)
            while j > 0 and body[j - 1].strip():
                j -= 1
            body.insert(j, '-- from: https://github.com/%s/blob/%s/Puiseux/Basic.lean#L%d' % (*repo, k + 1))
        body.append(L[k])
    write('41', '\n'.join(body), 'namespace PuiseuxSeries', (*repo, 'Puiseux/AlgClosed.lean', 'isAlgClosure'), 'end PuiseuxSeries')
    p = of('kim-em/isoperimetric', '919aa52aca02625e4525d67d688940261ab5d459', 'Isoperimetric/Statement.lean')
    write('43', 'noncomputable section\n\nopen Set MeasureTheory\n\nnamespace Isoperimetric', *[p(x) for x in
          ['Plane', 'trace', 'enclosed', 'length', 'area']], p('classical_isoperimetric', 'Isoperimetric/Main.lean'), 'end Isoperimetric')
    p = of('Solarys431/unico-lean-proofs', '794568d279e377c34e3ab93a5e0626467f7d9e0d', 'UnicoProofs/Platonici/Benchmark.lean')
    write('50', 'namespace LeanEval.Geometry.PlatonicClassification\n\nopen scoped Topology', p('E'), p('ConvexPolytope'),
          'namespace ConvexPolytope', *[p(x) for x in ['toSet', 'dim', 'IsFullDim', 'IsFace', 'faceDim', 'Flag', 'Isom',
                                                       'isSymmetry', 'IsRegular', 'Similar']], 'end ConvexPolytope',
          *[p(x) for x in ['regularPolytopes', 'regularSimilar', 'platonicCount']],
          p('platonicCount_three', 'UnicoProofs/Platonici/TeoremaPlatonici.lean'), 'end LeanEval.Geometry.PlatonicClassification')
    p = of('Solarys431/unico-lean-proofs', '794568d279e377c34e3ab93a5e0626467f7d9e0d', 'UnicoProofs/Morley.lean')
    write('84', 'noncomputable section\n\nopen Complex', p('raggio'), p('trisettore'), p('morley_classico'))
    p = of('rkirov/jordan_pick', 'b3c9b7cf7358bf81a077d78ad67e6e8247869ddd', 'JordanPick/PicksTheorem/EvalBridge.lean')
    write('92', 'namespace LeanEval.Geometry.PicksTheorem\n\nopen MeasureTheory',
          *[p(x) for x in ['toPlane', 'latPoly', 'inside', 'area', 'Adjacent', 'IsSimple', 'boundaryPts', 'interiorPts']],
          p('pick', 'JordanPick/PicksTheorem/EvalBridgeMain.lean'), 'end LeanEval.Geometry.PicksTheorem')
