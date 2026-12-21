module
public import BandLaws.Average
public import BandLaws.Edges

@[expose] public section
noncomputable section
open Finset MeasureTheory
open scoped Classical
namespace BandLaws
variable {N H D M b s v x y z u d : ℕ} {V : Finset ℕ}

variable {A B Q P : ℕ} {S : Finset ℕ}

def ratio (Q : ℕ) : ℝ := Q.totient / (Q : ℝ)
def err (Q : ℕ) : ℝ := 2^Q.primeFactors.card + 1

lemma ratio_bounds (hq : 0 < Q) : 0 < ratio Q ∧ ratio Q ≤ 1 := by
  have := Nat.totient_pos.mpr hq
  exact ⟨by unfold ratio; positivity, (div_le_one (by positivity)).mpr (by exact_mod_cast Q.totient_le)⟩

lemma sieve_up (hq : 0 < Q) (h : A ≤ B) :
    ((eligible (Ioc A B) Q).card : ℝ) ≤ ratio Q * (B - (A : ℝ)) + 2^Q.primeFactors.card := by
  have e := (abs_le.mp (sieve hq h)).2
  unfold ratio
  rw [div_mul_eq_mul_div, mul_comm (Q.totient : ℝ)]; linarith

lemma triangular (h : A ≤ B) :
    (∑ j ∈ Ico A B, ((j : ℝ) - A)) ≤ ((B : ℝ) - A)^2 / 2 := by
  induction B, h using Nat.le_induction with
  | base => simp
  | succ B h ih =>
    rw [sum_Ico_succ_top h]
    push_cast
    linarith

lemma gap_bill (hq : 0 < Q) (ab : A ≤ B) (s : S ⊆ eligible (Ioc A B) Q) :
    ∑ m ∈ S, ((B : ℝ) - m) ≤ ratio Q * ((B : ℝ) - A)^2 / 2 +
      2^Q.primeFactors.card * ((B : ℝ) - A) := by
  have eq : ∀ m ∈ S, ((B : ℝ) - m) = ∑ j ∈ Ico A B, if m ≤ j then (1 : ℝ) else 0 := by
    intro m hm
    obtain ⟨a, b⟩ := mem_Ioc.mp (mem_filter.mp (s hm)).1
    rw [← sum_filter, show (Ico A B).filter (m ≤ ·) = Ico m B by ext; simp; omega]
    simp [Nat.cast_sub b]
  rw [sum_congr rfl eq, sum_comm]
  calc
    _ ≤ ∑ j ∈ Ico A B, (ratio Q * ((j : ℝ) - A) + 2^Q.primeFactors.card) := by
      apply sum_le_sum
      intro j hj
      rw [← sum_filter, sum_const, nsmul_eq_mul, mul_one]
      refine le_trans ?_ (sieve_up hq (mem_Ico.mp hj).1)
      apply Nat.cast_le.mpr
      apply card_le_card
      intro m hm
      obtain ⟨g, l⟩ := mem_filter.mp hm
      obtain ⟨a, c⟩ := mem_filter.mp (s g)
      exact mem_filter.mpr ⟨mem_Ioc.mpr ⟨(mem_Ioc.mp a).1, l⟩, c⟩
    _ ≤ _ := by
      rw [sum_add_distrib, ← mul_sum, sum_const, nsmul_eq_mul, Nat.card_Ico, Nat.cast_sub ab,
        mul_comm (_ - _ : ℝ) (2 ^ _), mul_div_assoc]
      exact add_le_add_left (mul_le_mul_of_nonneg_left (triangular ab) (ratio_bounds hq).1.le) _

lemma tot_loss (hm : 0 < M) (mb : M ≤ B) (cop : M.Coprime Q)
    (hq : ∀ p : ℕ, p.Prime → p ≤ P → p ∣ Q) :
    (M : ℝ) - M.totient ≤ ∑ p ∈ primesIn P B, if p ∣ M then (B : ℝ) / p else 0 := by
  have sub : (Ioc 0 M).filter (fun v => ¬ v.Coprime M) ⊆
      (primesIn P B).biUnion (fun p => (Ioc 0 M).filter fun v => p ∣ M ∧ p ∣ v) := by
    intro v hv
    obtain ⟨a, g⟩ := mem_filter.mp hv
    obtain ⟨p, h, d, e⟩ := Nat.Prime.not_coprime_iff_dvd.mp g
    have l : P < p := by
      by_contra! t
      exact h.ne_one ((cop.of_dvd_left e).eq_one_of_dvd (hq p h t))
    exact mem_biUnion.mpr ⟨p, mem_filter.mpr ⟨mem_Ioc.mpr ⟨l, (Nat.le_of_dvd hm e).trans mb⟩, h⟩,
      mem_filter.mpr ⟨a, e, d⟩⟩
  have a : ((Ioc 0 M).filter (fun v => v.Coprime M)).card = M.totient := by
    rw [← units_card]
    apply card_bij (fun v _ => v%M)
    · intro v hv
      obtain ⟨_, c⟩ := mem_filter.mp hv
      exact units_mem.mpr ⟨Nat.mod_lt _ hm, (Nat.ModEq.gcd_eq
        (Nat.mod_modEq v M)).trans c⟩
    · intro v hv w hw e
      obtain ⟨l, a⟩ := mem_Ioc.mp (mem_filter.mp hv).1
      obtain ⟨r, b⟩ := mem_Ioc.mp (mem_filter.mp hw).1
      change v ≡ w [MOD M] at e
      rcases le_total v w with t|t
      · have d := (Nat.modEq_iff_dvd' t).mp e
        by_contra ne
        have := Nat.le_of_dvd (by omega) d
        omega
      · have d := (Nat.modEq_iff_dvd' t).mp e.symm
        by_contra ne
        have := Nat.le_of_dvd (by omega) d
        omega
    · intro b hb
      obtain ⟨l, c⟩ := units_mem.mp hb
      by_cases p : b = 0
      · subst b
        rw [Nat.coprime_zero_left] at c
        subst M
        exact ⟨1, by simp, by simp⟩
      · exact ⟨b, mem_filter.mpr ⟨mem_Ioc.mpr ⟨by omega, l.le⟩, c⟩, Nat.mod_eq_of_lt l⟩
  have g := card_filter_add_card_filter_not (s := Ioc 0 M) (fun v => v.Coprime M)
  rw [a, Nat.card_Ioc, Nat.sub_zero] at g
  have h := Nat.cast_le (α := ℝ) |>.mpr ((card_le_card sub).trans card_biUnion_le)
  rw [Nat.cast_sum] at h
  have l := congrArg (fun z : ℕ => (z : ℝ)) g
  rw [Nat.cast_add] at l
  refine le_trans (by linarith : (M : ℝ) - M.totient ≤ _) (h.trans ?_)
  apply sum_le_sum
  intro p hp
  have hp' := (mem_filter.mp hp).2.pos
  split
  · next e =>
      simp only [e, true_and, multiples_card hp', Nat.zero_div, Nat.sub_zero]
      exact (div_error hp' M).2.trans (by gcongr)
  · next e => simp [e]

lemma scaled_count (hq : 0 < Q) (ab : A ≤ B) (s : S ⊆ eligible (Ioc A B) Q)
    {p : ℕ} (hp : 0 < p) :
    (((S.filter (p ∣ ·)).card : ℝ)) ≤ ratio Q * (((B : ℝ) - A) / p) + err Q := by
  have l : (S.filter (p ∣ ·)).card ≤ (eligible (Ioc (A / p) (B / p)) Q).card := by
    apply card_le_card_of_injOn (fun m => m / p)
    · intro m hm
      obtain ⟨a, d⟩ := mem_filter.mp hm
      obtain ⟨g, c⟩ := mem_filter.mp (s a)
      obtain ⟨l, u⟩ := mem_Ioc.mp g
      exact mem_filter.mpr ⟨mem_Ioc.mpr ⟨(Nat.div_lt_iff_lt_mul hp).mpr
        (by rwa [Nat.div_mul_cancel d]), Nat.div_le_div_right u⟩,
        c.of_dvd_left (Nat.div_dvd_of_dvd d)⟩
    · intro x hx y hy e
      have l := Nat.div_mul_cancel (mem_filter.mp hx).2
      have r := Nat.div_mul_cancel (mem_filter.mp hy).2
      change x / p = y / p at e
      rwa [e, r, eq_comm] at l
  refine (Nat.cast_le.mpr l).trans ((sieve_up hq (Nat.div_le_div_right ab)).trans ?_)
  have g : ((B / p : ℕ) : ℝ) - ((A / p : ℕ) : ℝ) ≤ ((B : ℝ) - A) / p + 1 := by
    rw [sub_div]
    linarith [(div_error hp B).2, (abs_le.mp (div_error hp A).1).1]
  unfold err
  linarith [mul_le_mul_of_nonneg_left g (ratio_bounds hq).1.le, (ratio_bounds hq).2]
