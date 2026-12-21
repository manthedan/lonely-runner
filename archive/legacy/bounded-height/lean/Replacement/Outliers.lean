module

public import Replacement.Inverse

@[expose] public section
open Finset
namespace Replacement
noncomputable section

def scale (B : ℝ) := 600 * Real.exp (2 * B)
def A := scale 1
def outlierConstant := 9 + tailConstant * A

theorem scale_one {B : ℝ} (hb : 0 ≤ B) : 1 ≤ scale B := by
  unfold scale
  linarith [Real.one_le_exp_iff.mpr (show 0 ≤ 2 * B by positivity)]

theorem A_one : 1 ≤ A := scale_one zero_le_one

theorem outlier_one : 1 ≤ outlierConstant := by
  unfold outlierConstant
  linarith [one_le_mul_of_one_le_of_one_le tail_one A_one]

namespace Race
variable (R : Race)

/-- u is the error budget r/K. The two small-fraction assumptions pay
for the two applications of the global second moment. -/
structure Budget (K : ℕ) (W u : ℝ) : Prop where
  k : 1 ≤ K
  control : Controlled R.n W
  size : (R.r : ℝ) = K * u
  error : 2 ^ K * W ≤ u
  few : (K : ℝ) * (scale K)^2 * momentConstant * R.r ≤ R.n
  close : (K : ℝ) * (100 * K * A)^2 * momentConstant * R.r ≤ R.n

open Classical in
def pairedSet := R.H.filter R.Paired

def good := R.pairedSet.filter fun q ↦ R.weight q ≤ 1
def light (K : ℕ) := R.good.filter fun q ↦ R.mult q ≤ K
def nearEnd (K : ℕ) := R.good.filter fun q ↦ 100 * (K : ℝ) * R.gap q ≤ R.n

variable {R} {q K : ℕ} {W u : ℝ} {S : Finset ℕ}

theorem mem_paired : q ∈ R.pairedSet ↔ q ∈ R.H ∧ R.Paired q := by
  classical
  exact mem_filter

theorem mem_good : q ∈ R.good ↔ (q ∈ R.H ∧ R.Paired q) ∧ R.weight q ≤ 1 := by
  rw [good,mem_filter,mem_paired]

theorem chosen_image (hs : S ⊆ R.pairedSet) :
    S.image R.chosen ⊆ R.I ∧ (S.image R.chosen).card = S.card := by
  have ht := fun q (h : q ∈ S) ↦ R.mult_spec (mem_paired.mp (hs h)).2
  refine ⟨image_subset_iff.mpr (fun q h ↦ (ht q h).2.2),card_image_of_injOn ?_⟩
  exact pair_injective R.hg (n := R.n) fun q h ↦
    ⟨(mem_holes.mp (mem_paired.mp (hs h)).1).2.1,(ht q h).1,(ht q h).2.1⟩

theorem fractional_le (R : Race) :
    (R.fractional.card : ℝ) + R.pairedSet.card ≤ R.r := by
  obtain ⟨hs,hc⟩ := chosen_image (R := R) (Subset.refl R.pairedSet)
  have h : R.fractional ⊆ R.I \ R.pairedSet.image R.chosen := by
    intro v hv
    obtain ⟨hi,hd⟩ := mem_filter.mp hv
    refine mem_sdiff.mpr ⟨hi,?_⟩
    intro h
    obtain ⟨q,_,rfl⟩ := mem_image.mp h
    exact hd (dvd_mul_right _ _)
  have he := card_sdiff_add_card_eq_card hs
  rw [hc] at he
  exact_mod_cast (Nat.add_le_add_right (card_le_card h) _).trans he.le

theorem heavy_count (hs : S ⊆ R.H) {B : ℝ} (hb : ∀ q ∈ S, B ≤ R.weight q) :
    (S.card : ℝ) * B ≤ 2 * R.fractional.card := by
  calc
    _ = ∑ _q ∈ S, B := by simp
    _ ≤ ∑ q ∈ S, R.weight q := sum_le_sum hb
    _ ≤ ∑ q ∈ R.H, R.weight q :=
      sum_le_sum_of_subset_of_nonneg hs fun q _ _ ↦ R.weight_nonneg q
    _ ≤ _ := R.total_weight

namespace Budget
variable (h : R.Budget K W u)
include h

theorem k_one : (1 : ℝ) ≤ K := by exact_mod_cast h.k

theorem uk : W ≤ u :=
  (le_mul_of_one_le_left (zero_le_one.trans h.control.1) (one_le_pow₀ (by norm_num))).trans h.error

theorem u_pos : 0 < u := zero_lt_one.trans_le (h.control.1.trans h.uk)

theorem wr : W ≤ R.r := h.uk.trans (h.size ▸ le_mul_of_one_le_left h.u_pos.le h.k_one)

theorem wn : W ≤ R.n :=
  h.wr.trans (by exact_mod_cast (show R.r ≤ R.n from
    (card_le_card (sdiff_subset : R.I ⊆ R.V)).trans (R.size.le.trans (Nat.sub_le _ _))))

theorem global_count {B : ℝ} (hb : (K : ℝ) * B^2 * momentConstant * R.r ≤ R.n)
    (hs : S ⊆ R.H) (hl : ∀ q ∈ S, (R.n : ℝ) ≤ B * R.r * loss q) :
    (S.card : ℝ) ≤ u := by
  have hm : (S.card : ℝ) * (R.n : ℝ)^2 ≤ (B * R.r)^2 * momentConstant * R.n := by
    apply large_count h.control h.wn (by positivity)
    intro q hq
    obtain ⟨hp,hqn,_⟩ := mem_holes.mp (hs hq)
    exact ⟨hp,hqn.le,sub_le_self _ (by positivity),hl q hq⟩
  have hn : (0 : ℝ) < R.n := by exact_mod_cast R.npos
  apply (mul_le_mul_iff_left₀ (pow_pos hn 2)).mp
  apply hm.trans
  calc
    _ = ((K : ℝ) * B^2 * momentConstant * R.r) * (u * R.n) := by rw [h.size]; ring
    _ ≤ (R.n : ℝ) * (u * R.n) := mul_le_mul_of_nonneg_right hb (mul_nonneg h.u_pos.le hn.le)
    _ = _ := by ring

/-- Split at weight K. High weights cost at most 2u holes, low-weight
unpaired holes at most u by the global second moment. -/
theorem paired_many : (R.r : ℝ) ≤ R.pairedSet.card + 3 * u := by
  classical
  let S := R.H.filter fun q ↦ ¬ R.Paired q
  let p := fun q ↦ R.weight q ≤ (K : ℝ)
  have h₁ : ((S.filter p).card : ℝ) ≤ u := by
    apply h.global_count h.few (fun _ hv ↦ (mem_filter.mp (mem_filter.mp hv).1).1)
    intro q hq
    obtain ⟨hq,hb⟩ := mem_filter.mp hq
    obtain ⟨hq,hu⟩ := mem_filter.mp hq
    exact (cost_bound h.control h.wr hq hb).2 hu
  have h₂ : ((S.filter fun q ↦ ¬ p q).card : ℝ) * K ≤ 2 * R.fractional.card :=
    heavy_count (fun _ hv ↦ (mem_filter.mp (mem_filter.mp hv).1).1)
      fun _ hv ↦ (lt_of_not_ge (mem_filter.mp hv).2).le
  have h₃ : ((S.filter fun q ↦ ¬ p q).card : ℝ) ≤ 2*u := by
    apply (mul_le_mul_iff_left₀ (zero_lt_one.trans_le h.k_one)).mp
    linarith [R.fractional_le,h.size,Nat.cast_nonneg (α := ℝ) R.pairedSet.card]
  have he : (R.r : ℝ) = R.pairedSet.card + (S.card : ℝ) := by
    rw [← R.hcard]; exact card_split R.H R.Paired
  linarith [card_split S p]

/-- Now fractional insertions number at most 3u. Repeat the weight bound at one. -/
theorem good_many : (R.r : ℝ) ≤ R.good.card + 9 * u := by
  let p := fun q ↦ R.weight q ≤ 1
  have hc : ((R.pairedSet.filter fun q ↦ ¬ p q).card : ℝ) * 1 ≤ 2 * R.fractional.card :=
    heavy_count (fun _ hv ↦ (mem_paired.mp (mem_filter.mp hv).1).1)
      fun _ hv ↦ (lt_of_not_ge (mem_filter.mp hv).2).le
  change _ ≤ ((R.pairedSet.filter p).card : ℝ) + _
  linarith [card_split R.pairedSet p,h.paired_many,R.fractional_le]

theorem good_size (hq : q ∈ R.good) :
    R.mult q * R.gap q ≤ A * R.r * loss q := by
  obtain ⟨⟨hq,hp⟩,hb⟩ := mem_good.mp hq
  exact (cost_bound h.control h.wr hq hb).1 hp

theorem near_many : (R.r : ℝ) ≤ (R.nearEnd K).card + 10*u := by
  let p := fun q ↦ 100 * (K : ℝ) * R.gap q ≤ R.n
  have hc : ((R.good.filter fun q ↦ ¬ p q).card : ℝ) ≤ u := by
    apply h.global_count h.close (fun _ hv ↦ (mem_good.mp (mem_filter.mp hv).1).1.1)
    intro q hq
    obtain ⟨hq,hl⟩ := mem_filter.mp hq
    obtain ⟨⟨ht,hp⟩,_⟩ := mem_good.mp hq
    have hm : (1 : ℝ) ≤ R.mult q :=
      by exact_mod_cast (le_trans (by decide : 1 ≤ 2) (R.mult_spec hp).1)
    have hd := (le_mul_of_one_le_left (gap_pos ht).le hm).trans (h.good_size hq)
    apply (le_of_not_ge hl).trans
    linarith [mul_le_mul_of_nonneg_left hd (Nat.cast_nonneg (α := ℝ) K)]
  change _ ≤ ((R.good.filter p).card : ℝ) + _
  linarith [card_split R.good p,h.good_many]

/-- When k exceeds K, the good-hole bound puts n−q below A u times the loss. -/
theorem multiplier_tail :
    ((R.good.filter fun q ↦ ¬ R.mult q ≤ K).card : ℝ) ≤ tailConstant * (A * u) := by
  apply tail_count h.control (h.uk.trans (le_mul_of_one_le_left h.u_pos.le A_one))
  intro q hq
  obtain ⟨hq,hk⟩ := mem_filter.mp hq
  have ht := (mem_good.mp hq).1.1
  obtain ⟨hp,hqn,_⟩ := mem_holes.mp ht
  refine ⟨hp,hqn.le,?_⟩
  change R.gap q ≤ _
  apply (mul_le_mul_iff_right₀ (zero_lt_one.trans_le h.k_one)).mp
  have hk' : (K : ℝ) ≤ R.mult q := by exact_mod_cast (lt_of_not_ge hk).le
  apply (mul_le_mul_of_nonneg_right hk' (gap_pos ht).le).trans
  apply (h.good_size hq).trans
  rw [h.size]
  exact le_of_eq (by ring)

theorem outliers :
    ((R.I \ (R.light K).image R.chosen).card : ℝ) ≤ outlierConstant * u := by
  have hs : R.light K ⊆ R.pairedSet := fun _ hv ↦ (mem_filter.mp (mem_filter.mp hv).1).1
  obtain ⟨hi,hc⟩ := chosen_image hs
  have he : ((R.I \ (R.light K).image R.chosen).card : ℝ) + (R.light K).card = R.r := by
    have e := card_sdiff_add_card_eq_card hi
    rw [hc] at e
    exact_mod_cast e
  have h₁ := card_split R.good fun q ↦ R.mult q ≤ K
  unfold outlierConstant
  unfold light at he ⊢
  linarith [h.multiplier_tail,h.good_many]
