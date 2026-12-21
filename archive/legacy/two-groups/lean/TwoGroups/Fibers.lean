module

public import TwoGroups.Counting

/-! A common comparison for splitting central bits and sorting in binary space. -/
@[expose] public section
open Finset

namespace TwoGroups

abbrev Bit := Multiplicative (ZMod 2)
def high : Bit := Multiplicative.ofAdd 1

theorem bit_cases (i : Bit) : i = 1 ∨ i = high := by
  have h : ∀ b : Bit, b = 1 ∨ b = high := by decide
  exact h i

theorem high_ne : high ≠ 1 := by decide
theorem high_sq : high * high = 1 := by decide

theorem sum_bit {M : Type*} [AddCommMonoid M] (f : Bit → M) :
    ∑ i, f i = f 1 + f high := by
  rw [show (univ : Finset Bit) = {1, high} by decide, sum_pair high_ne.symm]

def pack (f : Bit → Bool) (i : Bit) : Bool :=
  if i = 1 then f 1 || f high else f 1 && f high

def wt (p : Bool) : ℤ := if p then 1 else 0

theorem pack_total (f : Bit → Bool) : ∑ i, wt (pack f i) = ∑ i, wt (f i) := by
  rw [sum_bit, sum_bit]
  unfold pack
  cases f 1 <;> cases f high <;> decide

/-- Translate by a point of the fiber. Singleton constraints become homogeneous. -/
private theorem pack_translate {f : Bit → Bool} {i j : Bit} (hi : f i) (hj : f j) :
    pack f (i * j) := by
  rcases bit_cases i with rfl | rfl <;> rcases bit_cases j with rfl | rfl <;>
    simp [pack, hi, hj, high_sq, high_ne]

def trial (f g h : Bit → Bool) (c i j : Bit) : ℤ :=
  wt (f i) * wt (g j) * wt (h (c * (i * j)))

private theorem trial_value (f g h : Bit → Bool) (c i j : Bit) :
    trial f g h c i j = if f i ∧ g j ∧ h (c * (i * j)) then 1 else 0 := by
  unfold trial wt
  cases f i <;> cases g j <;> cases h (c * (i * j)) <;> decide

/-- If the affine system is consistent, translation by a solution injects its
solutions into the packed system. Otherwise the left sum vanishes. -/
theorem affine_bound (f g h : Bit → Bool) (c : Bit) :
    ∑ i, ∑ j, trial f g h c i j ≤ ∑ i, ∑ j, trial (pack f) (pack g) (pack h) 1 i j := by
  by_cases hex : ∃ i j, f i ∧ g j ∧ h (c * (i * j))
  · obtain ⟨a, b, fa, gb, hab⟩ := hex
    rw [← Equiv.sum_comp (Equiv.mulLeft a) (fun i => ∑ j, trial (pack f) (pack g) (pack h) 1 i j)]
    refine sum_le_sum fun i _ => ?_
    rw [← Equiv.sum_comp (Equiv.mulLeft b) (fun j =>
      trial (pack f) (pack g) (pack h) 1 ((Equiv.mulLeft a) i) j)]
    refine sum_le_sum fun j _ => ?_
    rw [trial_value, trial_value]
    split
    · rename_i ok
      have hh := pack_translate hab ok.2.2
      have cc : c * c = 1 := by rcases bit_cases c with rfl | rfl <;> simp [high_sq]
      have e : c * (a * b) * (c * (i * j)) = 1 * (a * i * (b * j)) := by
        calc
          _ = (c * c) * (a * i * (b * j)) := by ac_rfl
          _ = _ := by rw [cc]
      rw [e] at hh
      exact le_of_eq (ite_eq_left ⟨pack_translate fa ok.1, pack_translate gb ok.2.1, hh⟩).symm
    · split <;> decide
  · refine sum_le_sum fun i _ => sum_le_sum fun j _ => ?_
    rw [trial_value, trial_value, ite_eq_right (fun h => hex ⟨i,j,h⟩)]
    split <;> decide

variable {G Q H : Type*} [Group G] [Group H] [Mul Q]
  [DecidableEq G] [DecidableEq H] [Fintype G] [Fintype Q] [Fintype H]

def fiber (e : Q × Bit ≃ G) (A : Finset G) (x : Q) (i : Bit) : Bool :=
  decide (e (x,i) ∈ A)

def compress (e : Q × Bit ≃ G) (d : Q × Bit ≃ H) (A : Finset G) : Finset H :=
  univ.filter fun y => pack (fiber e A (d.symm y).1) (d.symm y).2

omit [Group G] [Group H] [Mul Q] [Fintype G] [Fintype Q] in
theorem compressed_fiber (e : Q × Bit ≃ G) (d : Q × Bit ≃ H) (A : Finset G) (x : Q) :
    fiber d (compress e d A) x = pack (fiber e A x) := by
  funext i
  simp [fiber, compress]

omit [Group G] [Mul Q] [Fintype G] [Fintype Q] in
theorem flag_fiber (e : Q × Bit ≃ G) (A : Finset G) (x : Q) (i : Bit) :
    flag A (e (x,i)) = wt (fiber e A x i) := by
  simp [flag, wt, fiber]

omit [Group G] [Group H] [Mul Q] in
theorem compress_card (e : Q × Bit ≃ G) (d : Q × Bit ≃ H) (A : Finset G) :
    (compress e d A).card = A.card := by
  apply Int.ofNat_inj.mp
  rw [← sum_flag, ← sum_flag, ← Equiv.sum_comp d, ← Equiv.sum_comp e (flag A),
    Fintype.sum_prod_type, Fintype.sum_prod_type]
  simp_rw [flag_fiber, compressed_fiber, pack_total]

omit [Mul Q] in
theorem schur_pairs (e : Q × Bit ≃ G) (A : Finset G) :
    schur A = ∑ x, ∑ y, ∑ i, ∑ j,
      wt (fiber e A x i) * wt (fiber e A y j) * flag A (e (x,i) * e (y,j)) := by
  rw [schur_flag, ← Equiv.sum_comp e, Fintype.sum_prod_type]
  refine sum_congr rfl fun x _ => ?_
  rw [sum_comm (f := fun y i => ∑ j,
      wt (fiber e A x i) * wt (fiber e A y j) * flag A (e (x,i) * e (y,j)))]
  refine sum_congr rfl fun i _ => ?_
  rw [← Equiv.sum_comp e, Fintype.sum_prod_type]
  simp_rw [flag_fiber]

theorem compress_le (e : Q × Bit ≃ G) (d : Q × Bit ≃ H) (A : Finset G)
    (twist : ∀ x y, ∃ c, ∀ i j, e (x,i) * e (y,j) = e (x*y, c * (i*j)))
    (linear : ∀ x y i j, d (x,i) * d (y,j) = d (x*y, i*j)) :
    schur A ≤ schur (compress e d A) := by
  rw [schur_pairs e, schur_pairs d]
  refine sum_le_sum fun x _ => sum_le_sum fun y _ => ?_
  obtain ⟨c,hc⟩ := twist x y
  simp_rw [hc, linear, flag_fiber, compressed_fiber]
  simpa only [trial, one_mul] using affine_bound (fiber e A x) (fiber e A y) (fiber e A (x*y)) c

end TwoGroups
