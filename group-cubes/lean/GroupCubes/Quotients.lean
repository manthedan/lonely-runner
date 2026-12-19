module

public import GroupCubes.Residues

/-! Surjective residue maps and exact densities of their preimages. -/
@[expose] public section
noncomputable section
namespace GroupCubes
open Finset Function
open scoped Classical
variable {G : Type*} [AddCommGroup G] [Fintype G] {A B L : Finset G}

lemma subgroup_index {n : ℕ} (hn : n ∣ Nat.card G) : ∃ H : AddSubgroup G, H.index = n := by
  obtain ⟨H, h, _⟩ := Group.IsNilpotent.exists_normal_index_eq_of_dvd_card
    (G := Multiplicative G) hn
  exact ⟨AddSubgroup.toSubgroup.symm H, h⟩

lemma mod_eight (s : Small G) (hn : 8 ∣ Nat.card G) :
    ∃ φ : G →+ ZMod 8, Surjective φ := by
  obtain ⟨H, he⟩ := subgroup_index hn
  obtain ⟨φ, hf, _⟩ := dyadic_map s (k := 3) rfl H he
  exact ⟨φ, hf⟩

lemma dens_mono (h : A ⊆ B) : dens A ≤ dens B := by
  rw [dens_eq, dens_eq]
  exact div_le_div_of_nonneg_right (by exact_mod_cast card_le_card h) (by positivity)

lemma deficit (h : L ⊆ A) (h' : L ⊆ B) : dens (B \ A) ≤ dens B - dens L := by
  have he := card_sdiff_add_card_inter B A
  have hl := card_le_card (show L ⊆ B ∩ A from subset_inter h' h)
  rw [dens_eq, dens_eq, dens_eq, ← sub_div]
  apply div_le_div_of_nonneg_right _ (by positivity)
  rw [le_sub_iff_add_le]
  exact_mod_cast (show #(B \ A) + #L ≤ #B by omega)

omit [AddCommGroup G] [Fintype G] in
lemma miss_hit {x : G} (hb : x ∈ B) (ha : x ∉ A) : hit (B \ A) x = 1 :=
  hit_of (mem_sdiff.mpr ⟨hb, ha⟩)

lemma pull_zmod {n : ℕ} [NeZero n] {φ : G →+ ZMod n} (hf : Surjective φ)
    (S : Finset (ZMod n)) : dens (pull φ S) = (#S : ℚ) / n := by
  rw [pull_dens hf, dens_eq, ZMod.card]

lemma missing_bound {n : ℕ} [NeZero n] {φ : G →+ ZMod n} (hf : Surjective φ)
    (h : L ⊆ A) : dens (pull φ (L.image φ) \ A) ≤ (#(L.image φ) : ℚ) / n - dens L := by
  rw [← pull_zmod hf]
  exact deficit h (fun _ hx => mem_pull.mpr (mem_image_of_mem φ hx))

lemma fiber_bound {n : ℕ} [NeZero n] {φ : G →+ ZMod n} (hf : Surjective φ)
    (h : CubeFree A) :
    avg (fun x => bit (φ x = 0) * hit A x) ≤ 3/4 / n := by
  have hq := (h.restrict φ.ker).quarters
  have he := avg_local φ.ker (hit A)
  simp only [AddMonoidHom.mem_ker, ker_index hf, Nat.card_eq_fintype_card, ZMod.card] at he
  rw [he]
  apply div_le_div_of_nonneg_right _ (by positivity)
  simpa only [dens, show hit (restrictSet A φ.ker) = (fun x : φ.ker => hit A x.val) from
    funext (restrict_hit A φ.ker)] using hq

variable {φ : G →+ ZMod 8}

lemma mod_mem (s : Small G) (hf : Surjective φ) {n : ℕ} (hn : n ∣ 8) (x : G) :
    x ∈ multiples G n ↔ φ x ∈ multiples (ZMod 8) n := by
  constructor
  · rintro ⟨y, rfl⟩
    exact mem_mul.mpr ⟨φ y, (map_nsmul φ n y).symm⟩
  · intro hm
    obtain ⟨y, e⟩ := mem_mul.mp hm
    obtain ⟨z, rfl⟩ := hf y
    have hx : x - n • z ∈ φ.ker := by
      rw [AddMonoidHom.mem_ker, map_sub, map_nsmul, e, sub_self]
    rw [← s.dyadic_ker (n := 8) (k := 3) rfl hf] at hx
    simpa using (multiples G n).add_mem (mul_sub hn hx) (mul_mem n z)

lemma mod_two (s : Small G) (hf : Surjective φ) (x : G) :
    x ∈ multiples G 2 ↔ φ x ∈ evens := by
  rw [mod_mem s hf (by decide) x, mem_mul]
  exact (by decide : ∀ i : ZMod 8, (∃ y, (2:ℕ) • y = i) ↔ i ∈ evens) _

lemma mod_four (s : Small G) (hf : Surjective φ) (x : G) :
    x ∈ multiples G 4 ↔ φ x ∈ fours := by
  rw [mod_mem s hf (by decide) x, mem_mul]
  exact (by decide : ∀ i : ZMod 8, (∃ y, (4:ℕ) • y = i) ↔ i ∈ fours) _

lemma mod_model (s : Small G) (hf : Surjective φ) :
    extremal G = pull φ model := by
  ext x
  rw [mem_pull, mem_extremal, mod_two s hf x, mod_four s hf x,
    s.dyadic_ker (n := 8) (k := 3) rfl hf, AddMonoidHom.mem_ker]
  exact (by decide : ∀ i : ZMod 8, (i ∉ evens ∨ i ∈ fours ∧ i ≠ 0) ↔ i ∈ model) _

lemma even_mass (s : Small G) (hf : Surjective φ) (A : Finset G) :
    avg (fun x => bit (φ x ∈ evens) * hit A x) = layer A 2 / 2 := by
  obtain ⟨a, ha⟩ := hf 1
  have hn : a ∉ multiples G 2 := by rw [mod_two s hf, ha]; decide
  simp only [← mod_two s hf]
  exact s.even_weight hn A

end GroupCubes
