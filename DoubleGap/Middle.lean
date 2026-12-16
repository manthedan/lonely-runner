import DoubleGap.Normalize

/-! Finite prime count for intermediate scales. -/

noncomputable section
namespace LonelyRunner.DoubleGap

def dividesInd (q x : ℕ) : ℝ := if q ∣ x then 1 else 0

theorem divides_nonneg (q x : ℕ) : 0 ≤ dividesInd q x := by
  unfold dividesInd; split <;> simp

theorem div_sum (T : Finset ℕ) (q : ℕ) : ∑ x ∈ T, dividesInd q x =
    ((T.filter fun x => q ∣ x).card:ℝ) := Finset.sum_boole _ _

theorem par_formula {n : ℝ} {x y : ℕ} : parA n x y = ((x:ℝ)+y)/(2*n*(x.gcd y)) := by
  unfold parA parX parY rad
  rw [← add_mul, ← add_div, add_comm (y:ℝ)]
  ring

def shared (R x y : ℕ) : ℝ :=
  ∑ p ∈ primesTo R, dividesInd p x * dividesInd p y

theorem shared_nonneg (R x y : ℕ) : 0 ≤ shared R x y :=
  Finset.sum_nonneg fun p _ => mul_nonneg (divides_nonneg p x) (divides_nonneg p y)

theorem shared_one {R x y : ℕ} (hx : 0 < x) (hg : x.gcd y ≤ R) (he : x.gcd y ≠ 1) :
    1 ≤ shared R x y := by
  obtain ⟨p,hp,hpg⟩ := Nat.exists_prime_and_dvd he
  have hpr : p ∈ primesTo R := Finset.mem_filter.mpr
    ⟨Finset.mem_range.mpr (Nat.lt_succ_of_le
      ((Nat.le_of_dvd (Nat.gcd_pos_of_pos_left y hx) hpg).trans hg)),hp⟩
  apply le_trans _ (Finset.single_le_sum (f := fun q => dividesInd q x * dividesInd q y)
    (fun q _ => mul_nonneg (divides_nonneg q x) (divides_nonneg q y)) hpr)
  simp [dividesInd,hpg.trans (Nat.gcd_dvd_left _ _),hpg.trans (Nat.gcd_dvd_right _ _)]

theorem shared_total {n M c : ℝ} {T : Finset ℕ} {R : ℕ} (hb : Budget n M T)
    (hsq : (∑ p ∈ primesTo R, (primeCap p)^2) ≤ c) :
    (∑ x ∈ T, ∑ y ∈ T, shared R x y) ≤ c*n^2 := by
  have he : (∑ x ∈ T, ∑ y ∈ T, shared R x y) =
      ∑ p ∈ primesTo R, ((T.filter fun x => p ∣ x).card:ℝ)^2 := by
    unfold shared
    simp_rw [← div_sum, sq, Finset.sum_mul_sum]
    rw [Finset.sum_comm (s := primesTo R)]
    apply Finset.sum_congr rfl
    intro x _
    rw [Finset.sum_comm]
  rw [he]
  refine le_trans ?_ (mul_le_mul_of_nonneg_right hsq (sq_nonneg n))
  rw [Finset.sum_mul]
  apply Finset.sum_le_sum
  intro p hp
  rw [← mul_pow]
  exact pow_le_pow_left₀ (Nat.cast_nonneg _) (hb.freq p (Finset.mem_filter.mp hp).2) 2

theorem gcd_le {n M : ℝ} {x y R : ℕ} (hn : 0 < n) (hu : 10*(M/n) < 3*(R+1:ℝ))
    (hx : 0 < x) (hcx : (x:ℝ) ≤ 5*M/2) (hcy : (y:ℝ) ≤ 5*M/2)
    (h : 3/4 ≤ parA n x y) : x.gcd y ≤ R := by
  have hg := Nat.gcd_pos_of_pos_left y hx
  rw [par_formula,le_div_iff₀ (by positivity)] at h
  rw [← mul_div_assoc,div_lt_iff₀ hn] at hu
  have h₁ : ((x.gcd y:ℕ):ℝ) < R+1 := by
    apply (mul_lt_mul_iff_right₀ hn).mp
    linarith
  exact Nat.le_of_lt_succ (by exact_mod_cast h₁)

def deficit (M : ℝ) (x : ℕ) := max (1-(x:ℝ)/M) 0

private theorem middle_point {n M c a : ℝ} {x y R : ℕ} (hn : 0 < n) (hm : 0 < M)
    (_hc : 0 ≤ c) (ha : 0 ≤ a) (hl : 5/4 ≤ c*(M/n)) (hw : c^2 ≤ 2*a*(1-c))
    (hu : 10*(M/n) < 3*(R+1:ℝ)) (hx : 0 < x) (hcx : (x:ℝ) ≤ 5*M/2)
    (hcy : (y:ℝ) ≤ 5*M/2) :
    wt M x * wt M y - 9/4 * (wt M x * wt M y * gap (parA n x y)) ≤
      a*(deficit M x + deficit M y) + shared R x y := by
  have hpos := mul_nonneg (weight_nonneg hm x) (weight_nonneg hm y)
  have hpen := mul_nonneg hpos (gap_nonneg (parA n x y))
  have hs := shared_nonneg R x y
  have hd : 0 ≤ a*(deficit M x+deficit M y) :=
    mul_nonneg ha (add_nonneg (le_max_right _ _) (le_max_right _ _))
  by_cases h : 3/4 ≤ parA n x y ∧ parA n x y ≤ 5/4
  · by_cases he : x.gcd y = 1
    · have hB := h.2
      rw [par_formula,he,Nat.cast_one,div_le_iff₀ (by positivity)] at hB
      rw [← mul_div_assoc,le_div_iff₀ hn] at hl
      have hu' : (x:ℝ)/M + y/M ≤ 2*c := by
        rw [← add_div,div_le_iff₀ hm]
        linarith
      have hw' : wt M x * wt M y ≤ ((x:ℝ)/M)*((y:ℝ)/M) :=
        mul_le_mul (min_le_right _ _) (min_le_right _ _) (weight_nonneg hm y) (by positivity)
      have hh := pow_le_pow_left₀ (by positivity) hu' 2
      have ht : wt M x * wt M y ≤ c^2 := by
        nlinarith only [hw',hh,sq_nonneg ((x:ℝ)/M-y/M)]
      have h1 : 2*(1-c) ≤ deficit M x + deficit M y := by
        unfold deficit
        linarith [le_max_left (1-(x:ℝ)/M) 0,le_max_left (1-(y:ℝ)/M) 0]
      linarith only [ht,hpen,hs,hw,mul_le_mul_of_nonneg_left h1 ha]
    · have he' := shared_one hx (gcd_le hn hu hx hcx hcy h.1) he
      have hw' := mul_le_mul (weight_le_one M x) (weight_le_one M y) (weight_nonneg hm y) zero_le_one
      linarith
  · linarith only [mul_le_mul_of_nonneg_left (gap_outside h) hpos,hd,hs]

private theorem middle_close {n M a c b : ℝ} {R : ℕ} {T : Finset ℕ}
    (hn : 0 < n) (hb : Budget n M T)
    (hc : 0 ≤ c) (ha : 0 ≤ a) (hl : 5/4 ≤ c*(M/n)) (hw : c^2 ≤ 2*a*(1-c))
    (hu : 10*(M/n) < 3*(R+1:ℝ)) (hsq : (∑ p ∈ primesTo R, (primeCap p)^2) ≤ b)
    (hfinal : 2*a*1.02*0.15+b < 0.8^2 - 9/4*0.094) : False := by
  have hh := Finset.sum_le_sum (s:=T) fun x hx => Finset.sum_le_sum (s:=T) fun y hy =>
    middle_point hn hb.pos hc ha hl hw hu (hb.speed x hx) (hb.cap x hx) (hb.cap y hy)
  simp only [Finset.sum_sub_distrib,Finset.sum_add_distrib,Finset.sum_const,nsmul_eq_mul,
    ← Finset.mul_sum,← Finset.sum_mul] at hh
  have hmass := hb.good
  have hcost := hb.cost
  have hloss : (∑ v ∈ T, deficit M v) ≤ 0.15*n := (div_le_iff₀ hn).mp hb.loss
  have hs := mul_le_mul_of_nonneg_left (mul_le_mul hb.card hloss
    (Finset.sum_nonneg fun v _ => le_max_right _ _) (by positivity)) ha
  unfold mass at hmass
  unfold pairCost at hcost
  rw [le_div_iff₀ hn] at hmass
  rw [div_le_iff₀ (by positivity)] at hcost
  have hsq' := pow_le_pow_left₀ (by positivity) hmass 2
  have he := shared_total hb hsq
  linarith only [hsq',hs,hcost,hh,he,mul_lt_mul_of_pos_right hfinal (sq_pos_of_pos hn)]

theorem close_middle {n M : ℝ} {T : Finset ℕ} (hn : 0 < n) (hb : Budget n M T)
    (hl : 2 ≤ M/n) (hu : M/n < 210) (hsq : PrimeSquares) : False := by
  rcases lt_or_ge (M/n) 5 with h|h
  · exact middle_close (c:=0.625) (a:=0.53) hn hb (by norm_num) (by norm_num)
      (by linarith) (by norm_num) (by push_cast; linarith) hsq.2.1 (by norm_num)
  · exact middle_close (c:=0.25) (a:=0.042) hn hb (by norm_num) (by norm_num)
      (by linarith) (by norm_num) (by push_cast; linarith) hsq.2.2 (by norm_num)

end LonelyRunner.DoubleGap
