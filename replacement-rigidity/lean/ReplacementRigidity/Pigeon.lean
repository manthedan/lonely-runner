module

public import ReplacementRigidity.Phase

/-! Dirichlet approximation in reduced form and reflection place every
strict survivor of the retained grid on one side of a primitive hole. -/

@[expose] public section

open Finset
namespace ReplacementRigidity
noncomputable section
variable {n q g m F p : ℕ} {x t : ℝ} {V D W : Finset ℕ}

def Free (n : ℕ) (V : Finset ℕ) (t : ℝ) :=
  ∀ v ∈ V, 1 / (n : ℝ) < distance (v * t)

theorem Free.flip (h : Free n V t) : Free n V (1 - t) := fun m hm ↦ by
  rw [dist_flip]
  exact h m hm

theorem Free.fract (h : Free n V t) : Free n V (Int.fract t) := fun m hm ↦ by
  rw [dist_fract]
  exact h m hm

theorem Free.grid_time (h : Free n (race n g D W) t) : Free n (grid n D) (g * t) := by
  intro m hm
  rw [← dist_dilate]
  exact h _ (mem_union_left _ (mem_image_of_mem _ hm))

theorem Free.subset (h : Free n V t) (hs : W ⊆ V) : Free n W t := fun v hv ↦ h v (hs hv)

/-- The reduced form of Dirichlet's theorem gives a primitive centre.
Reflect the time if necessary to put it to the left of that centre. -/
theorem pigeon (hn : 4 ≤ n) (ht : t ∈ Set.Icc (0 : ℝ) 1) :
    ∃ u : ℝ, (u = t ∨ u = 1 - t) ∧ ∃ q p : ℕ, 0 < q ∧ q < n ∧ p ≤ q ∧ p.Coprime q ∧
      ∃ x : ℝ, 0 ≤ x ∧ x ≤ 1 ∧ Phase n q p x u := by
  obtain ⟨a, h, hq⟩ := Real.exists_rat_abs_sub_le_and_den_le t (n := n - 1) (by omega)
  have hn' : (4 : ℝ) ≤ n := by exact_mod_cast hn
  have hp := a.den_pos
  have ha : (0 : ℝ) < a.den := by positivity
  have hn0 : (0 : ℝ) < n := by linarith
  rw [Rat.cast_def, Nat.cast_sub (by omega : 1 ≤ n), Nat.cast_one, sub_add_cancel] at h
  have hb : |(a.num : ℝ) - a.den * t| ≤ 1 / (n : ℝ) := by
    rw [abs_sub_comm, mul_comm (a.den : ℝ)]
    rw [sub_div' ha.ne',abs_div, abs_of_pos ha, div_le_div_iff₀ ha (by positivity)] at h
    rw [le_div_iff₀ hn0]
    apply (mul_le_mul_iff_left₀ ha).mp
    linarith
  have h1 : 1 / (n : ℝ) < 1 := (div_lt_one hn0).mpr (by linarith)
  obtain ⟨hl, hu⟩ := abs_le.mp hb
  have hp0 : 0 ≤ a.num := by
    by_contra! hneg
    have hneg' : (a.num : ℝ) ≤ -1 := by exact_mod_cast (by omega : a.num ≤ -1)
    linarith [mul_nonneg ha.le ht.1]
  have hpq : a.num.natAbs ≤ a.den := by
    by_contra! hgt
    have hh : (a.den : ℝ) + 1 ≤ a.num := by exact_mod_cast (by omega : (a.den : ℤ) + 1 ≤ a.num)
    linarith [mul_le_of_le_one_right ha.le ht.2]
  have he : (a.num.natAbs : ℝ) = a.num := by rw [← Int.cast_natCast, Int.natAbs_of_nonneg hp0]
  rcases le_total ((a.den : ℝ) * t) (a.num : ℝ) with hh|hh
  · refine ⟨t, Or.inl rfl, a.den, a.num.natAbs, hp, by omega, hpq, a.reduced,
      (n : ℝ) * (a.num - a.den * t), mul_nonneg hn0.le (sub_nonneg.mpr hh),?_,?_⟩
    · rw [mul_comm]
      exact (le_div_iff₀ hn0).mp hu
    · unfold Phase
      rw [he]
  · refine ⟨1 - t, Or.inr rfl, a.den, a.den - a.num.natAbs, hp, by omega, by omega,
      (Nat.coprime_self_sub_left hpq).mpr a.reduced,
      (n : ℝ) * (a.den * t - a.num), mul_nonneg hn0.le (sub_nonneg.mpr hh),?_,?_⟩
    · rw [mul_comm]
      exact (le_div_iff₀ hn0).mp (by linarith)
    · unfold Phase
      rw [Nat.cast_sub hpq, he]
      ring

theorem orient (hn : 4 ≤ n) (hs : Free n (grid n D) t) (ht : t ∈ Set.Icc (0 : ℝ) 1) :
    ∃ u : ℝ, (u = t ∨ u = 1 - t) ∧ Free n (grid n D) u ∧
      ∃ q ∈ D, 0 < q ∧ q < n ∧ ∃ p : ℕ, p ≤ q ∧ ∃ F ∈ units n q, p * F ≡ 1 [MOD q] ∧
      ∃ x : ℝ, 0 ≤ x ∧ x ≤ 1 ∧ Phase n q p x u := by
  obtain ⟨u, hu, q, p, hq, hqn, hp, hc, x, hx, hx1, he⟩ := pigeon hn ht
  have h : Free n (grid n D) u := hu.elim (fun e ↦ e.symm ▸ hs) (fun e ↦ e.symm ▸ hs.flip)
  have hd : q ∈ D := by
    by_contra hm
    exact (h q (mem_grid.mpr ⟨⟨hq, hqn⟩, hm⟩)).not_ge (phase_self hq hqn hx hx1 he)
  obtain ⟨F, hf, hi⟩ := inv_unit hq hqn hc
  exact ⟨u, hu, h, q, hd, hq, hqn, p, hp, F, hf, hi, x, hx, hx1, he⟩
