import Mathlib
/-! Extracted by scripts/extract.py: the statement and its definitions; the proof is in the linked repository. -/

namespace FeuerbachMain

open EuclideanGeometry Affine Module

variable {V : Type*} {P : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V] [MetricSpace P]
  [NormedAddTorsor V P] [Fact (finrank ℝ V = 2)]

-- from: https://github.com/Solarys431/unico-lean-proofs/blob/794568d279e377c34e3ab93a5e0626467f7d9e0d/UnicoProofs/Feuerbach/Main.lean#L135
/-- **FEUERBACH'S THEOREM, internal part.** The nine-point circle of every
triangle in the Euclidean plane is tangent internally to the incircle. -/
theorem feuerbach_insphere (t : Triangle ℝ P) :
    t.insphere.IsIntTangent t.ninePointCircle := by sorry

-- from: https://github.com/Solarys431/unico-lean-proofs/blob/794568d279e377c34e3ab93a5e0626467f7d9e0d/UnicoProofs/Feuerbach/Main.lean#L184
/-- **FEUERBACH'S THEOREM, external part.** The nine-point circle of every
triangle in the Euclidean plane is tangent externally to each of the three
excircles. -/
theorem feuerbach_exsphere (t : Triangle ℝ P) (i : Fin 3) :
    (t.exsphere {i}).IsExtTangent t.ninePointCircle := by sorry

end FeuerbachMain
