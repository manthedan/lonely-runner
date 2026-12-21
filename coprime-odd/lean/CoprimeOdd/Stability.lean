module

public import CoprimeOdd.Removal

/-! # Transferring stability through symmetric removal

The same quotient works after restoring deleted points. The size error
and the symmetric difference each increase by at most the deletion size.
-/

@[expose] public section
namespace CoprimeOdd
open Finset

private lemma restore_points {n K : ℕ} [NeZero n] {A B : Finset (ZMod n)}
    {ε : ℝ} (hB : B ⊆ A) (hloss : (#(A \ B) : ℝ) ≤ ε / 2 * n)
    (hc : Close B (ε / 2) K) : Close A ε K := by
  obtain ⟨m,hm,ψ,hψ,hmin,hlarge,hdiff,hsize⟩ := hc
  refine ⟨m,hm,ψ,hψ,hmin,hlarge,?_,?_⟩
  · let S := univ.filter (fun x => m < 3 * (ψ x).val ∧ 3 * (ψ x).val < 2 * m)
    have hsub : A \ S ⊆ (A \ B) ∪ (B \ S) := by grind
    have hsub' : S \ A ⊆ S \ B := by grind
    have h₁ : (#(A \ S) : ℝ) ≤ #(A \ B) + (#(B \ S) : ℝ) := by
      exact_mod_cast (card_le_card hsub).trans (card_union_le ..)
    have h₂ : (#(S \ A) : ℝ) ≤ #(S \ B) := Nat.cast_le.mpr (card_le_card hsub')
    change (#(B \ S) : ℝ) + #(S \ B) ≤ ε / 2 * n at hdiff
    change (#(A \ S) : ℝ) + #(S \ A) ≤ ε * n
    linarith
  · have hcard : (#(A \ B) : ℝ) + #B = #A := by
      exact_mod_cast card_sdiff_add_card_eq_card hB
    have hle : (#B : ℝ) ≤ #A := Nat.cast_le.mpr (card_le_card hB)
    rw [abs_le] at hsize ⊢
    constructor <;> linarith

/-- Free-set stability restricted to a family of orders. -/
def StableOn (P : ℕ → Prop) : Prop :=
  ∀ ε : ℝ, 0 < ε → ∀ K : ℕ, ∃ δ : ℝ, 0 < δ ∧ ∃ N : ℕ,
    ∀ (n : ℕ) [NeZero n], N ≤ n → n.Coprime 6 → P n → ∀ A : Finset (ZMod n),
      Symmetric A → Free A → (bound n : ℝ) ≤ A.card + δ * n → Close A ε K

theorem sparse_on {P : ℕ → Prop} (h : StableOn P) :
    ∀ ε : ℝ, 0 < ε → ∀ K : ℕ, ∃ δ : ℝ, 0 < δ ∧ ∃ N : ℕ,
      ∀ (n : ℕ) [NeZero n], N ≤ n → n.Coprime 6 → P n → ∀ A : Finset (ZMod n),
        Symmetric A → ((triples A).card : ℝ) < δ * n^2 →
        (bound n : ℝ) ≤ A.card + δ * n → Close A ε K := by
  intro ε he K
  obtain ⟨δ,hδ,N,hfree⟩ := h (ε / 2) (by positivity) K
  let η := min (δ / 2) (ε / 2)
  obtain ⟨ρ,hρ,M,hrem⟩ := removal η (by unfold η; positivity)
  refine ⟨min ρ (δ / 2), by positivity, max N M, ?_⟩
  intro n inst hn hn6 hp A hs ht hsize
  obtain ⟨hnN,hnM⟩ := max_le_iff.mp hn
  change (#(triples A) : ℝ) < min ρ (δ / 2) * n^2 at ht
  obtain ⟨B,hB,hBs,hBf,hloss⟩ := hrem n hnM A hs
    (ht.trans_le (mul_le_mul_of_nonneg_right (min_le_left ..) (by positivity)))
  have hn' : (0 : ℝ) ≤ n := by positivity
  refine restore_points hB (hloss.trans (mul_le_mul_of_nonneg_right (min_le_right ..) hn')) ?_
  apply hfree n hnN hn6 hp B hBs hBf
  have hcard : (#(A \ B) : ℝ) + #B = #A := by
    exact_mod_cast card_sdiff_add_card_eq_card hB
  have h₁ := hloss.trans (mul_le_mul_of_nonneg_right (min_le_left ..) hn')
  have h₂ := mul_le_mul_of_nonneg_right (min_le_right ρ (δ / 2)) hn'
  linarith

/-- Uniform stability for sets with no primitive sums suffices to
handle symmetric sets with few primitive sums. -/
theorem sparse_of_free (h : Stability false) : Stability true := by
  simpa [Stability] using sparse_on (P := fun _ => True) (by simpa [StableOn,Stability] using h)

end CoprimeOdd
