module

public import TwoGrids.Counts

/-! Count nonzero offsets of two rational meshes. Each residue modulo
the reduced period occurs once per block, including for nonprimitive lifts. -/
@[expose] public section

open Finset
namespace TwoGrids.Mass

noncomputable section

variable {A B g h a b p : ℕ} {T : ℝ}

/-- Numerators j with a strictly positive residue at most T. -/
def hits (A B g : ℕ) (T : ℝ) : Finset ℕ :=
  {j ∈ range (g*B) | 0 < j*A % B ∧ (↑(j*A % B) : ℝ) ≤ T}

theorem block_injective (hc : a.Coprime b) :
    Function.Injective (fun j : ℕ => (j/b,j*a%b)) := by
  intro i j e
  obtain ⟨h₁,h₂⟩ := Prod.mk.inj e
  have h : i % b = j % b := Nat.ModEq.cancel_right_of_coprime hc.symm.gcd_eq_one h₂
  exact (Nat.div_add_mod i b).symm.trans (by rw [h₁,h,Nat.div_add_mod])

theorem permute (hc : a.Coprime b) (hb : 0 < b) (k : ℕ) :
    (range (k*b)).image (fun j => (j/b,j*a%b)) = range k ×ˢ range b := by
  apply eq_of_subset_of_card_le
  · rw [image_subset_iff]
    intro j hj
    exact mem_product.mpr ⟨mem_range.mpr ((Nat.div_lt_iff_lt_mul hb).mpr (mem_range.mp hj)),
      mem_range.mpr (Nat.mod_lt _ hb)⟩
  · rw [card_image_of_injective _ (block_injective hc),card_product,card_range,card_range,card_range]

theorem count_scaled (hc : a.Coprime b) (hb : 0 < b) (hh : 0 < h) (g : ℕ)
    (ht : T < (↑(h*b) : ℝ)) :
    #(hits (h*a) (h*b) g T) = g*h*⌊T/h⌋₊ := by
  let k := g*h
  let t := ⌊T/h⌋₊
  have hp : (0 : ℝ) < h := by positivity
  have hlt : t < b := by
    apply Nat.lt_of_not_ge
    intro e
    have hv : (b : ℝ) ≤ T/h := (Nat.le_floor_iff (by
      by_contra! hneg
      have := Nat.floor_of_nonpos hneg.le
      unfold t at e
      omega)).mp e
    rw [Nat.cast_mul,mul_comm] at ht
    exact ht.not_ge ((le_div_iff₀ hp).mp hv)
  have he (j : ℕ) : (0 < j*(h*a) % (h*b) ∧ (↑(j*(h*a) % (h*b)) : ℝ) ≤ T) ↔
      j*a%b ∈ Ioc 0 t := by
    rw [mul_left_comm, Nat.mul_mod_mul_left, Nat.cast_mul, mem_Ioc]
    constructor
    · rintro ⟨hl,hu⟩
      exact ⟨Nat.pos_of_mul_pos_left hl,Nat.le_floor ((le_div_iff₀' hp).mpr hu)⟩
    · rintro ⟨hl,hu⟩
      have ht' : 0 ≤ T/h := by
        by_contra! neg
        unfold t at hu
        rw [Nat.floor_of_nonpos neg.le] at hu
        omega
      exact ⟨Nat.mul_pos hh hl,(le_div_iff₀' hp).mp ((Nat.le_floor_iff ht').mp hu)⟩
  let f := fun j : ℕ => (j/b,j*a%b)
  have e : (hits (h*a) (h*b) g T).image f = range k ×ˢ Ioc 0 t := by
    have e₁ : hits (h*a) (h*b) g T = (range (k*b)).filter (fun j => (f j).2 ∈ Ioc 0 t) := by
      unfold hits k
      rw [← mul_assoc]
      exact filter_congr (fun j _ => he j)
    rw [e₁,← filter_image (p := fun z : ℕ × ℕ => z.2 ∈ Ioc 0 t),show (range (k*b)).image f = _ from permute hc hb k]
    ext z
    simp only [mem_filter,mem_product,mem_range,mem_Ioc]
    omega
  have inj : Function.Injective f := block_injective hc
  rw [← card_image_of_injective _ inj,e,card_product,card_range,Nat.card_Ioc,Nat.sub_zero]

theorem count_hits (hb : 0 < B) (A g : ℕ) (ht : T < B) :
    #(hits A B g T) = g*A.gcd B*⌊T/(A.gcd B : ℝ)⌋₊ := by
  have hp := Nat.gcd_pos_of_pos_right A hb
  have hb' := Nat.div_pos (Nat.le_of_dvd hb (Nat.gcd_dvd_right A B)) hp
  have e := count_scaled (Nat.coprime_div_gcd_div_gcd hp) hb' hp g (T := T)
  rw [Nat.mul_div_cancel' (Nat.gcd_dvd_left A B),Nat.mul_div_cancel' (Nat.gcd_dvd_right A B)] at e
  exact e ht

theorem hits_lower (hb : 0 < B) (A g : ℕ) (ht : T < B) :
    (g : ℝ) * (T - A.gcd B) ≤ #(hits A B g T) := by
  rw [count_hits hb _ _ ht,Nat.cast_mul,Nat.cast_mul,mul_assoc]
  apply mul_le_mul_of_nonneg_left _ (by positivity)
  have hp : (0 : ℝ) < A.gcd B := by exact_mod_cast Nat.gcd_pos_of_pos_right A hb
  linarith [(div_lt_iff₀' hp).mp (Nat.lt_floor_add_one (T/A.gcd B))]

theorem hits_upper (hb : 0 < B) (A g : ℕ) (hT : 0 ≤ T) (ht : T < B) :
    (#(hits A B g T) : ℝ) ≤ g*T := by
  rw [count_hits hb _ _ ht,Nat.cast_mul,Nat.cast_mul,mul_assoc]
  apply mul_le_mul_of_nonneg_left _ (by positivity)
  have hp : (0 : ℝ) < A.gcd B := by exact_mod_cast Nat.gcd_pos_of_pos_right A hb
  exact (le_div_iff₀' hp).mp (Nat.floor_le (div_nonneg hT hp.le))

/-- A prime dividing both A and the quotient permits division of A and T by p. -/
theorem sub_left (hp : 0 < p) (hd : p ∣ A) (hb : 0 < B) (g : ℕ)
    (hT : 0 ≤ T) (ht : T < B) :
    (#{j ∈ hits A B g T | p ∣ j*A/B} : ℝ) ≤ g * (T/p) := by
  obtain ⟨c,rfl⟩ := hd
  have hp' : (1 : ℝ) ≤ p := by exact_mod_cast hp
  have ht' : T / p < B := (div_le_self hT hp').trans_lt ht
  apply le_trans _ (hits_upper hb c g (by positivity) ht')
  apply Nat.cast_le.mpr
  apply card_le_card
  intro j hj
  obtain ⟨hj,dv⟩ := mem_filter.mp hj
  obtain ⟨hj,hl,hu⟩ := mem_filter.mp hj
  obtain ⟨u,eq⟩ := dv
  have e : p * (j*c % B) = j*(p*c) % B := by
    have e := Nat.div_add_mod (j*(p*c)) B
    rw [eq, mul_left_comm B p u, mul_left_comm j p c] at e
    rw [← Nat.mul_mod_mul_left p (j*c) B]
    have l := Nat.mod_lt (j*(p*c)) hb
    have hle : B ≤ p*B := by nlinarith
    rw [← e,← mul_assoc,Nat.mul_add_mod_self_left,mul_left_comm p j c,Nat.mod_eq_of_lt (l.trans_le hle)]
  refine mem_filter.mpr ⟨hj, Nat.pos_of_mul_pos_left (e.symm ▸ hl), ?_⟩
  rw [le_div_iff₀' (by positivity),← Nat.cast_mul,e]
  exact hu

/-- A prime dividing B and j permits division of B, j and T by p. -/
theorem sub_right (hp : 0 < p) (hd : p ∣ B) (hb : 0 < B) (A g : ℕ)
    (hT : 0 ≤ T) (ht : T < B) :
    (#{j ∈ hits A B g T | p ∣ j} : ℝ) ≤ g * (T/p) := by
  obtain ⟨c,rfl⟩ := hd
  have hc := Nat.pos_of_mul_pos_left hb
  have ht' : T/p < c := (div_lt_iff₀' (by positivity)).mpr (by simpa using ht)
  apply le_trans _ (hits_upper hc A g (by positivity) ht')
  apply Nat.cast_le.mpr
  apply card_le_card_of_injOn (fun j => j / p)
  · intro j hj
    obtain ⟨hj,dv⟩ := mem_filter.mp hj
    obtain ⟨j,rfl⟩ := dv
    obtain ⟨hj,hl,hu⟩ := mem_filter.mp hj
    rw [mem_range, mul_left_comm, Nat.mul_lt_mul_left hp] at hj
    rw [mul_assoc,Nat.mul_mod_mul_left] at hl hu
    change p*j/p ∈ hits A c g (T/p)
    rw [Nat.mul_div_cancel_left _ hp]
    refine mem_filter.mpr ⟨mem_range.mpr hj,Nat.pos_of_mul_pos_left hl,?_⟩
    rwa [le_div_iff₀' (by positivity),← Nat.cast_mul]
  · intro i hi j hj eq
    have e := congrArg (· * p) eq
    rwa [Nat.div_mul_cancel (mem_filter.mp hi).2, Nat.div_mul_cancel (mem_filter.mp hj).2] at e

end
end TwoGrids.Mass
