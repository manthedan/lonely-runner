module

public import GroupCubes.Structure

/-! Exact rational averages over finite types and uniform images. -/
@[expose] public section
noncomputable section
namespace GroupCubes
open Finset Function
open scoped Classical

variable {G Q : Type*} [Fintype G] [Fintype Q]

def avg (f : G → ℚ) : ℚ := (∑ x, f x) / Fintype.card G

lemma avg_congr {f g : G → ℚ} (h : ∀ x, f x = g x) : avg f = avg g := congrArg avg (funext h)

lemma avg_mono {f g : G → ℚ} (h : ∀ x, f x ≤ g x) : avg f ≤ avg g :=
  div_le_div_of_nonneg_right (sum_le_sum fun x _ => h x) (by positivity)

lemma avg_nonneg {f : G → ℚ} (h : ∀ x, 0 ≤ f x) : 0 ≤ avg f :=
  div_nonneg (sum_nonneg fun x _ => h x) (by positivity)

lemma avg_add (f g : G → ℚ) : avg (fun x => f x + g x) = avg f + avg g := by
  simp [avg, sum_add_distrib, add_div]

lemma avg_sub (f g : G → ℚ) : avg (fun x => f x - g x) = avg f - avg g := by
  simp [avg, sum_sub_distrib, sub_div]

lemma avg_mul (a : ℚ) (f : G → ℚ) : avg (fun x => a * f x) = a * avg f := by
  simp [avg, ← mul_sum, mul_div_assoc]

lemma avg_mul' (f : G → ℚ) (a : ℚ) : avg (fun x => f x * a) = avg f * a := by
  simp [avg, ← sum_mul, div_mul_eq_mul_div]

lemma avg_const [Nonempty G] (a : ℚ) : avg (fun _ : G => a) = a := by
  have h : (Fintype.card G : ℚ) ≠ 0 := by positivity
  simp [avg, mul_comm _ a, h]

lemma avg_le [Nonempty G] {f : G → ℚ} {a : ℚ} (h : ∀ x, f x ≤ a) : avg f ≤ a :=
  (avg_mono h).trans_eq (avg_const a)

lemma avg_comm (f : G → Q → ℚ) :
    avg (fun x => avg (f x)) = avg (fun y => avg (fun x => f x y)) := by
  unfold avg
  rw [← sum_div, ← sum_div, sum_comm, div_right_comm]

lemma avg_perm {e : G → G} (he : Bijective e) (f : G → ℚ) :
    avg (fun x => f (e x)) = avg f := by
  unfold avg
  rw [Fintype.sum_bijective e he _ f (fun _ => rfl)]

lemma avg_sq [Nonempty G] (f : G → ℚ) :
    avg f ^ 2 ≤ avg (fun x => f x ^ 2) := by
  have h := avg_nonneg (f := fun x => f x ^ 2 - 2 * avg f * f x + avg f ^ 2)
    (fun x => by nlinarith [sq_nonneg (f x - avg f)])
  rw [avg_add, avg_sub, avg_mul, avg_const] at h
  linarith

def bit (p : Prop) : ℚ := if p then 1 else 0

@[simp] lemma bit_of {p : Prop} (h : p) : bit p = 1 := by simp [bit, h]
@[simp] lemma bit_not {p : Prop} (h : ¬p) : bit p = 0 := by simp [bit, h]

lemma bit0 (p : Prop) : 0 ≤ bit p := by unfold bit; split <;> norm_num
lemma bit1 (p : Prop) : bit p ≤ 1 := by unfold bit; split <;> norm_num

def hit (A : Finset G) (x : G) : ℚ := bit (x ∈ A)

section
omit [Fintype G]
@[simp] lemma hit_of {A : Finset G} {x : G} (h : x ∈ A) : hit A x = 1 := bit_of h
@[simp] lemma hit_not {A : Finset G} {x : G} (h : x ∉ A) : hit A x = 0 := bit_not h
lemma hit0 (A : Finset G) (x : G) : 0 ≤ hit A x := bit0 _
lemma hit1 (A : Finset G) (x : G) : hit A x ≤ 1 := bit1 _

end

def dens (A : Finset G) : ℚ := avg (hit A)

lemma dens_eq (A : Finset G) : dens A = (#A : ℚ) / Fintype.card G := by
  unfold dens avg
  rw [← sum_subset (subset_univ A) (fun x _ hx => hit_not hx)]
  rw [sum_congr rfl (g := fun _ => (1:ℚ)) (fun _ hx => hit_of hx)]
  simp

lemma dens0 (A : Finset G) : 0 ≤ dens A := avg_nonneg (hit0 A)

lemma dense_has {A : Finset G} (h : 0 < dens A) : A.Nonempty := by
  by_contra hn
  simp [dens_eq, not_nonempty_iff_eq_empty.mp hn] at h

variable [AddCommGroup G] [AddCommGroup Q]

lemma shift (a : G) (f : G → ℚ) : avg (fun x => f (x + a)) = avg f :=
  avg_perm (Equiv.addRight a).bijective f

lemma shiftL (a : G) (f : G → ℚ) : avg (fun x => f (a + x)) = avg f :=
  avg_perm (Equiv.addLeft a).bijective f

/-- Translating once in the domain and once in the codomain avoids explicit fiber counts. -/
lemma uniform {φ : G →+ Q} (h : Surjective φ) (f : Q → ℚ) :
    avg (fun x => f (φ x)) = avg f := by
  have ht (y : Q) : avg (fun x => f (φ x + y)) = avg (fun x => f (φ x)) := by
    obtain ⟨z, rfl⟩ := h y
    simpa only [map_add] using shift z (fun x => f (φ x))
  have hh := avg_comm (fun x y => f (φ x + y))
  simpa only [ht, shiftL, avg_const] using hh.symm

def restrictSet (A : Finset G) (H : AddSubgroup G) : Finset H :=
  univ.filter fun x => x.val ∈ A

@[simp] lemma mem_restrict {A : Finset G} {H : AddSubgroup G} {x : H} :
    x ∈ restrictSet A H ↔ x.val ∈ A := by simp [restrictSet]

@[simp] lemma restrict_hit (A : Finset G) (H : AddSubgroup G) (x : H) :
    hit (restrictSet A H) x = hit A x.val := by simp only [hit, mem_restrict]

lemma CubeFree.restrict {A : Finset G} (h : CubeFree A) (H : AddSubgroup G) :
    CubeFree (restrictSet A H) := by
  intro x y z
  simp only [mem_restrict, AddSubgroup.coe_add]
  exact h x y z

lemma avg_range (φ : G →+ G) [Fintype φ.range] (f : G → ℚ) :
    avg (fun x => f (φ x)) = avg (fun x : φ.range => f x.val) :=
  uniform φ.rangeRestrict_surjective (fun x => f x.val)

def layer (A : Finset G) (n : ℕ) : ℚ := avg (fun x => hit A (n • x))

lemma layer_eq (A : Finset G) (n : ℕ) :
    layer A n = dens (restrictSet A (multiples G n)) := by
  unfold dens
  change layer A n = avg (fun x => hit (restrictSet A (multiples G n)) x)
  simp only [restrict_hit]
  exact @avg_range G _ _ (nsmulAddMonoidHom n) (inferInstanceAs (Fintype (multiples G n))) (hit A)

end GroupCubes
