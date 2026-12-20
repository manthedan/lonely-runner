module

public import MissingReplacements.Hits

/-! A finite union bound over all exceptional speeds. -/

@[expose] public section

namespace MissingReplacements
open Finset

def candidates (d a k : ℕ) : Finset (ℕ × ℕ) :=
  ((range d).filter (d.Coprime ·)) ×ˢ Ioo a (a + k)

theorem candidates_card (d a k : ℕ) :
    (candidates d a k).card = d.totient * (k - 1) := by
  rw [candidates, card_product, Nat.card_Ioo, Nat.add_sub_cancel_left,
    Nat.totient_eq_card_coprime]

theorem budget {N d D k : ℕ} {R : Finset ℕ} (hd : 0 < d)
    (hk : (∑ r ∈ R, r) + (N + 1) * d.totient < k)
    (hm : 2 * (D * d) * R.card ≤ N * k * d.totient) :
    (∑ r ∈ R, (2 * (D * d) + r)) < (N + 1) * (d.totient * (k - 1)) := by
  rw [sum_add_distrib, sum_const, smul_eq_mul, mul_comm R.card]
  have hp := Nat.totient_pos.mpr hd
  have h : k - 1 + 1 = k := by omega
  have he : (N + 1) * (d.totient * (k - 1)) + (N + 1) * d.totient =
      N * k * d.totient + k * d.totient := by
    calc
      _ = (N + 1) * d.totient * (k - 1 + 1) := by ring
      _ = _ := by rw [h]; ring
  have := Nat.le_mul_of_pos_right k hp
  omega

theorem search {N d D a k : ℕ} {V : Finset ℕ} (hd : 0 < d) (hD : 0 < D)
    (hv : ∀ v ∈ V, 0 < v) (hmiss : d ∉ V)
    (hk : (∑ r ∈ extras N V, r) + (N + 1) * d.totient < k)
    (hm : 2 * (D * d) * (extras N V).card ≤ N * k * d.totient)
    (hw : ∀ i ∈ Ioo a (a + k), D < 2 * i ∧ i < D ∧
      (d = 1 ∨ (5 * d ≤ 2 * N ∧ 5 * i < 3 * D))) :
    ∃ p i : ℕ, p < d ∧ d.Coprime p ∧ i ∈ Ioo a (a + k) ∧
      Clear N V (sample (N + 1) d D p i) := by
  classical
  let S := candidates d a k
  let R := extras N V
  let bad (r : ℕ) := S.filter fun x => ∃ e, Hit (N + 1) d D r x.1 x.2 e
  have hsingle (r : ℕ) (hr : r ∈ R) : (N + 1) * (bad r).card ≤ 2 * (D * d) + r := by
    apply hit_card (Nat.succ_pos N) hd (hv r (mem_filter.mp hr).1)
    intro x hx
    obtain ⟨hx, he⟩ := mem_filter.mp hx
    exact ⟨mem_range.mp (mem_filter.mp (mem_product.mp hx).1).1, he⟩
  have hcard : (R.biUnion bad).card < S.card := by
    apply lt_of_mul_lt_mul_left _ (Nat.zero_le (N + 1))
    calc
      _ ≤ (N + 1) * ∑ r ∈ R, (bad r).card :=
        Nat.mul_le_mul_left _ card_biUnion_le
      _ = ∑ r ∈ R, (N + 1) * (bad r).card := mul_sum _ _ _
      _ ≤ ∑ r ∈ R, (2 * (D * d) + r) := sum_le_sum hsingle
      _ < _ := by rw [show S = candidates d a k from rfl, candidates_card]; exact budget hd hk hm
  obtain ⟨⟨p, i⟩, hx, hsafe⟩ := exists_mem_notMem_of_card_lt_card hcard
  obtain ⟨hp, hi⟩ := mem_product.mp hx
  obtain ⟨hp, hc⟩ := mem_filter.mp hp
  refine ⟨p, i, mem_range.mp hp, hc, hi, ?_⟩
  intro r hr
  by_contra! hb
  obtain ⟨hi₁, hi₂, hw'⟩ := hw i hi
  obtain ⟨hlarge, he⟩ := bad_hit hd hD (hv r hr) (fun h => hmiss (h ▸ hr)) hc hi₁ hi₂ hw' hb
  exact hsafe (mem_biUnion.mpr ⟨r, mem_filter.mpr ⟨hr, hlarge⟩, mem_filter.mpr ⟨hx, he⟩⟩)

end MissingReplacements
