module
public import BandLaws.Farey
public import BandLaws.Lower

@[expose] public section
noncomputable section
open Finset MeasureTheory
open scoped Classical
namespace BandLaws
variable {N H D M b s v x y z u d : ℕ} {V : Finset ℕ}

def wings (H q i : ℕ) : Set ℝ :=
  Set.Icc (i / (q : ℝ)) (i / (q : ℝ) + 1 / (q * (H : ℝ))) ∪
  Set.Icc (((i : ℝ) + 1) / q - 1 / (q * (H : ℝ))) (((i : ℝ) + 1) / q)

def short (H : ℕ) (R : ℝ) := ⋃ q ∈ Icc 1 ⌊R⌋₊, ⋃ i ∈ range q, wings H q i
def near (H : ℕ) (R : ℝ) (p : Point) :=
  Set.Icc (center p - 1 / (R * H)) (center p + 1 / (R * H))

lemma short_cost (hh : 0 < H) {R : ℝ} (hr : 0 ≤ R) :
    volume.real (short H R) ≤ 2 * R / H := by
  unfold short
  refine (measureReal_biUnion_finset_le ..).trans ?_
  calc
    _ ≤ ∑ _q ∈ Icc 1 ⌊R⌋₊, 2 / (H : ℝ) := by
      apply sum_le_sum
      intro q hq
      have qpos : 0 < q := (mem_Icc.mp hq).1
      refine (measureReal_biUnion_finset_le ..).trans ?_
      calc
        _ ≤ ∑ _i ∈ range q, (1 / (q * (H : ℝ)) + 1 / (q * (H : ℝ))) := by
          apply sum_le_sum
          intro i _
          unfold wings
          refine (measureReal_union_le ..).trans ?_
          rw [Real.volume_real_Icc, Real.volume_real_Icc, add_sub_cancel_left, sub_sub_cancel,
            max_eq_left (by positivity)]
        _ = _ := by rw [sum_const, card_range, nsmul_eq_mul]; field_simp; ring
    _ = 2 * (⌊R⌋₊ : ℝ) / H := by simp; ring
    _ ≤ _ := by gcongr; exact Nat.floor_le hr

lemma cover (hh : 0 < H) (hv : V.Nonempty) (hV : Bounded V H) {R : ℝ} (hr : 0 < R) :
    {t ∈ Set.Ioo 0 1 | Clear N V t} ⊆
      short H R ∪ ⋃ p ∈ points N V (2 * H), near H R p := by
  rintro t ⟨ht, hc⟩
  obtain ⟨a, q, b, r, c⟩ := cell_exists (by omega : 0 < 2 * H) ht
  have z := witnessed_end hv hV hc c
  obtain ⟨hq, hr', _, _, d, aq, _, e, l, u⟩ := c
  have len : b / (r : ℝ) - a / (q : ℝ) = 1 / (q * (r : ℝ)) := by
    have e' : (b : ℝ) * q = a * (r : ℝ) + 1 := by exact_mod_cast e
    field_simp
    linarith
  by_cases h : R * H ≤ (q : ℝ) * r
  · right
    have w := one_div_le_one_div_of_le (by positivity) h
    rcases z with z|z
    · exact Set.mem_iUnion₂.mpr ⟨⟨q, a⟩, z, by unfold near center; dsimp; constructor <;> linarith⟩
    · exact Set.mem_iUnion₂.mpr ⟨⟨r, b⟩, z, by unfold near center; dsimp; constructor <;> linarith⟩
  left
  rcases le_total q r with qr|rq
  · have rh : H ≤ r := by omega
    have small : (q : ℝ) ≤ R := le_of_not_gt (fun g => h (mul_le_mul g.le
      (by exact_mod_cast rh) (by positivity) (by positivity)))
    have w : 1 / (q * (r : ℝ)) ≤ 1 / (q * (H : ℝ)) := by gcongr
    exact Set.mem_iUnion₂.mpr ⟨q, mem_Icc.mpr ⟨hq, Nat.le_floor small⟩,
      Set.mem_iUnion₂.mpr ⟨a, mem_range.mpr aq, Or.inl ⟨l, by linarith⟩⟩⟩
  · have qh : H ≤ q := by omega
    have small : (r : ℝ) ≤ R := le_of_not_gt (fun g => h (by
      rw [mul_comm R]; exact mul_le_mul (by exact_mod_cast qh) g.le (by positivity) (by positivity)))
    have w : 1 / (q * (r : ℝ)) ≤ 1 / (r * (H : ℝ)) := by rw [mul_comm (r : ℝ)]; gcongr
    have bp : 0 < b := by by_contra! hb; rw [Nat.eq_zero_of_le_zero hb, zero_mul] at e; omega
    have br : b ≤ r := by
      by_contra! hb
      nlinarith
    have g : ((b - 1 : ℕ) : ℝ) + 1 = b := by exact_mod_cast Nat.sub_add_cancel bp
    refine Set.mem_iUnion₂.mpr ⟨r, mem_Icc.mpr ⟨hr', Nat.le_floor small⟩,
      Set.mem_iUnion₂.mpr ⟨b - 1, mem_range.mpr (by omega), Or.inr ?_⟩⟩
    rw [g]
    exact ⟨by linarith, u⟩

lemma upper (hh : 0 < H) (hv : V.Nonempty) (hV : Bounded V H) (N : ℕ) :
    miss N V ≤ 4 * Real.sqrt ((total N V (2 * H) : ℝ) / H^2) := by
  by_cases h : total N V (2 * H) = 0
  · have empty : {t ∈ Set.Ioo 0 1 | Clear N V t} = ∅ := by
      apply Set.eq_empty_of_forall_notMem
      rintro t ⟨ht, hc⟩
      obtain ⟨a, q, b, r, c⟩ := cell_exists (by omega : 0 < 2 * H) ht
      have e := card_eq_zero.mp ((points_card N V (2 * H)).trans h)
      have f := witnessed_end hv hV hc c
      simp [e] at f
    rw [miss, empty, h]; simp
  let R := Real.sqrt (total N V (2 * H))
  have hr : 0 < R := by unfold R; positivity
  have comp : IsCompact (short H R ∪ ⋃ p ∈ points N V (2 * H), near H R p) := by
    apply IsCompact.union
    · exact (finite_toSet _).isCompact_biUnion fun _ _ =>
        (finite_toSet _).isCompact_biUnion fun _ _ => isCompact_Icc.union isCompact_Icc
    · exact (finite_toSet _).isCompact_biUnion fun _ _ => isCompact_Icc
  refine (measureReal_mono (cover hh hv hV hr) comp.measure_lt_top.ne).trans
    ((measureReal_union_le ..).trans ?_)
  refine (add_le_add (short_cost hh hr.le) (measureReal_biUnion_finset_le ..)).trans ?_
  have e : ∀ p : Point, volume.real (near H R p) = 2 / (R * H) := by
    intro p
    rw [near, Real.volume_real_Icc, show center p + 1 / (R * H) - (center p - 1 / (R * H)) =
      2 / (R * H) by ring, max_eq_left (by positivity)]
  simp_rw [e]
  rw [sum_const, nsmul_eq_mul, points_card, Real.sqrt_div (by positivity),
    Real.sqrt_sq (by positivity)]
  change 2 * R / H + (total N V (2 * H) : ℝ) * (2 / (R * H)) ≤ 4 * (R / H)
  have sq : R^2 = (total N V (2 * H) : ℝ) := Real.sq_sqrt (by positivity)
  field_simp
  nlinarith

lemma zero_iff (hn : 0 < N) (hh : N ≤ H) (hv : V.Nonempty) (hV : Bounded V H) :
    miss N V = 0 ↔ total N V (2 * H) = 0 := by
  have h : 0 < H := by omega
  constructor
  · intro e
    have l := lower hn hh hv hV
    rw [e] at l
    by_contra he
    exact l.not_gt (by positivity)
  · intro e
    have l := upper h hv hV N
    rw [e] at l
    exact le_antisymm (by simpa using l) measureReal_nonneg
