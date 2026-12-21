module
public import BandLaws.Wall

@[expose] public section
noncomputable section
open Finset MeasureTheory
open scoped Classical
namespace BandLaws
variable {N H D M b s v x y z u d : ℕ} {V : Finset ℕ}

lemma gcd_safe (hm : 0 < M) (c : s.Coprime M) (e : fold M v = fold M (x * s)) :
    v.gcd M = x.gcd M := by
  have h : ∀ {d}, d ∣ M → (d ∣ v ↔ d ∣ x * s) := by
    intro d hd
    have l := reduce_fold hm (Nat.pos_of_dvd_of_pos hd hm) hd e
    rw [fold_iff (Nat.pos_of_dvd_of_pos hd hm)] at l
    rw [← ZMod.natCast_eq_zero_iff, ← ZMod.natCast_eq_zero_iff (x * s)]
    rcases l with l|l <;> simp [l]
  rw [← c.gcd_mul_right_cancel x]
  exact Nat.dvd_antisymm
    (Nat.dvd_gcd ((h (Nat.gcd_dvd_right ..)).mp (Nat.gcd_dvd_left ..)) (Nat.gcd_dvd_right ..))
    (Nat.dvd_gcd ((h (Nat.gcd_dvd_right ..)).mpr (Nat.gcd_dvd_left ..)) (Nat.gcd_dvd_right ..))

def hits (M v : ℕ) (a : ZMod M) := (units M).filter fun b : ℕ => (v : ZMod M) * b = a

lemma hits_bound (hm : 0 < M) (a : ZMod M) : (hits M v a).card ≤ v.gcd M := by
  have h := Nat.gcd_dvd_left M v
  have p := Nat.pos_of_dvd_of_pos (Nat.div_dvd_of_dvd h) hm
  rw [Nat.gcd_comm, ← card_range (M.gcd v)]
  apply card_le_card_of_injOn (fun b => b / (M / M.gcd v))
  · intro b hb
    have l := (units_mem.mp (mem_filter.mp hb).1).1
    exact mem_range.mpr ((Nat.div_lt_iff_lt_mul p).mpr (by rwa [Nat.mul_div_cancel' h]))
  · intro b hb c hc e
    have k := (mem_filter.mp hb).2.trans (mem_filter.mp hc).2.symm
    rw [← Nat.cast_mul, ← Nat.cast_mul, ZMod.natCast_eq_natCast_iff] at k
    have l : b % (M / M.gcd v) = c % (M / M.gcd v) := k.cancel_left_div_gcd hm
    dsimp at e
    exact (Nat.div_add_mod b (M / M.gcd v)).symm.trans (by rw [e, l, Nat.div_add_mod])

def killed (N M v : ℕ) :=
  (Icc 1 (M / N / v.gcd M)).biUnion fun i =>
    hits M v ((i * v.gcd M : ℕ) : ZMod M) ∪ hits M v (-((i * v.gcd M : ℕ) : ZMod M))

lemma killed_bound (hm : 0 < M) (N v : ℕ) : (killed N M v).card ≤ 2 * (M / N) := by
  refine card_biUnion_le.trans ?_
  calc
    _ ≤ ∑ _ ∈ Icc 1 (M / N / v.gcd M), (v.gcd M + v.gcd M) := sum_le_sum fun _ _ =>
      (card_union_le ..).trans (Nat.add_le_add (hits_bound hm _) (hits_bound hm _))
    _ ≤ _ := by
      rw [sum_const, smul_eq_mul, Nat.card_Icc, Nat.add_sub_cancel]
      nlinarith [Nat.div_mul_le_self (M / N) (v.gcd M)]

lemma hit_covers (hm : 0 < M) (c : b ∈ units M) (f : ¬ M ∣ v) (h : x ≤ M / N)
    (e : (v : ZMod M) * b = x ∨ (v : ZMod M) * b = -(x : ZMod M)) :
    v.gcd M ≤ M / N ∧ b ∈ killed N M v := by
  have cp := (units_mem.mp c).2
  have eq : x.gcd M = v.gcd M := by
    apply gcd_safe hm cp
    rw [fold_iff hm, Nat.cast_mul]
    rcases e with e|e
    · exact Or.inl e.symm
    · exact Or.inr (by rw [e, neg_neg])
  have pos : 0 < x := by
    by_contra! g
    rw [Nat.eq_zero_of_le_zero g, Nat.gcd_zero_left] at eq
    exact f (eq.symm ▸ Nat.gcd_dvd_left v M)
  have d : v.gcd M ∣ x := eq ▸ Nat.gcd_dvd_left x M
  have g := Nat.le_of_dvd pos d
  refine ⟨g.trans h, mem_biUnion.mpr ⟨x / v.gcd M, mem_Icc.mpr
    ⟨Nat.div_pos g (Nat.gcd_pos_of_pos_right v hm), Nat.div_le_div_right h⟩, ?_⟩⟩
  rw [Nat.div_mul_cancel d]
  exact mem_union.mpr (e.imp (fun a => mem_filter.mpr ⟨c, a⟩) (fun a => mem_filter.mpr ⟨c, a⟩))

lemma obstruction (hn : 0 < N) (hm : 0 < M) (f : Free V M) :
    M.totient ≤ K N V M + 2 * (M / N) * (V.filter fun v => v.gcd M ≤ M / N).card := by
  let S := V.filter fun v => v.gcd M ≤ M / N
  have sub : units M ⊆ nums N V M ∪ S.biUnion (killed N M) := by
    intro b hb
    by_cases h : Clear N V (b / (M : ℝ))
    · exact mem_union_left _ (mem_filter.mpr ⟨hb, h⟩)
    unfold Clear at h
    push Not at h
    obtain ⟨v, hv, k, hk⟩ := h
    let j := (v : ℤ) * b - k * M
    have l : j.natAbs ≤ M / N := le_of_not_gt fun g => hk.not_gt ((scaled hn hm k).mpr g)
    have e : (j : ZMod M) = v * (b : ZMod M) := (cong_iff j).mpr ⟨k, rfl⟩
    have eq : (v : ZMod M) * b = j.natAbs ∨ (v : ZMod M) * b = -(j.natAbs : ZMod M) := by
      rw [← e, ← Int.cast_natCast (R := ZMod M), Int.natCast_natAbs]
      rcases le_total 0 j with a|a
      · left; rw [abs_of_nonneg a]
      · right; rw [abs_of_nonpos a, Int.cast_neg, neg_neg]
    obtain ⟨g, a⟩ := hit_covers hm hb (f v hv) l eq
    exact mem_union_right _ (mem_biUnion.mpr ⟨v, mem_filter.mpr ⟨hv, g⟩, a⟩)
  rw [← units_card]
  refine (card_le_card sub).trans ((card_union_le ..).trans (Nat.add_le_add_left ?_ _))
  refine card_biUnion_le.trans ((sum_le_sum (fun v _ => killed_bound hm N v)).trans ?_)
  simp [S, mul_comm]
