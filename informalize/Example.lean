/- Examples of #informalize (Informalize.lean). Run from the project's directory:

    lake env lean informalize/Example.lean

with a RunInformath server that has the project's tables in its menu (Informalize.lean). -/
import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Data.Nat.Factorial.Basic
import Mathlib.Algebra.Group.Basic
import Mathlib.Algebra.BigOperators.Intervals
import Informalize

-- the server: http://localhost:8080 by default, or
-- set_option informalize.server "http://localhost:8094"

-- declarations of Mathlib
#informalize Nat.Prime.two_le
#informalize mul_inv_cancel

-- a declaration of this file
theorem double_pos (n : ℕ) (h : 0 < n) : 0 < 2 * n := by omega
#informalize double_pos

-- in French
set_option informalize.lang "Fre" in
#informalize Nat.Prime.two_le

-- a definition, a sum, a theorem with several hypotheses
#informalize Nat.Coprime
#informalize Finset.sum_range_succ
#informalize Nat.Prime.eq_one_or_self_of_dvd

-- several at once, in one request
#informalize Nat.Prime.two_le Nat.Coprime mul_inv_cancel

-- a definition of this file, and then all the declarations of this file so far
def IsSquare' (n : ℕ) : Prop := ∃ m, m * m = n
theorem four_isSquare : IsSquare' 4 := ⟨2, rfl⟩
#informalize

-- entries as lines of a .dkgf, with Lean's names: the rest of the line as it is
informal IsSquare' : "#1 is a square"
def Twin (p : ℕ) : Prop := p.Prime ∧ (p + 2).Prime
informal Twin : "#1 is a twin prime"
theorem twin_three : Twin 3 := ⟨Nat.prime_three, Nat.prime_five⟩
#informalize IsSquare' four_isSquare twin_three

-- a verbal form and a notation, separated by |
def addTo {α : Type} [Add α] (a b : α) : α := a + b
informal addTo : "the sum of #1 and #2" | $#1 \oplus #2$
#informalize addTo

-- definitions by cases and by recursion, by their equations
def half : ℕ → ℕ
  | 0 => 0
  | 1 => 0
  | n + 2 => half n + 1
informal half : "the half of #1"
#informalize half Nat.factorial Nat.gcd

-- drafts for the constants without entries: Try this inserts them before the command
def Cube (n : ℕ) : Prop := ∃ m, m * m * m = n
theorem cube_eight : Cube 8 := ⟨2, rfl⟩
#informalize cube_eight

-- proofs: the proof texts of the theorems, by terms and by tactics
theorem my_cases (n : ℕ) : n = 0 ∨ 0 < n := by
  rcases n with _ | m
  · left; rfl
  · right
    exact Nat.succ_pos m
set_option informalize.proofs true in
#informalize lt_of_lt_of_le Set.Subset.trans four_isSquare my_cases mul_inv_cancel

-- proofs by pattern matching, as intro, match and a tactic proof of each case
theorem my_le_double : ∀ n : ℕ, n ≤ n + n
  | 0 => le_refl 0
  | n + 1 => by omega
set_option informalize.proofs true in
#informalize Nat.Prime.two_le my_le_double
