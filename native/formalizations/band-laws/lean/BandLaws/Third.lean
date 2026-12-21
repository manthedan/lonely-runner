module
public import BandLaws.Slots
public import BandLaws.Upper

@[expose] public section
noncomputable section
open Finset MeasureTheory
open scoped Classical
namespace BandLaws
variable {N H D M b s v x y z u d : ℕ} {V : Finset ℕ}

lemma unc_sum (hn : 3 ≤ N) (V U : Finset ℕ) (S : ℕ → Finset ℕ)
    (h : ∀ u ∈ U, ∀ M ∈ S u, M ∈ Ico N (2 * N) ∧ u.Coprime M ∧ 2 * u < M) :
    2 * (∑ u ∈ U, unc N V (S u) u) ≤ ∑ M ∈ U.biUnion S, K N V M := by
  let T := U.biUnion S
  let P := fun u M => M ∈ S u ∧ Avoid N V M u
  have e : ∀ u ∈ U, unc N V (S u) u = ∑ M ∈ T, if P u M then 1 else 0 := by
    intro u hu
    rw [← sum_filter, sum_const, smul_eq_mul, mul_one]
    unfold unc
    congr 1
    ext M
    simp only [mem_filter, P]
    exact ⟨fun g => ⟨mem_biUnion.mpr ⟨u, hu, g.1⟩, g⟩, fun g => g.2⟩
  rw [sum_congr rfl e, sum_comm, mul_sum]
  apply sum_le_sum
  intro M hM
  obtain ⟨v, hv, hMv⟩ := mem_biUnion.mp hM
  obtain ⟨a, b⟩ := mem_Ico.mp (h v hv M hMv).1
  rw [witness_halves (by omega) (by omega) a b, ← sum_filter, sum_const, smul_eq_mul, mul_one]
  apply Nat.mul_le_mul_left
  apply card_le_card
  intro u hu
  obtain ⟨g, k, c⟩ := mem_filter.mp hu
  exact mem_filter.mpr ⟨half_mem.mpr (h u g M k).2, c⟩

lemma fixed_third (hn : 0 < N) (hV : Bounded V H) {C : ℝ} (ch : (H : ℝ) ≤ C * N)
    (hu : u ∉ V) (l : 2 * u < N) (S : Finset ℕ) (h : ∀ M ∈ S, N + u < M ∧ M < 2 * N) :
    S.card ≤ 3 * ⌈(2 * C + 1) / 4⌉₊ * (top N V).card + unc N V S u := by
  refine (third_general hV hu S h).trans ?_
  gcongr
  exact fixed_cap hn l ch

lemma one_third (hn : 3 ≤ N) (hV : Bounded V H) (hh : H < 3 * N)
    (hu : 1 ∉ V) (e : miss N V = 0) : N - 2 ≤ 3 * (top N V).card := by
  let S := Ioo (N + 1) (2 * N)
  have c : S.card = N - 2 := by rw [Nat.card_Ioo]; omega
  have k := third_general hV hu S (fun _ h => mem_Ioo.mp h)
  have l := slots_low (by omega : 0 < N) (by omega : H + 1 ≤ 3 * N)
  have g : unc N V S 1 = 0 := by
    apply card_eq_zero.mpr
    apply filter_eq_empty_iff.mpr
    intro M hM a
    obtain ⟨p, q⟩ := mem_Ioo.mp hM
    have hv : V.Nonempty := by
      by_contra h
      have m : V = ∅ := not_nonempty_iff_eq_empty.mp h
      simp [miss, Clear, m] at e
      change volume.real (Set.Ioo (0 : ℝ) 1) = 0 at e
      simp [Real.volume_real_Ioo] at e
    have bV : Bounded V (3 * N) := fun v h => ⟨(hV v h).1, (hV v h).2.trans hh.le⟩
    have z := (zero_iff (by omega : 0 < N) (by omega) hv bV).mp e
    have u : K N V M ≤ total N V (2 * (3 * N)) := single_le_sum (f := K N V)
      (fun _ _ => Nat.zero_le _) (mem_Icc.mpr ⟨by omega, by omega⟩)
    rw [count_avoid (by omega) (by omega), z] at u
    exact (card_pos.mpr ⟨1, mem_filter.mpr ⟨units_mem.mpr ⟨by omega, Nat.coprime_one_left _⟩, a⟩⟩).not_ge u
  rw [g, c, add_zero] at k
  nlinarith
