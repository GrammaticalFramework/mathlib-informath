import Mathlib
/-! Extracted by scripts/extract.py: the statement and its definitions; the proof is in the linked repository. -/

noncomputable section

open Complex

-- from: https://github.com/Solarys431/unico-lean-proofs/blob/794568d279e377c34e3ab93a5e0626467f7d9e0d/UnicoProofs/Morley.lean#L337
/-- La semiretta aperta uscente da `X` con direzione `d`. -/
def raggio (X d : ℂ) : Set ℂ := {w | ∃ t : ℝ, 0 < t ∧ w = X + (t : ℂ) * d}

-- from: https://github.com/Solarys431/unico-lean-proofs/blob/794568d279e377c34e3ab93a5e0626467f7d9e0d/UnicoProofs/Morley.lean#L571
/-- Trisettore dell'angolo interno in `X` del triangolo `X Y Z`, adiacente al lato
`XY`: la semiretta da `X` che ruota la direzione `Y − X` di un terzo dell'angolo
orientato da `XY` a `XZ` (il segno di `arg` codifica l'orientazione). -/
def trisettore (X Y Z : ℂ) : Set ℂ :=
  raggio X (exp ((↑(((Z - X) / (Y - X)).arg / 3) : ℂ) * I) * (Y - X))

-- from: https://github.com/Solarys431/unico-lean-proofs/blob/794568d279e377c34e3ab93a5e0626467f7d9e0d/UnicoProofs/Morley.lean#L1037
/-- **Teorema di Morley, forma classica.** In un triangolo con vertici non
allineati, i tre punti d'incontro dei trisettori adiacenti a ciascun lato
formano un triangolo equilatero. -/
theorem morley_classico (A B C P₁ P₂ P₃ : ℂ)
    (hnc : ¬ Collinear ℝ ({A, B, C} : Set ℂ))
    (h₁ : P₁ ∈ trisettore A B C ∩ trisettore B A C)
    (h₂ : P₂ ∈ trisettore B C A ∩ trisettore C B A)
    (h₃ : P₃ ∈ trisettore C A B ∩ trisettore A C B) :
    dist P₁ P₂ = dist P₂ P₃ ∧ dist P₂ P₃ = dist P₃ P₁ := by sorry
