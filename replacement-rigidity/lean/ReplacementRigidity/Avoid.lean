module

public import ReplacementRigidity.Base
public import Mathlib.Data.Nat.GCD.BigOperators
public import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
public import Mathlib.Analysis.SpecialFunctions.Exp

/-! Divisor avoidance by counting preimages modulo g, followed by transport
to the inverse class modulo q. The divisors may repeat. -/

@[expose] public section
open Finset
namespace ReplacementRigidity
noncomputable section

def avoid (g : ℕ) (s : Finset ℕ) (b : ℕ → ℕ) :=
  (range g).filter fun j ↦ ∀ i ∈ s, ¬ b i ∣ j

/-- Each surviving multiple of a divisor d of g has d surviving preimages
under multiplication by d modulo g. No independence is needed. -/
theorem avoid_multiples {g d : ℕ} (hg : 0 < g) (hd : d ∣ g)
    (s : Finset ℕ) (b : ℕ → ℕ) (hb : ∀ i ∈ s, b i ∣ g) :
    ((avoid g s b).filter fun j ↦ d ∣ j).card * d ≤ (avoid g s b).card := by
  let S := (avoid g s b).filter fun j ↦ d ∣ j
  let f := fun p : ℕ × ℕ ↦ p.1 / d + g / d * p.2
  have hp := Nat.pos_of_dvd_of_pos hd hg
  have spec : ∀ p ∈ S ×ˢ range d, f p ∈ avoid g s b ∧
      d * f p = p.1 + g * p.2 ∧ p.1 < g := by
    rintro ⟨j, k⟩ h
    obtain ⟨hj, hk⟩ := mem_product.mp h
    obtain ⟨h0, h1⟩ := mem_filter.mp hj
    obtain ⟨h2, h3⟩ := mem_filter.mp h0
    have hjg := mem_range.mp h2
    have he : d * f (j, k) = j + g * k := by
      simp only [f, mul_add,← mul_assoc, Nat.mul_div_cancel' h1, Nat.mul_div_cancel' hd]
    refine ⟨mem_filter.mpr ⟨mem_range.mpr ?_,?_⟩, he, hjg⟩
    · apply (Nat.mul_lt_mul_left hp).mp
      rw [he, mul_comm d]
      exact lt_of_lt_of_le (Nat.add_lt_add_right hjg _) (by
        rw [add_comm,← Nat.mul_succ]
        exact Nat.mul_le_mul_left _ (mem_range.mp hk))
    · intro i hi hji
      apply h3 i hi
      have ht := dvd_mul_of_dvd_right hji d
      rw [he] at ht
      exact (Nat.dvd_add_iff_left (dvd_mul_of_dvd_left (hb i hi) k)).mpr ht
  rw [← card_range d, ← card_product, card_range]
  apply card_le_card_of_injOn f (fun p h ↦ (spec p h).1)
  intro p h t ht he
  obtain ⟨_, hp',hpg⟩ := spec p h
  obtain ⟨_, ht',htg⟩ := spec t ht
  rw [he, ht'] at hp'
  have heq := (Nat.div_mod_unique hg).mpr ⟨hp'.symm, hpg⟩
  have htq := (Nat.div_mod_unique hg).mpr
    (show t.1 + g * t.2 = t.1 + g * t.2 ∧ t.1 < g from ⟨rfl, htg⟩)
  exact Prod.ext (heq.2.symm.trans htq.2) (heq.1.symm.trans htq.1)

def factor (d : ℕ) : ℝ := 1 - 1 / (d : ℝ)

theorem factor_nonneg {d : ℕ} (hd : 1 ≤ d) : 0 ≤ factor d := by
  have h : (1 : ℝ) ≤ d := by exact_mod_cast hd
  exact sub_nonneg.mpr (one_div_le_one_div_of_le (by norm_num) h |>.trans (by norm_num))

theorem avoid_bound {g : ℕ} (hg : 0 < g) (s : Finset ℕ) (b : ℕ → ℕ)
    (hb : ∀ i ∈ s, b i ∣ g) :
    g * (∏ i ∈ s, factor (b i)) ≤ ((avoid g s b).card : ℝ) := by
  induction s using Finset.induction_on with
  | empty => simp [avoid]
  | @insert i s hi ih =>
    have hd := hb i (mem_insert_self _ _)
    have hs : ∀ j ∈ s, b j ∣ g := fun _ h ↦ hb _ (mem_insert_of_mem h)
    have hp := Nat.pos_of_dvd_of_pos hd hg
    have h := avoid_multiples hg hd s b hs
    let S := avoid g s b
    let T := S.filter fun j ↦ b i ∣ j
    have he : avoid g (insert i s) b = S \ T := by
      ext j
      simp [S, T, avoid]
      tauto
    have hc : (S \ T).card + T.card = S.card := by
      rw [card_sdiff_of_subset (filter_subset _ _), Nat.sub_add_cancel (card_le_card (filter_subset _ _))]
    have hf : (T.card : ℝ) * b i ≤ S.card := by exact_mod_cast h
    have he' : ((S \ T).card : ℝ) + T.card = S.card := by exact_mod_cast hc
    rw [he, prod_insert hi, mul_left_comm]
    refine le_trans (mul_le_mul_of_nonneg_left (ih hs) (factor_nonneg hp)) ?_
    unfold factor
    have hr : (0 : ℝ) < b i := by exact_mod_cast hp
    rw [← he'] at hf ⊢
    field_simp
    linarith

theorem factor_exp {d : ℕ} (hd : 2 ≤ d) : Real.exp (-2 * (1 / (d : ℝ))) ≤ factor d := by
  have h : (2 : ℝ) ≤ d := by exact_mod_cast hd
  have hp : (0 : ℝ) < d := by linarith
  have ha : 1 / (d : ℝ) ≤ 1 / 2 := one_div_le_one_div_of_le (by norm_num) h
  rw [neg_mul, Real.exp_neg, inv_eq_one_div, div_le_iff₀ (Real.exp_pos _)]
  unfold factor
  apply le_trans _ (mul_le_mul_of_nonneg_left (Real.add_one_le_exp _) (by linarith))
  nlinarith [one_div_pos.mpr hp]

theorem inverse_exists {q F : ℕ} (h : F.Coprime q) : ∃ p : ℕ, p * F ≡ 1 [MOD q] := by
  by_cases hq : 1 < q
  · obtain ⟨p, _, he⟩ := Nat.exists_mul_mod_eq_one_of_coprime h hq
    exact ⟨p, by rw [mul_comm]; exact he.trans (Nat.mod_eq_of_lt hq).symm⟩
  rcases (show q = 0 ∨ q = 1 by omega) with rfl | rfl
  · simp at h
    exact ⟨1, by simp [h]⟩
  exact ⟨0, by simp [Nat.ModEq]⟩

def lifts (g q F : ℕ) (s : Finset ℕ) (b : ℕ → ℕ) :=
  (range (g * q)).filter fun U ↦ U * F ≡ 1 [MOD q] ∧ ∀ i ∈ s, ¬ b i ∣ U

/-- Translate the surviving j by a fixed inverse residue and multiply j by q.
The translation is divisible by all the relevant divisors coprime to q.
Any remaining divisor is already excluded by UF ≡ 1. -/
theorem lift_bound {g q F : ℕ} (hg : 0 < g) (hq : 0 < q) (hf : F.Coprime q)
    (s : Finset ℕ) (b : ℕ → ℕ) (hb : ∀ i ∈ s, b i ∣ g) :
    g * (∏ i ∈ s, factor (b i)) ≤ ((lifts g q F s b).card : ℝ) := by
  let S := s.filter fun i ↦ (b i).Coprime q
  let D := ∏ i ∈ S, b i
  have hd : D.Coprime q := Nat.Coprime.prod_left fun _ h ↦ (mem_filter.mp h).2
  obtain ⟨p, hp⟩ := inverse_exists (hd.mul_left hf)
  let f := fun j ↦ (p * D + j * q) % (g * q)
  have he (j : ℕ) : f j ≡ p * D + j * q [MOD g * q] := Nat.mod_modEq _ _
  apply (avoid_bound hg s b hb).trans
  apply Nat.cast_le.mpr
  apply card_le_card_of_injOn f
  · intro j hj
    have hu : f j * F ≡ 1 [MOD q] := by
      have ha : p * D + j * q ≡ p * D [MOD q] := Nat.add_mul_mod_self_right _ _ _
      apply ((((he j).of_mul_left g).trans ha).mul_right F).trans
      rwa [mul_assoc]
    refine mem_filter.mpr ⟨mem_range.mpr (Nat.mod_lt _ (Nat.mul_pos hg hq)), hu,?_⟩
    intro i hi hdiv
    have hc := (Nat.coprime_of_mul_modEq_one F hu).of_dvd_left hdiv
    have hd' : b i ∣ D := dvd_prod_of_mem b (mem_filter.mpr ⟨hi, hc⟩ : i ∈ S)
    have h1 := ((he j).dvd_iff (dvd_mul_of_dvd_left (hb i hi) q)).mp hdiv
    have h2 := (Nat.dvd_add_iff_right (dvd_mul_of_dvd_right hd' p)).mpr h1
    exact (mem_filter.mp hj).2 i hi (hc.dvd_of_dvd_mul_right h2)
  · intro j hj k hk heq
    have hc : p * D + j * q ≡ p * D + k * q [MOD g * q] := heq
    exact ((hc.add_left_cancel' _).mul_right_cancel' hq.ne').eq_of_lt_of_lt
      (mem_range.mp (mem_filter.mp hj).1) (mem_range.mp (mem_filter.mp hk).1)
