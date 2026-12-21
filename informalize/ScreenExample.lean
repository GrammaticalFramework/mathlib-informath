import Mathlib.Data.Nat.Prime.Basic
import Formalize

-- a concept defined in Lean, and its wording
def Twin (p : ℕ) : Prop :=
  p.Prime ∧ (p + 2).Prime
informal Twin : "#1 is a twin prime"

-- from Lean to text
theorem twin_three : Twin 3 :=
  ⟨Nat.prime_three, Nat.prime_five⟩
#informalize Twin twin_three

-- from text to Lean
#formalize r"Let $p \in \mathbb{N}$ such that
  $p$ is a twin prime. Then $p > 2$."

