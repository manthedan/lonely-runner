module

public import TwoGrids.Denominators
public import TwoGrids.Grids

/-! Primitive approximations are unique and keep the entire grid away
from integers. The closed upper bound on the approximation error suffices. -/
@[expose] public section

namespace TwoGrids.Mass
noncomputable section

/-- The fraction i/q is reduced and the residual after multiplication by q is small. -/
def Near (e : ℝ) (N q i : ℕ) (x : ℝ) : Prop :=
  i.Coprime q ∧ |q*x-i| ≤ e/(4*N)

variable {N q r i j g m : ℕ} {x e : ℝ}

theorem small_int {z : ℤ} (h : |(z : ℝ)| < 1) : z = 0 := by
  by_contra! ne
  exact h.not_ge (by exact_mod_cast Int.one_le_abs ne)

theorem scaled_error (hn : 0 < N) (he : 0 < e) (hj : j ≤ N)
    {y : ℝ} (h : |y| ≤ e/(4*N)) : |j*y| ≤ e/4 := by
  rw [abs_mul,abs_of_nonneg (Nat.cast_nonneg j)]
  have e₁ : (j : ℝ) ≤ N := by exact_mod_cast hj
  apply le_trans (mul_le_mul e₁ h (abs_nonneg _) (by positivity))
  apply le_of_eq
  field_simp

theorem Near.unique (he : 0 < e) (hu : e ≤ 1/2) (hn : 0 < N)
    (hq : 0 < q) (qu : q ≤ N) (ru : r ≤ N)
    (hi : Near e N q i x) (hj : Near e N r j x) :
    q = r ∧ i = j := by
  have hi' := scaled_error hn he ru hi.2
  have hj' := scaled_error hn he qu hj.2
  have eq : (r : ℤ)*i - q*j = 0 := by
    apply small_int
    push_cast
    obtain ⟨l,u⟩ := abs_le.mp hi'
    obtain ⟨l',u'⟩ := abs_le.mp hj'
    rw [abs_lt]
    constructor <;> linarith
  have E : r*i = q*j := by exact_mod_cast sub_eq_zero.mp eq
  have h₁ : q ∣ r := hi.1.symm.dvd_of_dvd_mul_right ⟨j,E⟩
  have h₂ : r ∣ q := hj.1.symm.dvd_of_dvd_mul_right ⟨i,E.symm⟩
  obtain rfl := Nat.dvd_antisymm h₁ h₂
  exact ⟨rfl,Nat.eq_of_mul_eq_mul_left hq E⟩

theorem Near.away (he : 0 < e) (hu : e ≤ 1/2) (hn : 0 < N)
    (h : Near e N q i x) (good : Good e N q) (hj : 0 < j) (jl : j ≤ (1-e)*N) :
    (1+e/4)/N ≤ distToInt (j*x) := by
  have hn' : (0 : ℝ) < N := by positivity
  have hq : (0 : ℝ) < q := by exact_mod_cast (good.bounds he hu).1
  have jq : j < q := by exact_mod_cast jl.trans_lt good.1
  have jn := jq.le.trans (good.bounds he hu).2.1
  have err := scaled_error hn he jn h.2
  let k := round (j*x)
  by_contra! bad
  have h₁ : |q*(j*x-(k : ℝ))| < 1-e/4 := by
    rw [abs_mul,abs_of_pos hq]
    have H : (q : ℝ) * ((1+e/4)/N) ≤ 1-e/4 := by
      rw [← mul_div_assoc,div_le_iff₀ hn']
      linarith [mul_le_mul_of_nonneg_right good.2.1 (by positivity : 0 ≤ 1+e/4),
        mul_nonneg (sq_nonneg e) hn'.le]
    exact (mul_lt_mul_of_pos_left bad hq).trans_le H
  have eq : (j : ℤ)*i - q*k = 0 := by
    apply small_int
    push_cast
    obtain ⟨l,u⟩ := abs_lt.mp h₁
    obtain ⟨l',u'⟩ := abs_le.mp err
    rw [abs_lt]
    constructor <;> linarith
  have dv : q ∣ j*i := by
    rw [← Int.natCast_dvd_natCast,Nat.cast_mul]
    exact ⟨k,sub_eq_zero.mp eq⟩
  exact jq.not_ge (Nat.le_of_dvd hj (h.1.symm.dvd_of_dvd_mul_right dv))

theorem Near.grid (he : 0 < e) (hu : e ≤ 1/2) (hn : 0 < N)
    (h : Near e N q i (g*x)) (good : Good e N q) (hm : m ≤ (1-e)*N) :
    ∀ v ∈ TwoGrids.grid g m, (1+e/4)/N ≤ distToInt (v*x) := by
  intro v hv
  obtain ⟨j,hj,rfl⟩ := Finset.mem_image.mp hv
  obtain ⟨hl,jm⟩ := Finset.mem_Icc.mp hj
  rw [Nat.cast_mul,mul_comm (g : ℝ),mul_assoc]
  exact h.away he hu hn good hl ((Nat.cast_le.mpr jm).trans hm)

end
end TwoGrids.Mass
