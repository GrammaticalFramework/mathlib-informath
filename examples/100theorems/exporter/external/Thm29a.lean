import Mathlib
/-! Extracted by scripts/extract.py: the statement and its definitions; the proof is in the linked repository. -/

open Affine Simplex Real EuclideanGeometry RealInnerProductSpace

variable {V : Type*} {P : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V] [MetricSpace P]
  [NormedAddTorsor V P]

namespace Affine.Triangle

-- from: https://github.com/wwylele/Feuerbach/blob/bdd66fa4be2db41e1ac5f1e2dd8c99ffb1b23a1b/Feuerbach/Basic.lean#L714
/--
**Feuerbach's Theorem** for excircles
-/
theorem isExtTangent_exsphere_ninePointCircle (s : Affine.Triangle ℝ P)
    (signs : Finset (Fin 3)) (h1 : signs ≠ ∅) (h2 : signs ≠ Finset.univ) :
    (s.exsphere signs).IsExtTangent s.ninePointCircle := by sorry

-- from: https://github.com/wwylele/Feuerbach/blob/bdd66fa4be2db41e1ac5f1e2dd8c99ffb1b23a1b/Feuerbach/Basic.lean#L726
/--
**Feuerbach's Theorem** for incircle
-/
theorem isIntTangent_insphere_ninePointCircle (s : Affine.Triangle ℝ P) :
    s.insphere.IsIntTangent s.ninePointCircle := by sorry

end Affine.Triangle
