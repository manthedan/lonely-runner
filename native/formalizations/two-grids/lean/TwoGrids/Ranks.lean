module

public import TwoGrids.Basic
public import Mathlib.Data.Finset.Max
public import Mathlib.Data.Nat.Factorization.Basic

/-! Lower bounds for distinct primes in increasing order. -/
@[expose] public section

open Finset

namespace TwoGrids.Sieve

/-- A lower bound for the prime of zero-based rank i. The bound stays at 19 after rank seven. -/
def primeBound : ℕ → ℕ
  | 0 => 2
  | 1 => 3
  | 2 => 5
  | 3 => 7
  | 4 => 11
  | 5 => 13
  | 6 => 17
  | _ => 19

def Primes (s : Finset ℕ) : Prop := ∀ p ∈ s, Nat.Prime p

variable {s : Finset ℕ} {p : ℕ}

theorem Primes.sub (h : Primes (insert p s)) : Primes s :=
  fun _ hq => h _ (mem_insert_of_mem hq)

theorem rank_lower (hp : p.Prime) (hs : Primes s) (lt : ∀ q ∈ s, q < p) : primeBound s.card ≤ p := by
  by_contra! bad
  have e : insert p s ⊆ (range (primeBound s.card)).filter Nat.Prime := by
    intro q hq
    rcases mem_insert.mp hq with rfl | hq
    · exact mem_filter.mpr ⟨mem_range.mpr bad, hp⟩
    exact mem_filter.mpr ⟨mem_range.mpr ((lt q hq).trans bad), hs q hq⟩
  have h := card_le_card e
  rw [card_insert_of_notMem (show p ∉ s from fun he => (lt _ he).false)] at h
  generalize s.card = w at h
  by_cases hw : w ≤ 6
  · interval_cases w <;> revert h <;> decide
  · have eq : primeBound w = 19 := by unfold primeBound; split <;> omega
    rw [eq] at h
    have : ((range 19).filter Nat.Prime).card = 7 := by decide
    omega

theorem odd_rank_lower (hpr : p.Prime) (hs : Primes s) (lt : ∀ q ∈ s, q < p)
    (h2 : 2 ∉ s) (hp : 2 < p) : primeBound (s.card+1) ≤ p := by
  rw [← card_insert_of_notMem h2]
  apply rank_lower hpr
  · intro q hq
    rcases mem_insert.mp hq with rfl | h
    · exact Nat.prime_two
    · exact hs q h
  · intro q hq
    rcases mem_insert.mp hq with rfl | h
    · exact hp
    · exact lt _ h

/-- Product of the rank bounds, exact through the first eight primes. -/
def primorial : ℕ → ℕ
  | 0 => 1
  | n+1 => primeBound n * primorial n

theorem primorial_le (hs : Primes s) : primorial s.card ≤ ∏ p ∈ s, p := by
  induction s using Finset.induction_on_max with
  | empty => simp [primorial]
  | insert p s lt ih =>
    have h : p ∉ s := fun e => (lt p e).false
    rw [card_insert_of_notMem h, primorial, prod_insert h]
    exact Nat.mul_le_mul (rank_lower (hs p (mem_insert_self ..)) hs.sub lt) (ih hs.sub)

theorem factor_primes (u : ℕ) : Primes u.primeFactors :=
  fun _ h => (Nat.mem_primeFactors.mp h).1

theorem primorial_dvd_bound {u : ℕ} (hu : 0 < u) :
    primorial u.primeFactors.card ≤ u :=
  (primorial_le (factor_primes u)).trans (Nat.le_of_dvd hu (Nat.prod_primeFactors_dvd u))

theorem coprime_of_free {u x : ℕ} (hu : 0 < u)
    (hx : ∀ p ∈ u.primeFactors, ¬p ∣ x) : x.Coprime u :=
  Nat.coprime_of_dvd fun p hp hpu hpx => hx p (hp.mem_primeFactors hpx hu.ne') hpu

end TwoGrids.Sieve
