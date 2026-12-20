module
public import WindowForcing.Tools

@[expose] public section
noncomputable section
open Finset MeasureTheory
open scoped Classical
namespace WindowForcing
variable {N H D M b s v x y z u' d a n m p : ℕ} {V : Finset ℕ}

lemma toggle (h : 0 < a) : (2 * a).factorization 2 = 1 + a.factorization 2 := by
  rw [Nat.factorization_mul (by decide) h.ne', add_apply,
    Nat.prime_two.factorization_self]

def bases (n : ℕ) := (Ioc 0 (n / 2)).filter fun a => ¬ a.factorization 2 % 2 = 1

lemma base_info (h : a ∈ bases n) :
    (0 < a ∧ a ≤ n / 2) ∧ a.factorization 2 % 2 ≠ 1 := by
  simpa [bases] using h

lemma matched (n : ℕ) : (bases n).card = T n := by
  unfold T
  apply card_bij (fun a _ => 2 * a)
  · intro a ha
    obtain ⟨⟨l, r⟩, e⟩ := base_info ha
    exact mem_filter.mpr ⟨mem_Ioc.mpr (by omega), by rw [toggle l]; omega⟩
  · intro a _ b _ e
    omega
  · intro v hv
    obtain ⟨g, e⟩ := mem_filter.mp hv
    obtain ⟨l, r⟩ := mem_Ioc.mp g
    obtain ⟨a, rfl⟩ := Nat.dvd_of_factorization_pos (show v.factorization 2 ≠ 0 by omega)
    rw [toggle (by omega)] at e
    exact ⟨a, mem_filter.mpr ⟨mem_Ioc.mpr (by omega), by omega⟩, rfl⟩

lemma optimal (n : ℕ) : Covers (oddVal n) n := by
  intro a ha h
  obtain ⟨l, r⟩ := mem_Ioc.mp ha
  by_cases e : a.factorization 2 % 2 = 1
  · exact h.1 (mem_filter.mpr ⟨mem_Ioc.mpr (by omega), e⟩)
  · exact h.2 (mem_filter.mpr ⟨mem_Ioc.mpr (by omega), by rw [toggle l]; omega⟩)

lemma cover_min (h : Covers V n) : T n ≤ low V n := by
  rw [← matched, low]
  apply card_le_card_of_injOn (fun a => if a ∈ V then a else 2 * a)
  · intro a ha
    obtain ⟨⟨l, r⟩, _⟩ := base_info ha
    dsimp only
    split
    · exact mem_inter.mpr ⟨by assumption, mem_Ioc.mpr (by omega)⟩
    · exact mem_inter.mpr ⟨by by_contra g; exact h a (mem_Ioc.mpr ⟨l, r⟩) ⟨by assumption, g⟩,
        mem_Ioc.mpr (by omega)⟩
  · intro a ha b hb e
    obtain ⟨⟨l, _⟩, u⟩ := base_info ha
    obtain ⟨⟨r, _⟩, v⟩ := base_info hb
    have := toggle l
    have := toggle r
    dsimp only at e
    split_ifs at e
    · exact e
    · subst a; omega
    · subst b; omega
    · omega

lemma cover_error (V : Finset ℕ) (n : ℕ) : T n ≤ low V n + (holes V (n / 2)).card := by
  have h : Covers (V ∪ holes V (n / 2)) n := by
    intro a ha e
    have g : gap V a := ⟨fun t => e.1 (mem_union_left _ t), fun t => e.2 (mem_union_left _ t)⟩
    exact e.1 (mem_union_right _ (mem_filter.mpr ⟨ha, g⟩))
  apply (cover_min h).trans
  unfold low
  rw [union_inter_distrib_right]
  exact (card_union_le ..).trans (Nat.add_le_add_left (card_le_card inter_subset_left) _)

lemma recursion (n : ℕ) : T n + T (n / 2) = n / 2 := by
  rw [← matched n, add_comm]
  unfold T oddVal bases
  rw [card_filter_add_card_filter_not, Nat.card_Ioc, Nat.sub_zero]

lemma digits (n : ℕ) :
    2 * n ≤ 6 * T n + Nat.log 2 n + 2 ∧ 6 * T n ≤ 2 * n + Nat.log 2 n + 1 := by
  induction n using Nat.strong_induction_on with
  | ind n ih =>
    have e := recursion n
    by_cases hn : 2 ≤ n
    · have l := Nat.le_log_of_pow_le (b := 2) (x := 1) (by decide) (by simpa using hn)
      have i := ih (n / 2) (by omega)
      rw [Nat.log_div_base] at i
      omega
    · omega

lemma third (n : ℕ) :
    (n : ℝ) / 3 - (↑(Nat.log 2 n) + 1) / 4 - 2 / 3 ≤ T n := by
  have e : 2 * (n : ℝ) ≤ 6 * T n + (Nat.log 2 n : ℝ) + 2 := by exact_mod_cast (digits n).1
  linarith [Nat.cast_nonneg (α := ℝ) (Nat.log 2 n)]
