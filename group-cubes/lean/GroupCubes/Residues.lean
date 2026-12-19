module

public import GroupCubes.Support

/-! Finite certificates for the two remaining link quotients and the sharp construction. -/
@[expose] public section
namespace GroupCubes
open Finset

def evens : Finset (ZMod 8) := {0, 2, 4, 6}
def fours : Finset (ZMod 8) := {0, 4}
def steps : Finset (ZMod 8) := {2, 6}
def model : Finset (ZMod 8) := {1, 3, 4, 5, 7}

lemma five_test {S : Finset (ZMod 5)} (h : SF S) (hc : #S = 2) :
    ∀ i : ZMod 5, i ≠ 0 → i ∉ S → (2:ℕ) • i ∈ S ∧ (3:ℕ) • i ∈ S := by
  obtain ⟨a, b, hab, rfl⟩ := card_eq_two.mp hc
  have ha : a ∈ ({a, b} : Finset (ZMod 5)) := by simp
  have hb : b ∈ ({a, b} : Finset (ZMod 5)) := by simp
  exact (by decide : ∀ a b : ZMod 5, a ≠ b → a+a ∉ ({a, b} : Finset _) →
    b+b ∉ ({a, b} : Finset _) → ∀ i : ZMod 5, i ≠ 0 → i ∉ ({a, b} : Finset _) →
    (2:ℕ) • i ∈ ({a, b} : Finset _) ∧ (3:ℕ) • i ∈ ({a, b} : Finset _))
    a b hab (h a ha a ha) (h b hb b hb)

set_option maxHeartbeats 2000000 in
private lemma eight_test_raw :
    ∀ a b c : ZMod 8, a ≠ b → a ≠ c → b ≠ c → a ∈ evens →
    let T : Finset (ZMod 8) := {a, b, c}
    a+a ∉ T → b+b ∉ T → c+c ∉ T → a+b ∉ T → a+c ∉ T → b+c ∉ T →
    T = {1, 4, 7} ∨ T = {3, 4, 5} := by decide +kernel

lemma eight_test {S : Finset (ZMod 8)} (h : SF S) (hc : #S = 3)
    (he : ∃ i ∈ S, i ∈ evens) : S = {1, 4, 7} ∨ S = {3, 4, 5} := by
  obtain ⟨a, ha, hae⟩ := he
  obtain ⟨b, c, hbc, heq⟩ := card_eq_two.mp
    (show #(S.erase a) = 2 by rw [card_erase_of_mem ha, hc])
  have hb : b ∈ S.erase a := by simp [heq]
  have hd : c ∈ S.erase a := by simp [heq]
  obtain ⟨hba, hb'⟩ := mem_erase.mp hb
  obtain ⟨hca, hc'⟩ := mem_erase.mp hd
  have e : S = {a, b, c} := by rw [← heq, insert_erase ha]
  subst S
  exact eight_test_raw a b c hba.symm hca.symm hbc hae (h _ ha _ ha) (h _ hb' _ hb')
    (h _ hc' _ hc') (h _ ha _ hb') (h _ ha _ hc') (h _ hb' _ hc')

lemma odd_steps {S : Finset (ZMod 8)} (h : S = {1, 4, 7} ∨ S = {3, 4, 5}) :
    #(S \ evens) = 2 ∧ ∀ u ∈ steps, ∀ x : ZMod 8, x ∉ evens → x ∉ S →
      (x+u ∈ S ∧ x+u+u ∈ S) ∨ (x-u ∈ S ∧ x-u-u ∈ S) := by
  rcases h with rfl | rfl <;> decide +kernel

set_option maxHeartbeats 2000000 in
lemma model_free : CubeFree model := by
  unfold CubeFree
  decide +kernel

end GroupCubes
