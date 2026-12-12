import Mathlib
/-! The list names the type `Nat`: Lean generates its induction principle `Nat.rec`
from the definition. Here it is stated for propositions. -/

-- from: https://github.com/leanprover/lean4/blob/v4.36.0-rc2/src/Init/Prelude.lean
/-- `Nat.rec` for a proposition: the principle that Lean generates from the definition of `Nat`. -/
theorem Nat.induction (P : ℕ → Prop) (zero : P 0) (succ : ∀ n, P n → P (n + 1)) : ∀ n, P n :=
  Nat.rec zero succ
