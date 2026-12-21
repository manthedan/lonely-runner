module

public import TwoGroups.Counting

/-! Recursion along index-two inclusions. The same step recognizes binary
initial segments and prefixes of the cyclic order layers. -/
@[expose] public section
open Finset
namespace TwoGroups

theorem ceiling_eq {n b : ℕ} (lo : 2^n < b) (hi : b ≤ 2^(n+1)) :
    ceilingPower b = 2^(n+1) := by
  unfold ceilingPower
  rw [le_antisymm (Nat.clog_le_of_le_pow hi)
    (Nat.succ_le_of_lt ((Nat.lt_clog_iff_pow_lt (by decide : 1 < 2)).mpr lo))]

def Initial {G : Type*} (r : G → ℕ) (A : Finset G) : Prop :=
  ∀ x ∈ A, ∀ y, r y < r x → y ∈ A

variable {G : Type*} [Group G] [DecidableEq G] [Fintype G]

theorem trivial_max (size : Fintype.card G = 1) (A : Finset G) :
    schur A = maximum A.card := by
  have ha := A.card_le_univ
  rw [size] at ha
  rcases (show A.card = 0 ∨ A.card = 1 by omega) with h | h
  · rw [card_eq_zero.mp h]
    simp [schur, maximum]
  · have he : A = univ := eq_univ_of_card A (h.trans size.symm)
    rw [he]
    simp [schur_sum, size, maximum, cubic, ceilingPower]

theorem upper_half {n : ℕ} (size : Fintype.card G = 2^(n+1)) (A : Finset G)
    (big : 2^n < A.card) (free : ∀ x ∉ A, ∀ y ∉ A, x * y ∈ A) :
    schur A = maximum A.card := by
  have zero : schur Aᶜ = 0 := by
    rw [schur_sum]
    refine sum_eq_zero fun x hx => sum_eq_zero fun y hy => ?_
    rw [ite_eq_right (show x * y ∉ Aᶜ by
      simpa using free x (mem_compl.mp hx) y (mem_compl.mp hy))]
  have eq := complement A
  rw [zero, add_zero, card_compl, size] at eq
  have hi := A.card_le_univ.trans_eq size
  rw [maximum, ite_eq_right (by omega), ceiling_eq big hi, eq]

variable {K : Type*} [Group K] [DecidableEq K] [Fintype K]

/-- In the small case the count is unchanged on restricting to the subgroup.
In the large case the remaining gap is contained in the other coset. -/
theorem layer_step {n : ℕ} (size : Fintype.card G = 2^(n+1))
    (small : Fintype.card K = 2^n) (f : K ↪ G) (mul : ∀ x y, f (x*y) = f x * f y)
    (coset : ∀ x ∉ univ.map f, ∀ y ∉ univ.map f, x*y ∈ univ.map f)
    (r : G → ℕ) (sep : ∀ x ∉ univ.map f, ∀ y, r (f y) < r x)
    (ih : ∀ B : Finset K, Initial (r ∘ f) B → schur B = maximum B.card)
    (A : Finset G) (init : Initial r A) : schur A = maximum A.card := by
  by_cases hs : A ⊆ univ.map f
  · let B := univ.filter fun y => f y ∈ A
    have eq : B.map f = A := by
      ext x
      constructor
      · intro hx
        obtain ⟨y,hy,rfl⟩ := mem_map.mp hx
        exact (mem_filter.mp hy).2
      · intro hx
        obtain ⟨y,_,rfl⟩ := mem_map.mp (hs hx)
        exact mem_map.mpr ⟨y, mem_filter.mpr ⟨mem_univ _,hx⟩,rfl⟩
    have hi : Initial (r ∘ f) B := by
      intro x hx y hy
      exact mem_filter.mpr ⟨mem_univ _, init _ (mem_filter.mp hx).2 _ hy⟩
    rw [← eq, schur_map f mul, card_map, ih B hi]
  · obtain ⟨x,hx,out⟩ := not_subset.mp hs
    have sub : univ.map f ⊆ A := by
      intro y hy
      obtain ⟨z,_,rfl⟩ := mem_map.mp hy
      exact init x hx _ (sep x out z)
    have big := card_lt_card (ssubset_iff_of_subset sub |>.mpr ⟨x,hx,out⟩)
    rw [card_map, card_univ, small] at big
    exact upper_half size A big fun a ha b hb => sub (coset a (mt (@sub a) ha) b (mt (@sub b) hb))

omit [DecidableEq G] in
theorem half_group {n : ℕ} (size : Fintype.card G = 2^(n+1)) :
    ∃ L : Subgroup G, Nat.card L = 2^n ∧ L.index = 2 := by
  rw [← Nat.card_eq_fintype_card, pow_succ] at size
  obtain ⟨L,hL⟩ := Sylow.exists_subgroup_card_pow_prime (G := G) 2
    (show 2^n ∣ Nat.card G by rw [size]; exact dvd_mul_right _ _)
  have eq := L.card_mul_index
  rw [hL, size] at eq
  exact ⟨L,hL,Nat.eq_of_mul_eq_mul_left (by positivity) eq⟩

def inclusion (L : Subgroup G) : L ↪ G := Function.Embedding.subtype (· ∈ L)

omit [DecidableEq G] [Fintype G] in
theorem mem_inclusion (L : Subgroup G) [Fintype L] (x : G) :
    x ∈ univ.map (inclusion L) ↔ x ∈ L := by
  simp [inclusion]

omit [DecidableEq G] [Fintype G] in
theorem coset_mul (L : Subgroup G) [Fintype L] (idx : L.index = 2) :
    ∀ x ∉ univ.map (inclusion L), ∀ y ∉ univ.map (inclusion L), x*y ∈ univ.map (inclusion L) := by
  simp only [mem_inclusion, Subgroup.mul_mem_iff_of_index_two idx]
  intro x hx y hy
  exact iff_of_false hx hy

theorem realize_max (n : ℕ) (size : Fintype.card G = 2^n) (b : ℕ) (hb : b ≤ 2^n) :
    ∃ B : Finset G, B.card = b ∧ schur B = maximum b := by
  classical
  induction n generalizing G with
  | zero =>
    obtain ⟨B,_,hB⟩ := exists_subset_card_eq (n := b) (s := (univ : Finset G))
      (by rw [card_univ, size]; exact hb)
    exact ⟨B,hB,by rw [trivial_max (by simpa using size),hB]⟩
  | succ n ih =>
    obtain ⟨L,hL,idx⟩ := half_group size
    rw [Nat.card_eq_fintype_card] at hL
    by_cases small : b ≤ 2^n
    · obtain ⟨B,hB,eq⟩ := ih hL small
      exact ⟨B.map (inclusion L), by rw [card_map,hB], by rw [schur_map _ (by intros; rfl),eq]⟩
    · obtain ⟨B,sub,_,hB⟩ := exists_subsuperset_card_eq (subset_univ (univ.map (inclusion L)))
        (n := b) (by rw [card_map, card_univ, hL]; omega) (by rw [card_univ, size]; exact hb)
      refine ⟨B,hB,?_⟩
      rw [← hB]
      exact upper_half size B (by omega) fun x hx y hy =>
        sub (coset_mul L idx x (mt (@sub x) hx) y (mt (@sub y) hy))

end TwoGroups
