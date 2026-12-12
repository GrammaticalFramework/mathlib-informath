import Mathlib
/-! Extracted by scripts/extract.py: the statement and its definitions; the proof is in the linked repository. -/

namespace LeanEval.Geometry.PicksTheorem

open MeasureTheory

-- from: https://github.com/rkirov/jordan_pick/blob/b3c9b7cf7358bf81a077d78ad67e6e8247869ddd/JordanPick/PicksTheorem/EvalBridge.lean#L21
/-- Coordinatewise cast of a lattice point to the plane. -/
def toPlane (z : ℤ × ℤ) : ℝ × ℝ := ((z.1 : ℝ), (z.2 : ℝ))

-- from: https://github.com/rkirov/jordan_pick/blob/b3c9b7cf7358bf81a077d78ad67e6e8247869ddd/JordanPick/PicksTheorem/EvalBridge.lean#L24
/-- The lattice polygon on integer vertex data `v`. -/
def latPoly {n : ℕ} (v : Fin n → ℤ × ℤ) : Polygon (ℝ × ℝ) n :=
  ⟨fun i => toPlane (v i)⟩

-- from: https://github.com/rkirov/jordan_pick/blob/b3c9b7cf7358bf81a077d78ad67e6e8247869ddd/JordanPick/PicksTheorem/EvalBridge.lean#L29
/-- The open interior region of a planar curve `S`: points off `S` whose
component in `Sᶜ` is bounded (the Jordan interior for a simple closed curve). -/
def inside (S : Set (ℝ × ℝ)) : Set (ℝ × ℝ) :=
  {x | x ∉ S ∧ Bornology.IsBounded (connectedComponentIn Sᶜ x)}

-- from: https://github.com/rkirov/jordan_pick/blob/b3c9b7cf7358bf81a077d78ad67e6e8247869ddd/JordanPick/PicksTheorem/EvalBridge.lean#L33
/-- Enclosed area: Lebesgue measure of the interior region. -/
noncomputable def area (S : Set (ℝ × ℝ)) : ℝ := (volume (inside S)).toReal

-- from: https://github.com/rkirov/jordan_pick/blob/b3c9b7cf7358bf81a077d78ad67e6e8247869ddd/JordanPick/PicksTheorem/EvalBridge.lean#L36
/-- Cyclic adjacency of edge indices. -/
def Adjacent {n : ℕ} (i j : Fin n) : Prop :=
  finRotate n i = j ∨ finRotate n j = i

-- from: https://github.com/rkirov/jordan_pick/blob/b3c9b7cf7358bf81a077d78ad67e6e8247869ddd/JordanPick/PicksTheorem/EvalBridge.lean#L40
/-- A simple (Jordan) polygon. -/
def IsSimple {n : ℕ} (poly : Polygon (ℝ × ℝ) n) : Prop :=
  poly.HasNondegenerateEdges ∧
  (∀ i j : Fin n, i ≠ j → ¬ Adjacent i j →
      Disjoint (poly.edgeSet ℝ i) (poly.edgeSet ℝ j)) ∧
  (∀ i : Fin n, poly.edgeSet ℝ i ∩ poly.edgeSet ℝ (finRotate n i)
      = {poly (finRotate n i)})

-- from: https://github.com/rkirov/jordan_pick/blob/b3c9b7cf7358bf81a077d78ad67e6e8247869ddd/JordanPick/PicksTheorem/EvalBridge.lean#L48
/-- Number of boundary lattice points. -/
noncomputable def boundaryPts {n : ℕ} (v : Fin n → ℤ × ℤ) : ℕ :=
  Nat.card {z : ℤ × ℤ | toPlane z ∈ (latPoly v).boundary (R := ℝ)}

-- from: https://github.com/rkirov/jordan_pick/blob/b3c9b7cf7358bf81a077d78ad67e6e8247869ddd/JordanPick/PicksTheorem/EvalBridge.lean#L52
/-- Number of interior lattice points. -/
noncomputable def interiorPts {n : ℕ} (v : Fin n → ℤ × ℤ) : ℕ :=
  Nat.card {z : ℤ × ℤ | toPlane z ∈ inside ((latPoly v).boundary (R := ℝ))}

-- from: https://github.com/rkirov/jordan_pick/blob/b3c9b7cf7358bf81a077d78ad67e6e8247869ddd/JordanPick/PicksTheorem/EvalBridgeMain.lean#L103
/-- **Pick's theorem** (eval statement), reduced to our `Pick.pick`. -/
theorem pick {n : ℕ} (hn : 3 ≤ n) (v : Fin n → ℤ × ℤ)
    (hsimple : IsSimple (latPoly v)) :
    area ((latPoly v).boundary (R := ℝ))
      = (interiorPts v : ℝ) + (boundaryPts v : ℝ) / 2 - 1 := by sorry

end LeanEval.Geometry.PicksTheorem
