module

public import MediantHybrid.Gap
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

@[expose] public section
namespace MediantHybrid
open MeasureTheory Set

variable {N a q b r c s d u : ℕ} {V : Finset ℕ}

lemma endpoints (h : top N V q r) :
    ∃ a b : ℕ, a < q ∧ b ≤ r ∧ b * q = a * r + 1 := by
  obtain ⟨hq, hr, _, _, _, hc, _⟩ := h
  have e := Nat.gcd_eq_gcd_ab q r
  rw [hc.gcd_eq_one, Int.natCast_one] at e
  let z := -Nat.gcdB q r
  let x := z % (q : ℤ)
  let y := Nat.gcdA q r - (r : ℤ) * (z / q)
  have hx : 0 ≤ x := Int.emod_nonneg _ (by omega)
  have hx' : x < (q : ℤ) := Int.emod_lt_of_pos _ (by omega)
  have hy : y * q = x * r + 1 := by
    unfold y x
    have hz := Int.emod_add_mul_ediv z q
    unfold z at *
    linear_combination -e - (r : ℤ) * hz
  have hy₀ : 0 ≤ y := by
    by_contra! hn
    nlinarith
  have hy' : y ≤ (r : ℤ) := by
    by_contra! hn
    nlinarith [mul_le_mul_of_nonneg_right (show x + 1 ≤ (q : ℤ) by omega)
      (show (0 : ℤ) ≤ r by omega)]
  refine ⟨x.toNat, y.toNat, by omega, by omega, ?_⟩
  apply Int.ofNat_inj.mp
  push_cast
  rwa [Int.toNat_of_nonneg hy₀, Int.toNat_of_nonneg hx]

lemma reduced_eq (hq : 0 < q) (hs : 0 < s) (h : a.Coprime q) (k : c.Coprime s)
    (e : (a : ℝ) / q = c / s) : q = s := by
  rw [div_eq_div_iff (by positivity) (by positivity)] at e
  have eq : a * s = c * q := by exact_mod_cast e
  exact Nat.dvd_antisymm (h.symm.dvd_of_dvd_mul_left (by rw [eq]; exact dvd_mul_left ..))
    (k.symm.dvd_of_dvd_mul_left (by rw [← eq]; exact dvd_mul_left ..))

lemma no_inside (h : top N V q r) (hd : b * q = a * r + 1) (hs : 0 < s) (hsn : s < N)
    (hl : (a : ℝ) / q < c / s) (hu : (c : ℝ) / s < b / r) : False := by
  obtain ⟨hq, hr, _, _, hsum, _⟩ := h
  rw [div_lt_div_iff₀ (by positivity) (by positivity)] at hl hu
  have h1 : a * s + 1 ≤ c * q := Nat.succ_le_of_lt (by exact_mod_cast hl)
  have h2 : c * r + 1 ≤ b * s := Nat.succ_le_of_lt (by exact_mod_cast hu)
  nlinarith [Nat.mul_le_mul_right r h1, Nat.mul_le_mul_right q h2,
    congrArg (· * s) hd]

lemma left_reduced (hd : b * q = a * r + 1) : a.Coprime q := by
  apply Nat.coprime_of_dvd
  intro p hp ha hq
  exact hp.not_dvd_one ((Nat.dvd_add_iff_right (dvd_mul_of_dvd_left ha r)).mpr
    (hd ▸ dvd_mul_of_dvd_right hq b : p ∣ a * r + 1))

lemma right_reduced (hd : b * q = a * r + 1) : b.Coprime r := by
  apply Nat.coprime_of_dvd
  intro p hp hb hr
  exact hp.not_dvd_one ((Nat.dvd_add_iff_right (dvd_mul_of_dvd_right hr a)).mpr
    (hd ▸ dvd_mul_of_dvd_left hb q : p ∣ a * r + 1))

lemma same_pair (h : top N V q r) (k : top N V s u)
    (hd : b * q = a * r + 1) (he : d * s = c * u + 1) {t : ℝ}
    (ht : t ∈ Ioo ((a : ℝ) / q) ((b : ℝ) / r)) (ht' : t ∈ Ioo ((c : ℝ) / s) ((d : ℝ) / u)) :
    q = s ∧ r = u := by
  constructor
  · apply reduced_eq h.1 k.1 (left_reduced hd) (left_reduced he)
    exact le_antisymm (le_of_not_gt fun e => no_inside k he h.1 h.2.2.1 e (ht.1.trans ht'.2))
      (le_of_not_gt fun e => no_inside h hd k.1 k.2.2.1 e (ht'.1.trans ht.2))
  · apply reduced_eq h.2.1 k.2.1 (right_reduced hd) (right_reduced he)
    exact le_antisymm
      (le_of_not_gt fun e => no_inside h hd k.2.1 k.2.2.2.1 (ht.1.trans ht'.2) e)
      (le_of_not_gt fun e => no_inside k he h.2.1 h.2.2.2.1 (ht'.1.trans ht.2) e)

lemma closure_sum (P : Finset (ℕ × ℕ)) (hp : ∀ i ∈ P, top N V i.1 i.2) :
    ∑ i ∈ P, cost N i.1 i.2 ≤ miss N V := by
  classical
  choose! a b hab using fun i hi => endpoints (hp i hi)
  let f (i : ℕ × ℕ) := Ioo ((a i : ℝ) / i.1) ((b i : ℝ) / i.2) ∩ free N V
  have sub (i) (hi : i ∈ P) : f i ⊆ Ioc 0 1 ∩ free N V := by
    rintro t ⟨⟨hl, hu⟩, ht⟩
    refine ⟨⟨lt_of_le_of_lt (by positivity) hl, hu.le.trans ?_⟩, ht⟩
    rw [div_le_iff₀ (by exact_mod_cast (hp i hi).2.1), one_mul]
    exact_mod_cast (hab i hi).2.1
  have hd : (P : Set (ℕ × ℕ)).PairwiseDisjoint f := by
    intro i hi j hj ne
    exact Set.disjoint_left.mpr fun _ hi' hj' => ne (Prod.ext_iff.mpr
      (same_pair (hp i hi) (hp j hj) (hab i hi).2.2 (hab j hj).2.2 hi'.1 hj'.1))
  calc
    _ ≤ ∑ i ∈ P, volume.real (f i) := Finset.sum_le_sum fun i hi =>
      (gap_result (hp i hi) (hab i hi).2.2).1
    _ = volume.real (⋃ i ∈ P, f i) := (measureReal_biUnion_finset hd
      (fun _ _ => measurableSet_Ioo.inter (measurable_free ..))
      (fun i hi => (measure_mono (sub i hi)).trans_lt (by finiteness) |>.ne)).symm
    _ ≤ miss N V := measureReal_mono (iUnion₂_subset sub) (by finiteness)

lemma force_sum (hq : 0 < q) (hr : 0 < r) (hqn : q < N) (hrn : r < N)
    (hn : N ≤ q + r) (hc : q.Coprime r) (h1 : q ∉ V) (h2 : r ∉ V)
    (hv : ∀ v ∈ V, 0 < v ∧ v < 3 * q ∧ v < 3 * r)
    (hm : miss N V < cost N q r) : q + r ∈ V := by
  by_contra he
  have ht : top N V q r := ⟨hq, hr, hqn, hrn, hn, hc, h1, h2, he, hv⟩
  have h := closure_sum (N := N) (V := V) {(q, r)} (by simpa using ht)
  exact hm.not_ge (by simpa using h)
