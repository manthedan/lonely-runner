module
public import BandLaws.Tools

@[expose] public section
noncomputable section
open Finset MeasureTheory
open scoped Classical
namespace BandLaws
variable {N H D M b s v x y z u d : ℕ} {V : Finset ℕ}

lemma distance_iff (N : ℕ) (V : Finset ℕ) (t : ℝ) :
    Clear N V t ↔ ∀ v ∈ V, 1 / (N : ℝ) < |v * t - round (v * t)| :=
  ⟨fun h v hv => h v hv _, fun h v hv k => (h v hv).trans_le (round_le _ k)⟩

lemma scaled (hn : 0 < N) (hm : 0 < M) (k : ℤ) :
    1 / (N : ℝ) < |v * (b / (M : ℝ)) - k| ↔
      M / N < ((v : ℤ) * b - k * M).natAbs := by
  rw [Nat.div_lt_iff_lt_mul hn, ← Nat.cast_lt (α := ℝ)]
  rw [Nat.cast_mul, ← Int.cast_natCast (R := ℝ) (Int.natAbs _), Int.natCast_natAbs]
  push_cast
  rw [show (v : ℝ) * (b / (M : ℝ)) - k = (v * (b : ℝ) - k * M) / M by field_simp,
    abs_div, abs_of_pos (by positivity : (0 : ℝ) < M)]
  field_simp

lemma cong_iff (j : ℤ) :
    (j : ZMod M) = v * (b : ZMod M) ↔ ∃ k : ℤ, (v : ℤ) * b - k * M = j := by
  rw [← Int.cast_natCast v, ← Int.cast_natCast b, ← Int.cast_mul,
    ZMod.intCast_eq_intCast_iff, Int.modEq_iff_dvd]
  constructor
  · rintro ⟨k, h⟩
    exact ⟨k, by linarith⟩
  · rintro ⟨k, h⟩
    exact ⟨k, by linarith⟩

lemma band_iff (hn : 0 < N) (hm : 0 < M) (hi : (b : ZMod M) * s = 1) :
    Clear N V (b / (M : ℝ)) ↔ Avoid N V M s := by
  constructor
  · intro h v hv j hj he
    have he' : (j : ZMod M) = v * (b : ZMod M) := by
      rw [he, mul_assoc, mul_comm (s : ZMod M), hi, mul_one]
    obtain ⟨k, rfl⟩ := (cong_iff j).mp he'
    exact (not_lt.mpr hj) ((scaled hn hm k).mp (h v hv k))
  · intro h v hv k
    rw [scaled hn hm]
    by_contra! he
    apply h v hv _ he
    rw [(cong_iff _).mpr ⟨k, rfl⟩, mul_assoc, hi, mul_one]

lemma units_mem : b ∈ units M ↔ b < M ∧ b.Coprime M := by simp [units]

lemma units_card (M : ℕ) : (units M).card = M.totient := by
  simp only [units, Nat.totient_eq_card_coprime, Nat.coprime_comm (m := M)]

def invRep (M b : ℕ) := ((b : ZMod M)⁻¹).val

lemma inv_eq (h : b.Coprime M) : (b : ZMod M) * invRep M b = 1 :=
  ZMod.mul_val_inv h

lemma inv_mem (hb : b ∈ units M) : invRep M b ∈ units M := by
  obtain ⟨lt, c⟩ := units_mem.mp hb
  have : NeZero M := ⟨by omega⟩
  exact units_mem.mpr ⟨ZMod.val_lt _, (ZMod.isUnit_iff_coprime ..).mp
    (isUnit_of_mul_isUnit_right (inv_eq c ▸ isUnit_one : IsUnit ((b : ZMod M) * invRep M b)))⟩

lemma cast_inj (a : b < M) (c : s < M) (e : (b : ZMod M) = s) : b = s := by
  simpa [Nat.mod_eq_of_lt a, Nat.mod_eq_of_lt c] using (ZMod.natCast_eq_natCast_iff' ..).mp e

lemma inv_twice (hb : b ∈ units M) : invRep M (invRep M b) = b := by
  have c := (units_mem.mp hb).2
  have i := (units_mem.mp (inv_mem hb)).2
  apply cast_inj (units_mem.mp (inv_mem (inv_mem hb))).1 (units_mem.mp hb).1
  exact (ZMod.isUnit_iff_coprime .. |>.mpr i).mul_right_inj.mp
    (by rw [inv_eq i, mul_comm, inv_eq c])

lemma count_avoid (hn : 0 < N) (hm : 0 < M) (V : Finset ℕ) :
    K N V M = ((units M).filter (Avoid N V M)).card := by
  apply card_bij (fun b _ => invRep M b)
  · intro b hb
    obtain ⟨h, c⟩ := mem_filter.mp hb
    exact mem_filter.mpr ⟨inv_mem h, (band_iff hn hm (inv_eq (units_mem.mp h).2)).mp c⟩
  · intro b hb a ha e
    simpa only [inv_twice (mem_filter.mp hb).1, inv_twice (mem_filter.mp ha).1] using
      congrArg (invRep M) e
  · intro s hs
    obtain ⟨h, c⟩ := mem_filter.mp hs
    exact ⟨invRep M s, mem_filter.mpr ⟨inv_mem h,
      (band_iff hn hm (by rw [mul_comm, inv_eq (units_mem.mp h).2] :
        (invRep M s : ZMod M) * s = 1)).mpr c⟩, inv_twice h⟩

lemma avoid_free (h : Avoid N V M s) : Free V M := by
  intro v hv hd
  apply h v hv 0 (by simp)
  simpa using (ZMod.natCast_eq_zero_iff ..).mpr hd

lemma blocked (hn : 0 < N) (hm : 0 < M) (h : ¬ Free V M) : K N V M = 0 := by
  rw [count_avoid hn hm, card_eq_zero, filter_eq_empty_iff]
  exact fun _ _ a => h (avoid_free a)

lemma zero_band (hm : 0 < M) (hl : M < N) (h : Free V M) : K N V M = M.totient := by
  rw [count_avoid (by omega) hm, ← units_card, filter_true_of_mem]
  intro b _ v hv j hj
  rw [Nat.div_eq_of_lt hl] at hj
  obtain rfl : j = 0 := by omega
  simpa [ZMod.natCast_eq_zero_iff] using h v hv
