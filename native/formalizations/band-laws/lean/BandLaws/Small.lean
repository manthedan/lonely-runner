module
public import BandLaws.Lifts

@[expose] public section
noncomputable section
open Finset MeasureTheory
open scoped Classical
namespace BandLaws
variable {N H D M b s v x y z u d : ℕ} {V : Finset ℕ}

variable {C U L : ℕ}

lemma automatic (hV : Bounded V (C * N)) (hn : 0 < N) (a : C * N + C * u < M)
    (b : M < (C + 1) * N) (_hu : 0 < u) (h : Disjoint (multiples C u) V) :
    Avoid N V M u := by
  intro v hv j hj e
  obtain ⟨p, l⟩ := hV v hv
  have c : j.natAbs ≤ C := by
    have := (Nat.div_lt_iff_lt_mul hn).mpr b
    omega
  have lt : j.natAbs * u ≤ C * u := Nat.mul_le_mul_right u c
  have g : (v : ZMod M) = (j.natAbs * u : ℕ) ∨ (v : ZMod M) = -((j.natAbs * u : ℕ) : ZMod M) := by
    rw [e, Nat.cast_mul, ← Int.cast_natCast (R := ZMod M) j.natAbs, Int.natCast_natAbs]
    rcases le_total 0 j with g|g
    · left; rw [abs_of_nonneg g]
    · right; rw [abs_of_nonpos g, Int.cast_neg, neg_mul, neg_neg]
  rcases g with g|g
  · have eq := cast_inj (by omega : v < M) (by omega : j.natAbs * u < M) g
    have jpos : 0 < j.natAbs := by
      by_contra! t
      rw [Nat.eq_zero_of_le_zero t, zero_mul] at eq
      omega
    exact Finset.disjoint_left.mp h (mem_image.mpr ⟨_, mem_Icc.mpr ⟨jpos, c⟩, eq.symm⟩) hv
  · rw [← add_eq_zero_iff_eq_neg, ← Nat.cast_add, ZMod.natCast_eq_zero_iff] at g
    have := Nat.le_of_dvd (by omega) g
    omega

lemma small_count (hV : Bounded V (C * N)) (hn : 0 < N) (hc : 0 < C)
    (l : C * U ≤ L) (_t : L < N) (S : Finset ℕ)
    (hs : ∀ u ∈ S, u ∈ Icc 1 U ∧ Disjoint (multiples C u) V) :
    ∑ u ∈ S, ((Ioo (C * N + L) ((C + 1) * N)).filter fun M => u.Coprime M).card ≤
      ∑ M ∈ Ioo (C * N) ((C + 1) * N), K N V M := by
  simp_rw [card_filter]
  rw [sum_comm]
  refine le_trans ?_ (sum_le_sum_of_subset (f := K N V)
    (show Ioo (C * N + L) ((C + 1) * N) ⊆ Ioo (C * N) ((C + 1) * N) by intro m hm; simp at *; omega))
  apply sum_le_sum
  intro m hm
  obtain ⟨a, b⟩ := mem_Ioo.mp hm
  rw [← card_filter, count_avoid hn (by omega)]
  apply card_le_card
  intro u h
  obtain ⟨g, c⟩ := mem_filter.mp h
  obtain ⟨e, d⟩ := hs u g
  obtain ⟨p, q⟩ := mem_Icc.mp e
  have y : C * u ≤ L := (Nat.mul_le_mul_left C q).trans l
  exact mem_filter.mpr ⟨units_mem.mpr ⟨by nlinarith, c⟩, automatic hV hn (by omega) b p d⟩

lemma rough_coprime (h : ∀ p : ℕ, p.Prime → p ≤ C → p ∣ D)
    (c : u.Coprime D) (p : 0 < x) (l : x ≤ C) : u.Coprime x := by
  apply Nat.coprime_of_dvd
  intro q hq g d
  exact hq.ne_one ((c.of_dvd_left g).eq_one_of_dvd (h q hq ((Nat.le_of_dvd p d).trans l)))

lemma rough_disjoint (h : ∀ p : ℕ, p.Prime → p ≤ C → p ∣ D)
    (cx : x.Coprime D) (cy : y.Coprime D) (ne : x ≠ y) :
    Disjoint (multiples C x) (multiples C y) := by
  apply Finset.disjoint_left.mpr
  intro v hx hy
  obtain ⟨i, hi, rfl⟩ := mem_image.mp hx
  obtain ⟨j, hj, e⟩ := mem_image.mp hy
  obtain ⟨ip, il⟩ := mem_Icc.mp hi
  obtain ⟨jp, jl⟩ := mem_Icc.mp hj
  apply ne
  exact Nat.dvd_antisymm
    ((rough_coprime h cx jp jl).dvd_of_dvd_mul_left (e ▸ dvd_mul_left .. : x ∣ j * y))
    ((rough_coprime h cy ip il).dvd_of_dvd_mul_left (e ▸ dvd_mul_left .. : y ∣ i * x))

lemma rough_count (h : ∀ p : ℕ, p.Prime → p ≤ C → p ∣ D) (l : C * U ≤ L) (V : Finset ℕ) :
    (eligible (Icc 1 U) D).card ≤
      ((eligible (Icc 1 U) D).filter fun u => Disjoint (multiples C u) V).card +
        (V ∩ Icc 1 L).card := by
  let S := eligible (Icc 1 U) D
  let P := fun u => Disjoint (multiples C u) V
  have g : ∀ u ∈ S.filter (fun u => ¬ P u), ∃ v, v ∈ multiples C u ∧ v ∈ V :=
    fun _ hu => Finset.not_disjoint_iff.mp (mem_filter.mp hu).2
  choose! f hf using g
  have b : (S.filter fun u => ¬ P u).card ≤ (V ∩ Icc 1 L).card := by
    apply card_le_card_of_injOn f
    · intro u hu
      obtain ⟨i, hi, e⟩ := mem_image.mp (hf u hu).1
      obtain ⟨p, q⟩ := mem_Icc.mp hi
      obtain ⟨a, c⟩ := mem_Icc.mp (mem_filter.mp (mem_filter.mp hu).1).1
      exact mem_inter.mpr ⟨(hf u hu).2, mem_Icc.mpr ⟨by nlinarith, by nlinarith⟩⟩
    · intro x hx y hy e
      by_contra ne
      exact Finset.disjoint_left.mp (rough_disjoint h (mem_filter.mp (mem_filter.mp hx).1).2
        (mem_filter.mp (mem_filter.mp hy).1).2 ne) (hf x hx).1 (e.symm ▸ (hf y hy).1)
  exact (card_filter_add_card_filter_not (s := S) P).symm.le.trans (Nat.add_le_add_left b _)
