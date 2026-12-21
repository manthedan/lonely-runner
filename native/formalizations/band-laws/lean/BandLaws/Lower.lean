module
public import BandLaws.Transfer

@[expose] public section
noncomputable section
open Finset MeasureTheory
open scoped Classical
namespace BandLaws
variable {N H D M b s v x y z u d : ℕ} {V : Finset ℕ}

lemma total_bound (N : ℕ) (V : Finset ℕ) (D : ℕ) : 2 * total N V D ≤ D * (D + 1) := by
  induction D with
  | zero => simp [total]
  | succ D ih =>
    have a : K N V (D + 1) ≤ D + 1 :=
      (card_le_card (filter_subset ..)).trans ((card_le_card (filter_subset ..)).trans
        (card_range _).le)
    have eq : Icc 1 (D + 1) = insert (D + 1) (Icc 1 D) := by ext; simp; omega
    unfold total at *
    rw [eq, sum_insert (by simp)]
    nlinarith

def slack (N M : ℕ) := (M / N + 1) * N - M

lemma slack_cast (hn : 0 < N) (M : ℕ) :
    (slack N M : ℝ) = ((M / N : ℕ) + 1 : ℝ) * N - M := by
  unfold slack
  rw [Nat.cast_sub (Nat.lt_mul_of_div_lt (Nat.lt_succ_self _) hn).le]
  push_cast
  rfl

lemma thin_count (hn : 0 < N) (hh : N ≤ H) (V : Finset ℕ) {r : ℝ} (hr : 0 ≤ r) :
    (((points N V (2 * H)).filter fun p => (slack N p.1 : ℝ) < 2 * r * N).card : ℝ)
      ≤ 12 * r * H^2 := by
  let T := range (2 * H / N + 1) ×ˢ Icc 1 ⌊2 * r * N⌋₊ ×ˢ range (2 * H)
  have bound : ((points N V (2 * H)).filter fun p => (slack N p.1 : ℝ) < 2 * r * N).card ≤ T.card := by
    apply card_le_card_of_injOn (fun p : Point => (p.1 / N, slack N p.1, p.2))
    · intro p hp
      obtain ⟨h, e⟩ := mem_filter.mp hp
      obtain ⟨⟨_, a⟩, ⟨b, _⟩, _⟩ := point_mem.mp h
      have l : 0 < slack N p.1 := Nat.sub_pos_of_lt (Nat.lt_mul_of_div_lt (Nat.lt_succ_self _) hn)
      exact mem_product.mpr ⟨mem_range.mpr (Nat.lt_succ_of_le (Nat.div_le_div_right a)),
        mem_product.mpr ⟨mem_Icc.mpr ⟨l, Nat.le_floor e.le⟩, mem_range.mpr (b.trans_le a)⟩⟩
    · intro p _ q _ e
      simp only [Prod.mk.injEq, slack] at e
      have a := Nat.lt_mul_of_div_lt (Nat.lt_succ_self (p.1 / N)) hn
      have b := Nat.lt_mul_of_div_lt (Nat.lt_succ_self (q.1 / N)) hn
      simp only [Nat.succ_eq_add_one] at a b
      rw [e.1] at a
      have c := e.2.1
      rw [e.1] at c
      exact Sigma.ext (by omega) (heq_of_eq e.2.2)
  simp only [T, card_product, card_range, Nat.card_Icc, Nat.add_sub_cancel] at bound
  have q : ((2 * H / N : ℕ) + 1 : ℝ) * N ≤ 3 * H := by
    exact_mod_cast (show (2 * H / N + 1) * N ≤ 3 * H by nlinarith [Nat.div_mul_le_self (2 * H) N])
  calc
    _ ≤ ((2 * H / N : ℕ) + 1 : ℝ) * ((⌊2 * r * N⌋₊ : ℝ) * (2 * H)) := by exact_mod_cast bound
    _ ≤ ((2 * H / N : ℕ) + 1 : ℝ) * ((2 * r * N) * (2 * H)) := by gcongr; exact Nat.floor_le (by positivity)
    _ = (((2 * H / N : ℕ) + 1 : ℝ) * N) * (4 * r * H) := by ring
    _ ≤ 3 * H * (4 * r * H) := by gcongr
    _ = _ := by ring

lemma large_weight (hn : 0 < N) (hh : 0 < H) (hm : 0 < M) (h : M ≤ 2 * H)
    {r : ℝ} (_hr : 0 ≤ r) (hr' : r ≤ 1 / 8) (l : 2 * r * N ≤ (slack N M : ℝ)) :
    r / (H : ℝ)^2 ≤ weight N H (2 * H) M := by
  rw [slack_cast hn] at l
  apply le_min
  · calc
      _ = (2 * r * N) / ((2 * H : ℝ) * N * H) := by field_simp
      _ ≤ _ := by gcongr; exact (slack_pos hn M).le |> sub_nonneg.mpr; exact_mod_cast h
  · push_cast
    field_simp
    linarith

set_option maxHeartbeats 600000 in
lemma lower (hn : 0 < N) (hh : N ≤ H) (hv : V.Nonempty) (hV : Bounded V H) :
    ((total N V (2 * H) : ℝ) / H^2)^2 / 24 ≤ miss N V := by
  have h : 0 < H := by omega
  let r := (total N V (2 * H) : ℝ) / H^2 / 24
  have hr : 0 ≤ r := by unfold r; positivity
  have hr' : r ≤ 1 / 8 := by
    have t : (total N V (2 * H) : ℝ) ≤ 3 * (H : ℝ)^2 :=
      by exact_mod_cast (show total N V (2 * H) ≤ 3 * H^2 by nlinarith [total_bound N V (2 * H)])
    unfold r
    field_simp
    linarith
  let P := points N V (2 * H)
  let bad := fun p : Point => (slack N p.1 : ℝ) < 2 * r * N
  have few : ((P.filter bad).card : ℝ) ≤ (total N V (2 * H) : ℝ) / 2 := by
    refine (thin_count hn hh V hr).trans (le_of_eq ?_)
    unfold r
    field_simp
    ring
  have many : (total N V (2 * H) : ℝ) / 2 ≤ (P.filter (fun p => ¬ bad p)).card := by
    have e : ((P.filter bad).card : ℝ) + (P.filter (fun p => ¬ bad p)).card = total N V (2 * H) :=
      by exact_mod_cast (card_filter_add_card_filter_not bad).trans (points_card N V (2 * H))
    linarith
  refine le_trans ?_ (transfer hn h (by omega : 0 < 2 * H) hv hV)
  have sum_eq : ∑ p ∈ P, weight N H (2 * H) p.1 =
      ∑ M ∈ Icc 1 (2 * H), weight N H (2 * H) M * K N V M := by
    rw [show P = (Icc 1 (2 * H)).sigma (nums N V) from rfl, sum_sigma]
    simp [K, mul_comm]
  rw [← sum_eq]
  calc
    _ = 2 * ((total N V (2 * H) : ℝ) / 2 * (r / (H : ℝ)^2)) := by unfold r; ring
    _ ≤ 2 * ((P.filter (fun p => ¬ bad p)).card * (r / (H : ℝ)^2)) := by gcongr
    _ = 2 * (∑ _p ∈ P.filter (fun p => ¬ bad p), r / (H : ℝ)^2) := by simp
    _ ≤ _ := by
      apply mul_le_mul_of_nonneg_left _ (by norm_num)
      refine le_trans (sum_le_sum (g := fun p => weight N H (2 * H) p.1) ?_)
        (sum_le_sum_of_subset_of_nonneg (f := fun p : Point => weight N H (2 * H) p.1) (filter_subset (fun p => ¬ bad p) P) ?_)
      swap
      · intro p hp _
        exact (weight_pos hn h (by omega) (point_mem.mp hp).1.1).le
      · intro p hp
        obtain ⟨a, b⟩ := mem_filter.mp hp
        exact large_weight hn h (point_mem.mp a).1.1 (point_mem.mp a).1.2 hr hr' (le_of_not_gt b)

lemma transfer_all (hn : 0 < N) (hh : 0 < H) (hd : 0 < D) (hV : Bounded V H) :
    2 * ∑ M ∈ Icc 1 D, weight N H D M * K N V M ≤ miss N V := by
  by_cases h : V.Nonempty
  · exact transfer hn hh hd h hV
  have e : miss N V = 1 := by
    rw [miss, show {t ∈ Set.Ioo 0 1 | Clear N V t} = Set.Ioo (0 : ℝ) 1 by
      ext; simp [Clear, not_nonempty_iff_eq_empty.mp h], Real.volume_real_Ioo]
    norm_num
  rw [e]
  have c : (total N V D : ℝ) ≤ (D : ℝ)^2 := by
    exact_mod_cast (show total N V D ≤ D^2 by nlinarith [total_bound N V D])
  calc
    _ ≤ 2 * ∑ M ∈ Icc 1 D, 1 / (2 * (D : ℝ)^2) * K N V M := by
      apply mul_le_mul_of_nonneg_left _ (by norm_num)
      exact sum_le_sum fun _ _ => mul_le_mul_of_nonneg_right (min_le_right ..) (by positivity)
    _ = 2 * (1 / (2 * (D : ℝ)^2) * (total N V D : ℝ)) := by rw [← mul_sum, total, Nat.cast_sum]
    _ ≤ 1 := by field_simp; exact c
