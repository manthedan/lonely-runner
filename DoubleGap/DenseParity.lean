import DoubleGap.Grid
import DoubleGap.Middle

/-!
The small-scale case.  On the odd grid the distance from a fixed point,
restricted to either side, has successive values separated by at least
two.  Summing the resulting arithmetic progression bounds the total of
the two affine savings below the reference cost 2/5.
-/

noncomputable section
namespace LonelyRunner.DoubleGap
namespace Parity

variable {n : ℝ} {x y p : ℕ} {M : ℝ} {T : Finset ℕ}

/-- Distances on a two-spaced grid have sum at least m(m-1). -/
private theorem sep_sum (S : Finset ℕ) (f : ℕ → ℝ)
    (hf : ∀ x ∈ S, 0 ≤ f x)
    (hg : ∀ x ∈ S, ∀ y ∈ S, x ≠ y → f x+2 ≤ f y ∨ f y+2 ≤ f x) :
    (S.card:ℝ) * (S.card-1:ℝ) ≤ ∑ x ∈ S, f x := by
  induction S using Finset.strongInductionOn generalizing f with
  | _ S ih =>
    by_cases hne : S.Nonempty
    case neg =>
      rw [Finset.not_nonempty_iff_eq_empty.mp hne]
      simp
    obtain ⟨x,hx,hmin⟩ := Finset.exists_min_image S f hne
    have hsub : S.erase x ⊆ S := Finset.erase_subset _ _
    have hn (y) (hy : y ∈ S.erase x) : 0 ≤ f y - 2 := by
      have h := hsub hy
      rcases hg y h x hx (Finset.mem_erase.mp hy).1 with h₁|h₁
      · linarith only [h₁,hmin y h]
      · linarith only [h₁,hf x hx]
    have hgap (y) (hy : y ∈ S.erase x) (z) (hz : z ∈ S.erase x) (h : y ≠ z) :
        f y - 2 + 2 ≤ f z - 2 ∨ f z - 2 + 2 ≤ f y - 2 := by
      rcases hg y (hsub hy) z (hsub hz) h with h'|h'
      · exact Or.inl (by linarith only [h'])
      · exact Or.inr (by linarith only [h'])
    have hi := ih _ (Finset.erase_ssubset hx) (fun y => f y - 2) hn hgap
    have hcard : ((S.erase x).card:ℝ)+1 = S.card := by
      exact_mod_cast Finset.card_erase_add_one hx
    rw [Finset.sum_sub_distrib,Finset.sum_const,nsmul_eq_mul] at hi
    rw [← Finset.sum_erase_add S f hx,← hcard]
    linarith only [hi,hf x hx]

private theorem affine_sum (S : Finset ℕ) (f : ℕ → ℝ) {r : ℝ} (hr : 0 < r)
    (hf : ∀ x ∈ S, 0 ≤ f x)
    (hg : ∀ x ∈ S, ∀ y ∈ S, x ≠ y → f x+2 ≤ f y ∨ f y+2 ≤ f x) :
    (∑ x ∈ S, (0.4-f x/r)) ≤ (0.4*r+1)^2/(4*r) := by
  have h := sep_sum S f hf hg
  rw [Finset.sum_sub_distrib,Finset.sum_const,nsmul_eq_mul,← Finset.sum_div]
  field_simp
  nlinarith only [h,sq_nonneg (2*(S.card:ℝ)-(0.4*r+1))]

def saving (n : ℝ) (x y : ℕ) : ℝ := max 0 (0.4 - gap (((x:ℝ)+y)/(2*n)))

def oddSaving (n : ℝ) (x y : ℕ) : ℝ := if 2 ∣ y then 0 else saving n x y

private theorem odd_separated {a b : ℕ} (ha : ¬2 ∣ a) (hb : ¬2 ∣ b) (hne : a ≠ b) :
    (a:ℝ)+2 ≤ b ∨ (b:ℝ)+2 ≤ a := by
  have h : a+2 ≤ b ∨ b+2 ≤ a := by omega
  exact_mod_cast h

private theorem gap_formula {A : ℝ} (h : gap A < 0.4) :
    3/4 ≤ A ∧ A ≤ 5/4 ∧ gap A = max (1-A) (2*(A-1)) := by
  by_cases he : 3/4 ≤ A ∧ A ≤ 5/4
  · exact ⟨he.1,he.2,by rw [gap,ite_eq_left he]⟩
  · linarith [gap_outside he]

private theorem left_save (hn : 0 < n) (x : ℕ) (S : Finset ℕ)
    (h : ∀ y ∈ S, ¬ 2 ∣ y ∧ 0 < saving n x y ∧ x+y ≤ 2*n) :
    (∑ y ∈ S, saving n x y) ≤ (0.4*(2*(n:ℝ))+1)^2/(4*(2*(n:ℝ))) := by
  let f := fun y : ℕ => 2*(n:ℝ)-x-y
  have hf (y) (hy : y ∈ S) : 0 ≤ f y := by
    have h' : (x:ℝ)+y ≤ 2*n := by exact_mod_cast (h y hy).2.2
    dsimp [f]
    linarith only [h']
  have hg (y) (hy : y ∈ S) (z) (hz : z ∈ S) (hne : y ≠ z) :
      f y+2 ≤ f z ∨ f z+2 ≤ f y := by
    dsimp [f]
    rcases odd_separated (h y hy).1 (h z hz).1 hne with h'|h'
    · exact Or.inr (by linarith only [h'])
    · exact Or.inl (by linarith only [h'])
  refine le_trans (Finset.sum_le_sum ?_) (affine_sum S f (by positivity) hf hg)
  intro y hy
  obtain ⟨_,hpos,_⟩ := h y hy
  have hgap : gap (((x:ℝ)+y)/(2*n)) < 0.4 := by
    unfold saving at hpos
    exact lt_of_sub_pos (lt_of_not_ge fun h' => hpos.not_ge (max_le le_rfl h'))
  have hmax := (gap_formula hgap).2.2
  have hle : f y/(2*n) ≤ gap (((x:ℝ)+y)/(2*n)) := by
    rw [hmax]
    apply le_max_of_le_left
    dsimp [f]
    field_simp
    linarith
  rw [saving,max_eq_right (sub_nonneg.mpr hgap.le)]
  linarith only [hle]

private theorem right_save (hn : 0 < n) (x : ℕ) (S : Finset ℕ)
    (h : ∀ y ∈ S, ¬ 2 ∣ y ∧ 0 < saving n x y ∧ 2*n < x+y) :
    (∑ y ∈ S, saving n x y) ≤ (0.4*(n:ℝ)+1)^2/(4*(n:ℝ)) := by
  let f := fun y : ℕ => (x:ℝ)+y-2*n
  have hf (y) (hy : y ∈ S) : 0 ≤ f y := by
    have h' : 2*(n:ℝ) < x+y := by exact_mod_cast (h y hy).2.2
    exact sub_nonneg.mpr h'.le
  have hg (y) (hy : y ∈ S) (z) (hz : z ∈ S) (hne : y ≠ z) :
      f y+2 ≤ f z ∨ f z+2 ≤ f y := by
    dsimp [f]
    rcases odd_separated (h y hy).1 (h z hz).1 hne with h'|h'
    · exact Or.inl (by linarith only [h'])
    · exact Or.inr (by linarith only [h'])
  refine le_trans (Finset.sum_le_sum ?_) (affine_sum S f (by positivity) hf hg)
  intro y hy
  obtain ⟨_,hpos,_⟩ := h y hy
  have hgap : gap (((x:ℝ)+y)/(2*n)) < 0.4 := by
    unfold saving at hpos
    exact lt_of_sub_pos (lt_of_not_ge fun h' => hpos.not_ge (max_le le_rfl h'))
  have hmax := (gap_formula hgap).2.2
  have hle : f y/n ≤ gap (((x:ℝ)+y)/(2*n)) := by
    rw [hmax]
    apply le_max_of_le_right
    dsimp [f]
    field_simp
    linarith
  rw [saving,max_eq_right (sub_nonneg.mpr hgap.le)]
  linarith only [hle]

theorem odd_saving_sum (hn : 24 ≤ n) (x : ℕ) (T : Finset ℕ) :
    (∑ y ∈ T, oddSaving n x y) ≤ 0.138*n := by
  classical
  let L := fun y : ℕ => ¬ 2 ∣ y ∧ 0 < saving n x y ∧ x+y ≤ 2*n
  let R := fun y : ℕ => ¬ 2 ∣ y ∧ 0 < saving n x y ∧ 2*n < x+y
  have hn' : 0 < n := by linarith
  have hl := left_save hn' x (T.filter L) (fun _ hy => (Finset.mem_filter.mp hy).2)
  have hr := right_save hn' x (T.filter R) (fun _ hy => (Finset.mem_filter.mp hy).2)
  have hnum : (0.4*(2*(n:ℝ))+1)^2/(4*(2*(n:ℝ))) +
      (0.4*(n:ℝ)+1)^2/(4*(n:ℝ)) ≤ 0.138*n := by
    have h24 : (24:ℝ) ≤ n := by exact_mod_cast hn
    field_simp
    nlinarith only [h24,sq_nonneg ((n:ℝ)-24)]
  apply le_trans _ ((add_le_add hl hr).trans hnum)
  rw [Finset.sum_filter,Finset.sum_filter,← Finset.sum_add_distrib]
  apply Finset.sum_le_sum
  intro y _
  dsimp only [oddSaving,L,R]
  split_ifs <;> first | linarith | grind


private theorem mult_sum_le (hb : Budget n M T) :
    (∑ x ∈ T, dividesInd 2 x) ≤ 0.1001*n := by
  rw [div_sum]
  simpa [primeCap] using hb.freq 2 (by decide)

private theorem wt_bounds (hb : Budget n M T) (x) : 0 ≤ wt M x ∧ wt M x ≤ 1 := by
  exact ⟨le_min zero_le_one (div_nonneg (Nat.cast_nonneg _) hb.pos.le),min_le_left _ _⟩

private theorem odd_nonneg (n x y) : 0 ≤ oddSaving n x y := by
  unfold oddSaving
  split
  · exact le_rfl
  · exact le_max_left _ _

private theorem saving_bound (hn : 24 ≤ n) (hb : Budget n M T)
    (hξ : M/n < 2) (hx : x ∈ T) (hy : y ∈ T) :
    0.4*(wt M x * wt M y) - wt M x * wt M y * gap (parA n x y) ≤
      wt M x * oddSaving n x y + dividesInd 2 y * oddSaving n y x + 0.4*shared 6 x y := by
  have hwx := wt_bounds hb x
  have hwy := wt_bounds hb y
  have hp := mul_nonneg hwx.1 hwy.1
  have hw₁ := mul_le_of_le_one_right hwx.1 hwy.2
  have hw₂ := hw₁.trans hwx.2
  have hL := mul_nonneg hwx.1 (odd_nonneg n x y)
  have hR := mul_nonneg (divides_nonneg 2 y) (odd_nonneg n y x)
  have hS := shared_nonneg 6 x y
  rcases le_or_gt 0.4 (gap (parA n x y)) with h|h
  · linarith only [mul_le_mul_of_nonneg_left h hp,hL,hR,hS]
  have hg := gcd_le (R:=6) (n:=n) (M:=M) (by linarith) (by push_cast; linarith)
    (hb.speed x hx) (hb.cap x hx) (hb.cap y hy) (gap_formula h).1
  by_cases hxy : x.gcd y = 1
  · have he : parA n x y = ((x:ℝ)+y)/(2*n) := by
      unfold parA parX parY rad
      rw [hxy]
      push_cast
      ring
    have hs : saving n x y = 0.4-gap (parA n x y) := by
      rw [saving, ← he, max_eq_right (sub_nonneg.mpr h.le)]
    have hs' : saving n y x = 0.4-gap (parA n x y) := by
      rw [saving,add_comm (y:ℝ), ← he,max_eq_right (sub_nonneg.mpr h.le)]
    by_cases hey : 2 ∣ y
    · have hox : ¬2 ∣ x := by
        intro h'
        have hh := Nat.dvd_gcd h' hey
        rw [hxy] at hh
        omega
      have hr : dividesInd 2 y * oddSaving n y x = 0.4-gap (parA n x y) := by
        simp only [dividesInd,ite_eq_left hey,oddSaving,ite_eq_right hox,one_mul,hs']
      linarith only [hL,hr,hS,mul_le_mul_of_nonneg_right hw₂ (sub_nonneg.mpr h.le)]
    · have hl : oddSaving n x y = 0.4-gap (parA n x y) := by
        rw [oddSaving,ite_eq_right hey,hs]
      rw [hl]
      linarith only [hR,hS,mul_le_mul_of_nonneg_right hw₁ (sub_nonneg.mpr h.le)]
  · have hsh := shared_one (hb.speed x hx) hg hxy
    linarith only [hL,hR,hw₂,hsh,mul_nonneg hp (gap_nonneg (parA n x y))]

private theorem weighted_odd_sum (hn : 24 ≤ n) (T : Finset ℕ)
    (f : ℕ → ℝ) (hf : ∀ x, 0 ≤ f x) :
    (∑ x ∈ T, ∑ y ∈ T, f x * oddSaving n x y) ≤ (∑ x ∈ T, f x) * (0.138*n) := by
  rw [Finset.sum_mul]
  exact Finset.sum_le_sum fun x _ => by
    rw [← Finset.mul_sum]
    exact mul_le_mul_of_nonneg_left (odd_saving_sum hn x T) (hf x)

theorem case_two (hn : 24 ≤ n) (hb : Budget n M T) (hξ : M/n < 2) (hpr : PrimeSquares) : False := by
  have hn' : (0:ℝ) < n := by linarith
  have hgood := (le_div_iff₀ hn').mp hb.good
  have hcost := (div_le_iff₀ (show 0 < (n:ℝ)^2 by positivity)).mp hb.cost
  have hsum := Finset.sum_le_sum (s := T) fun x hx => Finset.sum_le_sum (s := T)
    fun y hy => saving_bound hn hb hξ hx hy
  simp_rw [Finset.sum_sub_distrib,Finset.sum_add_distrib,← Finset.mul_sum] at hsum
  have h1 := weighted_odd_sum hn T (wt M) (fun x => (wt_bounds hb x).1)
  have h2 := weighted_odd_sum hn T (dividesInd 2) (divides_nonneg 2)
  rw [Finset.sum_comm] at h2
  have h3 := shared_total hb hpr.1
  simp_rw [← Finset.mul_sum] at h1
  have heven := mul_le_mul_of_nonneg_right (mult_sum_le hb)
    (show (0:ℝ) ≤ 0.138*n by positivity)
  have h4 := h2.trans heven
  have hsq : (∑ x ∈ T, wt M x * ∑ y ∈ T, wt M y) = (∑ x ∈ T, wt M x)^2 := by
    rw [sq,Finset.sum_mul]
  rw [hsq] at hsum
  have hp := mul_le_mul_of_nonneg_right hgood hn'.le
  nlinarith only [hsum,hcost,h1,h4,h3,hp, sq_pos_of_pos hn',
    sq_nonneg ((∑ x ∈ T, wt M x)-0.8*n)]

end Parity

theorem close_small {n : ℝ} {M : ℝ} {T : Finset ℕ}
    (hn : 24 ≤ n) (hb : Budget n M T) (hξ : M / n < 2) (hpr : PrimeSquares) : False :=
  Parity.case_two hn hb hξ hpr

end LonelyRunner.DoubleGap
