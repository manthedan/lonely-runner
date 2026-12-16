import DoubleGap.DenseGrid

/-! Count directed distances between two grids by the reduced numerator
and the block of the starting mark. -/

open MeasureTheory Set
noncomputable section
namespace LonelyRunner.DoubleGap.Dense

variable {v u : ℕ} {n : ℝ} {T : ℝ}

def nextMark (i j : Label) : ℤ :=
  if center i < center j then j.2 else j.2 + j.1

def stepDist (i j : Label) : ℝ := (nextMark i j : ℝ)/j.1 - center i

def indexZ (i j : Label) : ℤ :=
  ((i.1 / i.1.gcd j.1 : ℕ) : ℤ) * nextMark i j -
  ((j.1 / i.1.gcd j.1 : ℕ) : ℤ) * i.2

def indexN (i j : Label) : ℕ := (indexZ i j).toNat

theorem step_of_lt {i j : Label} (h : center i < center j) :
    stepDist i j = center j - center i := by
  rw [stepDist, nextMark, ite_eq_left h]
  rfl

theorem step_of_le {i j : Label} (hu : 0 < j.1) (h : center j ≤ center i) :
    stepDist i j = center j + 1 - center i := by
  have hu' : (0:ℝ) < j.1 := by exact_mod_cast hu
  rw [stepDist, nextMark, ite_eq_right (not_lt.mpr h)]
  push_cast
  rw [add_div, div_self hu'.ne']
  rfl

theorem step_pos {i j : Label} (hu : 0 < j.1)
    (hi : center i ∈ Ioc T (T+1)) (hj : center j ∈ Ioc T (T+1)) :
    0 < stepDist i j := by
  rcases lt_or_ge (center i) (center j) with h|h
  · rw [step_of_lt h]
    exact sub_pos.mpr h
  · rw [step_of_le hu h]
    linarith only [hi.2, hj.1]

theorem indexZ_real {i j : Label} (hv : 0 < i.1) (hu : 0 < j.1) :
    (indexZ i j : ℝ) = (i.1:ℝ)/i.1.gcd j.1 * j.1 * stepDist i j := by
  have hv' : (0:ℝ) < i.1 := by exact_mod_cast hv
  have hu' : (0:ℝ) < j.1 := by exact_mod_cast hu
  have hg : 0 < i.1.gcd j.1 := Nat.gcd_pos_of_pos_left _ hv
  rw [indexZ, stepDist]
  simp only [Int.cast_sub, Int.cast_mul, Int.cast_natCast]
  rw [Nat.cast_div_charZero (Nat.gcd_dvd_left _ _),
    Nat.cast_div_charZero (Nat.gcd_dvd_right _ _), center]
  field_simp

theorem indexZ_pos {i j : Label} (hv : 0 < i.1) (hu : 0 < j.1)
    (hi : center i ∈ Ioc T (T+1)) (hj : center j ∈ Ioc T (T+1)) :
    0 < indexZ i j := by
  have hg : 0 < i.1.gcd j.1 := Nat.gcd_pos_of_pos_left _ hv
  have hs := step_pos hu hi hj
  have hp : (0:ℝ) < indexZ i j := by rw [indexZ_real hv hu]; positivity
  exact_mod_cast hp

theorem indexN_pos {i j : Label} (hv : 0 < i.1) (hu : 0 < j.1)
    (hi : center i ∈ Ioc T (T+1)) (hj : center j ∈ Ioc T (T+1)) :
    0 < indexN i j := by
  unfold indexN
  have := indexZ_pos hv hu hi hj
  omega

theorem parA_pos (hn : 24 ≤ n) (hv : 0 < v) (hu : 0 < u) :
    0 < parA n v u := by
  have hg : 0 < v.gcd u := Nat.gcd_pos_of_pos_left _ hv
  have hd := rad_pos hn
  unfold parA parX parY
  positivity

theorem step_ratio {i j : Label} (hn : 24 ≤ n) (hv : 0 < i.1) (hu : 0 < j.1)
    (hi : center i ∈ Ioc T (T+1)) (hj : center j ∈ Ioc T (T+1)) :
    (indexN i j : ℝ) / parA n i.1 j.1 =
    stepDist i j / (radius (rad n) i + radius (rad n) j) := by
  have hg : 0 < i.1.gcd j.1 := Nat.gcd_pos_of_pos_left _ hv
  have hd := rad_pos hn
  have hA := parA_pos hn hv hu
  have he : (indexN i j : ℤ) = indexZ i j := Int.toNat_of_nonneg (indexZ_pos hv hu hi hj).le
  have hreal : (indexN i j : ℝ) = indexZ i j := by exact_mod_cast he
  rw [hreal,indexZ_real hv hu, div_eq_div_iff hA.ne' (by unfold radius; positivity)]
  unfold parA parX parY radius
  field_simp

private def markBlock (T : ℝ) (v u : ℕ) (k : ℤ) : ℤ :=
  (k - ⌊(v:ℝ)*T⌋ - 1) / ((v / v.gcd u : ℕ) : ℤ)

private theorem markBlock_mem (hv : 0 < v) {k : ℤ} (hk : k ∈ marks T v) :
    markBlock T v u k ∈ Finset.Ico 0 ((v.gcd u : ℕ) : ℤ) := by
  have hg : 0 < v.gcd u := Nat.gcd_pos_of_pos_left _ hv
  have hb := Nat.div_pos (Nat.le_of_dvd hv (Nat.gcd_dvd_left v u)) hg
  have hb' : (0:ℤ) < ((v/v.gcd u : ℕ) : ℤ) := by exact_mod_cast hb
  have he : (v.gcd u:ℤ) * ((v/v.gcd u : ℕ) : ℤ) = v := by
    exact_mod_cast Nat.mul_div_cancel' (Nat.gcd_dvd_left v u)
  rw [marks,Finset.mem_Ioc] at hk
  rw [markBlock,Finset.mem_Ico,Int.ediv_lt_iff_lt_mul hb',he]
  exact ⟨Int.ediv_nonneg (by omega) hb'.le,by omega⟩

private theorem same_block {x y d : ℤ} (hd : 0 < d)
    (he : x/d = y/d) (hm : d ∣ x-y) : x = y := by
  have a := (Int.le_ediv_iff_mul_le hd).mp (le_refl (x/d))
  have b := (Int.le_ediv_iff_mul_le hd).mp (le_refl (y/d))
  have c := (Int.ediv_lt_iff_lt_mul hd).mp (show x/d < x/d+1 by omega)
  have e := (Int.ediv_lt_iff_lt_mul hd).mp (show y/d < y/d+1 by omega)
  rw [he] at a c
  rw [add_mul,one_mul] at c e
  have h : x-y = 0 := Int.eq_zero_of_dvd_of_natAbs_lt_natAbs hm (by omega)
  omega

private theorem first_mark_eq (hv : 0 < v) {k l k' l' : ℤ}
    (hidx : indexZ ⟨v,k⟩ ⟨u,l⟩ = indexZ ⟨v,k'⟩ ⟨u,l'⟩)
    (hbl : markBlock T v u k = markBlock T v u k') : k = k' := by
  let b := v / v.gcd u
  let a := u / v.gcd u
  have hg : 0 < v.gcd u := Nat.gcd_pos_of_pos_left _ hv
  have hb : 0 < b := Nat.div_pos (Nat.le_of_dvd hv (Nat.gcd_dvd_left v u)) hg
  have hc : b.Coprime a := Nat.coprime_div_gcd_div_gcd hg
  have hbez := Nat.gcd_eq_gcd_ab b a
  rw [hc.gcd_eq_one, Nat.cast_one] at hbez
  let j := nextMark ⟨v,k⟩ ⟨u,l⟩
  let j' := nextMark ⟨v,k'⟩ ⟨u,l'⟩
  change (b:ℤ)*j - a*k = (b:ℤ)*j' - a*k' at hidx
  have hm : (b:ℤ) ∣ k-k' := by
    refine ⟨(b.gcdA a)*(k-k')+(b.gcdB a)*(j-j'),?_⟩
    linear_combination (k-k')*hbez - (b.gcdB a)*hidx
  have hmb : (b:ℤ) ∣ (k - ⌊(v:ℝ)*T⌋ - 1) - (k' - ⌊(v:ℝ)*T⌋ - 1) := by
    convert hm using 1
    ring
  have h := same_block (by exact_mod_cast hb : (0:ℤ) < b) hbl hmb
  omega

private theorem index_inj (hv : 0 < v) (hu : 0 < u) (T : ℝ) :
    Set.InjOn (fun z : ℤ × ℤ => (indexN ⟨v,z.1⟩ ⟨u,z.2⟩, markBlock T v u z.1))
      (↑(marks T v ×ˢ marks T u) : Set (ℤ × ℤ)) := by
  rintro ⟨k,l⟩ h ⟨k',l'⟩ h' he
  obtain ⟨hk,hl⟩ := Finset.mem_product.mp h
  obtain ⟨hk',hl'⟩ := Finset.mem_product.mp h'
  have hj := indexZ_pos (i := ⟨v,k⟩) (j := ⟨u,l⟩) hv hu
    ((mem_marks hv).mp hk) ((mem_marks hu).mp hl)
  have hj' := indexZ_pos (i := ⟨v,k'⟩) (j := ⟨u,l'⟩) hv hu
    ((mem_marks hv).mp hk') ((mem_marks hu).mp hl')
  change (indexN ⟨v,k⟩ ⟨u,l⟩, markBlock T v u k) =
    (indexN ⟨v,k'⟩ ⟨u,l'⟩, markBlock T v u k') at he
  obtain ⟨hidx,hbl⟩ := Prod.mk.inj he
  unfold indexN at hidx
  have hi : indexZ ⟨v,k⟩ ⟨u,l⟩ = indexZ ⟨v,k'⟩ ⟨u,l'⟩ := by omega
  have hkEq := first_mark_eq hv hi hbl
  subst k'
  have hg : 0 < v.gcd u := Nat.gcd_pos_of_pos_left _ hv
  have hb := Nat.div_pos (Nat.le_of_dvd hv (Nat.gcd_dvd_left v u)) hg
  have hb' : (((v / v.gcd u : ℕ) : ℤ)) ≠ 0 := by positivity
  simp only [indexZ, sub_left_inj] at hi
  have hjEq := mul_left_cancel₀ hb' hi
  simp only [nextMark] at hjEq
  simp only [marks,Finset.mem_Ioc] at hl hl'
  congr 1
  split_ifs at hjEq <;> omega


def discount (k A : ℝ) : ℝ := if k = 1 then 1 else 1 - gap A

theorem grid_tent (T : ℝ) (hn : 24 ≤ n) (hv : 0 < v) (hu : 0 < u)
    (ht : TentBound) {k : ℝ} (hk : k = 1 ∨ k = 2) :
    (∑ x ∈ marks T v, ∑ y ∈ marks T u,
       tent k (parA n v u) (indexN ⟨v,x⟩ ⟨u,y⟩)) ≤
      (v.gcd u : ℝ) * (parA n v u * discount k (parA n v u)) := by
  classical
  let I := marks T v ×ˢ marks T u
  let f := fun z : ℤ × ℤ => (indexN ⟨v,z.1⟩ ⟨u,z.2⟩, markBlock T v u z.1)
  let J := I.image (fun z => (f z).1)
  let B := Finset.Ico (0:ℤ) (v.gcd u : ℤ)
  let h := fun z : ℕ × ℤ => tent k (parA n v u) z.1
  have hsub : I.image f ⊆ J ×ˢ B := by
    intro w hw
    obtain ⟨z,hz,rfl⟩ := Finset.mem_image.mp hw
    exact Finset.mem_product.mpr ⟨Finset.mem_image.mpr ⟨z,hz,rfl⟩,
      markBlock_mem hv (Finset.mem_product.mp hz).1⟩
  have hsum : (∑ j ∈ J, tent k (parA n v u) j) ≤
      parA n v u * discount k (parA n v u) := by
    have hj (j) (hj : j ∈ J) : 0 < j := by
      obtain ⟨z,hz,rfl⟩ := Finset.mem_image.mp hj
      obtain ⟨hx,hy⟩ := Finset.mem_product.mp hz
      exact indexN_pos (i := ⟨v,z.1⟩) (j := ⟨u,z.2⟩) hv hu ((mem_marks hv).mp hx)
        ((mem_marks hu).mp hy)
    have hb := ht _ (parA_pos hn hv hu) J hj
    rcases hk with rfl|rfl
    · simpa [discount] using hb.1
    · simpa [discount] using hb.2
  have hbcard : (B.card:ℝ) = v.gcd u := by simp [B, Int.card_Ico]
  calc
    _ = ∑ z ∈ I, h (f z) := by rw [Finset.sum_product]
    _ = ∑ z ∈ I.image f, h z := (Finset.sum_image (index_inj hv hu T)).symm
    _ ≤ ∑ z ∈ J ×ˢ B, h z :=
      Finset.sum_le_sum_of_subset_of_nonneg hsub (fun _ _ _ => le_max_left _ _)
    _ = (v.gcd u : ℝ) * ∑ j ∈ J, tent k (parA n v u) j := by
      rw [Finset.sum_product, Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro j _
      simp only [h,Finset.sum_const,nsmul_eq_mul,hbcard]
    _ ≤ _ := mul_le_mul_of_nonneg_left hsum (by positivity)

end LonelyRunner.DoubleGap.Dense
