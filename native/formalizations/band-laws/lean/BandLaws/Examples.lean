module
public import BandLaws.Lifts

@[expose] public section
noncomputable section
open Finset MeasureTheory
open scoped Classical
namespace BandLaws
variable {N H D M b s v x y z u d : ℕ} {V : Finset ℕ}

lemma interval_block (_hn : 0 < N) (hm : 0 < M) (h : M ≤ N) (x : ℕ) :
    ¬ Free (Ioc x (x + N)) M := by
  intro f
  have a := Nat.lt_mul_of_div_lt (Nat.lt_succ_self (x / M)) hm
  exact f _ (mem_Ioc.mpr ⟨a, by nlinarith [Nat.div_mul_le_self x M]⟩) (dvd_mul_left ..)

lemma middle_block (hm : 0 < M) (h : M ≤ 2 * N) : ¬ Free (Ioc N (2 * N)) M := by
  rcases le_or_gt M N with a|a
  · rw [two_mul] at *
    exact interval_block (by omega) hm a N
  · exact fun f => f M (mem_Ioc.mpr ⟨a, h⟩) dvd_rfl

lemma odds_zero (a : N ≤ M) (b : M < 2 * N) :
    K N ((Ico 1 (2 * N)).filter Odd) M = 0 := by
  have hm : 0 < M := by omega
  have hn : 0 < N := by omega
  rcases Nat.even_or_odd M with he|ho
  · rw [count_avoid hn hm, card_eq_zero, filter_eq_empty_iff]
    intro s hs e
    obtain ⟨l, c⟩ := units_mem.mp hs
    have even := even_iff_two_dvd.mp he
    have pos := cop_pos (Nat.le_of_dvd hm even) c
    exact (first hn a b |>.mp e).2 s (mem_filter.mpr
      ⟨mem_Ico.mpr ⟨pos, by omega⟩, Nat.coprime_two_right.mp (c.of_dvd_right even)⟩) rfl
  · exact blocked hn hm fun f => f M (mem_filter.mpr ⟨mem_Ico.mpr ⟨hm, b⟩, ho⟩) dvd_rfl

lemma middle_zero (hm : 0 < M) (h : M ≤ 2 * N) : K N (Ioc N (2 * N)) M = 0 :=
  blocked (by omega) hm (middle_block hm h)

lemma doubled_zero (hm : 0 < M) (h : M ≤ 2 * N ∨ Even M ∧ M ≤ 4 * N) :
    K N ((Ioc N (2 * N)).image (2*·)) M = 0 := by
  apply blocked (by omega) hm
  intro f
  rcases h with h|⟨⟨k, hk⟩, h⟩
  · apply middle_block hm h
    intro v hv d
    exact f _ (mem_image_of_mem _ hv) (dvd_mul_of_dvd_right d _)
  · apply middle_block (M := k) (N := N) (by omega) (by omega)
    intro v hv d
    apply f _ (mem_image_of_mem _ hv)
    rw [show M = 2 * k by omega]
    exact Nat.mul_dvd_mul_left _ d

lemma high_zero (hm : 0 < M) (h : 2 * M ≤ 3 * N ∨ 2 * N < M ∧ M ≤ 3 * N) :
    K N (Ioc (2 * N) (3 * N)) M = 0 := by
  apply blocked (by omega) hm
  rcases h with h|h
  · rcases le_or_gt M N with a|a
    · rw [show 3 * N = 2 * N + N by omega]
      exact interval_block (by omega) hm a _
    · exact fun f => f (2 * M) (mem_Ioc.mpr ⟨by omega, h⟩) (dvd_mul_left ..)
  · exact fun f => f M (mem_Ioc.mpr h) dvd_rfl
