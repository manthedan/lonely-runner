module
public import WindowForcing.Windows
public import WindowForcing.Blocks

@[expose] public section
noncomputable section
open Finset MeasureTheory
open scoped Classical
namespace WindowForcing
variable {N H D M b s v x y z u' d a n m p : ℕ} {V : Finset ℕ}

lemma middle (V : Finset ℕ) (m n : ℕ) :
    (J m n).card ≤ (V ∩ Ico (m - n) m).card + (V ∩ J m n).card +
      ((J m n).filter (gap V)).card := by
  let B := (J m n).filter fun a => 2 * a ∈ V
  have sub : J m n ⊆ (B ∪ (V ∩ J m n)) ∪ ((J m n).filter (gap V)) := by
    intro a ha
    simp [B, ha, gap]
    tauto
  have l : B.card ≤ (V ∩ Ico (m - n) m).card := by
    apply card_le_card_of_injOn (2 * ·)
    · intro a ha
      obtain ⟨t, g⟩ := mem_filter.mp ha
      exact mem_inter.mpr ⟨g, mem_Ico.mpr (mem_filter.mp t).2⟩
    · intro i _ j _ h; dsimp at h; omega
  exact (card_le_card sub).trans ((card_union_le ..).trans
    (Nat.add_le_add ((card_union_le ..).trans (Nat.add_le_add l le_rfl)) le_rfl))

lemma zero_middle (hV : Bounded V H) (r : m < 2 * N) (h : 5 * H < 6 * m) (en : m + n = H)
    (ha : a ∈ J m n) :
    H < 3 * a ∧ a < N ∧ (gap V a ↔ Free V a) ∧ (gap V a → K N V a = a.totient) := by
  obtain ⟨_, l, u⟩ := mem_filter.mp ha
  have e : gap V a ↔ Free V a := (free_triple hV (by omega)).symm
  exact ⟨by omega, by omega, e, fun g => zero_band (by omega) (by omega) (e.mp g)⟩

lemma combined (hn : 3 ≤ N) (hV : Bounded V H) (l : N ≤ m) (r : m < 2 * N)
    (h : 2 * H < 3 * m) (hm : m ∉ V) (en : m + n = H) :
    2 * ((V ∩ Ioc m H).card + T n + ((J m n).card - (V ∩ J m n).card -
      ((J m n).filter (gap V)).card)) + m.totient ≤
      2 * (n + (holes V (n / 2)).card + V.card) + K N V m := by
  have := (conserve hn hV l r h hm en).2
  have := middle V m n
  have := cover_error V n
  have := unit_bound (show 3 ≤ m by omega) n
  omega

lemma nonunit (h : 2 * n < m) : n + m.totient ≤ u m (n + 1) + m := by
  have sub : (Ioc 0 n) \ ((halves m).filter (· < n + 1)) ⊆ range m \ units m := by
    intro a ha
    obtain ⟨l, e⟩ := mem_sdiff.mp ha
    obtain ⟨g, t⟩ := mem_Ioc.mp l
    exact mem_sdiff.mpr ⟨mem_range.mpr (by omega), fun w =>
      e (mem_filter.mpr ⟨mem_filter.mpr ⟨w, by omega⟩, by omega⟩)⟩
  have c := card_le_card sub
  rw [card_sdiff_of_subset (show units m ⊆ range m from filter_subset ..),
    units_card, card_range] at c
  have t := card_le_card (show units m ⊆ range m from filter_subset ..)
  rw [units_card, card_range] at t
  have i := card_le_card (inter_subset_right (s₁ := Ioc 0 n)
    (s₂ := (halves m).filter (· < n + 1)))
  have e := card_sdiff_add_card_inter (Ioc 0 n) ((halves m).filter (· < n + 1))
  rw [Nat.card_Ioc, Nat.sub_zero] at e
  unfold u
  omega

lemma errors (hn : 3 ≤ N) (hV : Bounded V H) (l : N ≤ m) (r : m < 2 * N)
    (h : 2 * H < 3 * m) (hm : m ∉ V) (en : m + n = H) :
    let W := low V n + (V ∩ Ico (m - n) m).card + (V ∩ Ioc m H).card
    2 * n ≤ 2 * W + 2 * (m - m.totient) + K N V m ∧
    2 * W ≤ 2 * n + (2 * V.card - m.totient) + K N V m := by
  have := conserve hn hV l r h hm en
  have := nonunit (show 2 * n < m by omega)
  have := unit_bound (show 3 ≤ m by omega) n
  dsimp only at *
  omega

lemma parity (h : H < 3 * N) (l : p ≤ H) :
    (H - p) / 2 ≤ (3 * N - 1 - H) / 3 ↔ 5 * H ≤ 6 * N + 3 * p - 2 + 3 * ((H - p) % 2) := by omega

lemma density (hn : 3 ≤ N) (hV : Bounded V H) (size : V.card ≤ N) (hl : 2 * N - 1 ≤ H)
    (hr : H < 3 * N) (hp : p.Prime) (h : 2 * H < 3 * p) (r : p < 2 * N) (l : p < H)
    (hm : p ∉ V) (e : miss N V = 0) (t : 5 * H ≤ 6 * N + 3 * p - 2 + 3 * ((H - p) % 2)) :
    let n := H - p
    2 * ((V ∩ Ioc p H).card + T n) + (p - 1) ≤ 2 * (n + N) ∧
    ((V ∩ Ioc p H).card : ℝ) ≤ 2 * n / 3 + (2 * (N : ℝ) - p + 1) / 2 +
      ((Nat.log 2 n : ℝ) + 1) / 4 + 2 / 3 := by
  let n := H - p
  have z : ∀ M, 0 < M → K N V M = 0 :=
    fun M pos => zero_of_exact (by omega) (by omega) pos hV e
  have a : Covers V n := by
    intro i hi
    obtain ⟨b, c⟩ := mem_Ioc.mp hi
    have w := (parity hr l.le).mpr t
    unfold n at c
    exact exact_hit hn hV (fun M _ => z M (by unfold strip at *; omega)) b (by omega)
  have q := (conserve hn hV (by omega) r h hm (show p + n = H by unfold n; omega)).2
  rw [Nat.totient_prime hp, z p hp.pos] at q
  have := unit_bound (show 3 ≤ p by omega) n
  have := cover_min a
  have j : 2 * ((V ∩ Ioc p H).card + T n) + (p - 1) ≤ 2 * (n + N) := by omega
  refine ⟨j,?_⟩
  have j' : 2 * (((V ∩ Ioc p H).card : ℝ) + T n) + (↑(p - 1) : ℝ) ≤
      2 * ((n : ℝ) + N) := by exact_mod_cast j
  rw [Nat.cast_sub hp.pos, Nat.cast_one] at j'
  unfold n at j'
  linarith [third (H - p)]
