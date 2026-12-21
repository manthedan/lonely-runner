module

public import ReplacementRigidity.Definitions
public import Mathlib.Tactic.FieldSimp
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.GCongr
public import Mathlib.Tactic.Positivity
public import Mathlib.Tactic.Ring
public import Mathlib.Tactic.NormNum
public import Mathlib.Tactic.Push
public import Mathlib.Algebra.BigOperators.Group.Finset.Basic
public import Mathlib.Algebra.Order.BigOperators.Group.Finset
public import Mathlib.Data.Nat.ModEq
public import Mathlib.Data.Nat.Factors

/-! The hole and insertion counts agree. For a blocked race the least
qualifying multiplier determines the height of each inverse test. -/

@[expose] public section

open Finset
namespace ReplacementRigidity
noncomputable section

def holes (n g : ℕ) (V : Finset ℕ) := (Ico 1 n).filter fun q ↦ g * q ∉ V

theorem mem_holes {n g q : ℕ} {V : Finset ℕ} :
    q ∈ holes n g V ↔ 1 ≤ q ∧ q < n ∧ g * q ∉ V := by
  simp [holes, and_assoc]

theorem holes_card {n g : ℕ} {V : Finset ℕ} (hg : 0 < g) (hc : V.card = n - 1) :
    (holes n g V).card = (V \ template n g).card := by
  have hi : Function.Injective (fun x : ℕ ↦ g * x) := fun _ _ ↦ Nat.mul_left_cancel hg
  have ht : (template n g).card = V.card := by
    rw [template, card_image_of_injective _ hi, Nat.card_Ico, hc]
  rw [← card_sdiff_comm ht, ← card_image_of_injective (holes n g V) hi]
  congr 1
  ext v
  simp only [mem_image, mem_holes, mem_sdiff, template, mem_Ico]
  constructor
  · rintro ⟨q, ⟨hq, hqn, hm⟩, rfl⟩
    exact ⟨⟨q, ⟨hq, hqn⟩, rfl⟩, hm⟩
  · rintro ⟨⟨q, ⟨hq, hqn⟩, rfl⟩, hm⟩
    exact ⟨q, ⟨hq, hqn, hm⟩, rfl⟩

/-- The insertion divided by g lies in (kn − n / 2, kn). Equal insertions force equal k. -/
theorem pair_order {n q k q' k' : ℕ} (hq : q < n) (hq' : q' < n)
    (hd : 2 * k * (n - q) < n) (he : k * q = k' * q') : k ≤ k' := by
  by_contra! h
  have h₁ := Nat.mul_le_mul_right n h
  have h₂ := Nat.mul_le_mul_left k' hq'.le
  rw [Nat.mul_sub] at hd
  nlinarith [Nat.sub_le_iff_le_add.mp hd.le]

theorem pair_injective {n g : ℕ} {S : Finset ℕ} {k : ℕ → ℕ}
    (hg : 0 < g) (h : ∀ q ∈ S, q < n ∧ 2 ≤ k q ∧ 2 * k q * (n - q) < n) :
    Set.InjOn (fun q ↦ g * (k q * q)) (S : Set ℕ) := by
  intro q hq t ht he
  obtain ⟨hq', hk, hd⟩ := h q hq
  obtain ⟨ht', _, hd'⟩ := h t ht
  have e := Nat.mul_left_cancel hg he
  have eq := le_antisymm (pair_order hq' ht' hd e) (pair_order ht' hq' hd' e.symm)
  rw [← eq] at e
  exact Nat.mul_left_cancel (by omega : 0 < k q) e

/-- The counting argument is only needed for races with no strict time. -/
structure Race where
  n : ℕ
  g : ℕ
  V : Finset ℕ
  hn : 2 ≤ n
  hg : 0 < g
  size : V.card = n - 1
  pos : ∀ v ∈ V, 0 < v
  blocked : ¬ Strict n V

namespace Race
variable (R : Race)

abbrev H := holes R.n R.g R.V
abbrev I := R.V \ template R.n R.g
abbrev r := R.I.card

theorem hcard : R.H.card = R.r := holes_card R.hg R.size
theorem npos : 0 < R.n := lt_of_lt_of_le (by decide : 0 < 2) R.hn

/-- A candidate must be a genuine insertion. The multiplier bound is strict. -/
def Pair (q k : ℕ) := 2 ≤ k ∧ 2 * k * (R.n - q) < R.n ∧ R.g * (k * q) ∈ R.I

def Paired (q : ℕ) := ∃ k, R.Pair q k

open Classical in
/-- Use the least qualifying multiplier. The value zero is only a default for unpaired holes. -/
def mult (q : ℕ) := if h : R.Paired q then Nat.find (show ∃ k, R.Pair q k from h) else 0

theorem mult_spec {q : ℕ} (h : R.Paired q) : R.Pair q (R.mult q) := by
  classical
  rw [mult, dite_eq_left h]
  exact Nat.find_spec h

theorem mult_le {q k : ℕ} (h : R.Pair q k) : R.mult q ≤ k := by
  classical
  rw [mult, dite_eq_left (show R.Paired q from ⟨k, h⟩)]
  exact Nat.find_min' _ h

def gap (q : ℕ) : ℝ := R.n - (q : ℝ)

open Classical in
/-- The parameter Y determines the test interval and the zero - residue cutoff. -/
def height (q : ℕ) : ℝ :=
  if R.Paired q then R.mult q * R.gap q else max (R.n / 2 : ℝ) (2 * R.gap q)

variable {R} {q : ℕ}
theorem gap_pos (hq : q ∈ R.H) : 0 < R.gap q :=
  sub_pos.mpr (by exact_mod_cast (mem_holes.mp hq).2.1)

theorem gap_cast (hq : q ∈ R.H) : ((R.n - q : ℕ) : ℝ) = R.gap q :=
  Nat.cast_sub (mem_holes.mp hq).2.1.le

theorem height_paired (hp : R.Paired q) : R.height q = R.mult q * R.gap q := by
  classical
  exact ite_eq_left hp

theorem height_unpaired (hp : ¬ R.Paired q) :
    R.height q = max (R.n / 2 : ℝ) (2 * R.gap q) := by
  classical
  exact ite_eq_right hp

theorem pair_small {k : ℕ} (hq : q ∈ R.H) (hp : R.Pair q k) :
    2 * (k : ℝ) * R.gap q < R.n := by
  rw [← gap_cast hq]
  exact_mod_cast hp.2.1

theorem height_bounds (hq : q ∈ R.H) :
    2 * R.gap q ≤ R.height q ∧ R.height q ≤ 2 * R.n := by
  by_cases hp : R.Paired q
  · rw [height_paired hp]
    have hm := R.mult_spec hp
    exact ⟨mul_le_mul_of_nonneg_right (by exact_mod_cast hm.1) (gap_pos hq).le,
      by linarith [pair_small hq hm, Nat.cast_nonneg (α := ℝ) R.n]⟩
  · rw [height_unpaired hp]
    exact ⟨le_max_right _ _, max_le (by linarith [Nat.cast_nonneg (α := ℝ) R.n])
      (by unfold gap; linarith [Nat.cast_nonneg (α := ℝ) q])⟩

theorem height_pos (hq : q ∈ R.H) : 0 < R.height q :=
  lt_of_lt_of_le (mul_pos (by norm_num) (gap_pos hq)) (height_bounds hq).1
