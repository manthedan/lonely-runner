module

public import PoissonGaps.Finite

@[expose] public section
open Finset
namespace PoissonGaps
noncomputable section

def probe (w G t : ℝ) := w * test (G/w) (t/w)

def price (w G g : ℝ) := if g ≤ G then g-47*w else 0

theorem probe_off {w G t : ℝ} (hw : 0 < w) (hG : 125*w ≤ G) (ht : G < t) :
    probe w G t = 0 := by
  rw [probe,test_off ((le_div_iff₀ hw).mpr hG) (div_lt_div_of_pos_right ht hw),mul_zero]

theorem scaled_bound {x : ℕ → ℝ} (h : StrictMono x) {w G : ℝ}
    (hw : 0 < w) (hG : 125*w ≤ G) (n : ℕ) :
    ∑ i ∈ range n, price w G (gap x i) ≤
      ∑ p ∈ pairs (n+1), probe w G (x p.2-x p.1) := by
  let y := fun i ↦ x i/w
  have hy : StrictMono y := fun _ _ hij ↦ div_lt_div_of_pos_right (h hij) hw
  have a := mul_le_mul_of_nonneg_left (finite_bound hy ((le_div_iff₀ hw).mpr hG) n) hw.le
  have e (i : ℕ) : w * debit (G/w) (gap y i) = price w G (gap x i) := by
    have he : gap y i = gap x i/w := by simp only [gap,y,sub_div]
    by_cases hg : gap x i ≤ G
    · rw [debit,price,he,ite_eq_left (div_le_div_of_nonneg_right hg hw.le),ite_eq_left hg,
        mul_sub,mul_div_cancel₀ _ hw.ne',mul_comm w]
    · rw [debit,price,he,ite_eq_right (mt (div_le_div_iff_of_pos_right hw).mp hg),
        ite_eq_right hg,mul_zero]
  simp only [mul_sum,e] at a
  simpa only [y,← sub_div,probe] using a

end
end PoissonGaps
