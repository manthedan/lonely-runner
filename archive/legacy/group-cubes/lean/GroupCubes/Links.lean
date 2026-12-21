module

public import GroupCubes.Fibers

/-! Sum-free links, repeated generators and translation distance. -/
@[expose] public section
noncomputable section
namespace GroupCubes
open Finset
open scoped Classical
variable {G : Type*} [AddCommGroup G] {A : Finset G} {u t : G}

def SF (A : Finset G) : Prop := ∀ x ∈ A, ∀ y ∈ A, x + y ∉ A

def link (A : Finset G) (t : G) := A.filter fun x => x + t ∈ A

@[simp] lemma mem_link {x : G} : x ∈ link A t ↔ x ∈ A ∧ x + t ∈ A := by simp [link]

lemma CubeFree.sf (h : CubeFree A) (ht : t ∈ A) : SF (link A t) := by
  intro x hx y hy hz
  simp only [mem_link] at hx hy hz
  exact h x y t hx.1 hy.1 ht hz.1 hx.2 hy.2 hz.2

lemma CubeFree.zero (h : CubeFree A) : 0 ∉ A := by
  intro hz
  exact h 0 0 0 hz hz hz (by simpa) (by simpa) (by simpa) (by simpa)

lemma CubeFree.progression (h : CubeFree A) (hu : u ∈ A) (h2 : (2:ℕ) • u ∈ A) (x : G) :
    x ∈ A → x + u ∈ A → x + u + u ∈ A → False := by
  rw [two_smul] at h2
  intro hx hxu hxx
  exact h x u u hx hu hu hxu hxu h2 hxx

lemma CubeFree.triple (h : CubeFree A) (hu : u ∈ A) (h2 : (2:ℕ) • u ∈ A) :
    (3:ℕ) • u ∉ A := by
  rw [show (3:ℕ) • u = u + u + u by abel]
  exact
    h.progression hu h2 u hu (by simpa [two_smul] using h2)

omit [AddCommGroup G] in
lemma avoid_two {x y : G} (h : x ∈ A → y ∉ A) : hit A x + hit A y ≤ 1 := by
  by_cases hx : x ∈ A
  · simp [hx, h hx]
  · simpa [hx] using hit1 A y

omit [AddCommGroup G] in
lemma avoid_three {x y z : G} (h : x ∈ A → y ∈ A → z ∉ A) :
    hit A x + hit A y + hit A z ≤ 2 := by
  by_cases hx : x ∈ A
  · linarith [hit_of hx, avoid_two (h hx)]
  · linarith [hit_not hx, hit1 A y, hit1 A z]

lemma link_low (A : Finset G) (x t : G) :
    hit A x + hit A (x + t) - 1 ≤ hit (link A t) x := by
  by_cases hx : x ∈ A
  · simp [hit, hx]
  · linarith [hit_not hx, hit1 A (x+t), hit0 (link A t) x]

variable [Fintype G]

lemma SF.half (h : SF A) : dens A ≤ 1/2 := by
  by_contra! hn
  obtain ⟨u, hu⟩ := dense_has (show 0 < dens A by linarith)
  have hs := avg_le (fun x => avoid_two (fun hx => h x hx u hu))
  rw [avg_add, shift] at hs
  unfold dens at hn
  linarith

lemma link_bound (A : Finset G) (t : G) : 2 * dens A - 1 ≤ dens (link A t) := by
  have h := avg_mono (fun x => link_low A x t)
  rw [avg_sub, avg_add, shift, avg_const] at h
  unfold dens
  linarith

lemma CubeFree.quarters (h : CubeFree A) : dens A ≤ 3/4 := by
  by_contra! hn
  obtain ⟨u, hu⟩ := dense_has (show 0 < dens A by linarith)
  linarith [(h.sf hu).half, link_bound A u]

lemma no_double (h : ∀ x ∈ A, (2:ℕ) • x ∉ A) : dens A + layer A 2 ≤ 1 := by
  have hh := avg_le (fun x => avoid_two (h x))
  rw [avg_add] at hh
  exact hh

lemma CubeFree.thirds (h : CubeFree A) (s : Small G) : dens A ≤ 2/3 := by
  by_cases hd : ∃ x ∈ A, (2:ℕ) • x ∈ A
  · obtain ⟨x, hx, h2⟩ := hd
    have hh := avg_le (fun z => avoid_three (h.progression hx h2 z))
    rw [avg_add, avg_add, shift, shift x (fun z => hit A (z + x)), shift] at hh
    unfold dens
    linarith
  push Not at hd
  linarith [no_double hd, s.layer_ge A]

/-- One side of the symmetric difference. -/
def loss (A : Finset G) (x u : G) : ℚ := hit A x - hit (link A u) x

def rho (A : Finset G) (u : G) : ℚ := avg (fun x => loss A x u)

lemma rho_eq (A : Finset G) (u : G) : rho A u = dens A - dens (link A u) :=
  avg_sub _ _

lemma rho_sub (A : Finset G) (u v : G) : rho A (u-v) ≤ rho A u + rho A v := by
  have point (x : G) : loss A x (u-v) ≤ loss A x u + loss A (x+(u-v)) v +
      (hit A (x+u) - hit A (x+(u-v))) := by
    simp only [loss, hit, mem_link, show x+(u-v)+v = x+u by abel]
    by_cases hx : x ∈ A <;> by_cases hy : x+(u-v) ∈ A <;>
      by_cases hz : x+u ∈ A <;> norm_num [hx, hy, hz]
  have hh := avg_mono point
  rw [avg_add, avg_add, avg_sub, shift (u-v) (fun x => loss A x v), shift, shift,
    sub_self, add_zero] at hh
  exact hh

lemma CubeFree.period (h : CubeFree A) (hu : u ∈ A) (h2 : (2:ℕ) • u ∈ A) :
    rho A ((3:ℕ) • u) ≤ 2 - 3 * dens A := by
  have point (x : G) : loss A x ((3:ℕ) • u) ≤
      1 - hit (link A u) (x+u) - hit A (x+(3:ℕ) • u) := by
    by_cases hl : x+u ∈ link A u
    · obtain ⟨hm, hn⟩ := mem_link.mp hl
      have hx : x ∉ A := fun hx => h.progression hu h2 x hx hm hn
      have hy : x+(3:ℕ) • u ∉ A := by
        rw [show x+(3:ℕ) • u = x+u+u+u by abel]
        exact h.progression hu h2 (x+u) hm hn
      simp [loss, hl, hx, hy]
    · unfold loss
      linarith [link_low A x ((3:ℕ) • u), hit_not hl]
  have hh := avg_mono point
  rw [avg_sub, avg_sub, avg_const, shift, shift] at hh
  change rho A _ ≤ 1 - dens _ - dens A at hh
  linarith [link_bound A u]

end GroupCubes
