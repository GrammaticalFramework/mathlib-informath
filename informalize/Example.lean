/- Examples of #informalize (Informalize.lean). Run from the project's directory:

    lake env lean informalize/Example.lean

with a RunInformath server that has the project's tables in its menu (Informalize.lean). -/
import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Algebra.Group.Basic
import Mathlib.Algebra.BigOperators.Intervals
import Informalize

set_option informalize.server "http://localhost:8094"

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

-- with an entry for IsSquare' in a file of one's own
set_option informalize.entries "informalize/example.dkgf" in
#informalize IsSquare' four_isSquare
