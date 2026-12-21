module

public import GroupCubes.OtherModels

/-! Extend a partially additive function from a dense domain.
Four translates have a common good point, so each difference is well-defined. -/
@[expose] public section
noncomputable section
namespace GroupCubes
open Finset Function
open scoped Classical

variable {G Q : Type*} [AddCommGroup G] [AddCommGroup Q] [Fintype G] {W : Finset G}

lemma common_good (h : 3/4 < dens W) (x y z : G) :
    ∃ w ∈ W, x+w ∈ W ∧ y+w ∈ W ∧ z+w ∈ W := by
  have hf : Surjective (0 : G →+ ZMod 1) := fun _ => ⟨0, Subsingleton.elim ..⟩
  obtain ⟨w, _, hw, h₁, h₂, h₃⟩ := pick_four hf 0 x y z (M := Wᶜ) (by
    rw [compl_dens, ZMod.card]; push_cast; linarith)
  exact ⟨w, by simpa using hw, by simpa using h₁, by simpa using h₂, by simpa using h₃⟩

lemma repair (h : 3/4 < dens W) (f : G → Q)
    (ha : ∀ x ∈ W, ∀ y ∈ W, x+y ∈ W → f (x+y) = f x + f y) :
    ∃ φ : G →+ Q, ∀ x ∈ W, φ x = f x := by
  have pair (x : G) : ∃ y ∈ W, x+y ∈ W := by
    obtain ⟨y, hy, hxy, _⟩ := common_good h x 0 0
    exact ⟨y, hy, hxy⟩
  choose y hy hxy using pair
  let d := fun x => f (x+y x) - f (y x)
  have stable (x v : G) (hv : v ∈ W) (hxv : x+v ∈ W) :
      d x = f (x+v) - f v := by
    obtain ⟨w, hw, hxw, hwy, hwv⟩ := common_good h x (-(y x)) (-v)
    have via (u : G) (hu : u ∈ W) (hxu : x+u ∈ W) (hwu : -u+w ∈ W) :
        f (x+u) - f u = f (x+w) - f w := by
      have e₁ := ha _ hu _ hwu (by simpa using hw)
      have e₂ := ha _ hxu _ hwu (by simpa [add_assoc] using hxw)
      rw [add_neg_cancel_left] at e₁
      rw [add_assoc, add_neg_cancel_left] at e₂
      rw [e₂, e₁]
      abel
    exact (via _ (hy x) (hxy x) hwy).trans (via v hv hxv hwv).symm
  have hadd (x v : G) : d (x+v) = d x + d v := by
    obtain ⟨w, hw, hvw, hxw, _⟩ := common_good h v (x+v) 0
    rw [stable (x+v) w hw hxw, stable v w hw hvw, stable x (v+w) hvw (by rwa [← add_assoc]),
      add_assoc x]
    abel
  refine ⟨⟨⟨d, by simp [d]⟩, hadd⟩, ?_⟩
  intro x hx
  change f (x+y x) - f (y x) = f x
  rw [ha _ hx _ (hy x) (hxy x), add_sub_cancel_right]

end GroupCubes
