import Mathlib
/-! Ramsey's theorem, translated by hand from Lean 3 (the proof is in the linked repository). -/

namespace Ramsey

-- from: https://github.com/b-mehta/combinatorics/blob/extras/src/inf_ramsey.lean#L16
/-- The sets of `r` elements of `m` (Lean 3: `rset'`, written `r-edges_of m`). -/
def rset (r : ℕ) {α : Type*} (m : Set α) : Set (Finset α) := {x | x.card = r ∧ ∀ t ∈ x, t ∈ m}

-- from: https://github.com/b-mehta/combinatorics/blob/extras/src/inf_ramsey.lean#L29
theorem ramsey_r {α : Type} (K : Finset α) {r : ℕ} {M₁ : Set ℕ} (hM₁ : M₁.Infinite)
    (c : Finset ℕ → α) (h : ∀ e ∈ rset r M₁, c e ∈ K) :
    ∃ M₂ ⊆ M₁, M₂.Infinite ∧ ∃ col ∈ K, ∀ i ∈ rset r M₂, c i = col := by sorry

end Ramsey
