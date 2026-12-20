module

public import Mathlib.Algebra.Order.Round
public import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
public import Mathlib.Data.Nat.Totient
public import Mathlib.Basic.Real.Sign
public import Mathlib.MeasureTheory.Integral.IntervalIntegral.Periodic
public import Mathlib.MeasureTheory.Measure.Lebesgue.Basic
public import Mathlib.Topology.MetricSpace.HausdorffDistance

@[expose] public section
namespace MediantHybrid
open MeasureTheory Set
noncomputable section

def distToInt (x : ℝ) : ℝ := |x - round x|
def free (N : ℕ) (V : Finset ℕ) : Set ℝ := {t | ∀ v ∈ V, 1 / (N : ℝ) ≤ distToInt (v * t)}
def mass (E : Set ℝ) : ℝ := volume.real (Ioc 0 1 ∩ E)
def miss (N : ℕ) (V : Finset ℕ) : ℝ := mass (free N V)

def top (N : ℕ) (V : Finset ℕ) (q r : ℕ) : Prop :=
  0 < q ∧ 0 < r ∧ q < N ∧ r < N ∧ N ≤ q + r ∧ q.Coprime r ∧
  q ∉ V ∧ r ∉ V ∧ q + r ∉ V ∧ ∀ v ∈ V, 0 < v ∧ v < 3 * q ∧ v < 3 * r
def gap (N : ℕ) (V : Finset ℕ) (a q b r : ℕ) : ℝ :=
  volume.real (Ioo ((a : ℝ) / q) ((b : ℝ) / r) ∩ free N V)
def cost (N q r : ℕ) : ℝ := (2 * (N : ℝ) - q - r) / (2 * N * q * r)

def coeff (N m : ℝ) : ℝ := Real.sin (2 * Real.pi * m / N) / (Real.pi * m)
def cubic (x : ℝ) : ℝ := x ^ 3 - 3 * x ^ 2 / 2 + x / 2
def B (x : ℝ) : ℝ := cubic (Int.fract x)
def numerator (x y z : ℝ) : ℝ := B (x + y - z) + B (x - y + z) + B (-x + y + z) - B (x + y + z)
def K₃ (N a b c : ℝ) : ℝ := numerator (a / N) (b / N) (c / N) / (3 * a * b * c)
def orientation (x : ℝ) : ℝ :=
  if Int.fract x = 0 then 0 else Real.sign (1 - 2 * Int.fract x)

def hit (N r : ℕ) (t : ℝ) : ℝ := (free N {r})ᶜ.indicator 1 t
def fibre (N g r : ℕ) (t : ℝ) : ℝ := (∑ j ∈ Finset.range g, hit N r (t + j / g)) / g
def window (N L : ℕ) (y : ℝ) : Finset ℤ :=
  Finset.Ioo ⌊y - L / (N : ℝ)⌋ ⌈y + L / (N : ℝ)⌉
def grid (g m : ℕ) : Finset ℕ := (Finset.Icc 1 m).image (fun v => g * v)
def base (N m : ℕ) : ℝ := min (((N : ℝ) - m) / (4 * N)) (((N : ℝ) - m) ^ 2 / (8 * N * m))
def eta (N m g r : ℕ) : ℝ :=
  min ((N : ℝ) * g.gcd r / (2 * g)) ((N : ℝ) * m * g.gcd r / r)

theorem distToInt_eq_infDist (x : ℝ) :
    distToInt x = Metric.infDist x (Set.range ((↑) : ℤ → ℝ)) := by
  sorry

theorem distToInt_eq_min (x : ℝ) :
    distToInt x = min (Int.fract x) (1 - Int.fract x) := by
  sorry

/- Farey gaps and sum closure. -/
theorem gap_localization {N a q b r v : ℕ} {t : ℝ} (hq : 0 < q) (hr : 0 < r)
    (hqn : q < N) (hrn : r < N) (hd : b * q = a * r + 1) (hv : 0 < v)
    (ht : t ∈ Ioo ((a : ℝ) / q) ((b : ℝ) / r)) (k : ℤ) (hk : |v * t - k| < 1 / (N : ℝ)) :
    ∃ d x y : ℕ, 0 < d ∧ x.Coprime y ∧ v = d * (x * q + y * r) ∧ k = ↑(d * (x * a + y * b)) := by
  sorry

theorem mediant_gap_formula {N a q b r : ℕ} {V : Finset ℕ}
    (h : top N V q r) (hd : b * q = a * r + 1) :
    gap N V a q b r = 1 / ((q : ℝ) * r) - (if 2 * q ∈ V then 1 / (2 * (N : ℝ) * q) else 0)
      - (if 2 * r ∈ V then 1 / (2 * (N : ℝ) * r) else 0) := by
  sorry

theorem mediant_gap_lower {N a q b r : ℕ} {V : Finset ℕ}
    (h : top N V q r) (hd : b * q = a * r + 1) :
    0 < cost N q r ∧ cost N q r ≤ gap N V a q b r := by
  sorry

theorem mediant_gap_eq_iff {N a q b r : ℕ} {V : Finset ℕ}
    (h : top N V q r) (hd : b * q = a * r + 1) :
    gap N V a q b r = cost N q r ↔ 2 * q ∈ V ∧ 2 * r ∈ V := by
  sorry

theorem sum_closure_lower {N : ℕ} {V : Finset ℕ} (P : Finset (ℕ × ℕ))
    (hp : ∀ i ∈ P, top N V i.1 i.2) : ∑ i ∈ P, cost N i.1 i.2 ≤ miss N V := by
  sorry

theorem sum_forced {N q r : ℕ} {V : Finset ℕ} (hq : 0 < q) (hr : 0 < r)
    (hqn : q < N) (hrn : r < N) (hn : N ≤ q + r) (hc : q.Coprime r) (h1 : q ∉ V) (h2 : r ∉ V)
    (hv : ∀ v ∈ V, 0 < v ∧ v < 3 * q ∧ v < 3 * r)
    (hm : miss N V < cost N q r) : q + r ∈ V := by
  sorry

theorem exact_cover_sum {N q r : ℕ} {V : Finset ℕ} (hq : 0 < q) (hr : 0 < r)
    (hqn : q < N) (hrn : r < N) (hn : N ≤ q + r) (hc : q.Coprime r) (h1 : q ∉ V) (h2 : r ∉ V)
    (hv : ∀ v ∈ V, 0 < v ∧ v < 3 * q ∧ v < 3 * r)
    (hm : miss N V = 0) : q + r ∈ V := by
  sorry

/- The Fourier kernel and its sign. -/
theorem kernel_hasSum (N a b c : ℝ) :
    HasSum (fun n : ℤ => coeff N (n * a) * coeff N (n * b) * coeff N (n * c)) (K₃ N a b c) := by
  sorry

theorem first_lobe_formula {N a b c : ℝ} (ha : 0 < a) (hab : a ≤ b) (hbc : b ≤ c)
    (hs : a + b + c ≤ N) :
    K₃ N a b c = (4 * a * b - max (a + b - c) 0 ^ 2) / (N ^ 2 * a * b * c) - 8 / N ^ 3 := by
  sorry

theorem first_lobe_bounds {N a b c : ℝ} (ha : 0 < a) (hab : a ≤ b) (hbc : b ≤ c)
    (hs : a + b + c ≤ N) :
    3 / (N ^ 2 * c) ≤ K₃ N a b c + 8 / N ^ 3 ∧ K₃ N a b c + 8 / N ^ 3 ≤ 4 / (N ^ 2 * c) ∧
    (1 - 8 * c / (3 * N)) * (K₃ N a b c + 8 / N ^ 3) ≤ K₃ N a b c := by
  sorry

theorem first_lobe_triangle {N a b c : ℝ} (ha : 0 < a) (hab : a ≤ b) (hbc : b ≤ c)
    (hs : a + b + c ≤ N) (ht : c < a + b) :
    let x := a + b - c
    0 < x * (2 * a - x) * (2 * b - x) / (N ^ 2 * a * b * c * (a + b + c)) ∧
    x * (2 * a - x) * (2 * b - x) / (N ^ 2 * a * b * c * (a + b + c)) ≤ K₃ N a b c := by
  sorry

theorem first_lobe_sign {N a b c : ℝ} (ha : 0 < a) (hab : a ≤ b) (hbc : b ≤ c)
    (hs : a + b + c ≤ N) : Real.sign (K₃ N a b c) = Real.sign (N - 2 * c) := by
  sorry

theorem folded_residue_sign {N a b c : ℝ} (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) :
    Real.sign (K₃ N a b c) = orientation (a / N) * orientation (b / N) * orientation (c / N) := by
  sorry

/- Fibre averaging and grid bounds. -/
theorem window_mem {N L : ℕ} {y : ℝ} {k : ℤ} :
    k ∈ window N L y ↔ |y - k| < L / (N : ℝ) := by
  sorry

theorem fibre_average {N g r : ℕ} (hn : 2 ≤ N) (hg : 0 < g) (hr : 0 < r) (t : ℝ) :
    let L := g / g.gcd r
    fibre N g r t = (window N L (L * (r * t))).card / (L : ℝ) ∧
    |fibre N g r t - 2 / N| ≤ (g.gcd r : ℝ) / g := by
  sorry

theorem fibre_integral (N r : ℕ) {g : ℕ} (hg : 0 < g) {f : ℝ → ℝ}
    (hf : IntervalIntegrable f volume 0 1) (hp : Function.Periodic f (1 / (g : ℝ))) :
    (∫ t in (0 : ℝ)..1, f t * hit N r t) = ∫ t in (0 : ℝ)..1, f t * fibre N g r t := by
  sorry

theorem hybrid_invariant_lower {N g : ℕ} {G R : Finset ℕ} {E : Set ℝ}
    (hn : 2 ≤ N) (hg : 0 < g) (hr : ∀ r ∈ R, 0 < r)
    (he : MeasurableSet E) (hs : E ⊆ free N G)
    (hp : Function.Periodic (fun t => t ∈ E) (1 / (g : ℝ))) :
    mass E * (1 - ∑ r ∈ R, (2 / (N : ℝ) + (g.gcd r : ℝ) / g)) ≤
      mass E - ∑ r ∈ R, ∫ t in Ioc (0 : ℝ) 1 ∩ E, fibre N g r t ∧
    mass E - ∑ r ∈ R, ∫ t in Ioc (0 : ℝ) 1 ∩ E, fibre N g r t ≤ miss N (G ∪ R) := by
  sorry

theorem hybrid_lower {N g : ℕ} {G R : Finset ℕ}
    (hn : 2 ≤ N) (hg : 0 < g) (hd : ∀ v ∈ G, g ∣ v) (hr : ∀ r ∈ R, 0 < r) :
    miss N G * (1 - ∑ r ∈ R, (2 / (N : ℝ) + (g.gcd r : ℝ) / g)) ≤ miss N (G ∪ R) := by
  sorry

theorem hybrid_arc_lower {ι : Type} {N g : ℕ} {G R W : Finset ℕ}
    {S : Finset ι} {a b : ι → ℝ} {p : ℝ}
    (hn : 2 ≤ N) (hg : 0 < g) (hG : G ⊆ W.image (fun v => g * v)) (hr : ∀ r ∈ R, 0 < r)
    (hab : ∀ i ∈ S, a i ≤ b i) (he : ∑ i ∈ S, (b i - a i) = p) (hp : 0 < p)
    (hd : (S : Set ι).PairwiseDisjoint (fun i => Ioc (a i) (b i)))
    (hs : ∀ i ∈ S, Ioc (a i) (b i) ⊆ Ioc 0 1 ∩ free N W) :
    p * (1 - (2 / (N : ℝ)) * ∑ r ∈ R,
      (1 + min ((N : ℝ) * g.gcd r / (2 * g)) ((S.card : ℝ) * g.gcd r / (p * r)))) ≤ miss N (G ∪ R) := by
  sorry

theorem totient_lower {Q : ℕ} (hq : 0 < Q) :
    ((Q : ℝ) + 1) / 2 ≤ ∑ q ∈ Finset.Icc 1 Q, (q.totient : ℝ) / q := by
  sorry

theorem grid_arc {N m q a : ℕ} (hm : 0 < m) (hq : 0 < q) (hn : q + m < N) (hc : q.Coprime a) :
    Icc ((a : ℝ) / q + 1 / ((N : ℝ) * q)) ((a : ℝ) / q + ((N : ℝ) - q) / (N * q * m)) ⊆
      free N (Finset.Icc 1 m) := by
  sorry

theorem grid_arcs_disjoint {N m q r a b : ℕ} (hm : 0 < m) (hn : 0 < N)
    (ha : a < q) (hb : b < r) (hq : q ≤ m) (hr : r ≤ m)
    (hc : q.Coprime a) (hd : r.Coprime b) (hne : (a, q) ≠ (b, r)) :
    Disjoint (Icc ((a : ℝ) / q + 1 / ((N : ℝ) * q)) ((a : ℝ) / q + ((N : ℝ) - q) / (N * q * m)))
      (Icc ((b : ℝ) / r + 1 / ((N : ℝ) * r)) ((b : ℝ) / r + ((N : ℝ) - r) / (N * r * m))) := by
  sorry

theorem hybrid_grid_lower {N m g : ℕ} {G R : Finset ℕ}
    (hm : 0 < m) (hn : m + 2 ≤ N) (hg : 0 < g) (hG : G ⊆ grid g m) (hr : ∀ r ∈ R, 0 < r) :
    base N m * (1 - 2 / (N : ℝ) * ∑ r ∈ R, (1 + eta N m g r)) ≤ miss N (G ∪ R) := by
  sorry

theorem hybrid_grid_positive {N m g : ℕ} {G R : Finset ℕ}
    (hm : 0 < m) (hn : m + 2 ≤ N) (hg : 0 < g) (hG : G ⊆ grid g m) (hr : ∀ r ∈ R, 0 < r)
    (h : ∑ r ∈ R, (1 + eta N m g r) < (N : ℝ) / 2) : 0 < miss N (G ∪ R) := by
  sorry

theorem grid_majority_lower {N m g : ℕ} {G R : Finset ℕ} {κ : ℝ}
    (hm : 0 < m) (hn : m + 2 ≤ N) (hg : 0 < g) (hG : G ⊆ grid g m) (hr : ∀ r ∈ R, 0 < r)
    (hk : 0 < κ) (hR : (R.card : ℝ) ≤ (1 / 2 - κ) * N)
    (h : ∀ r ∈ R, (N : ℝ) / (2 * κ) ≤ (g : ℝ) / g.gcd r ∨ (N : ℝ) * m / κ ≤ (r : ℝ) / g.gcd r) :
    0 < κ * (1 + 2 * κ) * base N m ∧ κ * (1 + 2 * κ) * base N m ≤ miss N (G ∪ R) := by
  sorry

end
end MediantHybrid
