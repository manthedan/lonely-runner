module

public import Replacement.Lifts
public import Mathlib.Data.Nat.Totient

@[expose] public section
open Finset
namespace Replacement
noncomputable section

def sift (s : Finset ℕ) (a b : ℝ) :=
  (Ico ⌈a⌉₊ ⌈b⌉₊).filter fun x ↦ ∀ p ∈ s, ¬ p ∣ x

theorem mem_sift {s : Finset ℕ} {a b : ℝ} {x : ℕ} :
    x ∈ sift s a b ↔ (a ≤ x ∧ (x : ℝ) < b) ∧ ∀ p ∈ s, ¬ p ∣ x := by
  simp only [sift,mem_filter,mem_Ico,Nat.ceil_le,Nat.lt_ceil]

theorem coprime_sift {s : Finset ℕ} {a b : ℝ} {x q : ℕ}
    (hx : x ∈ sift s a b) (hq : 0 < q) (hs : q.primeFactors ⊆ s) : x.Coprime q :=
  Nat.coprime_of_dvd fun p hp hd hq' ↦
    (mem_sift.mp hx).2 p (hs (Nat.mem_primeFactors.mpr ⟨hp,hq',hq.ne'⟩)) hd

theorem sift_step {s : Finset ℕ} {p : ℕ} (a b : ℝ) (hp : Nat.Prime p) (hne : p ∉ s)
    (hs : ∀ t ∈ s, Nat.Prime t) :
    (sift s (a / p) (b / p)).card + (sift (insert p s) a b).card = (sift s a b).card := by
  have he : sift (insert p s) a b = (sift s a b).filter fun x ↦ ¬ p ∣ x := by
    ext x
    simp [mem_sift]
    tauto
  have hp' : (0 : ℝ) < p := by exact_mod_cast hp.pos
  have hm (x : ℕ) : x ∈ sift s (a / p) (b / p) ↔ p * x ∈ sift s a b := by
    rw [mem_sift,mem_sift,Nat.cast_mul,mul_comm (p : ℝ),div_le_iff₀ hp',lt_div_iff₀ hp']
    refine and_congr_right fun _ ↦ forall_congr' fun t ↦ forall_congr' fun ht ↦ ?_
    have htp : ¬ t ∣ p := by
      intro h
      have het := (Nat.dvd_prime hp |>.mp h).resolve_left (hs t ht).ne_one
      exact hne (het ▸ ht)
    simp [(hs t ht).dvd_mul,htp]
  have hc : (sift s (a / p) (b / p)).card =
      ((sift s a b).filter fun x ↦ p ∣ x).card := by
    apply card_bij (fun x _ ↦ p * x)
    · exact fun x h ↦ mem_filter.mpr ⟨(hm x).mp h,dvd_mul_right _ _⟩
    · exact fun _ _ _ _ h ↦ Nat.mul_left_cancel hp.pos h
    · intro y hy
      obtain ⟨h,⟨x,rfl⟩⟩ := mem_filter.mp hy
      exact ⟨x,(hm x).mpr h,rfl⟩
  rw [hc,he,card_filter_add_card_filter_not]

/-- Removing multiples of p rescales both real endpoints exactly. The base
interval has error at most one and each sieving step at most doubles the error. -/
theorem sift_error (s : Finset ℕ) (hs : ∀ p ∈ s, Nat.Prime p)
    {a b : ℝ} (ha : 0 ≤ a) (hab : a ≤ b) :
    |((sift s a b).card : ℝ) - (b-a) * density s| ≤ 2 ^ s.card := by
  induction s using Finset.induction_on generalizing a b with
  | empty =>
    simp [sift,density,Nat.cast_sub (Nat.ceil_mono hab)]
    rw [abs_le]
    constructor <;> linarith [Nat.le_ceil a,Nat.le_ceil b,Nat.ceil_lt_add_one ha,
      Nat.ceil_lt_add_one (ha.trans hab)]
  | @insert p s hne ih =>
    have hp := hs p (mem_insert_self _ _)
    have hs' : ∀ t ∈ s, Nat.Prime t := fun t ht ↦ hs t (mem_insert_of_mem ht)
    have h₁ := abs_le.mp (ih hs' ha hab)
    have h₂ := abs_le.mp (ih hs' (div_nonneg ha (Nat.cast_nonneg p))
      (div_le_div_of_nonneg_right hab (Nat.cast_nonneg p)))
    have he : ((sift s (a / p) (b / p)).card : ℝ) + (sift (insert p s) a b).card =
        (sift s a b).card := by exact_mod_cast sift_step a b hp hne hs'
    have hd : density (insert p s) = (1 - 1 / (p : ℝ)) * density s := prod_insert hne
    rw [card_insert_of_notMem hne,pow_succ,hd,abs_le]
    simp only [div_eq_mul_inv] at h₂ he ⊢
    constructor <;> linarith

def freq (q : ℕ) := density q.primeFactors

/-- For positive q this is q/φ(q). -/
def loss (q : ℕ) := 1 / freq q

theorem freq_pos (q : ℕ) : 0 < freq q := density_pos fun _ ↦ Nat.prime_of_mem_primeFactors

theorem loss_pos (q : ℕ) : 0 < loss q := one_div_pos.mpr (freq_pos q)

theorem loss_cancel (q : ℕ) : freq q * loss q = 1 :=
  mul_one_div_cancel (freq_pos q).ne'

theorem loss_one (q : ℕ) : 1 ≤ loss q := by
  rw [loss,le_div_iff₀ (freq_pos q),one_mul]
  unfold freq density
  exact prod_le_one₀ (fun _ h ↦ factor_nonneg (Nat.prime_of_mem_primeFactors h).pos)
    (fun p _ ↦ sub_le_self _ (by positivity))

theorem totient_formula (q : ℕ) : (q.totient : ℝ) = q * freq q := by
  have h := congrArg (fun x : ℚ ↦ (x : ℝ)) (Nat.totient_eq_mul_prod_factors q)
  simpa [freq,density,factor,one_div] using h

theorem density_union {s t : Finset ℕ} (hs : ∀ p ∈ s, Nat.Prime p)
    (ht : ∀ p ∈ t, Nat.Prime p) : density s * density t ≤ density (s ∪ t) := by
  have h₁ := density_pos (s := s ∪ t) (fun p hp ↦ (mem_union.mp hp).elim (hs p) (ht p))
  have h₂ : density (s ∩ t) ≤ 1 :=
    prod_le_one₀ (fun p h ↦ factor_nonneg (hs p (mem_inter.mp h).1).pos)
      (fun p _ ↦ sub_le_self _ (by positivity))
  unfold density
  rw [← prod_union_inter]
  exact mul_le_of_le_one_right h₁.le h₂
