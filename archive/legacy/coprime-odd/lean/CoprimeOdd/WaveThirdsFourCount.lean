module

public import CoprimeOdd.WaveThirdsThree

/-! # Counting labels hit by at least two of four primes -/

@[expose] public section
namespace CoprimeOdd.ThirdsSplit
open Finset

variable {n p q r s : ℕ} [NeZero n]

private lemma doubles_four {x : ZMod n} (ho : other n = {p,q,r,s})
    (hp : p < q) (hq : q < r) (hr : r < s) :
    x ∈ doubleHits n ↔
    (x ∈ hits n p ∧ x ∈ hits n q) ∨ (x ∈ hits n p ∧ x ∈ hits n r) ∨
    (x ∈ hits n p ∧ x ∈ hits n s) ∨ (x ∈ hits n q ∧ x ∈ hits n r) ∨
    (x ∈ hits n q ∧ x ∈ hits n s) ∨ (x ∈ hits n r ∧ x ∈ hits n s) := by
  have hpr := hp.trans hq
  have hqs := hq.trans hr
  have hps := hpr.trans hr
  simp only [doubleHits,ho,mem_biUnion,mem_filter,mem_inter,mem_insert,mem_singleton,
    exists_eq_left,and_assoc,or_and_right,exists_or,
    hp,hq,hr,hpr,hps,hqs,lt_self_iff_false,not_lt.mpr hp.le,not_lt.mpr hq.le,
    not_lt.mpr hr.le,not_lt.mpr hpr.le,not_lt.mpr hps.le,not_lt.mpr hqs.le,true_and,false_and,or_false,false_or,or_assoc]

private noncomputable def event (n : ℕ) [NeZero n] (P : Finset ℕ) (x : ZMod n) : ℝ :=
  if ∀ p ∈ P, x ∈ hits n p then 1 else 0

private lemma event_sum {P : Finset ℕ} (h : P ⊆ other n) :
    (∑ x : ZMod n, event n P x) = n * ∏ p ∈ P, (1 / (p:ℝ)) := by
  unfold event
  rw [← sum_filter,sum_const,nsmul_eq_mul,mul_one,
    full_trials n _ (h.trans (erase_subset _ _)),card_univ,ZMod.card]

set_option maxHeartbeats 800000 in
lemma four_exact (ho : other n = {p,q,r,s}) (hp : p < q) (hq : q < r) (hr : r < s) :
    (#(doubleHits n) : ℝ) * p*q*r*s =
    n * ((p:ℝ)*q+p*r+p*s+q*r+q*s+r*s-2*(p+q+r+s)+3) := by
  have hpr := hp.trans hq
  have hqs := hq.trans hr
  have hps := hpr.trans hr
  have hp0 := (other_info (show p ∈ other n by simp [ho])).1.pos
  have hq0 := (other_info (show q ∈ other n by simp [ho])).1.pos
  have hr0 := (other_info (show r ∈ other n by simp [ho])).1.pos
  have hs0 := (other_info (show s ∈ other n by simp [ho])).1.pos
  have count (x : ZMod n) :
      (if x ∈ doubleHits n then (1:ℝ) else 0) =
      event n {p,q} x + event n {p,r} x + event n {p,s} x +
      event n {q,r} x + event n {q,s} x + event n {r,s} x -
      2*(event n {p,q,r} x + event n {p,q,s} x + event n {p,r,s} x + event n {q,r,s} x) +
      3*event n {p,q,r,s} x := by
    simp only [doubles_four ho hp hq hr]
    by_cases a : x ∈ hits n p <;> by_cases b : x ∈ hits n q <;>
      by_cases c : x ∈ hits n r <;> by_cases d : x ∈ hits n s <;>
      norm_num [event,a,b,c,d]
  have he := sum_congr (s₁ := (univ : Finset (ZMod n))) rfl (fun x _ => count x)
  rw [← sum_filter,filter_mem_eq_inter,univ_inter,sum_const,nsmul_eq_mul,mul_one] at he
  simp only [sum_add_distrib,sum_sub_distrib,← mul_sum] at he
  have ev (P : Finset ℕ) (h : P ⊆ {p,q,r,s}) := event_sum (n := n) (P := P) (by rwa [ho])
  simp only [ev {p,q} (by simp [insert_subset_iff]),ev {p,r} (by simp [insert_subset_iff]),ev {p,s} (by simp [insert_subset_iff]),
    ev {q,r} (by simp [insert_subset_iff]),ev {q,s} (by simp [insert_subset_iff]),ev {r,s} (by simp [insert_subset_iff]),ev {p,q,r} (by simp [insert_subset_iff]),
    ev {p,q,s} (by simp [insert_subset_iff]),ev {p,r,s} (by simp [insert_subset_iff]),ev {q,r,s} (by simp),ev {p,q,r,s} Subset.rfl,
    prod_insert,mem_insert,mem_singleton,hp.ne,hq.ne,hr.ne,hpr.ne,hps.ne,hqs.ne,
    or_self,not_false_eq_true,prod_singleton] at he
  rw [he]
  field_simp
  ring

end CoprimeOdd.ThirdsSplit
