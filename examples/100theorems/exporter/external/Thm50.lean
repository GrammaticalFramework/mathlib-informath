import Mathlib
/-! Extracted by scripts/extract.py: the statement and its definitions; the proof is in the linked repository. -/

namespace LeanEval.Geometry.PlatonicClassification

open scoped Topology

-- from: https://github.com/Solarys431/unico-lean-proofs/blob/794568d279e377c34e3ab93a5e0626467f7d9e0d/UnicoProofs/Platonici/Benchmark.lean#L40
/-- The Euclidean model space `ℝⁿ`. -/
abbrev E (n : ℕ) := EuclideanSpace ℝ (Fin n)

-- from: https://github.com/Solarys431/unico-lean-proofs/blob/794568d279e377c34e3ab93a5e0626467f7d9e0d/UnicoProofs/Platonici/Benchmark.lean#L44
/-- A **convex polytope** in `ℝⁿ`: the convex hull of a finite nonempty set
whose listed vertices are exactly the extreme points of the hull. -/
structure ConvexPolytope (n : ℕ) where
  vertices : Finset (E n)
  vertices_nonempty : vertices.Nonempty
  vertices_eq_extremePoints :
    (vertices : Set (E n)) =
      Set.extremePoints ℝ (convexHull ℝ ((vertices : Set (E n))))

namespace ConvexPolytope

-- from: https://github.com/Solarys431/unico-lean-proofs/blob/794568d279e377c34e3ab93a5e0626467f7d9e0d/UnicoProofs/Platonici/Benchmark.lean#L54
/-- The underlying convex set of the polytope. -/
def toSet {n : ℕ} (P : ConvexPolytope n) : Set (E n) :=
  convexHull ℝ ((P.vertices : Set (E n)))

-- from: https://github.com/Solarys431/unico-lean-proofs/blob/794568d279e377c34e3ab93a5e0626467f7d9e0d/UnicoProofs/Platonici/Benchmark.lean#L58
/-- The affine dimension of `P`. -/
noncomputable def dim {n : ℕ} (P : ConvexPolytope n) : ℕ :=
  Module.finrank ℝ (vectorSpan ℝ P.toSet)

-- from: https://github.com/Solarys431/unico-lean-proofs/blob/794568d279e377c34e3ab93a5e0626467f7d9e0d/UnicoProofs/Platonici/Benchmark.lean#L62
/-- `P` is **full-dimensional** if `dim P = n`. -/
def IsFullDim {n : ℕ} (P : ConvexPolytope n) : Prop := P.dim = n

-- from: https://github.com/Solarys431/unico-lean-proofs/blob/794568d279e377c34e3ab93a5e0626467f7d9e0d/UnicoProofs/Platonici/Benchmark.lean#L65
/-- A **face** of `P` is a nonempty exposed subset. -/
def IsFace {n : ℕ} (P : ConvexPolytope n) (F : Set (E n)) : Prop :=
  IsExposed ℝ P.toSet F ∧ F.Nonempty

-- from: https://github.com/Solarys431/unico-lean-proofs/blob/794568d279e377c34e3ab93a5e0626467f7d9e0d/UnicoProofs/Platonici/Benchmark.lean#L69
/-- The affine dimension of a subset of `ℝⁿ`. -/
noncomputable def faceDim {n : ℕ} (F : Set (E n)) : ℕ :=
  Module.finrank ℝ (vectorSpan ℝ F)

-- from: https://github.com/Solarys431/unico-lean-proofs/blob/794568d279e377c34e3ab93a5e0626467f7d9e0d/UnicoProofs/Platonici/Benchmark.lean#L74
/-- A **flag** of a full-dimensional `n`-polytope `P`: a strictly
increasing chain `F_0 ⊂ F_1 ⊂ ⋯ ⊂ F_{n−1}` of faces with `faceDim F_k = k`. -/
structure Flag {n : ℕ} (P : ConvexPolytope n) where
  face : Fin n → Set (E n)
  isFace : ∀ k, P.IsFace (face k)
  dim_eq : ∀ k : Fin n, faceDim (face k) = k.val
  strict_mono : ∀ i j : Fin n, i < j → face i ⊂ face j

-- from: https://github.com/Solarys431/unico-lean-proofs/blob/794568d279e377c34e3ab93a5e0626467f7d9e0d/UnicoProofs/Platonici/Benchmark.lean#L81
/-- Affine isometries of `ℝⁿ` — the rigid motions. -/
abbrev Isom (n : ℕ) := E n ≃ᵃⁱ[ℝ] E n

-- from: https://github.com/Solarys431/unico-lean-proofs/blob/794568d279e377c34e3ab93a5e0626467f7d9e0d/UnicoProofs/Platonici/Benchmark.lean#L84
/-- `φ` is a **symmetry** of `P` if it maps `P` onto itself. -/
def isSymmetry {n : ℕ} (P : ConvexPolytope n) (φ : Isom n) : Prop :=
  ((φ : E n → E n)) '' P.toSet = P.toSet

-- from: https://github.com/Solarys431/unico-lean-proofs/blob/794568d279e377c34e3ab93a5e0626467f7d9e0d/UnicoProofs/Platonici/Benchmark.lean#L89
/-- `P` is **regular** (Platonic) if it is full-dimensional and its
symmetry group acts transitively on its flags. -/
def IsRegular {n : ℕ} (P : ConvexPolytope n) : Prop :=
  P.IsFullDim ∧
    ∀ F G : P.Flag, ∃ φ : Isom n,
      P.isSymmetry φ ∧
        ∀ k : Fin n, ((φ : E n → E n)) '' F.face k = G.face k

-- from: https://github.com/Solarys431/unico-lean-proofs/blob/794568d279e377c34e3ab93a5e0626467f7d9e0d/UnicoProofs/Platonici/Benchmark.lean#L97
/-- Two polytopes are **similar** when related by a positive scaling and an
affine isometry. -/
def Similar {n : ℕ} (P Q : ConvexPolytope n) : Prop :=
  ∃ a : ℝ, 0 < a ∧ ∃ φ : Isom n,
    Q.toSet = (fun x : E n => a • x) '' ((φ : E n → E n) '' P.toSet)

end ConvexPolytope

-- from: https://github.com/Solarys431/unico-lean-proofs/blob/794568d279e377c34e3ab93a5e0626467f7d9e0d/UnicoProofs/Platonici/Benchmark.lean#L104
/-- The set of regular (Platonic) polytopes in dimension `d`. -/
def regularPolytopes (d : ℕ) : Set (ConvexPolytope d) :=
  {P | P.IsRegular}

-- from: https://github.com/Solarys431/unico-lean-proofs/blob/794568d279e377c34e3ab93a5e0626467f7d9e0d/UnicoProofs/Platonici/Benchmark.lean#L108
/-- The similarity relation on regular polytopes in dimension `d`. -/
def regularSimilar (d : ℕ) (P Q : regularPolytopes d) : Prop :=
  ConvexPolytope.Similar (P : ConvexPolytope d) (Q : ConvexPolytope d)

-- from: https://github.com/Solarys431/unico-lean-proofs/blob/794568d279e377c34e3ab93a5e0626467f7d9e0d/UnicoProofs/Platonici/Benchmark.lean#L113
/-- `p_d` — count of Platonic polytopes in dimension `d` up to similarity,
in `ℕ∞ = ℕ ∪ {⊤}` so `⊤` records "infinitely many". -/
noncomputable def platonicCount (d : ℕ) : ℕ∞ :=
  Set.encard {S : Set (regularPolytopes d) |
    ∃ P, S = {Q : regularPolytopes d | regularSimilar d P Q}}

-- from: https://github.com/Solarys431/unico-lean-proofs/blob/794568d279e377c34e3ab93a5e0626467f7d9e0d/UnicoProofs/Platonici/TeoremaPlatonici.lean#L49
/-- **I SOLIDI PLATONICI SONO CINQUE.** -/
theorem platonicCount_three : platonicCount 3 = 5 := by sorry

end LeanEval.Geometry.PlatonicClassification
