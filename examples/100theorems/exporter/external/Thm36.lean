import Mathlib
/-! Brouwer's theorem, translated by hand from Lean 3 (the proof is in the linked repository). -/

-- from: https://github.com/Shamrock-Frost/BrouwerFixedPoint/blob/master/src/brouwer_fixed_point.lean#L274
theorem brouwer_fixed_point {V : Type*}
    [NormedAddCommGroup V] [NormedSpace ℝ V] [FiniteDimensional ℝ V] :
    ∀ s : Set V, Convex ℝ s → IsCompact s → s.Nonempty →
      ∀ f : C(s, s), ∃ x, f x = x := by sorry
