module

public import TwoGroups.Binary

/-! Packing along the direction of an inversion makes strict progress. -/
@[expose] public section
open Finset
namespace TwoGroups

variable {E : Type*} [CommGroup E] [DecidableEq E] [Fintype E]

def weight (r : E → ℕ) (A : Finset E) : ℤ := ∑ x ∈ A, (r x : ℤ)

variable {Q : Type*} [Fintype Q]

omit [CommGroup E] in
theorem weight_pairs (r : E → ℕ) (e : Q × Bit ≃ E) (A : Finset E) :
    weight r A = ∑ x, (wt (fiber e A x 1) * r (e (x,1)) +
      wt (fiber e A x high) * r (e (x,high))) := by
  unfold weight
  rw [← sum_flag_mul, ← Equiv.sum_comp e, Fintype.sum_prod_type]
  simp_rw [sum_bit, flag_fiber]

omit [CommGroup E] in
theorem weight_drop (r : E → ℕ) (e : Q × Bit ≃ E) (A : Finset E)
    (smaller : ∀ x, r (e (x,1)) < r (e (x,high)))
    (miss : ∃ x, e (x,1) ∉ A ∧ e (x,high) ∈ A) :
    weight r (compress e e A) < weight r A := by
  rw [weight_pairs r e, weight_pairs r e]
  simp_rw [compressed_fiber]
  apply sum_lt_sum
  · intro x _
    have lt := smaller x
    simp only [pack, high_ne, ↓reduceIte]
    cases fiber e A x 1 <;> cases fiber e A x high <;> simp [wt]
    omega
  · obtain ⟨x,h1,h2⟩ := miss
    exact ⟨x,mem_univ _,by simp [pack, fiber, h1, h2, wt, high_ne, smaller x]⟩

namespace Binary

variable (v : Binary E)

/-- Two endpoints in each direction, parametrized by the smaller one. -/
def Bottom (z : E) := {x : E // v.rank x < v.rank (x*z)}

noncomputable def endpoints (z : E) (ne : z ≠ 1) : v.Bottom z × Bit ≃ E :=
  Equiv.ofBijective (fun p => p.1.val * liftBit z p.2) (by
    have undo (x : E) : x*z*z = x := by rw [mul_assoc, v.square, mul_one]
    constructor
    · rintro ⟨⟨x,hx⟩,i⟩ ⟨⟨y,hy⟩,j⟩ he
      have xy : x ≠ y*z := by
        rintro rfl
        rw [undo] at hx
        omega
      have yx : y ≠ x*z := by
        rintro rfl
        rw [undo] at hy
        omega
      rcases bit_cases i with rfl | rfl <;> rcases bit_cases j with rfl | rfl <;>
        simp [liftBit, high_ne] at he
      · exact Prod.ext (Subtype.ext he) rfl
      · exact (xy he).elim
      · exact (yx he.symm).elim
      · exact Prod.ext (Subtype.ext he) rfl
    · intro x
      have diff : v.rank x ≠ v.rank (x*z) :=
        fun h => ne (mul_left_cancel ((v.inj h).symm.trans (mul_one x).symm))
      rcases lt_or_gt_of_ne diff with h | h
      · exact ⟨(⟨x,h⟩,1),by simp [liftBit]⟩
      · exact ⟨(⟨x*z,by rw [undo]; exact h⟩,high),by simp [liftBit, high_ne, undo]⟩)

theorem improve (A : Finset E) (bad : ¬ Initial v.rank A) :
    ∃ B : Finset E, B.card = A.card ∧ schur A ≤ schur B ∧ weight v.rank B < weight v.rank A := by
  unfold Initial at bad
  push Not at bad
  obtain ⟨y,hy,x,lt,hx⟩ := bad
  let z := x*y
  have xz : x*z = y := by unfold z; rw [← mul_assoc,v.square,one_mul]
  have ne : z ≠ 1 := by
    intro h
    rw [h, mul_one] at xz
    exact lt.ne (congrArg v.rank xz)
  let : Fintype (v.Bottom z) := inferInstanceAs (Fintype {u : E // v.rank u < v.rank (u*z)})
  let : Mul (v.Bottom z) :=
    ⟨fun a b => ⟨a.val*b.val,v.pivot z ne _ _ a.property b.property⟩⟩
  let e := v.endpoints z ne
  have linear (a b : v.Bottom z) (i j : Bit) :
      e (a,i) * e (b,j) = e (a*b,i*j) :=
    pair_mul (v.square z) (fun u => mul_comm u z) a.val b.val i j
  refine ⟨compress e e A, compress_card e e A,
    compress_le e e A (fun a b => ⟨1,fun i j => by rw [one_mul, linear]⟩) linear,
    weight_drop v.rank e A ?_ ?_⟩
  · intro a
    change v.rank (a.val * liftBit z 1) < v.rank (a.val * liftBit z high)
    simpa [liftBit,high_ne] using a.property
  · refine ⟨⟨x,by rw [xz]; exact lt⟩,?_⟩
    change x * liftBit z 1 ∉ A ∧ x * liftBit z high ∈ A
    simp [liftBit,high_ne,xz,hx,hy]

/-- Minimize the weight among sets at least as good as A. No inversion remains. -/
theorem upper (A : Finset E) (v : Binary E) : schur A ≤ maximum A.card := by
  classical
  let s := univ.powerset.filter fun B : Finset E => B.card = A.card ∧ schur A ≤ schur B
  have mem (B : Finset E) : B ∈ s ↔ B.card = A.card ∧ schur A ≤ schur B := by simp [s]
  obtain ⟨B,hB,best⟩ := s.exists_min_image (weight v.rank) ⟨A,(mem A).mpr ⟨rfl,le_rfl⟩⟩
  obtain ⟨eq,le⟩ := (mem B).mp hB
  have init : Initial v.rank B := by
    by_contra bad
    obtain ⟨C,hc,ge,lt⟩ := v.improve B bad
    exact lt.not_ge (best C ((mem C).mpr ⟨hc.trans eq,le.trans ge⟩))
  rw [v.sorted B init,eq] at le
  exact le

end Binary
end TwoGroups
