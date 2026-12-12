import Mathlib
/-! Extracted by scripts/extract.py: the statement and its definitions; the proof is in the linked repository. -/

noncomputable section

open Set MeasureTheory

namespace Isoperimetric

-- from: https://github.com/kim-em/isoperimetric/blob/919aa52aca02625e4525d67d688940261ab5d459/Isoperimetric/Statement.lean#L23
/-- The Euclidean plane, with its standard norm and Lebesgue volume. -/
abbrev Plane := EuclideanSpace ℝ (Fin 2)

-- from: https://github.com/kim-em/isoperimetric/blob/919aa52aca02625e4525d67d688940261ab5d459/Isoperimetric/Statement.lean#L33
/-- The geometric trace, including the identified endpoints. -/
def trace (γ : ℝ → Plane) : Set Plane := γ '' Icc 0 1

-- from: https://github.com/kim-em/isoperimetric/blob/919aa52aca02625e4525d67d688940261ab5d459/Isoperimetric/Statement.lean#L36
/-- The bounded connected components of the complement of the trace. -/
def enclosed (γ : ℝ → Plane) : Set Plane :=
  {p | p ∉ trace γ ∧ Bornology.IsBounded (connectedComponentIn (trace γ)ᶜ p)}

-- from: https://github.com/kim-em/isoperimetric/blob/919aa52aca02625e4525d67d688940261ab5d459/Isoperimetric/Statement.lean#L40
/-- Geometric length; its finiteness must be proved before using `toReal`. -/
def length (γ : ℝ → Plane) : ℝ := (eVariationOn γ (Icc 0 1)).toReal

-- from: https://github.com/kim-em/isoperimetric/blob/919aa52aca02625e4525d67d688940261ab5d459/Isoperimetric/Statement.lean#L43
/-- Actual Lebesgue area; its finiteness must be proved before using `toReal`. -/
def area (γ : ℝ → Plane) : ℝ := (volume (enclosed γ)).toReal

-- from: https://github.com/kim-em/isoperimetric/blob/919aa52aca02625e4525d67d688940261ab5d459/Isoperimetric/Main.lean#L46
/-- A public formulation with precisely the four geometric hypotheses, and with
length and area defined by total variation and genuine Jordan-interior volume. -/
theorem classical_isoperimetric (γ : ℝ → EuclideanSpace ℝ (Fin 2))
    (hcontinuous : ContinuousOn γ (Icc 0 1)) (hclosed : γ 0 = γ 1)
    (hsimple : InjOn γ (Ico 0 1)) (hrectifiable : BoundedVariationOn γ (Icc 0 1)) :
    4 * Real.pi * area γ ≤ length γ ^ 2 ∧
      (4 * Real.pi * area γ = length γ ^ 2 ↔
        ∃ (c : Plane) (r : ℝ), 0 < r ∧ trace γ = Metric.sphere c r) := by sorry

end Isoperimetric
