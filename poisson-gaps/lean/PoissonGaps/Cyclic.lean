module

public import PoissonGaps.Grid
public import PoissonGaps.Period

@[expose] public section
open Finset
namespace PoissonGaps
noncomputable section

/-- A cyclic set in increasing order, continued periodically on the line.
Each distance strictly between zero and the period has exactly one realization
whose starting point is in the first period. -/
def Lifted (k : ℕ) (y : ℕ → ℕ) : Prop :=
  StrictMono y ∧ (∀ i, y (i+k) = y i + (k*k-k+1)) ∧
  ∀ d : ℕ, 0 < d → d < k*k-k+1 →
    ∃! p : ℕ × ℕ, p.1 < k ∧ p.1 < p.2 ∧ y p.2 = y p.1 + d

variable {k : ℕ} {y : ℕ → ℕ}

def scaled (k : ℕ) (y : ℕ → ℕ) (i : ℕ) : ℝ := (y i : ℝ)/k

theorem scaled_mono (hp : Lifted k y) (hk : 0 < k) : StrictMono (scaled k y) := by
  intro i j hij
  exact div_lt_div_of_pos_right (by exact_mod_cast hp.1 hij) (by positivity)

theorem scaled_period (hp : Lifted k y) (i : ℕ) :
    scaled k y (i+k) = scaled k y i + ((k*k-k+1 : ℕ) : ℝ)/k := by
  rw [scaled, scaled, hp.2.1, Nat.cast_add, add_div]

theorem cyclic_sum (hp : Lifted k y) (G : ℝ) :
    cycleTest (scaled k y) G k = ∑ d ∈ Ico 1 (k*k-k+1), probe circleWidth G (grid k d) := by
  let f (p : ℕ × ℕ) := y p.2 - y p.1
  have hf (p : ℕ × ℕ) (hm : p ∈ forward k) :
      0 < f p ∧ f p < k*k-k+1 ∧ y p.2 = y p.1 + f p := by
    obtain ⟨_,h1,h2⟩ := mem_forward.mp hm
    have h3 := hp.1 h1
    have h4 := hp.1 h2
    rw [hp.2.1] at h4
    unfold f
    omega
  refine sum_bij (fun p _ ↦ f p) ?_ ?_ ?_ ?_
  · intro p hm
    exact mem_Ico.mpr ⟨(hf p hm).1,(hf p hm).2.1⟩
  · intro p h1 q h2 he
    obtain ⟨a,b,c⟩ := hf p h1
    have d := (hf q h2).2.2
    obtain ⟨i,j,_⟩ := mem_forward.mp h1
    obtain ⟨u,w,_⟩ := mem_forward.mp h2
    exact (hp.2.2 _ a b).unique ⟨i,j,c⟩ ⟨u,w,he.symm ▸ d⟩
  · intro d hd
    obtain ⟨a,b⟩ := mem_Ico.mp hd
    obtain ⟨p,⟨hi,hj,he⟩,_⟩ := hp.2.2 d a b
    have hlt : p.2 < p.1+k := hp.1.lt_iff_lt.mp (by rw [hp.2.1,he]; omega)
    exact ⟨p,mem_forward.mpr ⟨hi,hj,hlt⟩,by unfold f; omega⟩
  · intro p hm
    rw [scaled, scaled, grid, ← sub_div, ← Nat.cast_sub (hp.1 (mem_forward.mp hm).2.1).le]

theorem cyclic_bill (hp : Lifted k y)
    (hb : ∀ i < k, gap (scaled k y) i ≤ 380037/250000) :
    bill (scaled k y) (380037/250000) k =
      ((k*k-k+1 : ℕ) : ℝ)/k - k*(47*circleWidth) := by
  have he : ∀ i ∈ range k, price circleWidth (380037/250000) (gap (scaled k y) i) =
      gap (scaled k y) i - 47*circleWidth := by
    intro i hi
    rw [price, ite_eq_left (hb i (mem_range.mp hi))]
  rw [bill, sum_congr rfl he, sum_sub_distrib, sum_const, card_range, nsmul_eq_mul]
  unfold gap
  rw [sum_range_sub, show scaled k y k = scaled k y 0 + ((k*k-k+1 : ℕ) : ℝ)/k by
    simpa using scaled_period hp 0]
  ring

theorem cycle_gap (hk : 100000 ≤ k) (hp : Lifted k y) :
    ∃ i < k, 380037*k < 250000*(y (i+1)-y i) := by
  have h0 : 0 < k := by omega
  have hr : (100000:ℝ) ≤ k := by exact_mod_cast hk
  have hk' : (0:ℝ) < k := by positivity
  have he : ((k*k-k+1 : ℕ) : ℝ) = (k:ℝ)*k - k + 1 := by
    rw [Nat.cast_add, Nat.cast_sub (Nat.le_mul_of_pos_right k h0), Nat.cast_mul, Nat.cast_one]
  have hv : (k:ℝ)*(380037/250000) < ((k*k-k+1 : ℕ) : ℝ) := by
    rw [he]
    linarith [mul_le_mul_of_nonneg_right hr hk'.le]
  have hl : (380037:ℝ)/250000 < ((k*k-k+1 : ℕ) : ℝ)/k :=
    (lt_div_iff₀ hk').mpr (by linarith)
  by_contra! hn
  have hb (i : ℕ) (hi : i < k) : gap (scaled k y) i ≤ 380037/250000 := by
    have h : (250000:ℝ) * ((y (i+1):ℝ) - y i) ≤ 380037*k := by
      rw [← Nat.cast_sub (hp.1 (Nat.lt_succ_self i)).le]
      exact_mod_cast hn i hi
    rw [gap, scaled, scaled, ← sub_div]
    exact (div_le_iff₀ hk').mpr (by linarith)
  have ha := periodic_bound (scaled_mono hp h0) (scaled_period hp) (by norm_num [circleWidth]) hl
  rw [cyclic_bill hp hb, cyclic_sum hp] at ha
  have hc := ha.trans (grid_bound (by norm_num [circleWidth]) (by norm_num [circleWidth]) hr hv)
  rw [he,area] at hc
  norm_num [circleWidth,peak,moment] at hc
  have hd : (k:ℝ)-1 ≤ ((k:ℝ)*k-k+1)/k := (le_div_iff₀ hk').mpr (by linarith)
  linarith only [hc,hd,hr]

end
end PoissonGaps
