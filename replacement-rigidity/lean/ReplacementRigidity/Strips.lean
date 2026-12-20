module

public import ReplacementRigidity.Equality
import Mathlib.Topology.Order.IntermediateValue

/-! One arbitrary insertion must cover a whole connected interval at every
lift. The nearest integers at successive lifts form a progression. -/

public section
open Finset
namespace ReplacementRigidity
variable {n q g w m p F : ℕ} {a b : ℝ}

/-- A connected interval inside the closed bad set stays at one integer.
Both limiting endpoints therefore satisfy the same strip inequality. -/
theorem one_strip (hn : 4 ≤ n) (hab : a < b) {f : ℝ → ℝ} (hf : Continuous f)
    (h : ∀ x ∈ Set.Ioo a b, distance (f x) ≤ 1 / (n : ℝ)) :
    ∃ z : ℤ, ∀ x ∈ Set.Icc a b, |f x - z| ≤ 1 / (n : ℝ) := by
  have hn' : (4 : ℝ) ≤ n := by exact_mod_cast hn
  have h1 : 1 / (n : ℝ) < 1 / 2 := by rw [div_lt_div_iff₀ (by linarith) (by norm_num)]; linarith
  have aux {x y : ℝ} (hx : x ∈ Set.Ioo a b) (hy : y ∈ Set.Ioo a b) :
      round (f y) ≤ round (f x) := by
    by_contra! hlt
    have he : (round (f x) : ℝ) + 1 ≤ round (f y) := by
      exact_mod_cast (show round (f x) + 1 ≤ round (f y) by omega)
    have hl := abs_le.mp (h x hx)
    have hr := abs_le.mp (h y hy)
    obtain ⟨u, hu, heq⟩ := isPreconnected_Ioo.intermediate_value hx hy hf.continuousOn
      (show (round (f x) : ℝ) + 1 / 2 ∈ Set.Icc (f x) (f y) from ⟨by linarith, by linarith⟩)
    have ht := abs_le.mp (h u hu)
    rcases le_or_gt (round (f u)) (round (f x)) with hle|hgt
    · linarith [show (round (f u) : ℝ) ≤ round (f x) by exact_mod_cast hle]
    · have : (round (f x) : ℝ) + 1 ≤ round (f u) := by
        exact_mod_cast (show round (f x) + 1 ≤ round (f u) by omega)
      linarith
  obtain ⟨c, hc⟩ := Set.nonempty_Ioo.mpr hab
  refine ⟨round (f c),?_⟩
  rw [← closure_Ioo hab.ne]
  apply closure_minimal (t := {x | |f x - round (f c)| ≤ 1 / (n : ℝ)}) _ (isClosed_le
    (hf.sub continuous_const).abs continuous_const)
  intro x hx
  change |f x - round (f c)| ≤ _
  rw [le_antisymm (aux hx hc) (aux hc hx)]
  exact h x hx

theorem lift_integer (hg : 0 < g) {y : ℝ}
    (h : ∀ j : ℕ, ∃ z : ℤ, |y + j * ((w : ℝ) / g) - z| < 1 / 4) : g ∣ w := by
  choose z hz using h
  let k := z 1 - z 0
  have hd (j : ℕ) : |(w : ℝ) / g - ((z (j + 1) - z j : ℤ) : ℝ)| < 1 / 2 := by
    have h1 := abs_lt.mp (hz (j + 1))
    have h2 := abs_lt.mp (hz j)
    push_cast at h1 ⊢
    rw [abs_lt]
    constructor <;> linarith
  have hk (j : ℕ) : z (j + 1) - z j = k := by
    have h1 := abs_lt.mp (hd j)
    have h2 : |(w : ℝ) / g - (k : ℝ)| < 1 / 2 := hd 0
    have h3 : |(((z (j + 1) - z j - k : ℤ) : ℝ))| < 1 := by
      rw [Int.cast_sub, abs_lt]
      constructor <;> linarith [abs_lt.mp h2]
    have he : |z (j + 1) - z j - k| < 1 := by exact_mod_cast h3
    rw [abs_lt] at he
    omega
  have he (j : ℕ) : z j = z 0 + j * k := by
    induction j with
    | zero => simp
    | succ j ih => push_cast; linarith [hk j]
  have h1 := abs_lt.mp (hz g)
  rw [he g, mul_div_cancel₀ _ (by positivity : (g : ℝ) ≠ 0)] at h1
  have h2 := abs_lt.mp (hz 0)
  push_cast at h1 h2
  have h3 : |(((w : ℤ) - g * k : ℤ) : ℝ)| < 1 := by
    push_cast
    rw [abs_lt]
    constructor <;> linarith
  have h4 : |(w : ℤ) - g * k| < 1 := by exact_mod_cast h3
  rw [abs_lt] at h4
  exact_mod_cast (show (g : ℤ) ∣ w from ⟨k, by omega⟩)

theorem forced (hg : 0 < g) (hq : 0 < q) (hqn : q < n) (hf : F ∈ units n q)
    (hi : p * F ≡ 1 [MOD q]) (hs : ¬ Strict n (race n g {q} {w})) (j : ℕ) :
    ∀ x ∈ Set.Ioo (cutoff n q) (top n q F),
      distance (w * (((p - x / n) / q + j) / g)) ≤ 1 / (n : ℝ) := by
  intro x hx
  by_contra! hw
  apply hs
  refine ⟨(((p - x / n) / q + j) / g),?_⟩
  intro v hv
  rcases mem_union.mp hv with hm|hm
  · obtain ⟨m, hmem, rfl⟩ := mem_image.mp hm
    rw [dist_div hg, mul_add,← Nat.cast_mul]
    have h := retained_clear hq hqn hf hi (sample_phase (by omega) hq p x) hx.1 hx.2 hmem
    simp only [distance, round_add_natCast, Int.cast_add, Int.cast_natCast, add_sub_add_right_eq_sub]
    exact h
  · rwa [mem_singleton.mp hm]

theorem forced_dvd (hn : 4 ≤ n) (hg : 0 < g) (hq : 0 < q) (hqn : q < n)
    (hw : 0 < w) (hs : ¬ Strict n (race n g {q} {w})) : g ∣ w := by
  obtain ⟨F, hf, hi⟩ := inv_unit hq hqn (Nat.coprime_one_left q)
  let a := cutoff n q
  let b := top n q F
  let f := fun x : ℝ ↦ w * (((1 - x / n) / q) / g)
  have hab : a < b := (top_bounds hqn hf).1
  have hn0 : 0 < n := by omega
  have hd : f b < f a := by
    unfold f
    gcongr
  apply lift_integer hg (y := (f a + f b) / 2)
  intro j
  have hj := forced hg hq hqn hf hi hs j
  obtain ⟨z, hz⟩ := one_strip hn hab (by fun_prop) hj
  have he (x : ℝ) (hx : x ∈ Set.Icc a b) :
      |f x + j * ((w : ℝ) / g) - z| ≤ 1 / (n : ℝ) := by
    convert hz x hx using 3
    unfold f
    push_cast
    ring
  have hl : 1 / (n : ℝ) ≤ 1 / 4 := one_div_le_one_div_of_le (by norm_num) (by exact_mod_cast hn)
  refine ⟨z, abs_lt.mpr ?_⟩
  constructor <;> linarith [abs_le.mp (he a (Set.left_mem_Icc.mpr hab.le)),
    abs_le.mp (he b (Set.right_mem_Icc.mpr hab.le))]

theorem forced_bounds (hn : 4 ≤ n) (hg : 0 < g) (hq : 0 < q) (hqn : q < n)
    (hs : ¬ Strict n (race n g {q} {g * m})) (hf : F ∈ units n q) :
    ∃ h : ℕ, m ≡ h * F [MOD q] ∧
      |m * cutoff n q - n * (h : ℝ)| ≤ q ∧ |m * top n q F - n * (h : ℝ)| ≤ q := by
  obtain ⟨p, hi⟩ := inverse_exists (mem_filter.mp hf).2
  have h := forced hg hq hqn hf hi hs 0
  simp only [Nat.cast_zero, add_zero, dist_div hg] at h
  have hab := (top_bounds hqn hf).1
  obtain ⟨z, hz⟩ := one_strip hn hab (by fun_prop) h
  let e := (m : ℤ) * p - q * z
  have he (x : ℝ) (hx : x ∈ Set.Icc (cutoff n q) (top n q F)) :
      |m * x - n * (e : ℝ)| ≤ q := by
    have hb := hz x hx
    have hn' : 0 < n := by omega
    rw [phase_dist hn' hq (sample_phase hn' hq p x), div_le_iff₀ (by positivity)] at hb
    rw [show 1 / (n : ℝ) * (n * (q : ℝ)) = q by field_simp] at hb
    exact hb
  have hl := he _ (Set.left_mem_Icc.mpr hab.le)
  have hu := he _ (Set.right_mem_Icc.mpr hab.le)
  have hp : 0 ≤ e := by
    by_contra! hneg
    have h1 : (e : ℝ) ≤ -1 := by exact_mod_cast (by omega : e ≤ -1)
    linarith [(abs_le.mp hl).2, mul_nonneg (Nat.cast_nonneg (α := ℝ) m) (cut_nonneg n q),
      mul_le_mul_of_nonneg_left h1 (Nat.cast_nonneg (α := ℝ) n),
      (show (q : ℝ) < n by exact_mod_cast hqn)]
  have hc : m * p ≡ e.natAbs [MOD q] := by
    apply Nat.modEq_iff_dvd.mpr
    refine ⟨-z,?_⟩
    rw [Int.natAbs_of_nonneg hp, Nat.cast_mul]
    unfold e
    ring
  refine ⟨e.natAbs,?_,?_⟩
  · apply Nat.ModEq.trans _ (hc.mul_right F)
    rw [mul_assoc]
    simpa using hi.symm.mul_left m
  · rw [← Int.cast_natCast e.natAbs, Int.natAbs_of_nonneg hp]
    exact ⟨hl, hu⟩
