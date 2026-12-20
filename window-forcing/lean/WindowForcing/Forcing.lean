module
public import WindowForcing.Blocks
public import WindowForcing.Average

@[expose] public section
noncomputable section
open Finset MeasureTheory
open scoped Classical
namespace WindowForcing
variable {N H D M b s v x y z u' d a n m p : ℕ} {V : Finset ℕ}

lemma pool_bound (hn : 3 ≤ N) (hl : 2 * N - 1 ≤ H) (ed : D + H = 3 * N)
    (ha : 0 < a) (hu : a ≤ D / 8) {η : ℝ} (e : 4 * η * N = D) :
    5 * (D : ℝ) * ((a.totient : ℝ) / a) ≤ 16 * (pool N H a η).card := by
  let q := (3 * D / 4 - 2 * a) / a
  have l : q * a ≤ 3 * D / 4 - 2 * a := Nat.div_mul_le_self ..
  have r : 3 * D / 4 - 2 * a < (q + 1) * a :=
    Nat.lt_mul_of_div_lt (Nat.lt_succ_self q) ha
  rw [add_mul, one_mul] at r
  have sub : ((Ioc (H + 2 * a) (H + 2 * a + q * a)).filter a.Coprime) ⊆ pool N H a η := by
    intro M h
    obtain ⟨g, c⟩ := mem_filter.mp h
    obtain ⟨b, t⟩ := mem_Ioc.mp g
    refine mem_filter.mpr ⟨mem_filter.mpr ⟨mem_Icc.mpr (by omega), ?_, ?_⟩, b, c⟩
    · unfold strip; omega
    · have u : 4 * (M : ℝ) + D ≤ 12 * N := by exact_mod_cast (show 4 * M + D ≤ 12 * N by omega)
      linarith
  have h := card_le_card sub
  rw [blocks ha] at h
  have w : 5 * (D : ℝ) ≤ 16 * ((q : ℝ) * a) := by
    exact_mod_cast (show 5 * D ≤ 16 * (q * a) by omega)
  calc
    _ ≤ 16 * ((q : ℝ) * a) * (a.totient / a) := by gcongr
    _ = 16 * ((q : ℝ) * a.totient) := by field_simp
    _ ≤ _ := by exact_mod_cast Nat.mul_le_mul_left 16 h

lemma hole_square (V : Finset ℕ) (F : ℕ → ℕ)
    (h : ∀ a ∈ holes V (D / 8), 5 * (D : ℝ) * ((a.totient : ℝ) / a) ≤ 16 * F a) :
    5 * ((holes V (D / 8)).card : ℝ) ^ 2 ≤ 4 * ↑(∑ a ∈ holes V (D / 8), F a) := by
  let S := holes V (D / 8)
  let f := fun a : ℕ => (a.totient : ℝ) / a
  let g := fun a : ℕ => (a : ℝ) / a.totient
  have cs : (S.card : ℝ) ^ 2 ≤ (∑ i ∈ S, f i) * ∑ i ∈ S, g i := by
    have w := sum_sq_le_sum_mul_sum_of_sq_le_mul S (r := fun _ => (1 : ℝ)) (f := f) (g := g)
      (fun _ _ => by unfold f; positivity) (fun _ _ => by unfold g; positivity) (by
        intro i hi
        have l := (mem_Ioc.mp (mem_filter.mp hi).1).1
        have := Nat.totient_pos.mpr l
        unfold f g
        field_simp
        exact le_rfl)
    simpa using w
  have upper : (∑ i ∈ S, g i) ≤ (D : ℝ) / 4 := by
    calc
      _ ≤ ∑ i ∈ Ioc 0 (D / 8), g i := sum_le_sum_of_subset_of_nonneg
        (filter_subset ..) (by intros; unfold g; positivity)
      _ ≤ factor (D / 8) * ↑(D / 8) := average _
      _ ≤ 2 * (↑(D / 8) : ℝ) := by gcongr; exact (factor_bounds _).2.le
      _ ≤ _ := by
        have t : 8 * (↑(D / 8) : ℝ) ≤ D := by exact_mod_cast (show 8 * (D / 8) ≤ D by omega)
        linarith
  have lower : 5 * (D : ℝ) * (∑ i ∈ S, f i) ≤ 16 * ↑(∑ i ∈ S, F i) := by
    rw [Nat.cast_sum, mul_sum, mul_sum]
    exact sum_le_sum h
  have z : 0 ≤ ∑ i ∈ S, f i := sum_nonneg (by intros; unfold f; positivity)
  change 5 * (S.card : ℝ) ^ 2 ≤ 4 * ↑(∑ i ∈ S, F i)
  linarith [cs.trans (mul_le_mul_of_nonneg_left upper z)]

lemma quantified (hn : 3 ≤ N) (hl : 2 * N - 1 ≤ H) (hr : H + 16 ≤ 3 * N) (hV : Bounded V H)
    {κ : ℝ} (ek : κ = (↑(3 * N - H) : ℝ) / N) :
    (T (2 * ((3 * N - H) / 8)) : ℝ) - N * Real.sqrt (36 * miss N V / (5 * κ)) ≤ low V (2 * ((3 * N - H) / 8)) := by
  let D := 3 * N - H
  have hd : 16 ≤ D := by unfold D; omega
  have ed : D + H = 3 * N := by unfold D; omega
  have en : 0 < N := by omega
  have ep : 0 < D := by omega
  have k : 0 < κ := by rw [ek]; change 0 < (D : ℝ) / N; positivity
  have e : κ * N = D := by rw [ek, div_mul_cancel₀ _ (by positivity)]
  have r : κ / 4 ≤ 1 / 2 := by
    have h : (D : ℝ) ≤ 2 * N := by exact_mod_cast (show D ≤ 2 * N by omega)
    apply le_of_mul_le_mul_right _ (by positivity : 0 < (N : ℝ))
    linarith
  let S := holes V (D / 8)
  let F := fun a => (pool N H a (κ / 4)).card
  have sq := hole_square V F (by
    intro a ha
    obtain ⟨l, t⟩ := mem_Ioc.mp (mem_filter.mp ha).1
    exact pool_bound hn hl ed l t (by linarith))
  have pay' : 4 * (κ / 4) / (9 * (N : ℝ) ^ 2) * ↑(∑ a ∈ S, F a) ≤ miss N V :=
    pair_charge hn (by omega) hV (by positivity) r _
  rw [div_mul_eq_mul_div, div_le_iff₀ (by positivity)] at pay'
  have err : (S.card : ℝ) ≤ N * Real.sqrt (36 * miss N V / (5 * κ)) := by
    rw [← div_le_iff₀' (by positivity)]
    apply Real.le_sqrt_of_sq_le
    rw [div_pow, div_le_div_iff₀ (by positivity) (by positivity)]
    change 5 * (S.card : ℝ) ^ 2 ≤ 4 * ↑(∑ a ∈ S, F a) at sq
    linarith [mul_le_mul_of_nonneg_left sq k.le]
  have c := cover_error V (2 * (D / 8))
  rw [Nat.mul_div_cancel_left _ (by decide : 0 < 2)] at c
  have cr : (T (2 * (D / 8)) : ℝ) ≤ low V (2 * (D / 8)) + (S.card : ℝ) := by exact_mod_cast c
  change (T (2 * (D / 8)) : ℝ) - _ ≤ low V (2 * (D / 8))
  linarith
