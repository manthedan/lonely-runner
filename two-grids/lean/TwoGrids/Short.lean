module

public import TwoGrids.Ranks

/-! Short sieves on a progression of stride one or two. -/
@[expose] public section

open Finset

namespace TwoGrids.Sieve

variable {p d t x : ℕ} {s : Finset ℕ}

theorem different_blocks (hc : p.Coprime d) (hp : 0 < p) {i j : ℕ}
    (hi : p ∣ x + d*i) (hj : p ∣ x + d*j) (lt : i < j) : i / p < j / p := by
  have h : p ∣ d * (j-i) := by
    rw [Nat.mul_sub_left_distrib, ← Nat.add_sub_add_left x (d*j) (d*i)]
    exact Nat.dvd_sub hj hi
  have hle := Nat.le_of_dvd (by omega : 0 < j-i) (hc.dvd_of_dvd_mul_left h)
  apply (Nat.le_div_iff_mul_le hp).mpr
  rw [Nat.succ_mul]
  have := Nat.div_mul_le_self i p
  omega

theorem strike_bound (hc : p.Coprime d) (hp : 0 < p) (x t : ℕ) :
    #{i ∈ range t | p ∣ x + d*i} ≤ (t-1)/p+1 := by
  apply le_trans _ (card_range ((t-1)/p+1)).le
  apply card_le_card_of_injOn (fun i => i / p)
  · intro i hi
    have hl := mem_range.mp (mem_filter.mp hi).1
    exact mem_range.mpr (Nat.lt_succ_of_le (Nat.div_le_div_right (show i ≤ t-1 by omega)))
  · intro i hi j hj e
    have ii := (mem_filter.mp hi).2
    have jj := (mem_filter.mp hj).2
    exact le_antisymm (le_of_not_gt fun h => (different_blocks hc hp jj ii h).ne e.symm)
      (le_of_not_gt fun h => (different_blocks hc hp ii jj h).ne e)

/-- Sum of worst-case strike counts for w distinct odd primes in t trials. -/
def cost (t : ℕ) : ℕ → ℕ
  | 0 => 0
  | w+1 => (t-1)/primeBound (w+1) + 1 + cost t w

theorem cost_bound (hs : Primes s) (h2 : 2 ∉ s) (t : ℕ) :
    ∑ p ∈ s, ((t-1)/p+1) ≤ cost t s.card := by
  induction s using Finset.induction_on_max with
  | empty => simp [cost]
  | insert p s lt ih =>
    have h : p ∉ s := fun e => (lt _ e).false
    have hp := hs p (mem_insert_self ..)
    simp only [mem_insert, not_or] at h2
    have e := odd_rank_lower hp hs.sub lt h2.2 (lt_of_le_of_ne hp.two_le h2.1)
    have pos : 0 < primeBound (s.card+1) := by unfold primeBound; split <;> decide
    rw [sum_insert h, card_insert_of_notMem h, cost]
    exact Nat.add_le_add (Nat.add_le_add_right (Nat.div_le_div_left e pos) _)
      (ih hs.sub h2.2)

theorem find_free (hs : Primes s) (h2 : 2 ∉ s) (hd : d = 1 ∨ d = 2)
    (h : cost t s.card < t) (x : ℕ) :
    ∃ i < t, ∀ p ∈ s, ¬p ∣ x + d*i := by
  by_contra! bad
  let F := fun p : ℕ => (range t).filter (fun i => p ∣ x + d*i)
  have sub : range t ⊆ s.biUnion F := by
    intro i hi
    obtain ⟨p,hp,he⟩ := bad i (mem_range.mp hi)
    exact mem_biUnion.mpr ⟨p,hp,mem_filter.mpr ⟨hi,he⟩⟩
  apply h.not_ge
  calc
    t = #(range t) := (card_range t).symm
    _ ≤ _ := card_le_card sub
    _ ≤ ∑ p ∈ s, #(F p) := card_biUnion_le
    _ ≤ ∑ p ∈ s, ((t-1)/p+1) := by
      apply sum_le_sum
      intro p hp
      have pr := hs p hp
      apply strike_bound _ pr.pos
      rcases hd with rfl | rfl
      · exact Nat.coprime_one_right _
      · apply pr.coprime_iff_not_dvd.mpr
        intro dv
        have := Nat.le_of_dvd (by decide : 0 < 2) dv
        have := pr.two_le
        exact h2 (by rwa [show 2 = p by omega])
    _ ≤ _ := cost_bound hs h2 t

/-- Sufficient interval lengths for zero through seven distinct prime factors. -/
def width : ℕ → ℕ
  | 0 => 1
  | 1 => 2
  | 2 => 4
  | 3 => 6
  | 4 => 10
  | 5 => 18
  | 6 => 36
  | _ => 63

theorem trials (w : ℕ) (hw : w ≤ 7) :
    (∃ t ≤ width w, cost t w < t) ∧
    (0 < w → ∃ t, 2*t ≤ width w ∧ cost t (w-1) < t) := by
  interval_cases w
  · exact ⟨⟨1,by decide⟩,by omega⟩
  · exact ⟨⟨2,by decide⟩,fun _ => ⟨1,by decide⟩⟩
  · exact ⟨⟨3,by decide⟩,fun _ => ⟨2,by decide⟩⟩
  · exact ⟨⟨5,by decide⟩,fun _ => ⟨3,by decide⟩⟩
  · exact ⟨⟨9,by decide⟩,fun _ => ⟨5,by decide⟩⟩
  · exact ⟨⟨18,by decide⟩,fun _ => ⟨9,by decide⟩⟩
  · exact ⟨⟨30,by decide⟩,fun _ => ⟨18,by decide⟩⟩
  · exact ⟨⟨63,by decide⟩,fun _ => ⟨30,by decide⟩⟩

theorem short_sieve {u m D : ℕ} (hu : 0 < u) (hw : u.primeFactors.card ≤ 7)
    (hl : m + width u.primeFactors.card ≤ D) :
    ∃ q, m < q ∧ q ≤ D ∧ q.Coprime u := by
  have hp := factor_primes u
  obtain ⟨hodd,heven⟩ := trials _ hw
  by_cases h2 : 2 ∈ u.primeFactors
  · obtain ⟨t,ht,he⟩ := heven (card_pos.mpr ⟨2,h2⟩)
    have pr : Primes (u.primeFactors.erase 2) := fun _ h => hp _ (mem_of_mem_erase h)
    rw [← card_erase_of_mem h2] at he
    obtain ⟨x, xl, xu, xo⟩ : ∃ x, m < x ∧ x ≤ m+2 ∧ ¬2 ∣ x := by
      by_cases e : 2 ∣ m
      · exact ⟨m+1,by omega⟩
      · exact ⟨m+2,by omega⟩
    obtain ⟨i,hi,good⟩ := find_free pr (notMem_erase _ _) (Or.inr rfl) he x
    refine ⟨x+2*i,by omega,by omega,coprime_of_free hu ?_⟩
    intro p h
    by_cases e : p = 2
    · subst p; omega
    exact good _ (mem_erase.mpr ⟨e,h⟩)
  · obtain ⟨t,ht,he⟩ := hodd
    obtain ⟨i,hi,good⟩ := find_free hp h2 (Or.inl rfl) he (m+1)
    exact ⟨_,by omega,by omega,coprime_of_free hu good⟩

end TwoGrids.Sieve
