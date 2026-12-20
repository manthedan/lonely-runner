module

public import TwoGrids.Packing

/-! Uniform measure at a radius above 1/N, given proportional slack.
N is an external scale, so the same windows work for subsets. -/
@[expose] public section

open Finset MeasureTheory
namespace TwoGrids.Mass

noncomputable section

variable {N a b g m n : ℕ} {e : ℝ}

def floorMass (e : ℝ) := e^4 / (2^19 * cutoff e ^ 3)

theorem small_area (he : 0 < e) (hu : e ≤ 1/2) (hn : 0 < N)
    (hg : 0 < g) (ha : 0 < a) (hab : a ≤ b) (hB : b ≤ cutoff e)
    {Q : Finset ℕ} (hq : e*N/(96*(↑(a*b) : ℝ)) ≤ (#Q : ℝ)) :
    floorMass e ≤ (#Q : ℝ)*(g*N/4 : ℝ)*length e N (g*b) := by
  have hb := ha.trans_le hab
  have B := cutoff_big he hu
  have B' : 0 < cutoff e := by linarith
  have ha' : (a : ℝ) ≤ cutoff e := (Nat.cast_le.mpr hab).trans hB
  apply le_trans _ (mul_le_mul_of_nonneg_right
    (mul_le_mul_of_nonneg_right hq (by positivity : (0 : ℝ) ≤ g * (N : ℝ)/4))
    (length_pos he hn (Nat.mul_pos hg hb)).le)
  have eq : e*N/(96*(↑(a*b) : ℝ)) * (g*N/4 : ℝ) * length e N (g*b) =
      e^2/(3072 * a * b^2 : ℝ) := by
    unfold length
    push_cast
    field_simp
    ring
  rw [eq]
  unfold floorMass
  apply div_le_div₀ (by positivity) _ (by positivity) _
  · exact pow_le_pow_of_le_one he.le (by linarith) (by decide)
  · have h : (a : ℝ) * (b : ℝ)^2 ≤ cutoff e * cutoff e ^ 2 :=
      mul_le_mul ha' (pow_le_pow_left₀ (by positivity) hB _) (by positivity) B'.le
    linarith [pow_pos B' 3]

theorem large_area (he : 0 < e) (hu : e ≤ 1/2) (hn : 0 < N)
    (hg : 0 < g) (hb : 0 < b) {P : Finset (ℕ × ℕ)}
    (hp : e^2*N^2/32768 ≤ (#P : ℝ)) :
    floorMass e ≤ (#P : ℝ)*(g*(e*b/32)/8 : ℝ)*length e N (g*b) := by
  apply le_trans _ (mul_le_mul_of_nonneg_right
    (mul_le_mul_of_nonneg_right hp (by positivity : (0 : ℝ) ≤ g * (e*b/32)/8))
    (length_pos he hn (Nat.mul_pos hg hb)).le)
  have eq : e^2*N^2/32768 * (g*(e*b/32)/8 : ℝ) * length e N (g*b) = e^4/2^26 := by
    unfold length
    push_cast
    field_simp
    ring
  rw [eq]
  apply div_le_div_of_nonneg_left (by positivity) (by positivity)
  have h := pow_le_pow_left₀ (by norm_num) (cutoff_big he hu) 3
  linarith

theorem ordered_measure (he : 0 < e) (hu : e ≤ 1/2)
    (hN : (384 * cutoff e ^ 2 / e)^2 ≤ N)
    (hg : 0 < g) (ha : 0 < a) (hab : a ≤ b) (hc : a.Coprime b)
    (hm : m ≤ (1-e)*N) (hn : n ≤ (1-e)*N) :
    ENNReal.ofReal (floorMass e) ≤ volume (event e N (g*a) (g*b) m n) := by
  have hb := ha.trans_le hab
  rcases le_or_gt (b : ℝ) (cutoff e) with hB | hB
  · have hC : (↑(a*b) : ℝ) ≤ cutoff e ^ 2 := by
      rw [Nat.cast_mul,sq]
      exact mul_le_mul ((Nat.cast_le.mpr hab).trans hB) hB (by positivity)
        ((Nat.cast_nonneg _).trans hB)
    obtain ⟨h,Q,hq,hQ⟩ := supply he hu hN (Nat.mul_pos ha hb) hC
    exact (ENNReal.ofReal_le_ofReal (small_area he hu h hg ha hab hB hq)).trans
      (small_pack he hu h hg ha hab hm hn hQ)
  · have h : 0 < N := by
      have hp : 0 < cutoff e := by linarith [cutoff_big he hu]
      have h' : (0 : ℝ) < N := lt_of_lt_of_le (by positivity) hN
      exact_mod_cast h'
    obtain ⟨P,hp,hP⟩ := many_pairs he hu ha hab hc hB hN
    exact (ENNReal.ofReal_le_ofReal (large_area he hu h hg hb hp)).trans
      (large_pack he hu h hg ha hab hm hn hP)

/-- The common dilation g contributes g times as many intervals of one g-th the length. -/
theorem uniform (he : 0 < e) (hu : e ≤ 1/2)
    (hN : (384 * cutoff e ^ 2 / e)^2 ≤ N)
    (ha : 0 < a) (hb : 0 < b) (hm : m ≤ (1-e)*N) (hn : n ≤ (1-e)*N) :
    ENNReal.ofReal (floorMass e) ≤ volume (event e N a b m n) := by
  have hg := Nat.gcd_pos_of_pos_left b ha
  have hc := Nat.coprime_div_gcd_div_gcd hg
  have da := Nat.gcd_dvd_left a b
  have db := Nat.gcd_dvd_right a b
  have ha' := Nat.div_pos (Nat.le_of_dvd ha da) hg
  have hb' := Nat.div_pos (Nat.le_of_dvd hb db) hg
  rcases le_total (a/a.gcd b) (b/a.gcd b) with h | h
  · have e' := ordered_measure he hu hN hg ha' h hc hm hn
    rwa [Nat.mul_div_cancel' da,Nat.mul_div_cancel' db] at e'
  · have e' := ordered_measure he hu hN hg hb' h hc.symm hn hm
    rw [Nat.mul_div_cancel' da,Nat.mul_div_cancel' db] at e'
    unfold event at *
    rwa [union_comm] at e'

end
end TwoGrids.Mass
