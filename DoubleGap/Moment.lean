import DoubleGap.Factors
import DoubleGap.ArithEulerLocal

/-!
A finite multiplicative moment. The upper estimate removes one prime at a
time. The full factor of every other prime is unchanged on its multiples.
-/

noncomputable section
namespace LonelyRunner.DoubleGap

def multiplier (q : ℕ → ℕ → ℝ) (J p x : ℕ) : ℝ :=
  1 + ∑ j ∈ Finset.range J, jump q p j * dividesInd (p^(j+1)) x

def moment (q : ℕ → ℕ → ℝ) (J : ℕ) (P : Finset ℕ) (x : ℕ) : ℝ :=
  ∏ p ∈ P, multiplier q J p x

theorem jump_nonneg {q : ℕ → ℕ → ℝ} {p : ℕ} (hp : p.Prime) (hq : ∀ j, 0 ≤ q p j) (j : ℕ) :
    0 ≤ jump q p j := by
  unfold jump rate
  rw [sub_nonneg, Real.exp_le_exp, Finset.sum_range_succ]
  exact mul_le_mul_of_nonneg_left (le_add_of_nonneg_right (hq j))
    (mul_nonneg (by norm_num) (log_prime_nonneg hp))

theorem moment_pos {q : ℕ → ℕ → ℝ} {P : Finset ℕ} (hp : ∀ p ∈ P, p.Prime)
    (hq : ∀ p ∈ P, ∀ j, 0 ≤ q p j) (J x : ℕ) : 0 < moment q J P x :=
  Finset.prod_pos fun p h => add_pos_of_pos_of_nonneg zero_lt_one (Finset.sum_nonneg fun j _ =>
    mul_nonneg (jump_nonneg (hp p h) (hq p h) j) (divides_nonneg _ _))

private theorem moment_invariant {P : Finset ℕ} {p : ℕ} (hp : p.Prime) (hx : p ∉ P)
    (hP : ∀ a ∈ P, a.Prime) (q : ℕ → ℕ → ℝ) (J j y : ℕ) :
    moment q J P (p^(j+1)*y) = moment q J P y := by
  apply Finset.prod_congr rfl
  intro a ha
  have hc := (Nat.coprime_primes (hP a ha) hp).mpr (show a ≠ p from fun h => hx (h ▸ ha))
  unfold multiplier
  congr 1
  apply Finset.sum_congr rfl
  intro i _
  have hd : a^(i+1) ∣ p^(j+1)*y ↔ a^(i+1) ∣ y :=
    ((hc.pow_left (i+1)).pow_right (j+1)).dvd_mul_left
  simp only [dividesInd,hd]

private theorem multiples {m : ℕ} (hm : 0 < m) (X : ℕ) (f : ℕ → ℝ) :
    (∑ x ∈ Finset.Icc 1 X, dividesInd m x * f x) = ∑ y ∈ Finset.Icc 1 (X/m), f (m*y) := by
  simp only [dividesInd, ite_mul, one_mul, zero_mul, ← Finset.sum_filter]
  symm
  apply Finset.sum_bij (fun y _ => m*y)
  · intro y hy
    obtain ⟨hy1,hy2⟩ := Finset.mem_Icc.mp hy
    have ht := (Nat.le_div_iff_mul_le hm).mp hy2
    exact Finset.mem_filter.mpr ⟨Finset.mem_Icc.mpr ⟨Nat.mul_pos hm hy1, by rwa [mul_comm]⟩,dvd_mul_right _ _⟩
  · intro _ _ _ _ h
    exact Nat.mul_left_cancel hm h
  · intro x hx
    obtain ⟨hx,⟨y,rfl⟩⟩ := Finset.mem_filter.mp hx
    obtain ⟨hx1,hx2⟩ := Finset.mem_Icc.mp hx
    refine ⟨y,Finset.mem_Icc.mpr ⟨?_, (Nat.le_div_iff_mul_le hm).mpr (by rwa [mul_comm])⟩,rfl⟩
    exact (Nat.pos_of_mul_pos_left hx1)
  · intro _ _; rfl

theorem moment_sum (q : ℕ → ℕ → ℝ) (J : ℕ) (P : Finset ℕ) (hP : ∀ p ∈ P, p.Prime)
    (hq : ∀ p ∈ P, ∀ j, 0 ≤ q p j ∧ q p j ≤ primeCap p) (X : ℕ) :
    (∑ x ∈ Finset.Icc 1 X, moment q J P x) ≤ X * ∏ p ∈ P, euler q J p := by
  induction P using Finset.induction_on generalizing X with
  | empty => simp [moment,Nat.card_Icc]
  | @insert p P hnp ih =>
    have hp := hP p (Finset.mem_insert_self _ _)
    have hP' : ∀ a ∈ P, a.Prime := fun a ha => hP a (Finset.mem_insert_of_mem ha)
    have hq' : ∀ a ∈ P, ∀ j, 0 ≤ q a j ∧ q a j ≤ primeCap a :=
      fun a ha => hq a (Finset.mem_insert_of_mem ha)
    let C := ∏ a ∈ P, euler q J a
    have hc : 0 ≤ C := Finset.prod_nonneg fun a ha =>
      zero_le_one.trans (LocalEuler.euler_one (hP' a ha) (hq' a ha) J)
    have hbj (j : ℕ) : (∑ x ∈ Finset.Icc 1 X, dividesInd (p^(j+1)) x * moment q J P x) ≤
        (X:ℝ)/(p:ℝ)^(j+1) * C := by
      rw [multiples (pow_pos hp.pos _)]
      simp_rw [moment_invariant hp hnp hP']
      exact (ih hP' hq' (X/p^(j+1))).trans
        (mul_le_mul_of_nonneg_right (by simpa using
          (Nat.cast_div_le (α := ℝ) (m := X) (n := p^(j+1)))) hc)
    have hi (x : ℕ) : moment q J (insert p P) x = moment q J P x +
        ∑ j ∈ Finset.range J, jump q p j * (dividesInd (p^(j+1)) x * moment q J P x) := by
      unfold moment
      rw [Finset.prod_insert hnp]
      unfold multiplier
      rw [add_mul, one_mul, Finset.sum_mul]
      simp only [mul_assoc]
    simp_rw [hi]
    rw [Finset.sum_add_distrib, Finset.sum_comm (t := Finset.range J), Finset.prod_insert hnp]
    have hs : (∑ j ∈ Finset.range J, ∑ x ∈ Finset.Icc 1 X,
        jump q p j * (dividesInd (p^(j+1)) x * moment q J P x)) ≤
        ∑ j ∈ Finset.range J, jump q p j * (X/(p:ℝ)^(j+1) * C) := by
      apply Finset.sum_le_sum
      intro j _
      rw [← Finset.mul_sum]
      exact mul_le_mul_of_nonneg_left (hbj j)
        (jump_nonneg hp (fun i => (hq p (Finset.mem_insert_self _ _) i).1) j)
    apply le_trans (add_le_add (ih hP' hq' X) hs)
    change X*C + _ ≤ X*(euler q J p*C)
    unfold euler
    rw [add_mul, one_mul, mul_add, Finset.sum_mul, Finset.mul_sum]
    apply add_le_add le_rfl
    apply Finset.sum_le_sum
    intro j _
    exact le_of_eq (by ring)

private theorem multiplier_log {p x : ℕ} (hp : p.Prime) (hx : 0 < x) (J : ℕ)
    (q : ℕ → ℕ → ℝ) :
    multiplier q J p x = Real.exp (∑ j ∈ Finset.range J,
      4.5*Real.log p*q p j*dividesInd (p^(j+1)) x) := by
  have hs : (Finset.range J).filter (fun j => p^(j+1) ∣ x) =
      Finset.range (min J (x.factorization p)) := by
    ext j
    simp only [Finset.mem_filter, Finset.mem_range, hp.pow_dvd_iff_le_factorization hx.ne', lt_min_iff]
    omega
  unfold multiplier
  simp only [dividesInd,mul_ite,mul_one,mul_zero,← Finset.sum_filter,hs, jump]
  rw [Finset.sum_range_sub, ← Finset.mul_sum]
  unfold rate
  simp

theorem moment_log {q : ℕ → ℕ → ℝ} {P : Finset ℕ} (hP : ∀ p ∈ P, p.Prime) {x : ℕ}
    (hx : 0 < x) (J : ℕ) : Real.log (moment q J P x) =
      ∑ p ∈ P, ∑ j ∈ Finset.range J, 4.5*Real.log p*q p j*dividesInd (p^(j+1)) x := by
  apply Eq.trans _ (Real.log_exp (∑ p ∈ P, ∑ j ∈ Finset.range J,
    4.5*Real.log p*q p j*dividesInd (p^(j+1)) x))
  rw [Real.exp_sum]
  exact congrArg Real.log (Finset.prod_congr rfl fun p hp => multiplier_log (hP p hp) hx J q)

theorem weighted_moment_log {n : ℝ} {M : ℝ} {T P : Finset ℕ} (hn : 0 < n)
    (hb : Budget n M T) (hP : ∀ p ∈ P, p.Prime) (J : ℕ) :
    (∑ x ∈ T, wt M x * Real.log (moment (muted (freq n M T)) J P x)) =
      4.5*n*energy (muted (freq n M T)) P J := by
  let q := muted (freq n M T)
  have hs (x : ℕ) (hx : x ∈ T) := moment_log (q := q) hP (hb.speed x hx) J
  rw [Finset.sum_congr rfl (fun x hx => congrArg (wt M x * ·) (hs x hx))]
  unfold energy
  simp_rw [Finset.mul_sum]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro p _
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro j _
  change (∑ x ∈ T, wt M x * (4.5*Real.log p*q p j*dividesInd (p^(j+1)) x)) =
    4.5*n*((q p j)^2*Real.log p)
  simp_rw [show ∀ x : ℕ, wt M x * (4.5*Real.log p*q p j*dividesInd (p^(j+1)) x) =
    (4.5*Real.log p*q p j) * (wt M x * dividesInd (p^(j+1)) x) by intro x; ring, ← Finset.mul_sum]
  by_cases h : p ≤ 19 ∧ j = 0
  · simp [q,muted,h]
  · simp only [q,muted,ite_eq_right h,freq]
    field_simp

theorem mute_bounds {q : ℕ → ℕ → ℝ} {p : ℕ} (hq : ∀ j, 0 ≤ q p j ∧ q p j ≤ primeCap p)
    (j : ℕ) : 0 ≤ muted q p j ∧ muted q p j ≤ primeCap p := by
  unfold muted
  split
  · exact ⟨le_rfl,(hq j).1.trans (hq j).2⟩
  · exact hq j

theorem mute_loss {q : ℕ → ℕ → ℝ} {P : Finset ℕ} {s : ℝ}
    (hP : ∀ p ∈ P, p.Prime) (hq : ∀ p ∈ P, ∀ j, 0 ≤ q p j ∧ q p j ≤ primeCap p)
    (hs : 0.8 ≤ s) (J : ℕ) :
    4.5 * energy q P J ≤ 4.5 * energy (muted q) P J +
      s * (∑ p ∈ P, firstCost p * Real.log p) := by
  unfold energy
  rw [Finset.mul_sum,Finset.mul_sum,Finset.mul_sum,← Finset.sum_add_distrib]
  apply Finset.sum_le_sum
  intro p hp
  have hl := log_prime_nonneg (hP p hp)
  by_cases h : p ≤ 19
  · have hq0 := hq p hp 0
    have hu := pow_le_pow_left₀ hq0.1 hq0.2 2
    have h1 := mul_le_mul_of_nonneg_right hu hl
    have h2 := mul_le_mul_of_nonneg_right hs (mul_nonneg (sq_nonneg (primeCap p)) hl)
    have hfrac : 4.5*(primeCap p)^2/0.8 = 5.625*(primeCap p)^2 := by ring
    cases J with
    | zero =>
      simp only [Finset.range_zero,Finset.sum_empty,firstCost,ite_eq_left h,hfrac]
      linarith only [h2, mul_nonneg (sq_nonneg (primeCap p)) hl]
    | succ J =>
      rw [Finset.sum_range_succ',Finset.sum_range_succ']
      simp only [muted,h,true_and,Nat.succ_ne_zero,ite_false,ite_true,firstCost,hfrac]
      linarith only [h1,h2]
  · simp [muted,h,firstCost]

end LonelyRunner.DoubleGap
