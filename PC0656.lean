import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-!
# Local algebra for a three-colour interface

The one-site transfer can remove a lower neighbour from an observable.
The pin comparison supplies a function with expectations of opposite signs.
-/

namespace PC0656

abbrev Colour := Fin 3

def kernel (t : ℝ) (a b : Colour) : ℝ := if a = b then t else 1

def transfer (t : ℝ) (w f : Colour → ℝ) (b : Colour) : ℝ :=
  ∑ a : Colour, kernel t a b * w a * f a

def mass (w f : Colour → ℝ) : ℝ := ∑ a : Colour, w a * f a

/-- Separate the diagonal correction from the all-ones matrix. -/
theorem transfer_formula (t : ℝ) (w f : Colour → ℝ) (b : Colour) :
    transfer t w f b = (t - 1) * (w b * f b) + mass w f := by
  have h (a : Colour) :
      kernel t a b * w a * f a =
        (if a = b then (t - 1) * (w b * f b) else 0) + w a * f a := by
    by_cases e : a = b
    · subst a
      simp only [kernel, ite_true]
      ring
    · simp [kernel, e]
  unfold transfer mass
  simp_rw [h]
  rw [Finset.sum_add_distrib]
  simp

theorem transfer_sum (t : ℝ) (w f : Colour → ℝ) :
    ∑ b : Colour, transfer t w f b = (t + 2) * mass w f := by
  simp only [Fin.sum_univ_three, transfer_formula, mass]
  ring

/-- Every right-hand side specifies exactly one replacement observable. -/
theorem unique_replacement (t : ℝ) (ht : 0 < t) (hlt : t < 1)
    (w : Colour → ℝ) (hw : ∀ a, 0 < w a) (g : Colour → ℝ) :
    ∃! f : Colour → ℝ, ∀ b, transfer t w f b = g b := by
  have hd : t - 1 ≠ 0 := sub_ne_zero.mpr hlt.ne
  have hs : t + 2 ≠ 0 := by linarith
  let s := (∑ b : Colour, g b) / (t + 2)
  have hsum : (t + 2) * s = ∑ b : Colour, g b := mul_div_cancel₀ _ hs
  let f := fun a => (g a - s) / ((t - 1) * w a)
  have hf (a : Colour) : (t - 1) * (w a * f a) = g a - s := by
    rw [← mul_assoc]
    exact mul_div_cancel₀ _ (mul_ne_zero hd (hw a).ne')
  have hm : mass w f = s := by
    apply mul_left_cancel₀ hd
    rw [mass, Fin.sum_univ_three, mul_add, mul_add, hf, hf, hf]
    rw [Fin.sum_univ_three] at hsum
    linarith only [hsum]
  refine ⟨f, fun b => ?_, ?_⟩
  · rw [transfer_formula, hf, hm, sub_add_cancel]
  · intro u hu
    have hu_mass : mass w u = s := by
      apply mul_left_cancel₀ hs
      rw [← transfer_sum, hsum]
      simp_rw [hu]
    funext b
    apply mul_left_cancel₀ (hw b).ne'
    apply mul_left_cancel₀ hd
    rw [hf, eq_sub_iff_add_eq, ← hu_mass, ← transfer_formula, hu]

/-- Specialize the inverse to the conditional numerator for an old observable. -/
theorem eliminate_neighbour (t : ℝ) (ht : 0 < t) (hlt : t < 1)
    (w : Colour → ℝ) (hw : ∀ a, 0 < w a) (G : Colour → Colour → ℝ) :
    ∃! f : Colour → ℝ, ∀ b,
      (∑ a : Colour, kernel t a b * w a * f a) =
        ∑ a : Colour, kernel t a b * w a * G a b :=
  unique_replacement t ht hlt w hw (fun b => transfer t w (fun a => G a b) b)

/-- The two pins have strictly ordered means for the contrast 0, 1, -1.
The weights x, y, z omit the edge to the pinned neighbour. -/
theorem pin_order (t x y z : ℝ) (ht : 0 < t) (hlt : t < 1)
    (hx : 0 < x) (hy : 0 < y) (hz : 0 < z) :
    (t*y-z)/(x+t*y+z) < (y-t*z)/(x+y+t*z) := by
  apply (div_lt_div_iff₀ (by positivity) (by positivity)).mpr
  have h : 0 < (1-t) * (x*(y+z) + 2*y*z*(1+t)) := by
    have : 0 < 1-t := sub_pos.mpr hlt
    positivity
  linarith only [h]

noncomputable def contrast (p q d : ℝ) : ℝ := (2*d-p-q)/(p-q)

theorem contrast_signs (p q : ℝ) (hpq : p < q) :
    contrast p q p = 1 ∧ contrast p q q = -1 := by
  have hn : p-q ≠ 0 := sub_ne_zero.mpr hpq.ne
  unfold contrast
  constructor <;> apply (div_eq_iff hn).mpr <;> ring

theorem contrast_odd (p q d : ℝ) :
    contrast (-q) (-p) (-d) = -contrast p q d := by
  unfold contrast
  rw [← neg_div, show -q - -p = p - q by ring]
  congr 1
  ring

/-- Moving the observable commutes with relabelling both the weights and the data. -/
theorem replacement_equivariant (t : ℝ) (ht : 0 < t) (hlt : t < 1)
    (w v f h : Colour → ℝ) (hv : ∀ a, 0 < v a) (π : Equiv.Perm Colour)
    (hw : ∀ a, v (π a) = w a)
    (hg : ∀ b, transfer t v h (π b) = transfer t w f b) :
    ∀ a, h (π a) = f a := by
  let alt := fun a => f (π.symm a)
  have ha : ∀ b, transfer t v alt b = transfer t v h b := by
    intro c
    obtain ⟨b, rfl⟩ := π.surjective c
    rw [hg]
    unfold transfer
    rw [← Equiv.sum_comp π (fun a => kernel t a (π b) * v a * alt a)]
    simp [kernel, hw, alt]
  have hEq : alt = h :=
    (unique_replacement t ht hlt v hv (transfer t v h)).unique ha (fun _ => rfl)
  intro a
  rw [← hEq]
  simp [alt]

#print axioms replacement_equivariant
#print axioms transfer_formula
#print axioms transfer_sum
#print axioms unique_replacement
#print axioms eliminate_neighbour
#print axioms pin_order
#print axioms contrast_signs
#print axioms contrast_odd

end PC0656
