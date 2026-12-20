module

import Challenge

/-! Standalone checks in a context with only the public problem and Mathlib. -/
open MediantHybrid MeasureTheory Set

#check (distToInt_eq_infDist : ∀ x : ℝ,
  |x - (round x : ℤ)| = Metric.infDist x (Set.range (fun z : ℤ => (z : ℝ))))
#check (distToInt_eq_min : ∀ x : ℝ, |x - (round x : ℤ)| = min (Int.fract x) (1 - Int.fract x))

section Gaps
variable {N a q b r v : ℕ} {V : Finset ℕ} {t : ℝ}
  (hq : 0 < q) (hr : 0 < r) (l : q < N) (u : r < N) (det : b * q = a * r + 1)
  (h : top N V q r) (size : N ≤ q + r) (cop : q.Coprime r) (x : q ∉ V) (y : r ∉ V)
  (small : ∀ w ∈ V, 0 < w ∧ w < 3 * q ∧ w < 3 * r)

#check (gap_localization hq hr l u det (v := v) (t := t) :
  0 < v → t ∈ Ioo ((a : ℝ) / q) ((b : ℝ) / r) → ∀ k : ℤ, |v * t - k| < 1 / (N : ℝ) →
  ∃ d i j : ℕ, 0 < d ∧ i.Coprime j ∧ v = d * (i * q + j * r) ∧ k = ↑(d * (i * a + j * b)))
#check (mediant_gap_formula h det :
  gap N V a q b r = 1 / ((q : ℝ) * r) - (if 2 * q ∈ V then 1 / (2 * (N : ℝ) * q) else 0)
    - (if 2 * r ∈ V then 1 / (2 * (N : ℝ) * r) else 0))
#check (mediant_gap_lower h det :
  0 < cost N q r ∧ (2 * (N : ℝ) - q - r) / (2 * N * q * r) ≤
    volume.real (Ioo ((a : ℝ) / q) ((b : ℝ) / r) ∩ {s | ∀ w ∈ V, 1 / (N : ℝ) ≤ distToInt (w * s)}))
#check (mediant_gap_eq_iff h det :
  gap N V a q b r = cost N q r ↔ 2 * q ∈ V ∧ 2 * r ∈ V)
#check (sum_closure_lower (N := N) (V := V) :
  ∀ P : Finset (ℕ × ℕ), (∀ i ∈ P, top N V i.1 i.2) →
    ∑ i ∈ P, cost N i.1 i.2 ≤ volume.real (Ioc 0 1 ∩ free N V))
#check (sum_forced hq hr l u size cop x y small : miss N V < cost N q r → q + r ∈ V)
#check (exact_cover_sum hq hr l u size cop x y small : miss N V = 0 → q + r ∈ V)

-- At q + r=N both doubled speeds are still below the strict height cutoff.
example : gap 7 {6, 8} 2 3 3 4 = 1 / 24 := by
  have h : top 7 {6, 8} 3 4 := by unfold top; decide
  rw [(mediant_gap_eq_iff h (a := 2) (b := 3) (by decide)).mpr (by decide)]
  norm_num [cost]

example : gap 7 {6} 2 3 3 4 = 5 / 84 := by
  rw [mediant_gap_formula (a := 2) (b := 3) (show top 7 {6} 3 4 by unfold top; decide) (by decide)]
  norm_num

example : ¬ top 7 {6, 8, 9} 3 4 := by unfold top; decide
end Gaps

section Kernel
variable {N a b c : ℝ} (ha : 0 < a) (hb : 0 < b) (hc : 0 < c)
  (ab : a ≤ b) (bc : b ≤ c) (s : a + b + c ≤ N)
#check (kernel_hasSum N a b c : HasSum (fun k : ℤ =>
  coeff N (k * a) * coeff N (k * b) * coeff N (k * c)) (K₃ N a b c))
#check (first_lobe_formula ha ab bc s :
  K₃ N a b c = (4 * a * b - max (a + b - c) 0 ^ 2) / (N ^ 2 * a * b * c) - 8 / N ^ 3)
#check (first_lobe_bounds ha ab bc s : 3 / (N ^ 2 * c) ≤ K₃ N a b c + 8 / N ^ 3 ∧
  K₃ N a b c + 8 / N ^ 3 ≤ 4 / (N ^ 2 * c) ∧ (1 - 8 * c / (3 * N)) * (K₃ N a b c + 8 / N ^ 3) ≤ K₃ N a b c)
#check (first_lobe_triangle ha ab bc s : c < a + b →
  let x := a + b - c
  0 < x * (2 * a - x) * (2 * b - x) / (N ^ 2 * a * b * c * (a + b + c)) ∧
  x * (2 * a - x) * (2 * b - x) / (N ^ 2 * a * b * c * (a + b + c)) ≤ K₃ N a b c)
#check (first_lobe_sign ha ab bc s : Real.sign (K₃ N a b c) = Real.sign (N - 2 * c))
#check (folded_residue_sign (N := N) ha hb hc :
  Real.sign (K₃ N a b c) = orientation (a / N) * orientation (b / N) * orientation (c / N))

example : K₃ 6 1 2 3 = 0 := by
  rw [first_lobe_formula (by norm_num) (by norm_num) (by norm_num) (by norm_num)]
  norm_num

-- Folded sum 4 + 4 + 4 exceeds 9. Exactly one argument is reflected.
example : Real.sign (K₃ 9 5 4 4) = -1 := by
  rw [folded_residue_sign (by norm_num) (by norm_num) (by norm_num)]
  norm_num [orientation, Int.fract_eq_self.mpr (show (0 : ℝ) ≤ 5 / 9 ∧ (5 : ℝ) / 9 < 1 by norm_num),
    Int.fract_eq_self.mpr (show (0 : ℝ) ≤ 4 / 9 ∧ (4 : ℝ) / 9 < 1 by norm_num), Real.sign]
end Kernel

section Hybrid
variable {N g m r : ℕ} {G R W : Finset ℕ} (hn : 2 ≤ N) (hg : 0 < g)
  (hr : ∀ v ∈ R, 0 < v) (hm : 0 < m) (bound : m + 2 ≤ N) (hG : G ⊆ grid g m)
#check (window_mem (N := N) (L := g) (y := 0) (k := 1) :
  (1 : ℤ) ∈ window N g 0 ↔ |(0 : ℝ) - ((1 : ℤ) : ℝ)| < g / (N : ℝ))
#check (fibre_average hn hg (r := r) : 0 < r → ∀ t : ℝ,
  let L := g / g.gcd r
  (∑ j ∈ Finset.range g, hit N r (t + j / g)) / g = (window N L (L * (r * t))).card / (L : ℝ) ∧
    |fibre N g r t - 2 / N| ≤ (g.gcd r : ℝ) / g)
variable (f : ℝ → ℝ) (hf : IntervalIntegrable f volume 0 1)
#check (fibre_integral N r hg hf : Function.Periodic f (1 / (g : ℝ)) →
  (∫ t in (0 : ℝ)..1, f t * hit N r t) = ∫ t in (0 : ℝ)..1, f t * fibre N g r t)
#check (hybrid_invariant_lower (G := G) (E := free N G) hn hg hr :
  MeasurableSet (free N G) → free N G ⊆ free N G →
  Function.Periodic (fun t => t ∈ free N G) (1 / (g : ℝ)) →
  miss N G * (1 - ∑ v ∈ R, (2 / (N : ℝ) + (g.gcd v : ℝ) / g)) ≤
    miss N G - ∑ v ∈ R, ∫ t in Ioc (0 : ℝ) 1 ∩ free N G, fibre N g v t ∧
  miss N G - ∑ v ∈ R, ∫ t in Ioc (0 : ℝ) 1 ∩ free N G, fibre N g v t ≤ miss N (G ∪ R))
#check (hybrid_lower (G := G) (R := R) hn hg :
  (∀ v ∈ G, g ∣ v) → (∀ v ∈ R, 0 < v) →
    miss N G * (1 - ∑ v ∈ R, (2 / (N : ℝ) + (g.gcd v : ℝ) / g)) ≤ miss N (G ∪ R))
variable {S : Finset ℕ} {a b : ℕ → ℝ} {p : ℝ} (hW : G ⊆ W.image (fun v => g * v))
#check (hybrid_arc_lower (a := a) (b := b) (S := S) (p := p) hn hg hW hr :
  (∀ i ∈ S, a i ≤ b i) → ∑ i ∈ S, (b i - a i) = p → 0 < p →
  (S : Set ℕ).PairwiseDisjoint (fun i => Ioc (a i) (b i)) →
  (∀ i ∈ S, Ioc (a i) (b i) ⊆ Ioc 0 1 ∩ free N W) →
  p * (1 - (2 / (N : ℝ)) * ∑ v ∈ R,
    (1 + min ((N : ℝ) * g.gcd v / (2 * g)) ((S.card : ℝ) * g.gcd v / (p * v)))) ≤ miss N (G ∪ R))
#check (totient_lower hm : ((m : ℝ) + 1) / 2 ≤ ∑ q ∈ Finset.Icc 1 m, (q.totient : ℝ) / q)
#check (grid_arc (N := N) (q := g) (a := r) hm hg :
  g + m < N → g.Coprime r → Icc ((r : ℝ) / g + 1 / ((N : ℝ) * g))
    ((r : ℝ) / g + ((N : ℝ) - g) / (N * g * m)) ⊆ free N (Finset.Icc 1 m))
variable {q x y : ℕ}
#check (grid_arcs_disjoint (q := q) (r := r) (a := x) (b := y) hm (N := N) :
  0 < N → x < q → y < r → q ≤ m → r ≤ m → q.Coprime x → r.Coprime y → (x, q) ≠ (y, r) →
  Disjoint (Icc ((x : ℝ) / q + 1 / ((N : ℝ) * q)) ((x : ℝ) / q + ((N : ℝ) - q) / (N * q * m)))
    (Icc ((y : ℝ) / r + 1 / ((N : ℝ) * r)) ((y : ℝ) / r + ((N : ℝ) - r) / (N * r * m))))
#check (hybrid_grid_lower hm bound hg hG hr :
  base N m * (1 - 2 / (N : ℝ) * ∑ v ∈ R, (1 + eta N m g v)) ≤ miss N (G ∪ R))
#check (hybrid_grid_positive hm bound hg hG hr :
  ∑ v ∈ R, (1 + eta N m g v) < (N : ℝ) / 2 → 0 < miss N (G ∪ R))
variable {k : ℝ} (hk : 0 < k) (hR : (R.card : ℝ) ≤ (1 / 2 - k) * N)
#check (grid_majority_lower hm bound hg hG hr hk hR :
  (∀ v ∈ R, (N : ℝ) / (2 * k) ≤ (g : ℝ) / g.gcd v ∨ (N : ℝ) * m / k ≤ (v : ℝ) / g.gcd v) →
  0 < k * (1 + 2 * k) * base N m ∧ k * (1 + 2 * k) * base N m ≤ miss N (G ∪ R))

example : (0 : ℤ) ∉ window 2 1 (1 / 2) := by rw [window_mem]; norm_num
example : (1 : ℤ) ∉ window 2 1 (1 / 2) := by rw [window_mem]; norm_num

-- The second threshold holds with equality, at g = 1.
example : 1 / 16 ≤ miss 6 (grid 1 2 ∪ {48}) := by
  have h := grid_majority_lower (N := 6) (m := 2) (g := 1) (R := {48})
    (G := grid 1 2) (κ := 1 / 4) (by decide) (by decide) (by decide) (by simp)
    (by simp) (by norm_num) (by norm_num) (by norm_num)
  norm_num [base] at h
  simpa using h
end Hybrid

-- Exercise the left alternative of A9, and equality in the cardinality limit.
example : 1 / 16 ≤ miss 8 (grid 16 2 ∪ {1, 3}) := by
  have h := grid_majority_lower (N := 8) (m := 2) (g := 16) (R := {1, 3})
    (G := grid 16 2) (κ := 1 / 4) (by decide) (by decide) (by decide) (by simp)
    (by simp) (by norm_num) (by norm_num) (by norm_num [show Nat.gcd 16 3 = 1 by decide])
  norm_num [base] at h ⊢
  exact le_trans (by norm_num) h

example : Real.sign (K₃ 10 1 1 8) = -1 := by
  rw [first_lobe_sign (by norm_num) (by norm_num) (by norm_num) (by norm_num)]
  norm_num [Real.sign]

example (x y : ℝ) (hx : 0 < x) (hy : 0 < y) : K₃ 5 x 10 y = 0 := by
  apply Real.sign_eq_zero_iff.mp
  rw [folded_residue_sign hx (by norm_num) hy]
  norm_num [orientation, show (10 : ℝ) / 5 = 2 by norm_num]

example : 1 / 12 ≤ miss 7 {6, 8} := by
  have h := sum_closure_lower (N := 7) (V := {6, 8}) {(3, 4), (4, 3)} (by unfold top; decide)
  norm_num [cost] at h
  exact h
