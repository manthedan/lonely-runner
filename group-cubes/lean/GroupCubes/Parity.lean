module

public import GroupCubes.Approximate

/-! The even and odd layers, parametrized by doubling from the whole group. -/
@[expose] public section
noncomputable section
namespace GroupCubes
open Finset
open scoped Classical
variable {G : Type*} [AddCommGroup G] [Fintype G] {A : Finset G} {a : G}

def slice (A : Finset G) (a : G) : Finset G := univ.filter fun x => a + (2:ℕ) • x ∈ A

@[simp] lemma mem_slice {x : G} : x ∈ slice A a ↔ a + (2:ℕ) • x ∈ A := by simp [slice]

lemma slice_hit (A : Finset G) (a x : G) : hit (slice A a) x = hit A (a + (2:ℕ) • x) := by
  simp only [hit, mem_slice]

lemma slice_zero (A : Finset G) : dens (slice A 0) = layer A 2 := by
  exact avg_congr fun x => by simp [slice_hit]

lemma slice_layer (A : Finset G) : layer (slice A 0) 2 = layer A 4 := by
  exact avg_congr fun x => by simp only [slice_hit, zero_add, ← mul_smul, show 2*2 = 4 by rfl]

lemma slice_odd (s : Small G) (ha : a ∉ multiples G 2) (A : Finset G) :
    dens (slice A a) = oddDens A :=
  (avg_congr fun x => slice_hit A a x).trans (s.odd_hit ha A)

lemma odd_exists (hd : layer A 2 < dens A) : ∃ a : G, a ∉ multiples G 2 := by
  by_contra! hn
  have hf : Function.Surjective (fun x : G => (2:ℕ) • x) := fun y => mem_mul.mp (hn y)
  exact hd.ne (avg_perm ⟨Finite.injective_iff_surjective.mpr hf, hf⟩ (hit A))

omit [Fintype G] in
lemma odd_triple (ha : a ∉ multiples G 2) : (3:ℕ) • a ∉ multiples G 2 := by
  intro hm
  apply ha
  convert (multiples G 2).sub_mem hm (mul_mem 2 a) using 1
  abel

lemma fourths_lower (h : CubeFree A) (s : Small G) (ht : ¬ 3 ∣ Nat.card G)
    (ha : a ∉ multiples G 2) (hd : 624/1000 ≤ dens A) : 496/1000 ≤ layer A 4 := by
  have point (x : G) := avoid_three (fun hx h₂ => h.triple (u := a + (2:ℕ) • x) hx h₂)
  have hh := avg_le point
  rw [avg_add, avg_add, s.odd_hit ha, s.odd_shift ha (fun x => hit A ((2:ℕ) • x))] at hh
  have he : avg (fun x => hit A ((3:ℕ) • (a + (2:ℕ) • x))) = oddDens A := by
    rw [← s.odd_hit (odd_triple ha), ← avg_perm (triple_perm ht)
      (fun x => hit A ((3:ℕ) • a + (2:ℕ) • x))]
    exact avg_congr fun x => by rw [smul_add, smul_comm (3:ℕ) (2:ℕ)]
  rw [he] at hh
  have eq : avg (fun x => hit A ((2:ℕ) • (2:ℕ) • x)) = layer A 4 :=
    avg_congr fun x => by rw [← mul_smul]; rfl
  rw [eq] at hh
  unfold oddDens layer dens at *
  linarith

lemma slice_progression (h : CubeFree A) (a : G) {x : G}
    (hx : x ∈ slice A 0) (h₂ : (2:ℕ) • x ∈ slice A 0) (z : G) :
    z ∈ slice A a → z+x ∈ slice A a → z+x+x ∉ slice A a := by
  simp only [mem_slice, zero_add, smul_add, ← add_assoc] at hx h₂ ⊢
  exact h.progression hx h₂ _

lemma no_even_double (h : CubeFree A) (hb : 2/3 < dens (slice A a)) :
    ∀ x ∈ slice A 0, (2:ℕ) • x ∉ slice A 0 := by
  intro x hx h₂
  have hh := avg_le fun z => avoid_three (slice_progression h a hx h₂ z)
  rw [avg_add, avg_add, shift, shift x (fun z => hit (slice A a) (z+x)), shift] at hh
  unfold dens at hb
  linarith

lemma slice_link (h : CubeFree A) (a : G) {x y : G}
    (hx : x ∈ slice A 0) (hy : y ∈ slice A 0) (hxy : x+y ∈ slice A 0) :
    dens (link (slice A a) x) ≤ 1/2 := by
  have point (z : G) : z ∈ link (slice A a) x → z+y ∉ link (slice A a) x := by
    simp only [mem_link, mem_slice, zero_add, smul_add, ← add_assoc] at hx hy hxy ⊢
    rintro ⟨hz, hzx⟩ ⟨hzy, hzyx⟩
    exact h _ _ _ hz hy hx hzy hzx (by rwa [add_comm]) hzyx
  have hh := avg_le fun z => avoid_two (point z)
  rw [avg_add, shift] at hh
  unfold dens
  linarith

lemma sf_slice (h : CubeFree A) (hb : 3/4 < dens (slice A a)) : SF (slice A 0) := by
  intro x hx y hy hxy
  linarith [slice_link h a hx hy hxy, link_bound (slice A a) x]

lemma SF.even_slice (hs : SF A) : SF (slice A 0) := by
  intro x hx y hy
  simp only [mem_slice, zero_add, smul_add] at hx hy ⊢
  exact hs _ hx _ hy

end GroupCubes
