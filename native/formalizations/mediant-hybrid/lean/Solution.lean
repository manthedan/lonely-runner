module

public import MediantHybrid

public section
namespace MediantHybrid
open MeasureTheory Set

theorem distToInt_eq_infDist (x : ℝ) :
    distToInt x = Metric.infDist x (Set.range ((↑) : ℤ → ℝ)) := by
  exact distance_formula x

theorem distToInt_eq_min (x : ℝ) :
    distToInt x = min (Int.fract x) (1 - Int.fract x) := by
  exact abs_sub_round_eq_min x

theorem gap_localization {N a q b r v : ℕ} {t : ℝ} (hq : 0 < q) (hr : 0 < r)
    (hqn : q < N) (hrn : r < N) (hd : b * q = a * r + 1) (hv : 0 < v)
    (ht : t ∈ Ioo ((a : ℝ) / q) ((b : ℝ) / r)) (k : ℤ) (hk : |v * t - k| < 1 / (N : ℝ)) :
    ∃ d x y : ℕ, 0 < d ∧ x.Coprime y ∧ v = d * (x * q + y * r) ∧ k = ↑(d * (x * a + y * b)) := by
  exact primitive_coordinates hq hr hqn hrn hd hv ht k hk

theorem mediant_gap_formula {N a q b r : ℕ} {V : Finset ℕ}
    (h : top N V q r) (hd : b * q = a * r + 1) :
    gap N V a q b r = 1 / ((q : ℝ) * r) - (if 2 * q ∈ V then 1 / (2 * (N : ℝ) * q) else 0)
      - (if 2 * r ∈ V then 1 / (2 * (N : ℝ) * r) else 0) := by
  have hq := h.1
  have hr := h.2.1
  have e : (b : ℝ) * q = a * r + 1 := by exact_mod_cast hd
  rw [exact_gap h hd, show (b : ℝ) / r - a / q = 1 / ((q : ℝ) * r) by field_simp; linarith]
  rfl

theorem mediant_gap_lower {N a q b r : ℕ} {V : Finset ℕ}
    (h : top N V q r) (hd : b * q = a * r + 1) :
    0 < cost N q r ∧ cost N q r ≤ gap N V a q b r := by
  exact ⟨cost_pos h, (gap_result h hd).1⟩

theorem mediant_gap_eq_iff {N a q b r : ℕ} {V : Finset ℕ}
    (h : top N V q r) (hd : b * q = a * r + 1) :
    gap N V a q b r = cost N q r ↔ 2 * q ∈ V ∧ 2 * r ∈ V := by
  exact (gap_result h hd).2

theorem sum_closure_lower {N : ℕ} {V : Finset ℕ} (P : Finset (ℕ × ℕ))
    (hp : ∀ i ∈ P, top N V i.1 i.2) : ∑ i ∈ P, cost N i.1 i.2 ≤ miss N V := by
  exact closure_sum P hp

theorem sum_forced {N q r : ℕ} {V : Finset ℕ} (hq : 0 < q) (hr : 0 < r)
    (hqn : q < N) (hrn : r < N) (hn : N ≤ q + r) (hc : q.Coprime r) (h1 : q ∉ V) (h2 : r ∉ V)
    (hv : ∀ v ∈ V, 0 < v ∧ v < 3 * q ∧ v < 3 * r)
    (hm : miss N V < cost N q r) : q + r ∈ V := by
  exact force_sum hq hr hqn hrn hn hc h1 h2 hv hm

theorem exact_cover_sum {N q r : ℕ} {V : Finset ℕ} (hq : 0 < q) (hr : 0 < r)
    (hqn : q < N) (hrn : r < N) (hn : N ≤ q + r) (hc : q.Coprime r) (h1 : q ∉ V) (h2 : r ∉ V)
    (hv : ∀ v ∈ V, 0 < v ∧ v < 3 * q ∧ v < 3 * r)
    (hm : miss N V = 0) : q + r ∈ V := by
  by_contra he
  have h : top N V q r := ⟨hq, hr, hqn, hrn, hn, hc, h1, h2, he, hv⟩
  exact he (sum_forced hq hr hqn hrn hn hc h1 h2 hv (hm.trans_lt (cost_pos h)))

theorem kernel_hasSum (N a b c : ℝ) :
    HasSum (fun n : ℤ => coeff N (n * a) * coeff N (n * b) * coeff N (n * c)) (K₃ N a b c) := by
  exact kernel_series N a b c

theorem first_lobe_formula {N a b c : ℝ} (ha : 0 < a) (hab : a ≤ b) (hbc : b ≤ c)
    (hs : a + b + c ≤ N) :
    K₃ N a b c = (4 * a * b - max (a + b - c) 0 ^ 2) / (N ^ 2 * a * b * c) - 8 / N ^ 3 := by
  exact polynomial ha hab hbc hs

theorem first_lobe_bounds {N a b c : ℝ} (ha : 0 < a) (hab : a ≤ b) (hbc : b ≤ c)
    (hs : a + b + c ≤ N) :
    3 / (N ^ 2 * c) ≤ K₃ N a b c + 8 / N ^ 3 ∧ K₃ N a b c + 8 / N ^ 3 ≤ 4 / (N ^ 2 * c) ∧
    (1 - 8 * c / (3 * N)) * (K₃ N a b c + 8 / N ^ 3) ≤ K₃ N a b c := by
  exact lobe_bounds ha hab hbc hs

theorem first_lobe_triangle {N a b c : ℝ} (ha : 0 < a) (hab : a ≤ b) (hbc : b ≤ c)
    (hs : a + b + c ≤ N) (ht : c < a + b) :
    let x := a + b - c
    0 < x * (2 * a - x) * (2 * b - x) / (N ^ 2 * a * b * c * (a + b + c)) ∧
    x * (2 * a - x) * (2 * b - x) / (N ^ 2 * a * b * c * (a + b + c)) ≤ K₃ N a b c := by
  exact triangle_bound ha hab hbc hs ht

theorem first_lobe_sign {N a b c : ℝ} (ha : 0 < a) (hab : a ≤ b) (hbc : b ≤ c)
    (hs : a + b + c ≤ N) : Real.sign (K₃ N a b c) = Real.sign (N - 2 * c) := by
  exact lobe_sign ha hab hbc hs

theorem folded_residue_sign {N a b c : ℝ} (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) :
    Real.sign (K₃ N a b c) = orientation (a / N) * orientation (b / N) * orientation (c / N) := by
  rw [K₃, sign_div (by positivity), folded]

theorem window_mem {N L : ℕ} {y : ℝ} {k : ℤ} :
    k ∈ window N L y ↔ |y - k| < L / (N : ℝ) := by
  exact mem_window

theorem fibre_average {N g r : ℕ} (hn : 2 ≤ N) (hg : 0 < g) (hr : 0 < r) (t : ℝ) :
    let L := g / g.gcd r
    fibre N g r t = (window N L (L * (r * t))).card / (L : ℝ) ∧
    |fibre N g r t - 2 / N| ≤ (g.gcd r : ℝ) / g := by
  exact ⟨exact_fibre hn hg hr t, fibre_error hn hg hr t⟩

theorem fibre_integral (N r : ℕ) {g : ℕ} (hg : 0 < g) {f : ℝ → ℝ}
    (hf : IntervalIntegrable f volume 0 1) (hp : Function.Periodic f (1 / (g : ℝ))) :
    (∫ t in (0 : ℝ)..1, f t * hit N r t) = ∫ t in (0 : ℝ)..1, f t * fibre N g r t := by
  exact weighted N r hg hf hp

theorem hybrid_invariant_lower {N g : ℕ} {G R : Finset ℕ} {E : Set ℝ}
    (hn : 2 ≤ N) (hg : 0 < g) (hr : ∀ r ∈ R, 0 < r)
    (he : MeasurableSet E) (hs : E ⊆ free N G)
    (hp : Function.Periodic (fun t => t ∈ E) (1 / (g : ℝ))) :
    mass E * (1 - ∑ r ∈ R, (2 / (N : ℝ) + (g.gcd r : ℝ) / g)) ≤
      mass E - ∑ r ∈ R, ∫ t in Ioc (0 : ℝ) 1 ∩ E, fibre N g r t ∧
    mass E - ∑ r ∈ R, ∫ t in Ioc (0 : ℝ) 1 ∩ E, fibre N g r t ≤ miss N (G ∪ R) := by
  exact general_bound hn hg hr he hs hp

theorem hybrid_lower {N g : ℕ} {G R : Finset ℕ}
    (hn : 2 ≤ N) (hg : 0 < g) (hd : ∀ v ∈ G, g ∣ v) (hr : ∀ r ∈ R, 0 < r) :
    miss N G * (1 - ∑ r ∈ R, (2 / (N : ℝ) + (g.gcd r : ℝ) / g)) ≤ miss N (G ∪ R) := by
  have h := general_bound hn hg hr (measurable_free N G) (Subset.refl _) (periodic_free N G hg hd)
  exact h.1.trans h.2

theorem hybrid_arc_lower {ι : Type} {N g : ℕ} {G R W : Finset ℕ}
    {S : Finset ι} {a b : ι → ℝ} {p : ℝ}
    (hn : 2 ≤ N) (hg : 0 < g) (hG : G ⊆ W.image (fun v => g * v)) (hr : ∀ r ∈ R, 0 < r)
    (hab : ∀ i ∈ S, a i ≤ b i) (he : ∑ i ∈ S, (b i - a i) = p) (hp : 0 < p)
    (hd : (S : Set ι).PairwiseDisjoint (fun i => Ioc (a i) (b i)))
    (hs : ∀ i ∈ S, Ioc (a i) (b i) ⊆ Ioc 0 1 ∩ free N W) :
    p * (1 - (2 / (N : ℝ)) * ∑ r ∈ R,
      (1 + min ((N : ℝ) * g.gcd r / (2 * g)) ((S.card : ℝ) * g.gcd r / (p * r)))) ≤ miss N (G ∪ R) := by
  exact lift_bound hn hg hG hr hab he hp hd hs _ (fun _ _ => le_rfl)

theorem totient_lower {Q : ℕ} (hq : 0 < Q) :
    ((Q : ℝ) + 1) / 2 ≤ ∑ q ∈ Finset.Icc 1 Q, (q.totient : ℝ) / q := by
  exact totient_sum hq

theorem grid_arc {N m q a : ℕ} (hm : 0 < m) (hq : 0 < q) (hn : q + m < N) (hc : q.Coprime a) :
    Icc ((a : ℝ) / q + 1 / ((N : ℝ) * q)) ((a : ℝ) / q + ((N : ℝ) - q) / (N * q * m)) ⊆
      free N (Finset.Icc 1 m) := by
  exact fun _ ht => arc_clear hm hq hn hc ht

theorem grid_arcs_disjoint {N m q r a b : ℕ} (hm : 0 < m) (hn : 0 < N)
    (ha : a < q) (hb : b < r) (hq : q ≤ m) (hr : r ≤ m)
    (hc : q.Coprime a) (hd : r.Coprime b) (hne : (a, q) ≠ (b, r)) :
    Disjoint (Icc ((a : ℝ) / q + 1 / ((N : ℝ) * q)) ((a : ℝ) / q + ((N : ℝ) - q) / (N * q * m)))
      (Icc ((b : ℝ) / r + 1 / ((N : ℝ) * r)) ((b : ℝ) / r + ((N : ℝ) - r) / (N * r * m))) := by
  have hi : (⟨q, a⟩ : Center) ∈ centers m := by simp [centers, ha, hq]; omega
  have hj : (⟨r, b⟩ : Center) ∈ centers m := by simp [centers, hb, hr]; omega
  exact closed_disjoint hm hn le_rfl hi hj (fun h =>
    hne (congrArg (fun i : Center => (i.2, i.1)) h))

theorem hybrid_grid_lower {N m g : ℕ} {G R : Finset ℕ}
    (hm : 0 < m) (hn : m + 2 ≤ N) (hg : 0 < g) (hG : G ⊆ grid g m) (hr : ∀ r ∈ R, 0 < r) :
    base N m * (1 - 2 / (N : ℝ) * ∑ r ∈ R, (1 + eta N m g r)) ≤ miss N (G ∪ R) := by
  exact hybrid hm hn hg hG hr

theorem hybrid_grid_positive {N m g : ℕ} {G R : Finset ℕ}
    (hm : 0 < m) (hn : m + 2 ≤ N) (hg : 0 < g) (hG : G ⊆ grid g m) (hr : ∀ r ∈ R, 0 < r)
    (h : ∑ r ∈ R, (1 + eta N m g r) < (N : ℝ) / 2) : 0 < miss N (G ∪ R) := by
  have hN : 0 < N := by omega
  refine lt_of_lt_of_le (mul_pos (base_pos hm hn) (sub_pos.mpr ?_)) (hybrid hm hn hg hG hr)
  field_simp at h ⊢
  linarith

theorem grid_majority_lower {N m g : ℕ} {G R : Finset ℕ} {κ : ℝ}
    (hm : 0 < m) (hn : m + 2 ≤ N) (hg : 0 < g) (hG : G ⊆ grid g m) (hr : ∀ r ∈ R, 0 < r)
    (hk : 0 < κ) (hR : (R.card : ℝ) ≤ (1 / 2 - κ) * N)
    (h : ∀ r ∈ R, (N : ℝ) / (2 * κ) ≤ (g : ℝ) / g.gcd r ∨ (N : ℝ) * m / κ ≤ (r : ℝ) / g.gcd r) :
    0 < κ * (1 + 2 * κ) * base N m ∧ κ * (1 + 2 * κ) * base N m ≤ miss N (G ∪ R) := by
  exact majority hm hn hg hG hr hk hR h

end MediantHybrid
