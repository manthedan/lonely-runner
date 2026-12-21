module
public import WindowForcing.Lifts

@[expose] public section
noncomputable section
open Finset MeasureTheory
open scoped Classical
namespace WindowForcing
variable {N H D M b s v x y z u' d a n m p : ℕ} {V : Finset ℕ}

lemma fold_cases (h : v < 2 * m) :
    (v < m ∧ fold m v = min v (m - v)) ∨
    (m ≤ v ∧ fold m v = min (v - m) (2 * m - v)) := by
  unfold fold
  rcases lt_or_ge v m with l|l
  · left; rw [Nat.mod_eq_of_lt l]; exact ⟨l, rfl⟩
  · right
    rw [Nat.mod_eq_sub_mod l, Nat.mod_eq_of_lt (show v - m < m by omega)]
    exact ⟨l, by omega⟩

lemma counted (hV : Bounded V H) (h : H < 2 * m) (hm : m ∉ V)
    {X : ℕ} (hx : 2 * X ≤ m + 1) :
    windows V m X = (V.filter fun v => fold m v < X).card := by
  have e : ∀ A : Finset ℕ, V ∩ A = V.filter (· ∈ A) := by intros; ext; simp
  unfold windows
  simp only [e, card_filter,← sum_add_distrib]
  apply sum_congr rfl
  intro v hv
  obtain ⟨l, r⟩ := hV v hv
  have ne : v ≠ m := by rintro rfl; contradiction
  have := fold_cases (show v < 2 * m by omega)
  simp only [mem_Ico, mem_Ioo]
  split_ifs <;> omega

lemma occupied_region (hm : 3 ≤ m) (V : Finset ℕ) (P : ℕ → Prop) [DecidablePred P] :
    ((occupied V m).filter P).card ≤ (V.filter (fun v => P (fold m v))).card := by
  apply le_trans _ (card_image_le (f := fold m))
  apply card_le_card
  intro a ha
  obtain ⟨t, p⟩ := mem_filter.mp ha
  obtain ⟨v, hv, rfl⟩ := (occ_mem hm (occ_sub hm V t)).mp t
  exact mem_image_of_mem _ (mem_filter.mpr ⟨hv, p⟩)

lemma window_budget (hn : 3 ≤ N) (hV : Bounded V H) (l : N ≤ m) (r : m < 2 * N)
    (h : H < 2 * m) (hm : m ∉ V) {X : ℕ} (hx : 2 * X ≤ m + 1) :
    2 * u m X ≤ 2 * windows V m X + K N V m ∧
    2 * windows V m X + m.totient ≤ 2 * u m X + 2 * V.card + K N V m := by
  have t : 3 ≤ m := by omega
  have c := (collision (by omega) t l r ((free_double hV h).mpr hm)).1
  have e := halves_card t
  rw [counted hV h hm hx]
  unfold u
  have b := occupied_region t V (· < X)
  have d := occupied_region t V (fun a => ¬ a < X)
  have s := card_le_card (filter_subset_filter (· < X) (occ_sub t V))
  have f := card_le_card (filter_subset_filter (fun a => ¬ a < X) (occ_sub t V))
  have := card_filter_add_card_filter_not (s := halves m) (· < X)
  have := card_filter_add_card_filter_not (s := occupied V m) (· < X)
  have := card_filter_add_card_filter_not (s := V) (fun v => fold m v < X)
  omega

lemma conserve (hn : 3 ≤ N) (hV : Bounded V H) (l : N ≤ m) (r : m < 2 * N)
    (h : 2 * H < 3 * m) (hm : m ∉ V) (en : m + n = H) :
    let W := low V n + (V ∩ Ico (m - n) m).card + (V ∩ Ioc m H).card
    2 * u m (n + 1) ≤ 2 * W + K N V m ∧
    2 * W + m.totient ≤ 2 * u m (n + 1) + 2 * V.card + K N V m := by
  have a : Ico 1 (n + 1) = Ioc 0 n := by ext; simp; omega
  have b : Ioo (m - (n + 1)) m = Ico (m - n) m := by ext; simp; omega
  have c : Ioo m (m + (n + 1)) = Ioc m H := by ext; simp; omega
  have d : V ∩ Ioo (2 * m - (n + 1)) (2 * m) = ∅ := by
    apply eq_empty_of_forall_notMem
    intro v hv
    have := (hV v (mem_inter.mp hv).1).2
    have := (mem_Ioo.mp (mem_inter.mp hv).2).1
    omega
  simpa only [windows, a, b, c, d, card_empty, add_zero, low] using
    window_budget hn hV l r (by omega) hm (X := n + 1) (by omega)

lemma unit_bound (hm : 3 ≤ m) (n : ℕ) : u m (n + 1) ≤ n := by
  apply le_trans (b := (Ioc 0 n).card) _ (by simp)
  apply card_le_card
  intro a ha
  obtain ⟨t, l⟩ := mem_filter.mp ha
  exact mem_Ioc.mpr ⟨cop_pos (by omega) (half_mem.mp t).1, by omega⟩
