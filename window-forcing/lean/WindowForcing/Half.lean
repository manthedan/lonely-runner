module
public import WindowForcing.Blocks

@[expose] public section
noncomputable section
open Finset MeasureTheory
open scoped Classical
namespace WindowForcing
variable {N H D M b s v x y z u' d a n m p : ℕ} {V : Finset ℕ}

def failed (V A : Finset ℕ) (b : ℕ) := A.filter fun a => a ∉ V ∧ a + b ∉ V

lemma shortage (V A : Finset ℕ) (b : ℕ) :
    A.card ≤ (failed V A b).card + (V ∩ A).card + (V ∩ A.image (· + b)).card := by
  let B := A.filter fun a => a + b ∈ V
  have h : A ⊆ (failed V A b ∪ (V ∩ A)) ∪ B := by
    intro a ha
    simp [failed, B, ha]
    tauto
  have e : B.card ≤ (V ∩ A.image (· + b)).card := by
    apply card_le_card_of_injOn (· + b)
    · intro a ha
      exact mem_inter.mpr ⟨(mem_filter.mp ha).2, mem_image_of_mem _ (mem_filter.mp ha).1⟩
    · exact fun _ _ _ _ t => Nat.add_right_cancel t
  exact (card_le_card h).trans ((card_union_le ..).trans (Nat.add_le_add (card_union_le ..) e))

lemma avoid_half (_hn : 3 ≤ N) (hV : Bounded V H) (hb : 0 < b) (nb : b ∉ V)
    (l : H < 2 * a) (g : strip N H (2 * a + b)) :
    Avoid N V (2 * a + b) a ↔ a ∉ V ∧ a + b ∉ V := by
  rw [four hV (by omega : 0 < a) hb rfl g.1 g.2.1 g.2.2]
  have h : 2 * a ∉ V := fun t => l.not_ge (hV _ t).2
  simp [h, nb]

lemma half_cost (hn : 3 ≤ N) (hh : 0 < H) (hV : Bounded V H)
    {η : ℝ} (he : 0 < η) (hr : η ≤ 1 / 2) :
    4 * η / (9 * (N : ℝ) ^ 2) * ↑(∑ b ∈ Ico 1 (3 * N) \ V, deficit V (tests N H b η) b) ≤ miss N V := by
  let F := fun b => failed V (tests N H b η) b
  apply charge hn hh hV he hr
  apply le_trans (b := ((Ico 1 (3 * N) \ V).sigma F).card)
  · rw [card_sigma]
    apply sum_le_sum
    intro b _
    unfold F deficit
    have := shortage V (tests N H b η) b
    omega
  apply card_le_card_of_injOn (fun p => ⟨2 * p.2 + p.1, p.2⟩)
  · rintro ⟨b, a⟩ t
    change Sigma.mk b a ∈ (Ico 1 (3 * N) \ V).sigma F at t
    simp only [F, failed, tests, mem_sigma, mem_sdiff, mem_Ico, mem_filter] at t
    obtain ⟨⟨⟨hb, _⟩, nb⟩, ⟨_, l, c, g, w⟩, f⟩ := t
    refine mem_sigma.mpr ⟨mem_filter.mpr ⟨?_, g, w⟩, mem_filter.mpr ⟨?_,
      (avoid_half hn hV hb nb l g).mpr f⟩⟩
    · have := g.2.2
      exact mem_Icc.mpr (by dsimp; omega)
    · exact half_mem.mpr ⟨(Nat.coprime_mul_right_add_right ..).mpr c, by dsimp; omega⟩
  · rintro ⟨b, a⟩ _ ⟨d, c⟩ _ t
    simp only [Sigma.mk.injEq, heq_eq_eq] at t ⊢
    omega

lemma covered_half (hn : 3 ≤ N) (hV : Bounded V H) (hb : 0 < b) (nb : b ∉ V)
    (e : ∀ M, strip N H M → K N V M = 0) :
    (∀ a ∈ tests N H b 0, a ∈ V ∨ a + b ∈ V) ∧
    (tests N H b 0).card ≤ 2 * (V.filter fun v => H < 2 * v ∧ 2 * v < 3 * N + b).card := by
  have hit : ∀ a ∈ tests N H b 0, a ∈ V ∨ a + b ∈ V := by
    intro a ha
    obtain ⟨_, l, c, g, _⟩ := mem_filter.mp ha
    by_contra! f
    have u : a ∈ units (2 * a + b) := units_mem.mpr
      ⟨by omega, (Nat.coprime_mul_right_add_right ..).mpr c⟩
    exact (witness_pos (by omega) (by omega) u
      ((avoid_half hn hV hb nb l g).mpr f)).ne' (e _ g)
  refine ⟨hit,?_⟩
  let A := tests N H b 0
  have z : failed V A b = ∅ := by
    apply eq_empty_of_forall_notMem
    intro i hi
    obtain ⟨t, u, w⟩ := mem_filter.mp hi
    exact (hit i t).elim u w
  have h := shortage V A b
  rw [z, card_empty, zero_add] at h
  rw [two_mul]
  apply h.trans
  apply Nat.add_le_add <;> apply card_le_card <;> intro i hi <;>
    obtain ⟨v, t⟩ := mem_inter.mp hi <;> refine mem_filter.mpr ⟨v,?_⟩
  · obtain ⟨_, l, _, ⟨_, _, r⟩, _⟩ := mem_filter.mp t
    omega
  · obtain ⟨a, ha, rfl⟩ := mem_image.mp t
    obtain ⟨_, l, _, ⟨_, _, r⟩, _⟩ := mem_filter.mp ha
    omega

lemma even_edge (h : b % 2 = 1) (_l : b < N) (t : a ∈ tests N (2 * N) b 0) :
    let V := (Ioc 0 N).image (fun i => 2 * i)
    a ∈ V ↔ a + b ∉ V := by
  obtain ⟨_, g, _, ⟨_, _, r⟩, _⟩ := mem_filter.mp t
  have eq : ∀ i, 0 < i → i ≤ 2 * N → (i ∈ (Ioc 0 N).image (fun i => 2 * i) ↔ i % 2 = 0) := by
    intro i hi hu
    simp only [mem_image, mem_Ioc]
    exact ⟨by rintro ⟨j, _, rfl⟩; omega, fun e => ⟨i / 2, by omega, by omega⟩⟩
  dsimp
  rw [eq a (by omega) (by omega), eq (a + b) (by omega) (by omega)]
  omega

lemma sharp_half (q : ℕ) :
    let N := 4 * q + 2
    let V := (Ioc 0 N).image (fun i => 2 * i)
    (tests N (2 * N) 1 0).card = 2 * (V.filter fun v => 2 * N < 2 * v ∧ 2 * v < 3 * N + 1).card := by
  let N := 4 * q + 2
  have t : tests N (2 * N) 1 0 = Ioc N (6 * q + 2) := by
    ext i
    simp only [tests, mem_filter, mem_range, strip, mem_Ioc, sub_zero]
    rw [iff_true_intro (Nat.coprime_one_right i), true_and]
    rw [show (3 : ℝ) * N = ↑(3 * N) by push_cast; rfl, Nat.cast_le]
    unfold N
    omega
  have f : (((Ioc 0 N).image (fun i => 2 * i)).filter fun v => 2 * N < 2 * v ∧ 2 * v < 3 * N + 1) =
      (Ioc (2 * q + 1) (3 * q + 1)).image (fun i => 2 * i) := by
    ext v
    simp only [mem_filter, mem_image, mem_Ioc, N]
    constructor
    · rintro ⟨⟨i, h, rfl⟩, g⟩
      exact ⟨i, by omega, rfl⟩
    · rintro ⟨i, h, rfl⟩
      exact ⟨⟨i, by omega, rfl⟩, by omega⟩
  dsimp only
  rw [t, f, card_image_of_injective _ (by intro i j h; dsimp at h; omega), Nat.card_Ioc, Nat.card_Ioc]
  unfold N
  omega
