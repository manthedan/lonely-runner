module

public import GroupCubes.HighOdd

/-! Filling a cube around one forbidden residue. -/
@[expose] public section
noncomputable section
namespace GroupCubes
open Finset Function
open scoped Classical
variable {G Q : Type*} [AddCommGroup G] [AddCommGroup Q] [Fintype G] [Fintype Q]
  {φ : G →+ Q} {A M : Finset G}

lemma pick_two (hf : Surjective φ) (i : Q) {f g : G → G}
    (hf₁ : Bijective f) (hf₂ : Bijective g) (hm : 2 * dens M < 1 / Fintype.card Q) :
    ∃ x : G, φ x = i ∧ f x ∉ M ∧ g x ∉ M := by
  by_contra! hn
  have hp (x : G) : bit (φ x = i) ≤ hit M (f x) + hit M (g x) := by
    by_cases hx : φ x = i
    · rw [bit_of hx]
      by_cases h : f x ∈ M
      · linarith [hit_of h, hit0 M (g x)]
      · linarith [hit_of (hn x hx h), hit0 M (f x)]
    rw [bit_not hx]
    exact add_nonneg (hit0 ..) (hit0 ..)
  have hu := avg_mono hp
  rw [avg_fiber hf, avg_add, avg_perm hf₁, avg_perm hf₂] at hu
  unfold dens at hm
  linarith

lemma pick_four (hf : Surjective φ) (i : Q) (x y z : G)
    (hm : 4 * dens M < 1 / Fintype.card Q) :
    ∃ w : G, φ w = i ∧ w ∉ M ∧ x+w ∉ M ∧ y+w ∉ M ∧ z+w ∉ M := by
  by_contra! hn
  have hp (w : G) : bit (φ w = i) ≤ hit M w + hit M (x+w) + hit M (y+w) + hit M (z+w) := by
    have h₁ := hit0 M w
    have h₂ := hit0 M (x+w)
    have h₃ := hit0 M (y+w)
    have h₄ := hit0 M (z+w)
    by_cases hw : φ w = i
    · rw [bit_of hw]
      by_cases ha : w ∈ M
      · linarith [hit_of ha]
      by_cases hb : x+w ∈ M
      · linarith [hit_of hb]
      by_cases hc : y+w ∈ M
      · linarith [hit_of hc]
      linarith [hit_of (hn w hw ha hb hc)]
    rw [bit_not hw]
    linarith
  have hu := avg_mono hp
  simp only [avg_fiber hf, avg_add, shiftL] at hu
  unfold dens at hm
  linarith

omit [Fintype Q] in
lemma fill {S : Finset Q} {x : G} (hm : x ∉ pull φ S \ A) (hx : φ x ∈ S) : x ∈ A := by
  by_contra hn
  exact hm (mem_sdiff.mpr ⟨mem_pull.mpr hx, hn⟩)

lemma exclude_step {ψ : G →+ ZMod 8} (hf : Surjective ψ) (h : CubeFree A)
    (hm : dens (pull ψ model \ A) ≤ 5/1000) {u : G} (hu : u ∈ A) (he : ψ u ∈ steps) : False := by
  obtain ⟨i, j, hi, hy, hj, hxj, hyj, huj⟩ := (by decide +kernel : ∀ r ∈ steps,
    ∃ i j : ZMod 8, i ∈ model ∧ r-i ∈ model ∧ j ∈ model ∧ i+j ∈ model ∧
      r-i+j ∈ model ∧ r+j ∈ model) _ he
  have hb : 4 * dens (pull ψ model \ A) < 1 / Fintype.card (ZMod 8) := by
    rw [ZMod.card]; push_cast; linarith
  obtain ⟨x, hx, h₁, h₂⟩ := pick_two hf i (f := id) (g := fun x => u-x) bijective_id
    (Equiv.subLeft u).bijective (M := pull ψ model \ A) (by linarith [dens0 (pull ψ model \ A)])
  obtain ⟨z, hz, h₃, h₄, h₅, h₆⟩ := pick_four hf j x (u-x) u hb
  rw [show id x = x by rfl] at h₁
  exact h x (u-x) z (fill h₁ (by rwa [hx])) (fill h₂ (by rwa [map_sub, hx]))
    (fill h₃ (by rwa [hz])) (by rwa [add_sub_cancel]) (fill h₄ (by rwa [map_add, hx, hz]))
    (fill h₅ (by rwa [map_add, map_sub, hx, hz]))
    (by rw [add_sub_cancel]; exact fill h₆ (by rwa [map_add, hz]))

theorem rigidity (h : CubeFree A) (s : Small G) (ht : ¬ 3 ∣ Nat.card G)
    (hd : 624/1000 ≤ dens A) : 8 ∣ Nat.card G ∧ A ⊆ extremal G := by
  obtain ⟨hs, hf⟩ := high_odd h s ht hd
  have hn := no_octuples hs s hf
  have he := eight_dvd hf hn
  have hm := missing_model hs s hf hn he hd
  obtain ⟨ψ, hψ⟩ := mod_eight s he
  rw [mod_model s hψ] at hm ⊢
  refine ⟨he, fun x hx => mem_pull.mpr ?_⟩
  have hz : ψ x ≠ 0 := by
    have hh := hn _ hx
    rwa [s.dyadic_ker (n := 8) (k := 3) rfl hψ, AddMonoidHom.mem_ker] at hh
  exact (by decide : ∀ i : ZMod 8, i ≠ 0 → i ∉ steps → i ∈ model) _ hz
    (exclude_step hψ h hm hx)

theorem construction (s : Small G) (he : 8 ∣ Nat.card G) :
    CubeFree (extremal G) ∧ dens (extremal G) = 5/8 := by
  obtain ⟨ψ, hψ⟩ := mod_eight s he
  rw [mod_model s hψ, pull_zmod hψ, show #model = 5 by decide]
  exact ⟨model_free.pullback ψ, by norm_num⟩

end GroupCubes
