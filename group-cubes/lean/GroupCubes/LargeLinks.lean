module

public import GroupCubes.Quotients

/-! Excluding the large links in Section 3. We charge missing points to the
entire support of the link, so no choice of a generator of the quotient is needed. -/
@[expose] public section
noncomputable section
namespace GroupCubes
open Finset Function
open scoped Classical

variable {G : Type*} [AddCommGroup G] [Fintype G] {A L : Finset G}

lemma index_five (h : CubeFree A) (s : Small G) (ht : ¬ 3 ∣ Nat.card G)
    (hd : 624/1000 ≤ dens A) (hl : L ⊆ A) (hb : 368/1000 ≤ dens L)
    {φ : G →+ ZMod 5} (hf : Surjective φ) (hs : SF (L.image φ))
    (hc : #(L.image φ) = 2) : False := by
  let B := pull φ (L.image φ)
  let M := B \ A
  have hm : dens M ≤ 2/5 - dens L := by simpa only [hc, Nat.cast_ofNat] using missing_bound hf hl
  have he : dens B = 2/5 := by simpa only [hc, Nat.cast_ofNat] using pull_zmod hf (L.image φ)
  have point (x : G) : hit A x + hit M x ≤ hit B x + bit (φ x = 0) * hit A x +
      hit M ((2:ℕ) • x) + hit M ((3:ℕ) • x) := by
    have hz := mul_nonneg (bit0 (φ x = 0)) (hit0 A x)
    have h₂ := hit0 M ((2:ℕ) • x)
    have h₃ := hit0 M ((3:ℕ) • x)
    by_cases hx : x ∈ A
    · have hu : x ∉ M := fun e => (mem_sdiff.mp e).2 hx
      rw [hit_not hu, add_zero]
      by_cases hx' : x ∈ B
      · linarith [hit_of hx', hit1 A x]
      have h0 := hit0 B x
      by_cases heq : φ x = 0
      · rw [bit_of heq, one_mul]; linarith
      obtain ⟨hp, hq⟩ := five_test hs hc _ heq (fun e => hx' (mem_pull.mpr e))
      by_cases hd' : (2:ℕ) • x ∈ A
      · have hy : (3:ℕ) • x ∈ B := mem_pull.mpr (by rwa [map_nsmul])
        have : hit M ((3:ℕ) • x) = 1 := miss_hit hy (h.triple hx hd')
        linarith [hit1 A x]
      · have hy : (2:ℕ) • x ∈ B := mem_pull.mpr (by rwa [map_nsmul])
        have : hit M ((2:ℕ) • x) = 1 := miss_hit hy hd'
        linarith [hit1 A x]
    · have hm' : hit M x = hit B x := by simp [hit, M, hx]
      linarith [hit_not hx]
  have hv := avg_mono point
  simp only [avg_add] at hv
  rw [avg_perm (triple_perm ht) (hit M)] at hv
  have h₂ := s.avg_double (hit0 M)
  have h₀ := fiber_bound hf h
  norm_num at h₀
  unfold dens at *
  linarith

variable {φ : G →+ ZMod 8}

lemma find_step (s : Small G) (he : 581/1000 ≤ layer A 2) (hf : Surjective φ)
    {S : Finset (ZMod 8)} (hs : (4 : ZMod 8) ∈ S)
    (hm : dens (pull φ S \ A) ≤ 7/1000) :
    ∃ u ∈ A, (2:ℕ) • u ∈ A ∧ φ u ∈ steps := by
  by_contra! hn
  let M := pull φ S \ A
  have point (x : G) : bit (φ x ∈ evens) * hit A x ≤
      hit (pull φ fours) x + hit M ((2:ℕ) • x) := by
    by_cases hx : x ∈ A ∧ φ x ∈ evens
    · by_cases hf' : φ x ∈ fours
      · rw [hit_of (mem_pull.mpr hf' : x ∈ pull φ fours), bit_of hx.2, hit_of hx.1]
        linarith [hit0 M ((2:ℕ) • x)]
      obtain ⟨h₁, h₂⟩ := (by decide : ∀ i ∈ evens, i ∉ fours →
        i ∈ steps ∧ (2:ℕ) • i = 4) _ hx.2 hf'
      have h₃ : (2:ℕ) • x ∉ A := fun hh => hn x hx.1 hh h₁
      have h₄ : (2:ℕ) • x ∈ pull φ S := mem_pull.mpr (by rwa [map_nsmul, h₂])
      rw [bit_of hx.2, hit_of hx.1, show hit M ((2:ℕ) • x) = 1 from miss_hit h₄ h₃]
      linarith [hit0 (pull φ fours) x]
    · have hz : bit (φ x ∈ evens) * hit A x = 0 := by
        by_cases ha : x ∈ A
        · simp [show φ x ∉ evens from fun h => hx ⟨ha, h⟩]
        · simp [ha]
      rw [hz]
      exact add_nonneg (hit0 _ _) (hit0 _ _)
  have hh := avg_mono point
  rw [even_mass s hf, avg_add] at hh
  have hp := pull_zmod hf fours
  rw [show #fours = 2 by decide] at hp
  norm_num at hp
  have h₂ := s.avg_double (hit0 M)
  change dens M ≤ _ at hm
  unfold dens at *
  linarith

lemma odd_outside (h : CubeFree A) (s : Small G) (hf : Surjective φ)
    {S : Finset (ZMod 8)} (hs : S = {1, 4, 7} ∨ S = {3, 4, 5})
    {u : G} (hu : u ∈ A) (h₂ : (2:ℕ) • u ∈ A) (he : φ u ∈ steps) :
    dens A ≤ layer A 2 / 2 + 2/8 + 4 * dens (pull φ S \ A) := by
  let M := pull φ S \ A
  let T := pull φ (S \ evens)
  have point (x : G) : hit A x ≤ bit (φ x ∈ evens) * hit A x + hit T x +
      hit M (x+u) + hit M (x+u+u) + hit M (x+ -u) + hit M (x+ -u+ -u) := by
    have h₁ := hit0 M (x+u)
    have h₂' := hit0 M (x+u+u)
    have h₃ := hit0 M (x+ -u)
    have h₄ := hit0 M (x+ -u+ -u)
    have h₅ := hit0 T x
    by_cases hx : φ x ∈ evens
    · rw [bit_of hx, one_mul]; linarith
    rw [bit_not hx, zero_mul]
    by_cases ha : x ∈ A
    · by_cases ht : φ x ∈ S
      · have : x ∈ T := mem_pull.mpr (mem_sdiff.mpr ⟨ht, hx⟩)
        linarith [hit_of this, hit1 A x]
      have missing (y : G) (e : φ y ∈ S) (hy : y ∉ A) : hit M y = 1 :=
        miss_hit (mem_pull.mpr e) hy
      rcases (odd_steps hs).2 (φ u) he _ hx ht with ⟨hp, hq⟩ | ⟨hp, hq⟩
      · by_cases hy : x+u ∈ A
        · have := missing (x+u+u) (by simpa only [map_add]) (h.progression hu h₂ x ha hy)
          linarith [hit1 A x]
        · have := missing (x+u) (by simpa only [map_add]) hy
          linarith [hit1 A x]
      · by_cases hy : x+ -u ∈ A
        · have hz : x+ -u+ -u ∉ A := fun hz => h.progression hu h₂ _ hz
            (by simpa [add_assoc] using hy) (by simpa [add_assoc] using ha)
          have := missing (x+ -u+ -u) (by simpa only [← sub_eq_add_neg, map_sub]) hz
          linarith [hit1 A x]
        · have := missing (x+ -u) (by simpa only [← sub_eq_add_neg, map_sub]) hy
          linarith [hit1 A x]
    · linarith [hit_not ha]
  have hh := avg_mono point
  simp only [avg_add, even_mass s hf, shift u (fun x => hit M (x+u)),
    shift (-u) (fun x => hit M (x+ -u)), shift] at hh
  have ht : dens T = 2/8 := by
    simpa only [(odd_steps hs).1, Nat.cast_ofNat] using pull_zmod hf (S \ evens)
  change dens A ≤ _ + _ + 4 * dens M
  unfold dens at *
  linarith

lemma index_eight (h : CubeFree A) (s : Small G) (hd : 624/1000 ≤ dens A)
    (he : 581/1000 ≤ layer A 2) (hl : L ⊆ A) (hb : 368/1000 ≤ dens L)
    (ev : ∃ x ∈ L, x ∈ multiples G 2) (hf : Surjective φ) (hs : SF (L.image φ))
    (hc : #(L.image φ) = 3) : False := by
  obtain ⟨x, hx, hm⟩ := ev
  have hp := eight_test hs hc ⟨φ x, mem_image_of_mem φ hx, (mod_two s hf _).mp hm⟩
  have h₄ : (4 : ZMod 8) ∈ L.image φ := by rcases hp with e|e <;> rw [e] <;> decide
  have hm' := missing_bound hf hl
  rw [hc] at hm'
  norm_num at hm'
  obtain ⟨u, hu, h₂, he'⟩ := find_step s he hf h₄ (by linarith)
  have hw := (h.restrict (multiples G 2)).thirds (s.sub _)
  rw [← layer_eq] at hw
  linarith [odd_outside h s hf hp hu h₂ he']

lemma small_links (h : CubeFree A) (s : Small G) (ht : ¬ 3 ∣ Nat.card G)
    (hd : 624/1000 ≤ dens A) (he : 581/1000 ≤ layer A 2) {t : G} (ha : t ∈ A) :
    dens (link A t) < 368/1000 := by
  by_contra! hn
  have ev : ∃ x ∈ link A t, x ∈ multiples G 2 := by
    by_contra! hm
    have hp (x : G) : hit A ((2:ℕ) • x) + hit A (t + (2:ℕ) • x) ≤ 1 := by
      rw [add_comm t]
      exact avoid_two (fun hx hy => hm _ (mem_link.mpr ⟨hx, hy⟩) (mul_mem 2 x))
    have hu := avg_le hp
    rw [avg_add] at hu
    by_cases hx : t ∈ multiples G 2
    · rw [even_shift (hit A) hx] at hu
      unfold layer at he
      linarith
    · rw [s.odd_hit hx] at hu
      unfold oddDens layer at hu
      linarith
  have hl : link A t ⊆ A := filter_subset _ _
  rcases (h.sf ha).large hn s ht ev with ⟨_, hf, hs, hc⟩ | ⟨_, hf, hs, hc⟩
  · exact index_five h s ht hd hl hn hf hs hc
  · exact index_eight h s hd he hl hn ev hf hs hc

end GroupCubes
