module

public import MissingReplacements.Search
import Mathlib.Tactic.Positivity

@[expose] public section

namespace MissingReplacements

theorem cast_mesh (N d D p i : ℕ) :
    (meshTime N d D p i : ℝ) = sample (N + 1) d D p i := by
  simp [meshTime, sample]

theorem mesh_mem {N d D p i : ℕ} (hp : p < d) (hi : 0 < i) (hi' : i < D) :
    (meshTime N d D p i : ℝ) ∈ Set.Ioo (0 : ℝ) 1 := by
  have hd : 0 < d := by omega
  have hD : 0 < D := by omega
  rw [cast_mesh, sample]
  refine ⟨by positivity, (div_lt_iff₀ (by positivity : (0 : ℝ) < d)).mpr ?_⟩
  rw [one_mul]
  have h : (i : ℝ) / ((D : ℝ) * ((N + 1 : ℕ) : ℝ)) < 1 := by
    rw [div_lt_iff₀ (by positivity), one_mul]
    exact_mod_cast hi'.trans_le (Nat.le_mul_of_pos_right D (Nat.succ_pos N))
  exact (add_lt_add_right h (p : ℝ)).trans_le (by exact_mod_cast hp)

theorem one_mesh {N k : ℕ} {V : Finset ℕ} (hv : ∀ v ∈ V, 0 < v) (hmiss : 1 ∉ V)
    (hm : 4 * (extras N V).card ≤ N)
    (hk : (∑ r ∈ extras N V, r) + (N + 1) < k) :
    ∃ i : ℕ, k < i ∧ i < 2 * k ∧ Clear N V (meshTime N 1 (2 * k) 0 i) := by
  have hbudget : 2 * (2 * k * 1) * (extras N V).card ≤ N * k * Nat.totient 1 := by
    rw [Nat.totient_one]
    nlinarith only [Nat.mul_le_mul_right k hm]
  obtain ⟨p, i, hp, _, hi, ht⟩ := search (a := k) (by decide : 0 < 1)
    (by omega : 0 < 2 * k) hv hmiss (by simpa using hk) hbudget
    (fun i hi => by rw [Finset.mem_Ioo] at hi; omega)
  rw [Finset.mem_Ioo] at hi
  have : p = 0 := by omega
  subst p
  exact ⟨i, hi.1, by omega, by rwa [cast_mesh]⟩

theorem unit_mesh {N d k : ℕ} {V : Finset ℕ} (hv : ∀ v ∈ V, 0 < v)
    (hd : 0 < d) (hsmall : 5 * d ≤ 2 * N) (hmiss : d ∉ V)
    (hm : 20 * d * (extras N V).card ≤ N * d.totient)
    (hk : (∑ r ∈ extras N V, r) + (N + 1) * d.totient < k) :
    ∃ p i : ℕ, p < d ∧ d.Coprime p ∧ 5 * k < i ∧ i < 6 * k ∧
      Clear N V (meshTime N d (10 * k) p i) := by
  have hbudget : 2 * (10 * k * d) * (extras N V).card ≤ N * k * d.totient := by
    nlinarith only [Nat.mul_le_mul_right k hm]
  obtain ⟨p, i, hp, hc, hi, ht⟩ := search (a := 5 * k) hd
    (by omega : 0 < 10 * k) hv hmiss hk hbudget
    (fun i hi => by rw [Finset.mem_Ioo] at hi; omega)
  rw [Finset.mem_Ioo] at hi
  exact ⟨p, i, hp, hc, hi.1, by omega, by rwa [cast_mesh]⟩

end MissingReplacements
