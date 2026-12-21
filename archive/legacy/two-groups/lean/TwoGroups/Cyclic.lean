module

public import TwoGroups.Bounds

public section
open Finset
namespace TwoGroups

/-- In a cyclic 2-group, every element outside the index-two subgroup
has strictly larger order than every element inside. -/
theorem order_prefix {G : Type*} [Group G] [Fintype G] [DecidableEq G] [IsCyclic G]
    (n : ℕ) (size : Fintype.card G = 2^n) (A : Finset G) (h : Initial orderOf A) :
    schur A = maximum A.card := by
  classical
  induction n generalizing G with
  | zero => exact trivial_max (by simpa using size) A
  | succ n ih =>
    obtain ⟨L,card,idx⟩ := half_group size
    have small : Fintype.card L = 2^n := by rwa [← Nat.card_eq_fintype_card]
    refine layer_step size small (inclusion L) (by intros; rfl) (coset_mul L idx)
      orderOf ?_ ?_ A h
    · intro x out y
      rw [mem_inclusion] at out
      change orderOf (y : G) < orderOf x
      rw [Subgroup.orderOf_coe]
      have hy := Nat.le_of_dvd Nat.card_pos (orderOf_dvd_natCard y)
      rw [card] at hy
      obtain ⟨k,_,hk⟩ := (Nat.dvd_prime_pow Nat.prime_two).mp
        (show orderOf x ∣ 2^(n+1) by rw [← size]; exact orderOf_dvd_card)
      have large : n < k := by
        by_contra! le
        apply out
        apply Subgroup.zpowers_le.mp
        rw [IsCyclic.subgroup_le_iff_card_dvd, Nat.card_zpowers, hk, card]
        exact pow_dvd_pow _ le
      rw [hk]
      exact hy.trans_lt (Nat.pow_lt_pow_right (by decide) large)
    · intro B hb
      have e : orderOf ∘ inclusion L = (orderOf : L → ℕ) := funext Subgroup.orderOf_coe
      rw [e] at hb
      exact ih small B hb

theorem all_centered {n : ℕ} (A : Finset (ZMod (2^n))) (h : Centered (n := n) A) :
    additiveSchur A = minimum (2^n) A.card := by
  let B : Finset (Multiplicative (ZMod (2^n))) := A
  have size : Fintype.card (Multiplicative (ZMod (2^n))) = 2^n := by
    rw [Fintype.card_multiplicative, ZMod.card]
  have init : Initial orderOf Bᶜ := by
    intro x hx y lt
    rw [mem_compl] at hx ⊢
    exact fun hy => hx (h y.toAdd hy x.toAdd lt)
  have eq := minimum_of_maximum B (order_prefix n size Bᶜ init)
  rw [size] at eq
  exact eq

theorem prefix_spec (n a : ℕ) (ha : a ≤ 2^n) :
    (centered n a).card = a ∧ Centered (n := n) (centered n a) := by
  let inst := layerOrder n
  let s : Finset (ZMod (2^n)) := univ
  let l := s.sort (· ≤ ·)
  change (l.take a).toFinset.card = a ∧ Centered (n := n) (l.take a).toFinset
  constructor
  · have nodup : (l.take a).Nodup := (List.take_sublist a l).nodup (s.sort_nodup _)
    rw [List.toFinset_card_of_nodup nodup, List.length_take]
    have len : l.length = 2^n := by rw [show l = s.sort (· ≤ ·) from rfl,
      length_sort, show s = univ from rfl, card_univ, ZMod.card]
    rw [len,min_eq_left ha]
  · intro x hx y lt
    rw [List.mem_toFinset] at hx ⊢
    have hy : y ∈ l.take a ++ l.drop a := by
      rw [List.take_append_drop]
      exact (mem_sort _).mpr (mem_univ _)
    rcases List.mem_append.mp hy with yes | no
    · exact yes
    · have p : (l.take a ++ l.drop a).Pairwise (· ≤ ·) := by
        rw [List.take_append_drop]
        exact pairwise_sort _ _
      have yx : y < x := Prod.Lex.left y.val x.val lt
      exact (yx.not_ge (p.rel_of_mem_append hx no)).elim

/-- The first size beyond half. When N = 4, the complement has size one. -/
theorem just_over (n : ℕ) : minimum (2^(n+2)) (2^(n+1)+1) = 3 * (2 : ℤ)^(n+1) := by
  cases n with
  | zero => decide
  | succ m =>
    have h : 1 < 2^(m+1) := Nat.one_lt_two_pow (by omega)
    have e : 2^(m+1+2) - (2^(m+1+1) + 1) = 2^(m+1+1) - 1 := by
      rw [pow_succ 2 (m+1+1)]
      omega
    have lo : 2^(m+1) < 2^(m+1+1) - 1 := by rw [pow_succ 2 (m+1)]; omega
    have pos : 1 ≤ 2^(m+1+1) := by omega
    simp only [minimum, maximum, e, show 2^(m+1+1)-1 ≠ 0 by omega,
      ↓reduceIte, ceiling_eq lo (Nat.sub_le _ _), Nat.sub_sub_self pos,
      cubic, Nat.cast_sub pos, Nat.cast_add, Nat.cast_pow, Nat.cast_ofNat, Nat.cast_one]
    ring

/-- GCD with the modulus is the power of two labeling a layer, with zero last. -/
theorem layer_iff (n : ℕ) (A : Finset (ZMod (2^n))) :
    Centered (n := n) A ↔
      ∀ x ∈ A, ∀ y : ZMod (2^n), Nat.gcd (2^n) y.val < Nat.gcd (2^n) x.val → y ∈ A := by
  have ord (x : ZMod (2^n)) : addOrderOf x = 2^n / Nat.gcd (2^n) x.val := by
    simpa using ZMod.addOrderOf_coe x.val (by positivity : 2^n ≠ 0)
  simp only [Centered, ord, Nat.div_lt_div_left (by positivity : 2^n ≠ 0)
    (Nat.gcd_dvd_left _ _) (Nat.gcd_dvd_left _ _)]

end TwoGroups
