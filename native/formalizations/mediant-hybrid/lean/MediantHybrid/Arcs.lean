module

public import MediantHybrid.Totient
public import MediantHybrid.Farey
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

@[expose] public section
namespace MediantHybrid
open MeasureTheory Set
noncomputable section

abbrev Center := Σ _ : ℕ, ℕ
def left (N : ℕ) (i : Center) : ℝ := (i.2 : ℝ) / i.1 + 1 / ((N : ℝ) * i.1)
def right (N m : ℕ) (i : Center) : ℝ := (i.2 : ℝ) / i.1 + ((N : ℝ) - i.1) / (N * i.1 * m)
def arc (N m : ℕ) (i : Center) := Ioc (left N i) (right N m i)

variable {N m q a j Q : ℕ} {i : Center} {t : ℝ}

lemma arc_clear (hm : 0 < m) (hq : 0 < q) (hn : q + m < N) (hc : q.Coprime a)
    (ht : t ∈ Icc (left N ⟨q, a⟩) (right N m ⟨q, a⟩)) :
    t ∈ free N (Finset.Icc 1 m) := by
  have hN : 0 < N := by omega
  have hq' : (0 : ℝ) < q := by positivity
  have hn' : (q : ℝ) ≤ N := by exact_mod_cast (show q ≤ N by omega)
  let s := t - (a : ℝ) / q
  obtain ⟨hl, hu⟩ := ht
  simp only [left, right] at hl hu
  have hs : 1 / (N : ℝ) ≤ q * s := by unfold s; field_simp at hl ⊢; linarith
  have hs' : (m : ℝ) * (q * s) ≤ 1 - q / (N : ℝ) := by unfold s; field_simp at hu ⊢; linarith
  have hs₀ : 0 ≤ q * s := le_trans (by positivity) hs
  rw [clear_iff]
  intro j hj k
  obtain ⟨hj, hjm⟩ := Finset.mem_Icc.mp hj
  have hjs := (mul_le_mul_of_nonneg_right (show (j : ℝ) ≤ m by exact_mod_cast hjm) hs₀).trans hs'
  have h0 : q / (N : ℝ) ≤ 1 := (div_le_one (by positivity)).mpr hn'
  have hj₀ : 0 ≤ j * (q * s) := by positivity
  have e : (q : ℝ) * (j * t - k) = j * (q * s) + (j * a : ℕ) - (k : ℝ) * q := by
    unfold s
    push_cast
    field_simp
    ring
  rw [← mul_le_mul_iff_right₀ hq', show (q : ℝ)*|j * t - k| = |(q : ℝ) * (j * t - k)| by rw [abs_mul, abs_of_pos hq'], mul_one_div]
  rcases lt_trichotomy ((j : ℤ) * a) (k * q) with h|h|h
  · have hv : ((j * a : ℕ) : ℝ) + 1 ≤ (k : ℝ) * q := by exact_mod_cast (show (j : ℤ) * a + 1 ≤ k * q by omega)
    rw [e]
    exact le_trans (by linarith) (neg_le_abs _)
  · have hd : q ∣ j := hc.dvd_of_dvd_mul_right (by
      have : (q : ℤ) ∣ (j : ℤ) * a := by rw [h]; exact dvd_mul_left ..
      exact_mod_cast this)
    have hqj : (q : ℝ) ≤ j := by exact_mod_cast Nat.le_of_dvd hj hd
    have hv : ((j * a : ℕ) : ℝ) = (k : ℝ) * q := by exact_mod_cast h
    have hx := (mul_le_mul_of_nonneg_left hs hq'.le).trans
      (mul_le_mul_of_nonneg_right hqj hs₀)
    rw [mul_one_div] at hx
    rw [e]
    exact le_trans (by linarith) (le_abs_self _)
  · have hv : (k : ℝ) * q + 1 ≤ ((j * a : ℕ) : ℝ) := by exact_mod_cast (show k * q + 1 ≤ (j : ℤ) * a by omega)
    rw [e]
    exact le_trans (by linarith) (le_abs_self _)

lemma arc_window (hm : 0 < m) (hq : 0 < i.1) (hN : 0 < N) (ht : t ∈ Icc (left N i) (right N m i)) :
    (i.2 : ℝ) / i.1 < t ∧ t < (i.2 : ℝ) / i.1 + 1 / ((i.1 : ℝ) * m) := by
  obtain ⟨hl, hu⟩ := ht
  exact ⟨lt_of_lt_of_le (lt_add_of_pos_right _ (by positivity)) hl,
    lt_of_le_of_lt hu (add_lt_add_right (by field_simp; linarith [show (0 : ℝ) < i.1 by positivity]) _)⟩

lemma separation {b r : ℕ} (hq : 0 < q) (hr : 0 < r) (hm : 0 < m) (hrm : r ≤ m)
    (h : (a : ℝ) / q < b / r) : (a : ℝ) / q + 1 / ((q : ℝ) * m) ≤ b / r := by
  rw [div_lt_div_iff₀ (by positivity) (by positivity)] at h
  have e : (a : ℝ) * r + 1 ≤ b * q := by
    exact_mod_cast Nat.succ_le_of_lt (show a * r < b * q by exact_mod_cast h)
  field_simp
  nlinarith [mul_le_mul_of_nonneg_right e (show (0 : ℝ) ≤ m by positivity),
    show (r : ℝ) ≤ m by exact_mod_cast hrm]

lemma closed_disjoint (hm : 0 < m) (hn : 0 < N) (hQ : Q ≤ m) :
    (centers Q : Set Center).PairwiseDisjoint (fun i => Icc (left N i) (right N m i)) := by
  intro i hi l hl ne
  obtain ⟨hq, hqm, _, hc⟩ := center_mem hi
  obtain ⟨hr, hrm, _, hd⟩ := center_mem hl
  apply Set.disjoint_left.mpr
  intro x hx hy
  obtain ⟨h1, h2⟩ := arc_window hm hq hn hx
  obtain ⟨h3, h4⟩ := arc_window hm hr hn hy
  rcases lt_trichotomy ((i.2 : ℝ) / i.1) ((l.2 : ℝ) / l.1) with h|h|h
  · exact (not_lt.mpr (separation hq hr hm (hrm.trans hQ) h)) (h3.trans h2)
  · have e := reduced_eq hq hr hc.symm hd.symm h
    rw [e, div_left_inj₀ (by positivity)] at h
    exact ne (Sigma.ext e (heq_of_eq (by exact_mod_cast h)))
  · exact (not_lt.mpr (separation hr hq hm (hqm.trans hQ) h)) (h1.trans h4)

lemma arcs_disjoint (hm : 0 < m) (hn : 0 < N) (hQ : Q ≤ m) :
    (centers Q : Set Center).PairwiseDisjoint (arc N m) :=
  fun _ hi _ hj ne => (closed_disjoint hm hn hQ hi hj ne).mono
    Ioc_subset_Icc_self Ioc_subset_Icc_self

lemma arc_subset (hm : 0 < m) (hn : 0 < N) (hi : i ∈ centers Q) :
    arc N m i ⊆ Ioc 0 1 := by
  obtain ⟨hq, _, ha, _⟩ := center_mem hi
  intro x hx
  obtain ⟨hl, hu⟩ := arc_window (i := i) hm hq hn (Ioc_subset_Icc_self hx)
  refine ⟨lt_of_le_of_lt (by positivity) hl, hu.le.trans ?_⟩
  field_simp
  exact_mod_cast (show i.2 * m + 1 ≤ i.1 * m by nlinarith)
