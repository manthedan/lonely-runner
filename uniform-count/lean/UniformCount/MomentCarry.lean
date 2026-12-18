module

public import UniformCount.BooleanBinomial
public import Mathlib.Algebra.MvPolynomial.Degrees
public import Mathlib.Algebra.MvPolynomial.Eval
import Mathlib.Algebra.Field.ZMod
import Mathlib.Data.Nat.Multiplicity
import Mathlib.Algebra.BigOperators.Pi
import Mathlib.Tactic.Ring

/-! Polynomial separation, cyclic selection §6. Signed binomial
coefficients recover the quotient at multiples of a prime, even for
negative coordinates. All degree bounds are Boolean difference bounds. -/

public section
namespace UniformCount
open Finset

namespace DiffDegree
variable {A R I : Type} [AddCommMonoid A] [CommRing R]

theorem sum_bound (S : Finset I) (f : I → A → R) {d : ℕ}
    (h : ∀ i ∈ S, DiffDegree d (f i)) :
    DiffDegree d (fun a => ∑ i ∈ S, f i a) := by
  classical
  induction S using Finset.induction_on with
  | empty => simpa using (const (A := A) d (0:R))
  | @insert i S hi ih =>
    simp only [sum_insert hi]
    exact (h _ (mem_insert_self ..)).add (ih fun j hj => h _ (mem_insert_of_mem hj))

theorem prod_bound (S : Finset I) (f : I → A → R) (d : I → ℕ)
    (h : ∀ i, DiffDegree (d i) (f i)) :
    DiffDegree (∑ i ∈ S, d i) (fun a => ∏ i ∈ S, f i a) := by
  classical
  induction S using Finset.induction_on with
  | empty => simpa using (const (A := A) 0 (1:R))
  | @insert i S hi ih =>
    simp only [sum_insert hi,prod_insert hi]
    exact (h i).mul ih

end DiffDegree

namespace Columns
variable {p : ℕ} {I J : Type} [Fintype J]

theorem signed_carry (hp : p.Prime) (x : ℤ) :
    ((Ring.choose ((p:ℤ)*x) p : ℤ) : ZMod p) = x := by
  let f (x : ℤ) := ((Ring.choose x p : ℤ) : ZMod p)
  have step (u : ℤ) : f (u+p) = f u + 1 := by
    unfold f
    rw [Ring.add_choose_eq p (Commute.all ..),Int.cast_sum,
      sum_eq_add_of_mem (p,0) (0,p) (by simp) (by simp) (by simp [hp.ne_zero])]
    · simp [Ring.choose_natCast]
    rintro ⟨i,j⟩ hij ⟨hi,hj⟩
    rw [mem_antidiagonal] at hij
    change i+j = p at hij
    have h0 : j ≠ 0 := by rintro rfl; exact hi (Prod.ext hij rfl)
    have h1 : j ≠ p := by rintro rfl; exact hj (Prod.ext (by simp at hij; exact hij) rfl)
    have hz : (p.choose j : ZMod p) = 0 := (ZMod.natCast_eq_zero_iff ..).mpr
      (by simpa using hp.dvd_choose_pow (n := 1) h0 (by simpa using h1))
    simp [Ring.choose_natCast,hz]
  change f _ = _
  induction x using Int.induction_on with
  | zero => simp [f,show Ring.choose (0:ℤ) p = 0 by cases p; exact (hp.ne_zero rfl).elim; simp]
  | succ k ih => rw [mul_add,mul_one,step,ih,Int.cast_add,Int.cast_one]
  | pred k ih =>
    have h := step ((p:ℤ)*(- (k:ℤ)-1))
    rw [show (p:ℤ)*(- (k:ℤ)-1)+p = (p:ℤ)*(- (k:ℤ)) by ring,ih] at h
    rw [Int.cast_sub,Int.cast_one,eq_sub_iff_add_eq]; exact h.symm

omit [Fintype J] in
theorem polynomial_degree (P : MvPolynomial J ℤ) :
    DiffDegree (p*P.totalDegree) (fun x : J → ℤ =>
      ((MvPolynomial.eval (fun j => Ring.choose (x j) p) P : ℤ) : ZMod p)) := by
  simp only [MvPolynomial.eval_eq,Int.cast_sum,Int.cast_mul,Int.cast_prod,Int.cast_pow]
  apply DiffDegree.sum_bound
  intro d hd
  have h := DiffDegree.prod_bound d.support
    (fun j (x : J → ℤ) => ((Ring.choose (x j) p : ℤ) : ZMod p) ^ d j)
    (fun j => p*d j) (fun j => ((DiffDegree.int_choose p).comp (Pi.evalAddMonoidHom (fun _ : J => ℤ) j)).pow _)
  apply ((DiffDegree.const 0 (P.coeff d : ZMod p)).mul h).mono
  rw [zero_add,← mul_sum]
  exact Nat.mul_le_mul_left _ (MvPolynomial.le_totalDegree hd)

theorem avoid_polynomial (hp : p.Prime) (P : MvPolynomial J ℤ)
    (h0 : ((MvPolynomial.eval 0 P : ℤ) : ZMod p) ≠ 0) (a : I → J → ℤ)
    (S : Finset I) (hs : Fintype.card J*(p-1)+p*P.totalDegree < S.card) :
    ∃ T ⊆ S, T.Nonempty ∧ ∃ x : J → ℤ, ∑ i ∈ T, a i = p • x ∧ MvPolynomial.eval x P ≠ 0 := by
  classical
  let : Fact p.Prime := ⟨hp⟩
  let f (j : J) (x : J → ℤ) := if (x j : ZMod p) = 0 then (1:ZMod p) else 0
  have deg : DiffDegree (Fintype.card J*(p-1)) (fun x => ∏ j, f j x) := by
    simpa using DiffDegree.prod_bound univ f (fun _ => p-1) (fun j =>
      (DiffDegree.zmod_zero 1 (pow_one p).symm).comp
        ((Int.castAddHom (ZMod p)).comp (Pi.evalAddMonoidHom (fun _ : J => ℤ) j)))
  have hz := (deg.mul (polynomial_degree P)).alternating a S hs
  by_contra! hfail
  rw [sum_eq_single (∅ : Finset I)] at hz
  · apply h0
    simpa [f,show Ring.choose (0:ℤ) p = 0 by cases p; exact (hp.ne_zero rfl).elim; simp,show (fun _ : J => (0:ℤ)) = 0 from rfl] using hz
  · intro T ht hne
    let u := ∑ i ∈ T, a i
    by_cases h : ∀ j, (u j : ZMod p) = 0
    · choose x hx using fun j => (ZMod.intCast_zmod_eq_zero_iff_dvd ..).mp (h j)
      have he : u = p • x := funext fun j => by simp [hx j]
      have hv := hfail T (mem_powerset.mp ht) (ne_empty_iff_nonempty.mp hne) x he
      have hc : ((MvPolynomial.eval (fun j => Ring.choose (u j) p) P : ℤ) : ZMod p) =
          ((MvPolynomial.eval x P : ℤ) : ZMod p) := by
        simp only [MvPolynomial.eval_eq,Int.cast_sum,Int.cast_mul,Int.cast_prod,Int.cast_pow,
          hx,signed_carry hp]
      rw [hc,hv,Int.cast_zero,mul_zero,mul_zero]
    push Not at h
    obtain ⟨j,hj⟩ := h
    rw [prod_eq_zero (mem_univ j) (show f j u = 0 by simp [f,hj]),zero_mul,mul_zero]
  simp

end Columns
end UniformCount
