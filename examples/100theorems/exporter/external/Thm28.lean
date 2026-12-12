import Mathlib
/-! Extracted by scripts/extract.py: the statement and its definitions; the proof is in the linked repository. -/

namespace Theorem28

open scoped Real
open EuclideanGeometry

-- from: https://github.com/plby/lean-proofs/blob/8822f7ddef30fadbd92e1c6ab4ed897af356af5e/src/latest/HundredTheorems/Theorem28.lean#L729
/--
Pascal's hexagon theorem (circle version, cf. HOL Light 28).

Six distinct points `x₁, …, x₆` on a circle with center `c` and radius `r`,
and points `x₇, x₈, x₉` which are intersections of appropriate pairs of
(chords) lines, imply that `x₇, x₈, x₉` are collinear.
-/
theorem pascal_hexagon
    (c : EuclideanSpace ℝ (Fin 2)) (r : ℝ)
    (x₁ x₂ x₃ x₄ x₅ x₆ x₇ x₈ x₉ : EuclideanSpace ℝ (Fin 2))
    (h_pairwise :
      List.Pairwise (· ≠ ·) [x₁, x₂, x₃, x₄, x₅, x₆])
    (hx₁ : dist c x₁ = r)
    (hx₂ : dist c x₂ = r)
    (hx₃ : dist c x₃ = r)
    (hx₄ : dist c x₄ = r)
    (hx₅ : dist c x₅ = r)
    (hx₆ : dist c x₆ = r)
    (h195 : Collinear ℝ {x₁, x₉, x₅})
    (h186 : Collinear ℝ {x₁, x₈, x₆})
    (h294 : Collinear ℝ {x₂, x₉, x₄})
    (h276 : Collinear ℝ {x₂, x₇, x₆})
    (h384 : Collinear ℝ {x₃, x₈, x₄})
    (h375 : Collinear ℝ {x₃, x₇, x₅}) :
    Collinear ℝ {x₇, x₈, x₉} := by sorry

end Theorem28
