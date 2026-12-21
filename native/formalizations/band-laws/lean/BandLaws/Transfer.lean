module
public import BandLaws.Band
public import Mathlib.MeasureTheory.Measure.Real

@[expose] public section
noncomputable section
open Finset MeasureTheory
open scoped Classical
namespace BandLaws
variable {N H D M b s v x y z u d : ℕ} {V : Finset ℕ}

abbrev Point := Σ _ : ℕ, ℕ
def points (N : ℕ) (V : Finset ℕ) (D : ℕ) : Finset Point :=
  (Icc 1 D).sigma (nums N V)
def center (p : Point) : ℝ := p.2 / (p.1 : ℝ)

lemma point_mem {p : Point} : p ∈ points N V D ↔
    (1 ≤ p.1 ∧ p.1 ≤ D) ∧ (p.2 < p.1 ∧ p.2.Coprime p.1) ∧ Clear N V (center p) := by
  simp only [points, mem_sigma, mem_Icc, nums, mem_filter, units_mem, center]

lemma points_card (N : ℕ) (V : Finset ℕ) (D : ℕ) : (points N V D).card = total N V D :=
  card_sigma ..

lemma num_pos (hv : V.Nonempty) (hc : Clear N V (b / (M : ℝ))) : 0 < b := by
  obtain ⟨v, hv⟩ := hv
  by_contra! he
  have := hc v hv 0
  rw [Nat.eq_zero_of_le_zero he] at this
  simp only [Nat.cast_zero, zero_div, mul_zero, Int.cast_zero, sub_zero, abs_zero] at this
  exact this.not_ge (by positivity)

lemma different {p q : Point} (hp : p ∈ points N V D) (hq : q ∈ points N V D)
    (hne : p ≠ q) : p.2 * q.1 ≠ q.2 * p.1 := by
  obtain ⟨⟨mp, _⟩, ⟨_, cp⟩, _⟩ := point_mem.mp hp
  obtain ⟨⟨mq, _⟩, ⟨_, cq⟩, _⟩ := point_mem.mp hq
  intro e
  have a := cp.symm.dvd_of_dvd_mul_left (show p.1 ∣ p.2 * q.1 by rw [e]; exact dvd_mul_left ..)
  have b := cq.symm.dvd_of_dvd_mul_left (show q.1 ∣ q.2 * p.1 by rw [← e]; exact dvd_mul_left ..)
  have c := Nat.dvd_antisymm a b
  rw [c] at e
  exact hne (Sigma.ext c (heq_of_eq (Nat.eq_of_mul_eq_mul_right mq e)))

lemma sep {p q : Point} (hp : p ∈ points N V D) (hq : q ∈ points N V D)
    (hne : p ≠ q) : 1 / (D : ℝ)^2 ≤ |center p - center q| := by
  obtain ⟨⟨mp, dp⟩, _⟩ := point_mem.mp hp
  obtain ⟨⟨mq, dq⟩, _⟩ := point_mem.mp hq
  have md : 0 < D := by omega
  have h : 1 ≤ |(p.2 : ℝ) * q.1 - q.2 * (p.1 : ℝ)| := by
    rcases lt_or_gt_of_ne (different hp hq hne) with l|l
    · have e : (p.2 : ℝ) * q.1 + 1 ≤ q.2 * (p.1 : ℝ) := by exact_mod_cast l
      linarith [neg_le_abs ((p.2 : ℝ) * q.1 - q.2 * (p.1 : ℝ))]
    · have e : (q.2 : ℝ) * p.1 + 1 ≤ p.2 * (q.1 : ℝ) := by exact_mod_cast l
      linarith [le_abs_self ((p.2 : ℝ) * q.1 - q.2 * (p.1 : ℝ))]
  unfold center
  rw [div_sub_div _ _ (by positivity) (by positivity), abs_div, abs_of_pos (by positivity :
    0 < (p.1 : ℝ) * q.1), mul_comm (p.1 : ℝ) (q.2 : ℝ)]
  gcongr; rw [sq]; gcongr

lemma slack_pos (hn : 0 < N) (M : ℕ) : (M : ℝ) < ((M / N : ℕ) + 1 : ℝ) * N := by
  exact_mod_cast Nat.lt_mul_of_div_lt (Nat.lt_succ_self (M / N)) hn

lemma weight_pos (hn : 0 < N) (hh : 0 < H) (hd : 0 < D) (hm : 0 < M) :
    0 < weight N H D M := by
  have := sub_pos.mpr (slack_pos hn M)
  unfold weight
  positivity

lemma thick (hn : 0 < N) (hh : 0 < H) (hm : 0 < M) (hV : Bounded V H)
    (hc : Clear N V (b / (M : ℝ))) {t : ℝ} (ht : |t - b / (M : ℝ)| < weight N H D M) :
    Clear N V t := by
  intro v hv k
  have hi : ((M / N : ℕ) + 1 : ℝ) ≤ |(v : ℝ) * b - k * M| := by
    have g := (scaled hn hm k).mp (hc v hv k)
    have e : ((M / N : ℕ) + 1 : ℝ) ≤ (((v : ℤ) * b - k * M).natAbs : ℝ) :=
      by exact_mod_cast g
    rw [← Int.cast_natCast (R := ℝ) (Int.natAbs _), Int.natCast_natAbs] at e
    push_cast at e
    exact e
  have l := ht.trans_le (min_le_left ..)
  have r : (v : ℝ) * |t - b / (M : ℝ)| <
      (((M / N : ℕ) + 1 : ℝ) * N - M) / (M * (N : ℝ)) := by
    rw [← div_div] at l
    exact lt_of_le_of_lt (mul_le_mul_of_nonneg_right (Nat.cast_le.mpr (hV v hv).2) (abs_nonneg _))
      ((lt_div_iff₀' (by positivity)).mp l)
  have g : ((M / N : ℕ) + 1 : ℝ) / M ≤ |(v : ℝ) * (b / (M : ℝ)) - k| := by
    rw [show (v : ℝ) * (b / (M : ℝ)) - k = (v * (b : ℝ) - k * M) / M by field_simp,
      abs_div, abs_of_pos (by positivity : (0 : ℝ) < M)]
    gcongr
  have a := abs_sub_le ((v : ℝ) * (b / (M : ℝ))) (v * t) k
  rw [← mul_sub, abs_mul, abs_of_nonneg (Nat.cast_nonneg v : (0 : ℝ) ≤ v), abs_sub_comm _ t] at a
  rw [show (((M / N : ℕ) + 1 : ℝ) * N - M) / (M * (N : ℝ)) =
      ((M / N : ℕ) + 1 : ℝ) / M - 1 / N by field_simp] at r
  linarith

def arc (N H D : ℕ) (p : Point) :=
  Set.Ioo (center p - weight N H D p.1) (center p + weight N H D p.1)

lemma transfer (hn : 0 < N) (hh : 0 < H) (hd : 0 < D) (hv : V.Nonempty) (hV : Bounded V H) :
    2 * ∑ M ∈ Icc 1 D, weight N H D M * K N V M ≤ miss N V := by
  have sub : (⋃ p ∈ points N V D, arc N H D p) ⊆ {t ∈ Set.Ioo 0 1 | Clear N V t} := by
    intro t ht
    obtain ⟨p, hp, hl, hr⟩ := Set.mem_iUnion₂.mp ht
    obtain ⟨⟨m, d⟩, ⟨b, _⟩, c⟩ := point_mem.mp hp
    have bp := num_pos hv c
    have a : weight N H D p.1 ≤ 1 / (p.1 : ℝ) := by
      apply (min_le_right ..).trans
      have dd : p.1 ≤ 2 * D^2 := by nlinarith
      gcongr
      exact_mod_cast dd
    have e : 1 / (p.1 : ℝ) ≤ center p := by unfold center; gcongr; exact_mod_cast bp
    have f : center p + 1 / (p.1 : ℝ) ≤ 1 := by
      unfold center
      rw [← add_div, div_le_iff₀ (by positivity), one_mul]
      exact_mod_cast b
    exact ⟨⟨by linarith, by linarith⟩, thick hn hh m hV c (abs_lt.mpr ⟨by
      change _ < t - center p; linarith, by change t - center p < _; linarith⟩)⟩
  have dis : (↑(points N V D) : Set Point).PairwiseDisjoint (arc N H D) := by
    intro p hp q hq ne
    apply Set.disjoint_left.mpr
    rintro t ⟨a, b⟩ ⟨c, d⟩
    have e : weight N H D p.1 ≤ 1 / (2 * (D : ℝ)^2) := min_le_right ..
    have f : weight N H D q.1 ≤ 1 / (2 * (D : ℝ)^2) := min_le_right ..
    rw [mul_comm 2, ← div_div] at e f
    apply (sep hp hq ne).not_gt
    rw [abs_lt]
    constructor <;> linarith
  have bound := measureReal_mono (μ := volume) sub
    (measure_ne_top_of_subset (Set.sep_subset ..) (by finiteness))
  rw [measureReal_biUnion_finset dis (fun _ _ => measurableSet_Ioo)
    (fun _ _ => by unfold arc; finiteness)] at bound
  refine le_trans (le_of_eq ?_) bound
  rw [points, sum_sigma, Finset.mul_sum]
  apply sum_congr rfl
  intro m hm
  simp only [arc, Real.volume_real_Ioo, add_sub_sub_cancel, two_mul, max_eq_left
    (add_nonneg (weight_pos hn hh hd (mem_Icc.mp hm).1).le (weight_pos hn hh hd (mem_Icc.mp hm).1).le),
    sum_const, nsmul_eq_mul, K]
  ring
