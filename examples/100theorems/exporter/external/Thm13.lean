import Mathlib
/-! Extracted by scripts/extract.py: the statement and its definitions; the proof is in the linked repository. -/

open Set AffineSubspace

namespace EulersGem

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

-- from: https://github.com/tangentproofs/eulers-gem/blob/a8155ae8a2e58e4dee838ae5841580a7c1488ff3/lean/EulersGem/AffDim.lean#L35
/-- Affine dimension of a set, Isabelle-style:
* empty set ↦ `-1`
* otherwise ↦ `finDim` of its affine span (as `ℤ`).

Junk value `0` when the direction is infinite-dimensional (inherited from
`Module.finrank` / `AffineSubspace.finDim`). Prefer a `[FiniteDimensional ℝ E]`
context for Euler-characteristic arguments. -/
noncomputable def affDim (s : Set E) : ℤ :=
  match (affineSpan ℝ s).finDim with
  | ⊥ => -1
  | (n : ℕ) => n

-- from: https://github.com/tangentproofs/eulers-gem/blob/a8155ae8a2e58e4dee838ae5841580a7c1488ff3/lean/EulersGem/Polytope.lean#L47
/-- `S` is a polytope: convex hull of a finite set (V-description).
Isabelle: `polytope`. -/
def IsPolytope (S : Set E) : Prop :=
  ∃ V : Set E, V.Finite ∧ S = convexHull ℝ V

-- from: https://github.com/tangentproofs/eulers-gem/blob/a8155ae8a2e58e4dee838ae5841580a7c1488ff3/lean/EulersGem/Polytope.lean#L52
/-- Face relation: Isabelle `face_of` = extreme + convex.
Mathlib `IsExtreme` alone does not require convexity of the face. -/
structure IsFaceOf (S T : Set E) : Prop where
  isExtreme : IsExtreme ℝ S T
  convex : Convex ℝ T

end EulersGem

-- from: https://github.com/tangentproofs/eulers-gem/blob/a8155ae8a2e58e4dee838ae5841580a7c1488ff3/lean/Results.lean#L65
/-- **Euler's polyhedron formula in real three-space.** The only geometric
hypotheses are that `p` is a finite convex hull and has affine dimension three. -/
theorem results_euler_polyhedron {p : Set (EuclideanSpace ℝ (Fin 3))}
    (hP : EulersGem.IsPolytope p) (hdim : EulersGem.affDim p = 3) :
    ({f : Set (EuclideanSpace ℝ (Fin 3)) |
      EulersGem.IsFaceOf p f ∧ EulersGem.affDim f = 0}.ncard : ℤ) -
    ({f : Set (EuclideanSpace ℝ (Fin 3)) |
      EulersGem.IsFaceOf p f ∧ EulersGem.affDim f = 1}.ncard : ℤ) +
    ({f : Set (EuclideanSpace ℝ (Fin 3)) |
      EulersGem.IsFaceOf p f ∧ EulersGem.affDim f = 2}.ncard : ℤ) = 2 := by sorry
