module
public import BandLaws.Transfer

@[expose] public section
noncomputable section
open Finset MeasureTheory
open scoped Classical
namespace BandLaws
variable {N H D M b s v x y z u d : ℕ} {V : Finset ℕ}

variable {a q r : ℕ} {t : ℝ}

def Cell (D : ℕ) (t : ℝ) (a q b r : ℕ) :=
  0 < q ∧ 0 < r ∧ q ≤ D ∧ r ≤ D ∧ D < q + r ∧ a < q ∧ b ≤ r ∧
  b * q = a * r + 1 ∧ a / (q : ℝ) ≤ t ∧ t ≤ b / (r : ℝ)

lemma refine_cell {a q b r : ℕ} (l : a / (q : ℝ) ≤ t) (u : t ≤ b / (r : ℝ))
    (hq : 0 < q) (hr : 0 < r) (dq : q ≤ D) (dr : r ≤ D)
    (aq : a < q) (br : b ≤ r) (e : b * q = a * r + 1) :
    ∃ i j k m, Cell D t i j k m := by
  by_cases h : D < q + r
  · exact ⟨a, q, b, r, hq, hr, dq, dr, h, aq, br, e, l, u⟩
  rcases le_total t ((a + b : ℕ) / ((q + r : ℕ) : ℝ)) with h'|h'
  · exact refine_cell l h' hq (by omega) dq (by omega) aq (by omega) (by nlinarith)
  · exact refine_cell h' u (by omega) hr (by omega) dr (by omega) br (by nlinarith)
termination_by D + 1 - (q + r)
decreasing_by all_goals omega

lemma cell_exists (hd : 0 < D) (ht : t ∈ Set.Ioo 0 1) : ∃ a q b r, Cell D t a q b r :=
  refine_cell (a := 0) (q := 1) (b := 1) (r := 1) (by simpa using ht.1.le)
    (by simpa using ht.2.le) (by decide) (by decide) hd hd (by decide) le_rfl rfl

lemma no_inner (hq : 0 < q) (hr : 0 < r) (e : b * q = a * r + 1)
    {k : ℤ} {w : ℕ} (hw : w < q + r)
    (l : w * (a / (q : ℝ)) < k) (u : (k : ℝ) < w * (b / (r : ℝ))) : False := by
  rw [← mul_div_assoc, div_lt_iff₀ (by positivity)] at l
  rw [← mul_div_assoc, lt_div_iff₀ (by positivity)] at u
  have l' : (w : ℤ) * a + 1 ≤ k * q := by
    have : (w : ℤ) * a < k * q := by exact_mod_cast l
    omega
  have u' : k * r + 1 ≤ (w : ℤ) * b := by
    have : k * r < (w : ℤ) * b := by exact_mod_cast u
    omega
  have e' : (b : ℤ) * q = a * (r : ℤ) + 1 := by exact_mod_cast e
  have g : (w : ℤ) < q + (r : ℤ) := by exact_mod_cast hw
  linarith only [g, mul_le_mul_of_nonneg_right l' (Int.natCast_nonneg r),
    mul_le_mul_of_nonneg_right u' (Int.natCast_nonneg q), congrArg (fun z => (w : ℤ) * z) e']

lemma ends (hV : Bounded V H) (hc : Clear N V t) (c : Cell (2 * H) t a q b r) :
    Clear N V (a / (q : ℝ)) ∨ Clear N V (b / (r : ℝ)) := by
  obtain ⟨hq, hr, _, _, d, _, _, e, l, u⟩ := c
  by_contra! h
  unfold Clear at h
  push Not at h
  obtain ⟨⟨v, hv, k, hk⟩, w, hw, j, hj⟩ := h
  have vl := mul_le_mul_of_nonneg_left l (Nat.cast_nonneg v)
  have wu := mul_le_mul_of_nonneg_left u (Nat.cast_nonneg w)
  have h1 := abs_le.mp hk
  have h2 := abs_le.mp hj
  have vt : 1 / (N : ℝ) < v * t - k := by
    rcases lt_abs.mp (hc v hv k) with a|a <;> linarith
  have wt : w * t - j < -(1 / (N : ℝ)) := by
    rcases lt_abs.mp (hc w hw j) with a|a <;> linarith
  apply no_inner (k := k + j) (w := v + w) hq hr e (by linarith [(hV v hv).2, (hV w hw).2])
  · push_cast
    linarith [mul_le_mul_of_nonneg_left l (Nat.cast_nonneg w)]
  · push_cast
    linarith [mul_le_mul_of_nonneg_left u (Nat.cast_nonneg v)]

lemma witnessed_end (hv : V.Nonempty) (hV : Bounded V H) (hc : Clear N V t)
    (c : Cell (2 * H) t a q b r) :
    (⟨q, a⟩ : Point) ∈ points N V (2 * H) ∨ (⟨r, b⟩ : Point) ∈ points N V (2 * H) := by
  have h := ends hV hc c
  obtain ⟨hq, hr, dq, dr, _, aq, br, e, _⟩ := c
  rcases h with h|h
  · left
    refine point_mem.mpr ⟨⟨hq, dq⟩, ⟨aq, ?_⟩, h⟩
    apply Nat.coprime_of_dvd
    intro p hp ha hq
    exact hp.not_dvd_one ((Nat.dvd_add_iff_right (dvd_mul_of_dvd_left ha r)).mpr
      (e ▸ dvd_mul_of_dvd_right hq b : p ∣ a * r + 1))
  · right
    have lt : b < r := by
      by_contra! he
      obtain rfl := br.antisymm he
      obtain ⟨v, hv⟩ := hv
      have h' := h v hv v
      rw [div_self (by positivity), mul_one, Int.cast_natCast, sub_self, abs_zero] at h'
      exact h'.not_ge (by positivity)
    refine point_mem.mpr ⟨⟨hr, dr⟩, ⟨lt, ?_⟩, h⟩
    apply Nat.coprime_of_dvd
    intro p hp hb hr
    exact hp.not_dvd_one ((Nat.dvd_add_iff_right (dvd_mul_of_dvd_right hr a)).mpr
      (e ▸ dvd_mul_of_dvd_left hb q : p ∣ a * r + 1))
