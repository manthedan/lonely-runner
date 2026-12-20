module
public import WindowForcing.Weights
public import WindowForcing.Doubling

@[expose] public section
noncomputable section
open Finset MeasureTheory
open scoped Classical
namespace WindowForcing
variable {N H D M b s v x y z u' d a n m p : ℕ} {V : Finset ℕ}

lemma block (ha : 0 < a) (x : ℕ) :
    ((Ioc x (x + a)).filter a.Coprime).card = a.totient := by
  let S := Ioc x (x + a)
  have inj : Set.InjOn (fun i => i % a) ↑S := by
    intro i hi j hj e
    obtain ⟨l, r⟩ := mem_Ioc.mp hi
    obtain ⟨l', r'⟩ := mem_Ioc.mp hj
    exact Nat.ModEq.eq_of_abs_lt e (by rw [abs_lt]; omega)
  have eq : S.image (· % a) = range a := by
    apply eq_of_subset_of_card_le
    · intro i hi
      obtain ⟨j, _, rfl⟩ := mem_image.mp hi
      exact mem_range.mpr (Nat.mod_lt _ ha)
    · rw [card_image_iff.mpr inj]
      simp [S]
  have cop : ∀ i, a.Coprime (i % a) ↔ a.Coprime i := by
    intro i
    unfold Nat.Coprime
    rw [Nat.gcd_comm a (i % a), ← Nat.gcd_rec]
  rw [Nat.totient_eq_card_coprime, ← eq]
  apply card_bij (fun i _ => i % a)
  · intro i hi
    exact mem_filter.mpr ⟨mem_image_of_mem _ (mem_filter.mp hi).1, (cop i).mpr (mem_filter.mp hi).2⟩
  · exact fun _ hi _ hj e => inj (mem_filter.mp hi).1 (mem_filter.mp hj).1 e
  · intro i hi
    obtain ⟨g, c⟩ := mem_filter.mp hi
    obtain ⟨j, hj, rfl⟩ := mem_image.mp g
    exact ⟨j, mem_filter.mpr ⟨hj, (cop j).mp c⟩, rfl⟩

lemma blocks (ha : 0 < a) (x q : ℕ) :
    ((Ioc x (x + q * a)).filter a.Coprime).card = q * a.totient := by
  induction q with
  | zero => simp
  | succ q ih =>
    rw [Nat.succ_mul, Nat.succ_mul, ← add_assoc, ← Ioc_union_Ioc_eq_Ioc
      (show x ≤ x + q * a by omega) (show x + q * a ≤ x + q * a + a by omega), filter_union,
      card_union_of_disjoint, ih, block ha]
    rw [Finset.disjoint_left]
    simp only [mem_filter, mem_Ioc]; omega

lemma pair_hit (hn : 3 ≤ N) (hV : Bounded V H) (g : strip N H M)
    (l : H + 2 * a < M) (c : a.Coprime M) (e : K N V M = 0) : ¬ gap V a := by
  have f : a ∈ halves M := half_mem.mpr ⟨c, by omega⟩
  intro t
  have := witness_pos (by omega) (by omega) (mem_filter.mp f).1
    (((split_forms hn hV g f).1 l).mpr t)
  omega

lemma exact_hit (hn : 3 ≤ N) (hV : Bounded V H)
    (e : ∀ M, strip N H M → K N V M = 0) (ha : 0 < a) (l : H + 3 * a < 3 * N) :
    ¬ gap V a := by
  let x := max (2 * N - 1) (H + 2 * a)
  have h : 0 < ((Ioc x (x + a)).filter a.Coprime).card := by
    rw [block ha]; exact Nat.totient_pos.mpr ha
  obtain ⟨M, t⟩ := card_pos.mp h
  obtain ⟨s, c⟩ := mem_filter.mp t
  obtain ⟨u, r⟩ := mem_Ioc.mp s
  unfold x at u r
  have g : strip N H M := by unfold strip; omega
  exact pair_hit hn hV g (by omega) c (e M g)

def classes (N : ℕ) (V : Finset ℕ) (M : ℕ) := (halves M).filter (Avoid N V M)

lemma charge (hn : 3 ≤ N) (hh : 0 < H) (hV : Bounded V H) {η : ℝ}
    (he : 0 < η) (hr : η ≤ 1 / 2) {k : ℕ}
    (hk : k ≤ ((bandSet N H η).sigma (classes N V)).card) :
    4 * η / (9 * (N : ℝ) ^ 2) * k ≤ miss N V := by
  rw [card_sigma] at hk
  have j : 2 * k ≤ ∑ M ∈ bandSet N H η, K N V M := by
    apply (Nat.mul_le_mul_left 2 hk).trans
    rw [mul_sum]
    exact sum_le_sum fun M h => (signs hn (mem_filter.mp h).2.1 V).symm.le
  apply le_trans _ (band_cost hn hh hV he hr)
  have t := mul_le_mul_of_nonneg_left (Nat.cast_le (α := ℝ) |>.mpr j)
    (by positivity : 0 ≤ 2 * (η / (9 * (N : ℝ) ^ 2)))
  rw [Nat.cast_mul, Nat.cast_ofNat] at t
  convert t using 1
  ring

lemma pair_charge (hn : 3 ≤ N) (hh : 0 < H) (hV : Bounded V H) {η : ℝ}
    (he : 0 < η) (hr : η ≤ 1 / 2) (Y : ℕ) :
    4 * η / (9 * (N : ℝ) ^ 2) * (↑(∑ a ∈ holes V Y, (pool N H a η).card) : ℝ) ≤ miss N V := by
  apply charge hn hh hV he hr
  rw [← card_sigma]
  apply card_le_card_of_injOn (fun p => ⟨p.2, p.1⟩)
  · rintro ⟨a, M⟩ h
    obtain ⟨ha, hm⟩ := mem_sigma.mp h
    obtain ⟨t, l, c⟩ := mem_filter.mp hm
    dsimp only at l c
    have f : a ∈ halves M := half_mem.mpr ⟨c, by omega⟩
    exact mem_sigma.mpr ⟨t, mem_filter.mpr ⟨f, ((split_forms hn hV
      (mem_filter.mp t).2.1 f).1 l).mpr (mem_filter.mp ha).2⟩⟩
  · rintro ⟨a, M⟩ _ ⟨b, P⟩ _ h
    simpa [Sigma.mk.injEq, and_comm] using h
