module

public import TwoGroups.Cubes
public import Mathlib.Data.Nat.Bitwise

/-! A verified mask implementation of the subset-sum recurrence. -/
@[expose] public section
open Finset
namespace TwoGroups.Mask

def readSet (s : ℕ) : Finset (ZMod 16) := univ.filter fun y => s.testBit y.val

theorem mem (s : ℕ) (y : ZMod 16) : y ∈ readSet s ↔ s.testBit y.val := by
  simp [readSet]

theorem above {s i : ℕ} (hs : s < 2^16) (hi : 16 ≤ i) : s.testBit i = false :=
  Nat.testBit_lt_two_pow (hs.trans_le (Nat.pow_le_pow_right (by decide) hi))

theorem inject {s t : ℕ} (hs : s < 2^16) (ht : t < 2^16) (eq : readSet s = readSet t) :
    s = t := by
  apply Nat.eq_of_testBit_eq
  intro i
  by_cases h : i < 16
  · have hi : (i : ZMod 16).val = i := by rw [ZMod.val_natCast, Nat.mod_eq_of_lt h]
    rw [← hi, Bool.eq_iff_iff, ← mem, ← mem, eq]
  · rw [above hs (by omega),above ht (by omega)]

/-- Put in the singleton and rotate by x, retaining all old sums. -/
def bump (s x : ℕ) : ℕ := s ||| ((s ||| 1) <<< x) % 65536 ||| (s >>> (16-x))

theorem bump_bound {s : ℕ} (hs : s < 2^16) (x : ℕ) : bump s x < 2^16 :=
  Nat.or_lt_two_pow (Nat.or_lt_two_pow hs (Nat.mod_lt _ (by decide)))
    ((Nat.shiftRight_le _ _).trans_lt hs)

private theorem wrap : ∀ y x : ZMod 16, y.val < x.val → (y-x).val = 16 - x.val + y.val := by
  decide

theorem bump_spec {s : ℕ} (hs : s < 2^16) {i : ℕ} (hi : i < 16) :
    readSet (bump s i) = readSet s ∪ insert (i : ZMod 16) ((readSet s).image (· + (i : ZMod 16))) := by
  ext y
  have vi : (i : ZMod 16).val = i := by rw [ZMod.val_natCast,Nat.mod_eq_of_lt hi]
  have im : y ∈ (readSet s).image (· + (i : ZMod 16)) ↔ y - i ∈ readSet s := by
    rw [mem_image]
    constructor
    · rintro ⟨x,hx,rfl⟩
      simpa using hx
    · exact fun h => ⟨_,h,sub_add_cancel _ _⟩
  have one (j : ℕ) : Nat.testBit 1 j = decide (0 = j) := Nat.testBit_two_pow (n := 0)
  have eq : y = (i : ZMod 16) ↔ y.val = i := by rw [← (ZMod.val_injective 16).eq_iff, vi]
  rw [mem_union,mem_insert,im,eq,mem,mem,mem]
  simp only [bump, Nat.testBit_or, Nat.testBit_shiftRight, show 65536 = 2^16 by decide,
    Nat.testBit_mod_two_pow, y.val_lt, decide_true, Bool.true_and, Nat.testBit_shiftLeft,
    one, Bool.or_eq_true, Bool.and_eq_true, decide_eq_true_eq]
  by_cases h : i ≤ y.val
  · rw [ZMod.val_sub (vi.trans_le h),vi,above hs (by omega : 16 ≤ 16 - i + y.val)]
    have e : 0 = y.val - i ↔ y.val = i := by omega
    simp [h,e,or_comm, or_left_comm]
  · rw [wrap y i (by omega), vi]
    have ne : y.val ≠ i := by omega
    simp [h,ne]

theorem avoids {d : ℕ} (hd : d < 2^16) (s : ℕ) :
    readSet s ⊆ (readSet d)ᶜ ↔ s &&& d = 0 := by
  constructor
  · intro sub
    apply Nat.eq_of_testBit_eq
    intro i
    rw [Nat.testBit_and,Nat.zero_testBit]
    by_cases hi : i < 16
    · have hv : (i : ZMod 16).val = i := by rw [ZMod.val_natCast, Nat.mod_eq_of_lt hi]
      have hn : s.testBit i → ¬d.testBit i := by
        rw [← hv,← mem,← mem]
        exact fun h => mem_compl.mp (sub h)
      cases hs : s.testBit i <;> cases ht : d.testBit i <;> first | rfl | exact (hn hs ht).elim
    · simp [above hd (by omega : 16 ≤ i)]
  · intro he y hy
    rw [mem_compl,mem]
    rw [mem] at hy
    intro h
    have e := congrArg (fun t : ℕ => t.testBit y.val) he
    simp [Nat.testBit_and,hy,h] at e

def step (d s : ℕ) := (List.range 16).filterMap fun x =>
  let t := bump s x
  if t &&& d == 0 then some t else none

def run (d : ℕ) : ℕ → List ℕ
  | 0 => [0]
  | k+1 => (run d k).flatMap (step d)

theorem bounded (d k s : ℕ) (h : s ∈ run d k) : s < 2^16 := by
  induction k generalizing s with
  | zero =>
    simp [run] at h
    omega
  | succ k ih =>
    obtain ⟨a,ha,h⟩ := List.mem_flatMap.mp h
    obtain ⟨x,_,hx⟩ := List.mem_filterMap.mp h
    dsimp only at hx
    split at hx
    · obtain rfl := Option.some.inj hx
      exact bump_bound (ih _ ha) x
    · contradiction

end TwoGroups.Mask
