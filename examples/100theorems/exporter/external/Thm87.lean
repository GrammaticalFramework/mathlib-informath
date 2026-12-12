import Mathlib
/-! Extracted by scripts/extract.py: the statement and its definitions; the proof is in the linked repository. -/

namespace Theorem87

open scoped EuclideanGeometry

-- from: https://github.com/plby/lean-proofs/blob/8822f7ddef30fadbd92e1c6ab4ed897af356af5e/src/latest/HundredTheorems/Theorem87.lean#L21
/-- The (standard) Euclidean plane as a real inner product space. -/
abbrev Plane : Type := EuclideanSpace ℝ (Fin 2)

-- from: https://github.com/plby/lean-proofs/blob/8822f7ddef30fadbd92e1c6ab4ed897af356af5e/src/latest/HundredTheorems/Theorem87.lean#L24
/-- `P` is a common point of the lines determined by `(A,B)` and `(A',B')`. -/
def IntersectsIn (A B A' B' P : Plane) : Prop :=
  Collinear ℝ ({A, B, P} : Set Plane) ∧
  Collinear ℝ ({A', B', P} : Set Plane)

-- from: https://github.com/plby/lean-proofs/blob/8822f7ddef30fadbd92e1c6ab4ed897af356af5e/src/latest/HundredTheorems/Theorem87.lean#L29
/-- `P` is the **unique** intersection point of the lines through `A,B` and `A',B'`. -/
def UniqueIntersection (A B A' B' P : Plane) : Prop :=
  IntersectsIn A B A' B' P ∧
  ∀ Q : Plane,
    IntersectsIn A B A' B' Q → Q = P

-- from: https://github.com/plby/lean-proofs/blob/8822f7ddef30fadbd92e1c6ab4ed897af356af5e/src/latest/HundredTheorems/Theorem87.lean#L510
theorem desargues_plane
  {A B C A' B' C' O Pab Pbc Pca : Plane}
  -- concurrency at O
  (hO_AA' : Collinear ℝ ({A, A', O} : Set Plane))
  (hO_BB' : Collinear ℝ ({B, B', O} : Set Plane))
  (hO_CC' : Collinear ℝ ({C, C', O} : Set Plane))
  -- unique intersections of corresponding sides
  (hPab : UniqueIntersection A B A' B' Pab)
  (hPbc : UniqueIntersection B C B' C' Pbc)
  (hPca : UniqueIntersection C A C' A' Pca) :
  -- conclusion: these three intersection points are collinear
  Collinear ℝ ({Pab, Pbc, Pca} : Set Plane) := by sorry

end Theorem87
