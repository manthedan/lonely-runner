module

public import GroupCubes.Parity

/-! The correlation obstruction in the narrow range. -/
@[expose] public section
noncomputable section
namespace GroupCubes
open Finset
open scoped Classical
variable {G : Type*} [AddCommGroup G] [Fintype G]

def corr (f : G → ℚ) (x : G) := avg fun z => f z * f (z+x)
def crossAvg (f : G → ℚ) (t : G) := avg fun z => f z * f ((2:ℕ) • z + t)

lemma mean_cross (f : G → ℚ) : avg (crossAvg f) = avg f ^ 2 := by
  change avg (fun t => avg fun z => f z * f ((2:ℕ) • z + t)) = _
  rw [avg_comm]
  simp only [avg_mul, shiftL, avg_mul', sq]

lemma corr_mean (f : G → ℚ) : avg (corr f) = avg f ^ 2 := by
  change avg (fun x => avg fun z => f z * f (z + x)) = _
  rw [avg_comm]
  simp only [avg_mul, shiftL, avg_mul', sq]

lemma second_cross (f : G → ℚ) : avg (fun t => crossAvg f t ^ 2) =
    avg (fun x => corr f x * corr f ((2:ℕ) • x)) := by
  let w := fun (t z : G) => f z * f ((2:ℕ) • z+t)
  have point (t : G) : crossAvg f t ^ 2 = avg (fun x => avg (fun z => w t z * w t (z+x))) := by
    rw [avg_comm]
    simp only [avg_mul, shiftL, avg_mul']
    exact sq (avg (w t))
  have inner (x z : G) : avg (fun t => w t z * w t (z+x)) =
      f z * f (z+x) * corr f ((2:ℕ) • x) := by
    rw [corr, ← shiftL ((2:ℕ) • z) (fun t => f t * f (t + (2:ℕ) • x)), ← avg_mul]
    apply avg_congr
    intro t
    dsimp only [w]
    rw [smul_add, add_right_comm ((2:ℕ) • z)]
    ring
  rw [avg_congr point, avg_comm]
  apply avg_congr
  intro x
  rw [avg_comm, avg_congr (inner x), avg_mul']
  rfl

lemma corr_lower (f : G → ℚ) :
    (avg f ^ 2)^2 ≤ avg (fun x => corr f x * corr f ((2:ℕ) • x)) := by
  rw [← second_cross, ← mean_cross]
  exact avg_sq _

lemma corr_link (B : Finset G) (x : G) : corr (hit B) x = dens (link B x) := by
  apply avg_congr
  intro z
  by_cases hz : z ∈ B <;> simp [hit, hz]

lemma corr_le (B : Finset G) (x : G) : corr (hit B) x ≤ dens B := by
  rw [corr_link]
  exact dens_mono (filter_subset _ _)

lemma corr_compl (B : Finset G) (x : G) :
    corr (hit Bᶜ) x = 1 - 2 * dens B + dens (link B x) := by
  have point (z : G) : hit Bᶜ z * hit Bᶜ (z+x) =
      1 - hit B z - hit B (z+x) + hit (link B x) z := by
    by_cases hz : z ∈ B <;> by_cases hx : z+x ∈ B <;> norm_num [hit, hz, hx]
  unfold corr dens
  rw [avg_congr point, avg_add, avg_sub, avg_sub, shift, avg_const]
  ring

lemma compl_dens (B : Finset G) : dens Bᶜ = 1 - dens B := by
  have point (x : G) : hit Bᶜ x = 1 - hit B x := by
    by_cases hx : x ∈ B <;> simp [hit, hx]
  unfold dens
  rw [avg_congr point, avg_sub, avg_const]

/-- If a step x has no pair, a hit at 2z forces a missing pair at z or at 2z+x. -/
lemma has_pair {C : Finset G} (s : Small G) (hc : 498/1000 ≤ dens C)
    (hd : 496/1000 ≤ layer C 2) (hn : ∀ x ∈ C, (2:ℕ) • x ∉ C) (x : G) :
    ∃ y ∈ C, x+y ∈ C := by
  by_contra! hp
  let gap := fun y => 1 - (hit C y + hit C (x+y))
  have hg (y : G) : 0 ≤ gap y := sub_nonneg.mpr (avoid_two (hp y))
  have hh : avg gap = 1 - 2 * dens C := by
    unfold gap dens
    rw [avg_sub, avg_add, avg_const, shiftL]
    ring
  have point (z : G) : hit C ((2:ℕ) • z) ≤ gap z + gap (x + (2:ℕ) • z) := by
    by_cases hz : (2:ℕ) • z ∈ C
    · have hz' : z ∉ C := fun e => hn z e hz
      rw [hit_of hz]
      by_cases hx : x+z ∈ C
      · have h₁ := hp _ hz
        have h₂ : x + (x+(2:ℕ) • z) ∉ C := by
          rw [show x + (x+(2:ℕ) • z) = (2:ℕ) • (x+z) by abel]
          exact hn _ hx
        have : gap (x+(2:ℕ) • z) = 1 := by simp [gap, h₁, h₂]
        linarith [hg z]
      · have : gap z = 1 := by simp [gap, hz', hx]
        linarith [hg (x+(2:ℕ) • z)]
    · rw [hit_not hz]
      exact add_nonneg (hg _) (hg _)
  have hu := s.avg_double (f := fun y => gap (x+y)) fun y => hg _
  rw [shiftL] at hu
  have hv := avg_mono point
  rw [avg_add] at hv
  unfold layer at hd
  linarith

lemma corr_upper {C B : Finset G} (hc : 498/1000 ≤ dens C)
    (hd : 496/1000 ≤ layer C 2) (hb : dens B ≤ 256/1000)
    (hn : ∀ x ∈ C, (2:ℕ) • x ∉ C)
    (hl : ∀ x ∈ C, corr (hit B) x ≤ 12/1000) :
    avg (fun x => corr (hit B) x * corr (hit B) ((2:ℕ) • x)) ≤ 3466/1000000 := by
  let r := corr (hit B)
  have hr (x : G) : r x ≤ 256/1000 := (corr_le B x).trans hb
  have hr' (x : G) : 0 ≤ r x := by unfold r; rw [corr_link]; exact dens0 _
  have point (x : G) : r x * r ((2:ℕ) • x) ≤
      12/1000 * (256/1000) + (256/1000)^2 * (1-hit C x-hit C ((2:ℕ) • x)) := by
    by_cases hx : x ∈ C
    · have ht : r x ≤ 12/1000 := hl x hx
      by_cases hy : (2:ℕ) • x ∈ C
      · exact (hn x hx hy).elim
      rw [hit_of hx, hit_not hy]
      linarith [mul_le_mul ht (hr ((2:ℕ) • x)) (hr' _) (by norm_num)]
    rw [hit_not hx]
    by_cases hy : (2:ℕ) • x ∈ C
    · rw [hit_of hy]
      have ht : r ((2:ℕ) • x) ≤ 12/1000 := hl _ hy
      linarith [mul_le_mul (hr x) ht (hr' _) (by norm_num)]
    rw [hit_not hy]
    linarith [mul_le_mul (hr x) (hr ((2:ℕ) • x)) (hr' _) (by norm_num)]
  have hu := avg_mono point
  rw [avg_add, avg_const, avg_mul, avg_sub, avg_sub, avg_const] at hu
  unfold dens at hc
  unfold layer at hd
  exact hu.trans (by linarith)

lemma narrow_impossible {A : Finset G} (h : CubeFree A) (s : Small G) {a : G}
    (hc : 498/1000 ≤ dens (slice A 0)) (hd : 496/1000 ≤ layer (slice A 0) 2)
    (hb : 744/1000 ≤ dens (slice A a)) (hu : dens (slice A a) ≤ 3/4) : False := by
  let B := (slice A a)ᶜ
  have hn := no_even_double h (show 2/3 < dens (slice A a) by linarith)
  have hl (x : G) (hx : x ∈ slice A 0) : corr (hit B) x ≤ 12/1000 := by
    obtain ⟨y, hy, hxy⟩ := has_pair s hc hd hn x
    unfold B
    rw [corr_compl]
    linarith [slice_link h a hx hy hxy]
  have he : dens B = 1 - dens (slice A a) := compl_dens _
  have hh := (corr_lower (hit B)).trans (corr_upper hc hd (by linarith : dens B ≤ 256/1000) hn hl)
  change (dens B ^ 2)^2 ≤ _ at hh
  have h₁ : (1/4:ℚ)^2 ≤ dens B ^ 2 := by nlinarith
  nlinarith

end GroupCubes
