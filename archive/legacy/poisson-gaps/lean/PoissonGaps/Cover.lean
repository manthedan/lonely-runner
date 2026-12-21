module

public import PoissonGaps.Limits

@[expose] public section
open MeasureTheory Finset
namespace PoissonGaps
noncomputable section

variable {x : ℕ → ℝ} {T : ℝ} {n : ℕ}

def window (x : ℕ → ℝ) (T : ℝ) (i : ℕ) := box (x i) (x i+T)
def clipped (x : ℕ → ℝ) (T : ℝ) (i : ℕ) := box (x i) (min (x i+T) (x (i+1)))

def hits (x : ℕ → ℝ) (T : ℝ) (n : ℕ) (u : ℝ) :=
  ∑ i ∈ range (n+1), window x T i u

def cover (x : ℕ → ℝ) (T : ℝ) (n : ℕ) (u : ℝ) :=
  (∑ i ∈ range n, clipped x T i u) + window x T n u

theorem box_nonneg (a b u : ℝ) : 0 ≤ box a b u := by
  simp only [box, Set.indicator, Pi.one_apply]
  split <;> norm_num

theorem cover_nonneg (x : ℕ → ℝ) (T : ℝ) (n : ℕ) (u : ℝ) : 0 ≤ cover x T n u :=
  add_nonneg (sum_nonneg fun _ _ ↦ box_nonneg ..) (box_nonneg ..)

/-- At a covered location use the last start strictly before it. -/
theorem covered (h : StrictMono x) (u : ℝ) (hu : hits x T n u ≠ 0) :
    1 ≤ cover x T n u := by
  obtain ⟨i,hi,he⟩ := exists_ne_zero_of_sum_ne_zero hu
  have hu' : u ∈ Set.Ioc (x i) (x i+T) := by
    by_contra hn
    exact he (Set.indicator_of_notMem hn _)
  let s := (range (n+1)).filter (fun j ↦ x j < u)
  have hi' : i ∈ s := mem_filter.mpr ⟨hi,hu'.1⟩
  obtain ⟨j,hj,hmax⟩ := exists_max_image s id ⟨i,hi'⟩
  obtain ⟨hj',hjx⟩ := mem_filter.mp hj
  have hjn := mem_range.mp hj'
  have ht : u ≤ x j+T := hu'.2.trans (by gcongr; exact h.monotone (hmax i hi'))
  unfold cover
  by_cases e : j = n
  · subst j
    have hw : window x T n u = 1 := Set.indicator_of_mem (Set.mem_Ioc.mpr ⟨hjx,ht⟩) _
    rw [hw]
    exact le_add_of_nonneg_left (sum_nonneg fun _ _ ↦ box_nonneg ..)
  have he' : u ≤ x (j+1) := by
    by_contra! hn
    have hm : j+1 ∈ s := mem_filter.mpr ⟨mem_range.mpr (by omega),hn⟩
    exact Nat.not_succ_le_self _ (hmax _ hm)
  have hc : clipped x T j u = 1 :=
    Set.indicator_of_mem (Set.mem_Ioc.mpr ⟨hjx,le_min ht he'⟩) _
  apply le_add_of_le_of_nonneg _ (box_nonneg ..)
  rw [← hc]
  exact single_le_sum (f := fun i ↦ clipped x T i u) (fun _ _ ↦ box_nonneg ..)
    (mem_range.mpr (by omega))

theorem cover_area (h : StrictMono x) (ht : 0 ≤ T) (n : ℕ) :
    (∫ u, cover x T n u) = x n-x 0 + T - ∑ i ∈ range n, max (gap x i - T) 0 := by
  have hi (i : ℕ) : Integrable (clipped x T i) := box_int ..
  have he (i : ℕ) : (∫ u, clipped x T i u) = gap x i - max (gap x i-T) 0 := by
    rw [clipped, box_area, gap]
    have hm := h (Nat.lt_succ_self i)
    rcases le_total (x i+T) (x (i+1)) with ha|ha
    · rw [min_eq_left ha, max_eq_left (by linarith), max_eq_left (by linarith)]
      ring
    · rw [min_eq_right ha, max_eq_left (by linarith), max_eq_right (by linarith)]
      ring
  unfold cover
  have hw : Integrable (window x T n) := box_int ..
  rw [integral_add (integrable_finsetSum _ (fun i _ ↦ hi i)) hw,
    integral_finsetSum _ (fun i _ ↦ hi i)]
  simp_rw [he, window, box_area, add_sub_cancel_left, max_eq_left ht, sum_sub_distrib]
  unfold gap
  rw [sum_range_sub]
  ring

theorem hits_area (x : ℕ → ℝ) (ht : 0 ≤ T) (n : ℕ) :
    (∫ u, hits x T n u) = (n+1 : ℝ)*T := by
  unfold hits window
  rw [integral_finsetSum _ (fun _ _ ↦ box_int ..)]
  simp [box_area, max_eq_left ht]

theorem window_int (x : ℕ → ℝ) (T : ℝ) (i j : ℕ) :
    Integrable fun u ↦ window x T i u * window x T j u := by
  unfold window
  rw [box_mul]
  exact box_int ..

theorem hits_second (h : StrictMono x) (ht : 0 ≤ T) (n : ℕ) :
    (∫ u, hits x T n u ^ 2) =
      (n+1 : ℝ)*T + 2 * ∑ p ∈ pairs (n+1), max (T-dist x p) 0 := by
  have he (i j : ℕ) (hij : i ≤ j) :
      (∫ u, window x T i u * window x T j u) = max (T-(x j-x i)) 0 := by
    unfold window
    rw [box_mul, box_area, max_eq_right (h.monotone hij),
      min_eq_left (add_le_add_left (h.monotone hij) _)]
    congr 1
    ring
  unfold hits
  rw [(square_integral (n+1) _ (window_int x T)).2]
  congr 1
  · simp [fun i ↦ he i i le_rfl, max_eq_left ht]
  · exact congrArg (fun a : ℝ ↦ 2*a) (sum_congr rfl fun p hp ↦ he _ _ (mem_pairs.mp hp).1.le)

/-- Integrated Cauchy–Schwarz in its quadratic form, for any multiplier c. -/
theorem cs (h : StrictMono x) (ht : 0 ≤ T) (n : ℕ) (c : ℝ) :
    (2*c)*((n+1 : ℝ)*T) ≤
      ((n+1 : ℝ)*T + 2 * ∑ p ∈ pairs (n+1), max (T-dist x p) 0) +
      c^2 * (x n-x 0 + T - ∑ i ∈ range n, max (gap x i - T) 0) := by
  have hi : Integrable (hits x T n) :=
    integrable_finsetSum _ (fun _ _ ↦ box_int ..)
  have hi' : Integrable (cover x T n) :=
    (integrable_finsetSum _ (fun _ _ ↦ box_int ..)).add (box_int ..)
  have hi'' : Integrable (fun u ↦ hits x T n u ^ 2) :=
    (square_integral (n+1) _ (window_int x T)).1
  have he (u : ℝ) : 2*c * hits x T n u ≤ hits x T n u ^ 2 + c^2 * cover x T n u := by
    by_cases hu : hits x T n u = 0
    · rw [hu, mul_zero, zero_pow (by decide), zero_add]
      exact mul_nonneg (sq_nonneg _) (cover_nonneg ..)
    · linarith [sq_nonneg (hits x T n u - c), mul_le_mul_of_nonneg_left
        (covered h u hu) (sq_nonneg c)]
  rw [← hits_second h ht n, ← hits_area x ht n, ← cover_area h ht n,
    ← integral_const_mul, ← integral_const_mul,
    ← integral_add hi'' (hi'.const_mul (c^2))]
  exact integral_mono (hi.const_mul _) (hi''.add (hi'.const_mul _)) he

end
end PoissonGaps
