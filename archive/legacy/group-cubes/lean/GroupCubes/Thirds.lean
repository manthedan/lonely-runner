module

public import GroupCubes.Patterns

/-! Stability within 1/1000 of two thirds. -/
@[expose] public section
noncomputable section
namespace GroupCubes
open Finset Function
open scoped Classical
variable {G : Type*} [AddCommGroup G] {A : Finset G} {u : G}

/-- If the three phases violate addition, shifting the first two generators
by at most two steps gives a cube. -/
lemma phases_add (h : CubeFree A) (hu : u ∈ A) (h₂ : (2:ℕ) • u ∈ A)
    {x y : G} {a b c : ZMod 3} (hx : Pattern A u x a) (hy : Pattern A u y b)
    (hz : Pattern A u (x+y) c) : c = a+b := by
  by_contra he
  let d := a+b-c
  have hn : d ≠ 0 := sub_ne_zero.mpr (Ne.symm he)
  have hd : d+d ≠ 0 := (by decide : ∀ v : ZMod 3, v ≠ 0 → v+v ≠ 0) d hn
  let i := (d-a).val
  let j := (d-b).val
  let k := d.val
  have hi : i < 3 := ZMod.val_lt _
  have hj : j < 3 := ZMod.val_lt _
  have hk : k < 3 := ZMod.val_lt _
  have hku : k • u ∈ A := by
    rcases (by decide : ∀ v : ZMod 3, v ≠ 0 → v.val = 1 ∨ v.val = 2) d hn with e|e
    · simpa [k, e]
    · simpa [k, e]
  have ea : a + i = d := by simp [i]
  have eb : b + j = d := by simp [j]
  have ec : c + ↑(i+j) = d := by
    rw [Nat.cast_add]
    simp only [i, j, ZMod.natCast_zmod_val]
    unfold d
    abel
  have ek : (k : ZMod 3) = d := ZMod.natCast_zmod_val _
  apply h (x+i • u) (y+j • u) (k • u) ((hx i (by omega)).mpr (by rwa [ea]))
    ((hy j (by omega)).mpr (by rwa [eb])) hku
  · rw [add_add_add_comm, ← add_smul]
    exact (hz _ (by omega)).mpr (by rwa [ec])
  · rw [add_assoc, ← add_smul]
    exact (hx _ (by omega)).mpr (by rwa [Nat.cast_add, ← add_assoc, ea, ek])
  · rw [add_assoc, ← add_smul]
    exact (hy _ (by omega)).mpr (by rwa [Nat.cast_add, ← add_assoc, eb, ek])
  · rw [add_add_add_comm x, ← add_smul, add_assoc (x+y), ← add_smul]
    exact (hz _ (by omega)).mpr (by rwa [Nat.cast_add, ← add_assoc, ec, ek])

variable [Fintype G]

lemma step_exists (s : Small G) (h : CubeFree A) (hd : 1997/3000 ≤ dens A) :
    ∃ x ∈ A, (2:ℕ) • x ∈ A := by
  by_contra! hn
  have he := no_double hn
  obtain ⟨a, ha⟩ := odd_exists (show layer A 2 < dens A by linarith)
  have hb := slice_odd s ha A
  unfold oddDens at hb
  have hs := sf_slice h (show 3/4 < dens (slice A a) by linarith)
  have ht := hs.even_slice
  have hu := ht.half
  rw [slice_zero, slice_layer] at hu
  have hp := avg_le (fun x => avoid_two (hn (a+(2:ℕ) • x)))
  rw [avg_add, s.odd_hit ha, s.odd_shift ha (fun y => hit A ((2:ℕ) • y))] at hp
  have eq : avg (fun x => hit A ((2:ℕ) • (2:ℕ) • x)) = layer A 4 :=
    avg_congr fun x => by rw [← mul_smul]; rfl
  rw [eq] at hp
  have hc := s.layer_ge A
  unfold oddDens layer dens at *
  linarith

lemma phase_map (s : Small G) (h : CubeFree A) (hd : 1997/3000 ≤ dens A) :
    ∃ φ : G →+ ZMod 3, Surjective φ ∧ dens (nonzero φ \ A) ≤ 15/1000 := by
  obtain ⟨u, hu, h₂⟩ := step_exists s h hd
  have hg := good_size h hu h₂ hd
  have hp (x : G) : ∃ c, x ∈ good A u → Pattern A u x c := by
    by_cases hx : x ∈ good A u
    · obtain ⟨c, hc⟩ := mem_good.mp hx
      exact ⟨c, fun _ => hc⟩
    exact ⟨0, fun e => (hx e).elim⟩
  choose f hf using hp
  obtain ⟨φ, he⟩ := repair (show 3/4 < dens (good A u) by linarith) f
    (fun x hx y hy hz => phases_add h hu h₂ (hf x hx) (hf y hy) (hf _ hz))
  have hh (x : G) (hx : x ∈ good A u) : x ∈ A ↔ φ x ≠ 0 := by
    rw [he _ hx]
    simpa using hf x hx 0 (by decide)
  have hc := compl_dens (good A u)
  have hn : ∃ x : G, φ x ≠ 0 := by
    by_contra! ht
    have hi : A ⊆ (good A u)ᶜ := fun x hx => mem_compl.mpr fun h' =>
      (hh _ h').mp hx (ht x)
    linarith [dens_mono hi]
  obtain ⟨x, hx⟩ := hn
  have hs : Surjective φ := by
    intro i
    rcases (by decide : ∀ v : ZMod 3, v ≠ 0 → ∀ w : ZMod 3, w = 0 ∨ w = v ∨ w = v+v)
      _ hx i with e | e | e
    · exact ⟨0, (map_zero _).trans e.symm⟩
    · exact ⟨x, e.symm⟩
    · exact ⟨x+x, (map_add ..).trans e.symm⟩
  have hi : nonzero φ \ A ⊆ (good A u)ᶜ := by
    intro y hy
    obtain ⟨h₁, h₂'⟩ := mem_sdiff.mp hy
    exact mem_compl.mpr fun hw => h₂' ((hh _ hw).mpr (mem_nonzero.mp h₁))
  exact ⟨φ, hs, by linarith [dens_mono hi]⟩

lemma thirds_stability (s : Small G) (h : CubeFree A) (hd : 1997/3000 ≤ dens A) :
    ∃ φ : G →+ ZMod 3, Surjective φ ∧ A ⊆ nonzero φ := by
  obtain ⟨φ, hf, hm⟩ := phase_map s h hd
  let M := nonzero φ \ A
  have hb : 4 * dens M < 1 / Fintype.card (ZMod 3) := by
    rw [ZMod.card]; push_cast; unfold M; linarith
  have fill' {x : G} (hx : x ∉ M) (he : φ x ≠ 0) : x ∈ A :=
    by_contra fun hn => hx (mem_sdiff.mpr ⟨mem_nonzero.mpr he, hn⟩)
  refine ⟨φ, hf, ?_⟩
  intro x hx
  rw [mem_nonzero]
  intro he
  obtain ⟨y, hy, h₂, h₃⟩ := pick_two hf 1 bijective_id (Equiv.addLeft x).bijective
    (M := M) (by linarith [dens0 M])
  obtain ⟨z, hz, h₄, h₅, h₆, h₇⟩ := pick_four hf 1 x y (x+y) hb
  change y ∉ M at h₂
  change x+y ∉ M at h₃
  apply h x y z hx (fill' h₂ _) (fill' h₄ _) (fill' h₃ _)
    (fill' h₅ _) (fill' h₆ _) (fill' h₇ _)
  all_goals simp only [map_add, he, hy, hz]; decide

end GroupCubes
