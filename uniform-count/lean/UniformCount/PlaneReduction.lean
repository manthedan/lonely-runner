module

public import UniformCount.ThirdProjection
public import UniformCount.FullTransfer
import UniformCount.Composite
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-! Reduction of the former two-row input to the terminal planar
exclusion and the independent supported-selection problem. -/

public section
namespace UniformCount
open Finset

theorem plane_of_planar {m : ℕ} (hm : 2 ≤ m) (sel : Columns.Selection m)
    (plan : PlanarCase m) : PlaneCase m := by
  intro ε hε
  obtain ⟨L,hL,hεL,hplan⟩ := plan ε hε
  refine ⟨L,by omega,fun B hB => ?_⟩
  obtain ⟨N₀,h₀⟩ := hplan B hB
  obtain ⟨M,N,h⟩ := third_split m L B (by omega) hL
  let X := 2*adBound 3
  obtain ⟨N₁,h₁⟩ := Columns.full_transfer (by omega) sel (ε/2) (by positivity) (B+M) X (by omega)
  refine ⟨N₀+N+N₁,?_⟩
  intro p k hp hn n q hq hpq G _ _ ι π hi hs he r a hr hfree A hA h0 hperiod ha hu S hS f g hfg ht
  have hn' : 0 < n := pow_pos hp.pos _
  let : NeZero n := ⟨hn'.ne'⟩
  have hlen : (m+2)*n ≤ r := by
    have h : ((m:ℝ)+2)*n ≤ r := by linarith [mul_nonneg hε.le (Nat.cast_nonneg n)]
    exact_mod_cast h
  have hz (T : Finset (Fin r)) (ht : T.Nonempty) (hz : ∑ i ∈ T, π (a i) = 0) : n < T.card := by
    have h : (n:ℝ) < T.card := by linarith [hfree T ht hz,mul_nonneg hε.le (Nat.cast_nonneg n)]
    exact_mod_cast h
  have hx : r ≤ X*n := by
    by_contra! h
    obtain ⟨t,_,ht,hz'⟩ := composite_zero hn' (π ∘ a) univ (by simpa using h.le)
    exact (hz t (card_pos.mp (by omega)) hz').ne ht.symm
  have hv (T : Finset (Fin r)) (hT : T.Nonempty) (c) (hc : ∑ i ∈ T, a i = ι c) :=
    ha c ⟨T,hT,hc⟩
  obtain ⟨U,hU,hl,hout⟩ := h p k hp (by omega) q G ι π he r a hlen hz A (by omega) h0 hv S hS
    (f.prod g) hfg (by
      intro i h
      obtain ⟨x,y,hx,hy,hx',hy'⟩ := ht i h
      exact ⟨x,y,Prod.ext hx hy,hx',hy'⟩)
  rcases hout with ⟨l,hker,hval⟩ | hdata
  · have len : (m+2+ε/2)*n < (U.card:ℝ) := by
      have hsmall : (L:ℝ)*(r-(U.card:ℝ)) ≤ 2*n := by
        have h := Nat.cast_le (α := ℝ) |>.mpr hl
        rw [Nat.cast_mul,Nat.cast_sub (by simpa using U.card_le_univ)] at h
        simpa [n] using h
      have hc : 4*(r-(U.card:ℝ)) ≤ ε*(2*n) := by
        have hpos : (U.card:ℝ) ≤ r := by exact_mod_cast (show U.card ≤ r by simpa using U.card_le_univ)
        exact (mul_le_mul_of_nonneg_right hεL (sub_nonneg.mpr hpos)).trans (by
          rw [mul_assoc]; exact mul_le_mul_of_nonneg_left hsmall hε.le)
      linarith
    let red : (Fin 3 → ℤ) →+ (ZMod n × ZMod n) × ZMod n :=
      { toFun := fun z => ((z 0,z 1),z 2)
        map_zero' := by simp
        map_add' := by simp }
    apply h₁ n (by change N₀+N+N₁ ≤ n at hn; omega) _ G _ _ q hq a ι π hi he Row.kills A
      (by omega) h0 hv U len ((show U.card ≤ r by simpa using U.card_le_univ).trans hx)
      ((f.prod g).prod l) red (hker.trans (by omega))
    intro i h
    obtain ⟨x,y,hx,hy,hx',hy'⟩ := ht i (hU h)
    obtain ⟨z,hz,hz'⟩ := hval i h
    refine ⟨fun j => if j = 0 then x else if j = 1 then y else z,
      Prod.ext (Prod.ext hx hy) hz,fun j => ?_⟩
    dsimp only; split_ifs <;> omega
  exact h₀ p k hp (by omega) q hq hpq G ι π hi hs he r a hr hfree A hA h0 hperiod ha hu U hl
    (f.prod g) hfg hdata

end UniformCount
