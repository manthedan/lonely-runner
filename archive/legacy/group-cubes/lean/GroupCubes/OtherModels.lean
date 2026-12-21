module

public import GroupCubes.Containment

/-! Sharp examples from the quotients of order three and the Klein four-group. -/
@[expose] public section
noncomputable section
namespace GroupCubes
open Function Finset
open scoped Classical
abbrev Plane := ZMod 2 × ZMod 2

variable {G Q : Type*} [AddCommGroup G] [AddCommGroup Q] [Fintype G] [Fintype Q]

omit [Fintype Q] in
@[simp] lemma mem_nonzero {φ : G →+ Q} {x : G} : x ∈ nonzero φ ↔ φ x ≠ 0 := by
  simp [nonzero]

lemma nonzero_eq (φ : G →+ Q) :
    nonzero φ = pull φ ({0}ᶜ : Finset Q) := by ext; simp

lemma nonzero_density {φ : G →+ Q} (hf : Surjective φ) :
    dens (nonzero φ) = 1 - 1 / Fintype.card Q := by
  rw [nonzero_eq, pull_dens hf, compl_dens, dens_eq, card_singleton, Nat.cast_one]

lemma thirds_model {φ : G →+ ZMod 3} (hf : Surjective φ) :
    CubeFree (nonzero φ) ∧ dens (nonzero φ) = 2/3 := by
  refine ⟨?_, by rw [nonzero_density hf, ZMod.card]; norm_num⟩
  rw [nonzero_eq]
  apply CubeFree.pullback
  simp only [CubeFree, mem_compl, mem_singleton]
  decide

set_option synthInstance.maxSize 2048 in
lemma plane_model {φ : G →+ Plane} (hf : Surjective φ) :
    CubeFree (nonzero φ) ∧ dens (nonzero φ) = 3/4 := by
  refine ⟨?_, by rw [nonzero_density hf]; norm_num [Plane, ZMod.card]⟩
  rw [nonzero_eq]
  apply CubeFree.pullback
  simp only [CubeFree, mem_compl, mem_singleton]
  exact (by decide : ∀ x y z : Plane, x ≠ 0 → y ≠ 0 → z ≠ 0 →
    x+y ≠ 0 → x+z ≠ 0 → y+z ≠ 0 → x+y+z ≠ 0 → False)

lemma prime_map {p : ℕ} [Fact p.Prime] (hd : p ∣ Nat.card G) :
    ∃ φ : G →+ ZMod p, Surjective φ := by
  obtain ⟨H, he⟩ := subgroup_index hd
  obtain ⟨φ, hf, _⟩ := cyclic_map H he (isAddCyclic_of_prime_card (H.index_eq_card.symm.trans he))
  exact ⟨φ, hf⟩

lemma pair_map {H K : AddSubgroup G} (hne : H ≠ K) (hh : H.index = 2) (hk : K.index = 2) :
    ∃ φ : G →+ Plane, Surjective φ := by
  obtain ⟨f, hf, ef⟩ := cyclic_map H hh (isAddCyclic_of_prime_card (H.index_eq_card.symm.trans hh))
  obtain ⟨g, hg, eg⟩ := cyclic_map K hk (isAddCyclic_of_prime_card (K.index_eq_card.symm.trans hk))
  have h₁ : ¬ H ≤ K := fun h => hne (eq_by_index h (by omega))
  have h₂ : ¬ K ≤ H := fun h => hne (eq_by_index h (by omega)).symm
  obtain ⟨x, hx, hx'⟩ := Set.not_subset.mp h₁
  obtain ⟨y, hy, hy'⟩ := Set.not_subset.mp h₂
  have fx : f x = 0 := by rw [← AddMonoidHom.mem_ker, ef]; exact hx
  have gy : g y = 0 := by rw [← AddMonoidHom.mem_ker, eg]; exact hy
  have one : ∀ i : ZMod 2, i ≠ 0 → i = 1 := by decide
  have gx : g x = 1 := one _ (by rw [ne_eq, ← AddMonoidHom.mem_ker, eg]; exact hx')
  have fy : f y = 1 := one _ (by rw [ne_eq, ← AddMonoidHom.mem_ker, ef]; exact hy')
  refine ⟨f.prod g, ?_⟩
  rintro ⟨a, b⟩
  exact ⟨a.val • y + b.val • x, by simp [fx, fy, gx, gy, nsmul_eq_mul]⟩

lemma plane_of_pgroup (hp : ∃ k : ℕ, Nat.card G = 2^k) (hn : ¬ IsAddCyclic G) :
    ∃ φ : G →+ Plane, Surjective φ := by
  obtain ⟨_, _, hne, hh, hk⟩ := (IsAddPGroup.not_isAddCyclic_iff_exists_ne_index_eq_prime
    (IsAddPGroup.iff_card.mpr hp)).mp hn
  exact pair_map hne hh hk

lemma plane_map (hn : ¬ CyclicSylowTwo G) : ∃ φ : G →+ Plane, Surjective φ := by
  unfold CyclicSylowTwo at hn
  push Not at hn
  obtain ⟨P, hp, hi, hc⟩ := hn
  obtain ⟨f, hf⟩ := plane_of_pgroup hp hc
  let π : G →+ P := (nsmulAddMonoidHom P.index).codRestrict P (P.nsmul_index_mem)
  have hs : Surjective π := by
    obtain ⟨k, e⟩ := hp
    have ht : Nat.Coprime P.index (Nat.card P) := by
      rw [e]
      exact (Nat.prime_two.coprime_iff_not_dvd.mpr hi).symm.pow_right k
    intro x
    obtain ⟨y, hy⟩ := (coprime_smul ht).2 x
    exact ⟨y.val, Subtype.ext (congrArg Subtype.val hy)⟩
  exact ⟨f.comp π, hf.comp hs⟩

end GroupCubes
