import Mathlib

/-- A number whose square is even is even. -/
theorem even_of_even_sq (n : ℕ) (h : Even (n ^ 2)) : Even n := by
  by_contra hn
  have hodd : Odd n := Nat.not_even_iff_odd.mp hn
  have hsq : Odd (n ^ 2) := hodd.pow
  exact Nat.not_even_iff_odd.mpr hsq h

/-- No fraction in lowest terms has the square 2. -/
theorem sq_ne_two_mul_sq (m n : ℕ) (hmn : Nat.Coprime m n) : m ^ 2 ≠ 2 * n ^ 2 := by
  intro h
  have hm2 : Even (m ^ 2) := by
    rw [h]
    exact even_two_mul (n ^ 2)
  have hm : Even m := even_of_even_sq m hm2
  obtain ⟨k, hk⟩ := hm.two_dvd
  have hn2 : n ^ 2 = 2 * k ^ 2 := by
    rw [hk] at h
    linarith
  have hn : Even n := by
    apply even_of_even_sq
    rw [hn2]
    exact even_two_mul (k ^ 2)
  have hdvd : 2 ∣ Nat.gcd m n := Nat.dvd_gcd hm.two_dvd hn.two_dvd
  rw [hmn] at hdvd
  omega

/-- The square root of 2 is irrational. -/
theorem sqrt_two_irrational : Irrational (√2) := by
  rintro ⟨q, hq⟩
  have h2 : (q : ℝ) ^ 2 = 2 := by
    rw [hq]
    exact Real.sq_sqrt (by norm_num)
  have hq2 : q ^ 2 = 2 := by exact_mod_cast h2
  have hint : q.num ^ 2 = 2 * (q.den : ℤ) ^ 2 := by
    have hd : (q.den : ℚ) ≠ 0 := by exact_mod_cast q.den_ne_zero
    have hfrac : (q.num : ℚ) / q.den = q := q.num_div_den
    rw [← hfrac, div_pow, div_eq_iff (pow_ne_zero 2 hd)] at hq2
    exact_mod_cast hq2
  have hnat : q.num.natAbs ^ 2 = 2 * q.den ^ 2 := by
    zify
    rw [sq_abs]
    exact hint
  exact sq_ne_two_mul_sq q.num.natAbs q.den q.reduced hnat
