module

public import GroupCubes.Average

/-! Averaging on subgroups, their cosets, and preimages. -/
@[expose] public section
noncomputable section
namespace GroupCubes
open Finset Function
open scoped Classical

variable {G Q : Type*} [AddCommGroup G] [AddCommGroup Q] [Fintype G] [Fintype Q]

def pull (φ : G →+ Q) (B : Finset Q) : Finset G := univ.filter fun x => φ x ∈ B

omit [Fintype Q] in
@[simp] lemma mem_pull {φ : G →+ Q} {B : Finset Q} {x : G} :
    x ∈ pull φ B ↔ φ x ∈ B := by simp [pull]

lemma pull_dens {φ : G →+ Q} (hf : Surjective φ) (B : Finset Q) :
    dens (pull φ B) = dens B := by
  rw [dens, dens, ← uniform hf (hit B)]
  exact avg_congr fun x => by simp only [hit, mem_pull]

omit [Fintype Q] in
lemma CubeFree.pullback {B : Finset Q} (h : CubeFree B) (φ : G →+ Q) :
    CubeFree (pull φ B) := by
  intro x y z
  simp only [mem_pull, map_add]
  exact h _ _ _

lemma avg_fiber {φ : G →+ Q} (hf : Surjective φ) (i : Q) :
    avg (fun x => bit (φ x = i)) = 1 / Fintype.card Q := by
  have h := pull_dens hf ({i} : Finset Q)
  rw [dens, dens_eq, card_singleton, Nat.cast_one] at h
  exact (avg_congr fun x => by simp only [hit, mem_pull, mem_singleton] :
    avg (hit (pull φ {i})) = _).symm.trans h

lemma avg_mem (H : AddSubgroup G) : avg (fun x => bit (x ∈ H)) = 1 / H.index := by
  let := Fintype.ofFinite (G ⧸ H)
  have h := avg_fiber (QuotientAddGroup.mk'_surjective H) 0
  simpa only [QuotientAddGroup.mk'_apply, QuotientAddGroup.eq_zero_iff,
    AddSubgroup.index_eq_card, Nat.card_eq_fintype_card] using h

lemma avg_local (H : AddSubgroup G) [Fintype H] (f : G → ℚ) :
    avg (fun x => bit (x ∈ H) * f x) = avg (fun x : H => f x.val) / H.index := by
  have step (y : H) : avg (fun x => bit (x ∈ H) * f (x + y.val)) =
      avg (fun x => bit (x ∈ H) * f x) := by
    simpa only [H.add_mem_cancel_right y.property] using
      shift y.val (fun x => bit (x ∈ H) * f x)
  have step' (x : G) : avg (fun y : H => bit (x ∈ H) * f (x + y.val)) =
      bit (x ∈ H) * avg (fun y : H => f y.val) := by
    rw [avg_mul]
    by_cases hx : x ∈ H
    · rw [show avg (fun y : H => f (x + y.val)) = _ from
        shiftL (⟨x, hx⟩ : H) (fun y => f y.val)]
    · simp [hx]
  have h := avg_comm (fun x (y : H) => bit (x ∈ H) * f (x + y.val))
  simp only [step, step', avg_const, avg_mul', avg_mem] at h
  rw [← h, one_div, div_eq_inv_mul]

lemma avg_dilate (n : ℕ) (f : G → ℚ) :
    avg (fun x => bit (x ∈ multiples G n) * f x) =
      avg (fun x => f (n • x)) / (multiples G n).index := by
  rw [avg_local]
  exact congrArg (fun v : ℚ => v / (multiples G n).index)
    (@avg_range G _ _ (nsmulAddMonoidHom n) (inferInstanceAs (Fintype (multiples G n))) f).symm

lemma Small.avg_double (s : Small G) {f : G → ℚ} (hf : ∀ x, 0 ≤ f x) :
    avg (fun x => f ((2:ℕ) • x)) ≤ 2 * avg f := by
  have h : avg (fun x => bit (x ∈ multiples G 2) * f x) ≤ avg f :=
    avg_mono fun x => mul_le_of_le_one_left (hf x) (bit1 _)
  rw [avg_dilate, div_le_iff₀ (by exact_mod_cast (multiples G 2).index_pos)] at h
  rw [mul_comm]
  exact h.trans (mul_le_mul_of_nonneg_left (by exact_mod_cast s.two) (avg_nonneg hf))

def oddDens (A : Finset G) : ℚ := 2 * dens A - layer A 2

lemma Small.layer_ge (s : Small G) (A : Finset G) : 2 * dens A - 1 ≤ layer A 2 := by
  have h := s.avg_double (f := fun x => 1 - hit A x) (fun x => sub_nonneg.mpr (hit1 _ _))
  simp only [avg_sub, avg_const] at h
  unfold layer dens
  linarith

lemma even_shift (f : G → ℚ) {a : G} (ha : a ∈ multiples G 2) :
    avg (fun x => f (a + (2:ℕ) • x)) = avg (fun x => f ((2:ℕ) • x)) := by
  obtain ⟨y, rfl⟩ := mem_mul.mp ha
  simpa only [smul_add] using shiftL y (fun x => f ((2:ℕ) • x))

lemma Small.index_two (s : Small G) {a : G} (ha : a ∉ multiples G 2) :
    (multiples G 2).index = 2 := by
  have h : (multiples G 2).index ≠ 1 := fun e => ha (by rw [AddSubgroup.index_eq_one.mp e]; trivial)
  have := s.two
  have := (multiples G 2).index_pos
  omega

lemma Small.parity (s : Small G) {a : G} (ha : a ∉ multiples G 2) (x : G) :
    x - a ∈ multiples G 2 ↔ x ∉ multiples G 2 := by
  obtain ⟨φ, _, he⟩ := dyadic_map s (k := 1) rfl _ (s.index_two ha)
  rw [← he, AddMonoidHom.mem_ker] at ha
  rw [← he, AddMonoidHom.mem_ker, map_sub, AddMonoidHom.mem_ker]
  exact (by decide : ∀ i j : ZMod 2, j ≠ 0 → (i-j = 0 ↔ i ≠ 0)) _ _ ha

lemma Small.odd_shift (s : Small G) {a : G} (ha : a ∉ multiples G 2) (f : G → ℚ) :
    avg (fun x => f (a + (2:ℕ) • x)) = 2 * avg f - avg (fun x => f ((2:ℕ) • x)) := by
  have h := shiftL a (fun x => bit (x - a ∈ multiples G 2) * f x)
  simp only [add_sub_cancel_left] at h
  have e : avg (fun x => bit (x - a ∈ multiples G 2) * f x) =
      avg (fun x => f x - bit (x ∈ multiples G 2) * f x) := by
    apply avg_congr
    intro x
    rw [s.parity ha]
    by_cases hx : x ∈ multiples G 2 <;> simp [hx]
  rw [e, avg_sub, avg_dilate, avg_dilate, s.index_two ha] at h
  push_cast at h
  linarith

lemma Small.odd_hit (s : Small G) {a : G} (ha : a ∉ multiples G 2) (A : Finset G) :
    avg (fun x => hit A (a + (2:ℕ) • x)) = oddDens A := s.odd_shift ha (hit A)

lemma Small.even_weight (s : Small G) {a : G} (ha : a ∉ multiples G 2) (A : Finset G) :
    avg (fun x => bit (x ∈ multiples G 2) * hit A x) = layer A 2 / 2 := by
  rw [avg_dilate, s.index_two ha, Nat.cast_ofNat]
  rfl

end GroupCubes
