module

public import OddCubes.CellCount

/-! # The residual group-theoretic input

The rectangular types of Eberhard–Mellon, Lemma 3.2 case 9, already
have numerical cell partitions. Thus the counting argument needs only a
single covering assertion for the remaining transitive types.
-/

@[expose] public section
open Equiv Filter
namespace OddCubes

/-- Case 9 has two cells with block size m and parameters u and m-u. -/
theorem rectangular_cells {m u v : ℕ} (hu : 0 < u) (hu' : u < m)
    (hv : 0 < v) (hv' : v < m) (π : Perm (Fin 4)) :
    let s := ![u*v,u*(m-v),(m-u)*v,(m-u)*(m-v)]
    HasCellPartition (m^2) (s (π 0),s (π 1),s (π 2)) := by
  have hm : 0 < m := by omega
  have hmu := Nat.sub_pos_of_lt hu'
  have hmv := Nat.sub_pos_of_lt hv'
  refine ⟨m,Nat.mem_divisors.mpr ⟨dvd_pow_self _ (by decide),by positivity⟩,
    u*v,u*(m-v),(m-u)*v,(m-u)*(m-v),?_,π,rfl⟩
  refine ⟨by positivity, by positivity, by positivity, by positivity,
    Or.inr (Or.inl ⟨u,m-u,hu,hmu,?_,dvd_mul_right ..,dvd_mul_right ..,?_,
      dvd_mul_right ..,dvd_mul_right ..,?_⟩)⟩
  · rw [sq,Nat.mul_div_cancel _ hm,Nat.add_sub_of_le hu'.le]
  · rw [← mul_add,Nat.add_sub_of_le hv'.le]
  · rw [← mul_add,Nat.add_sub_of_le hv'.le]

/-- This structural input remains to be proved. Cases 6–8 and 10 are
absent because a part is one or two parts coincide. -/
def TransitiveTypes : Prop :=
  ∀ n : ℕ, 36 < n → ∀ t ∈ exceptional n \ oneOrRepeated n, HasCellPartition n t

theorem TransitiveTypes.count (h : TransitiveTypes) :
    ∃ C : ℝ, ∀ᶠ n : ℕ in atTop,
      ((exceptional n \ oneOrRepeated n).card : ℝ) ≤ C * (n : ℝ)^2 * n.divisors.card := by
  refine ⟨72,?_⟩
  filter_upwards [eventually_gt_atTop 36] with n hn
  exact_mod_cast card_le_of_cell_partitions (h n hn)

end OddCubes
