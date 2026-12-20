module

public import PoissonGaps.Scale

@[expose] public section
open Finset
namespace PoissonGaps
noncomputable section

def circleWidth : ℝ := 380037/31250000

def forward (k : ℕ) :=
  ((range k) ×ˢ (range (2*k))).filter (fun p ↦ p.1 < p.2 ∧ p.2 < p.1+k)

@[simp] theorem mem_forward {k : ℕ} {p : ℕ × ℕ} :
    p ∈ forward k ↔ p.1 < k ∧ p.1 < p.2 ∧ p.2 < p.1+k := by
  simp only [forward, mem_filter, mem_product, mem_range]
  omega

variable {x : ℕ → ℝ} {L G : ℝ} {k : ℕ}

def cycleTest (x : ℕ → ℝ) (G : ℝ) (k : ℕ) :=
  ∑ p ∈ forward k, probe circleWidth G (x p.2-x p.1)

def lineTest (x : ℕ → ℝ) (G : ℝ) (n : ℕ) :=
  ∑ p ∈ pairs (n+1), probe circleWidth G (x p.2-x p.1)

def bill (x : ℕ → ℝ) (G : ℝ) (n : ℕ) :=
  ∑ i ∈ range n, price circleWidth G (gap x i)

theorem first_period (h : StrictMono x) (hp : ∀ i, x (i+k) = x i+L)
    (hg : 125*circleWidth ≤ G) (hl : G < L) {n : ℕ} (hn : k ≤ n) :
    cycleTest x G k = ∑ i ∈ range k, ∑ j ∈ range (k+(n+1)),
      if i < j then probe circleWidth G (x j-x i) else 0 := by
  unfold cycleTest
  rw [← sum_product' (f := fun i j ↦ if i < j then probe circleWidth G (x j-x i) else 0)]
  change _ = ∑ p ∈ (range k) ×ˢ (range (k+(n+1))),
    if p.1 < p.2 then probe circleWidth G (x p.2-x p.1) else 0
  rw [← sum_filter]
  apply sum_subset
  · intro p
    simp only [mem_forward, mem_filter, mem_product, mem_range]
    omega
  · intro p ha hb
    simp only [mem_forward, mem_filter, mem_product, mem_range] at ha hb
    apply probe_off (by norm_num [circleWidth]) hg
    linarith [h.monotone (show p.1+k ≤ p.2 by omega), hp p.1]

theorem period_step (h : StrictMono x) (hp : ∀ i, x (i+k) = x i+L)
    (hg : 125*circleWidth ≤ G) (hl : G < L) {n : ℕ} (hn : k ≤ n) :
    lineTest x G (k+n) = cycleTest x G k + lineTest x G n := by
  unfold lineTest
  rw [Nat.add_assoc, sum_pairs _ (fun i j ↦ probe circleWidth G (x j-x i)), sum_range_add,
    ← first_period h hp hg hl hn, sum_pairs _ (fun i j ↦ probe circleWidth G (x j-x i))]
  congr 1
  refine sum_congr rfl fun i _ ↦ ?_
  rw [sum_range_add, sum_eq_zero (s := range k), zero_add]
  · refine sum_congr rfl fun j _ ↦ ?_
    rw [Nat.add_comm k i, Nat.add_comm k j, hp i, hp j, add_sub_add_right_eq_sub]
    simp
  · intro j hj
    exact ite_eq_right (by have := mem_range.mp hj; omega)

theorem bill_step (hp : ∀ i, x (i+k) = x i+L) (n : ℕ) :
    bill x G (k+n) = bill x G k + bill x G n := by
  unfold bill
  rw [sum_range_add]
  congr 1
  refine sum_congr rfl fun i _ ↦ ?_
  rw [Nat.add_comm k i, gap, show i+k+1 = i+1+k by omega, hp, hp, add_sub_add_right_eq_sub]
  rfl

/-- Repeating the list changes the excess by a fixed amount per period.
A negative change contradicts nonnegativity on a sufficiently long line. -/
theorem periodic_bound (h : StrictMono x) (hp : ∀ i, x (i+k) = x i+L)
    (hg : 125*circleWidth ≤ G) (hl : G < L) : bill x G k ≤ cycleTest x G k := by
  let E (n : ℕ) := lineTest x G n - bill x G n
  have he (m : ℕ) : E ((m+1)*k) = E k + m*(cycleTest x G k - bill x G k) := by
    induction m with
    | zero => simp
    | succ m ih =>
      rw [Nat.succ_mul (m+1), Nat.add_comm _ k]
      have hn : k ≤ (m+1)*k := by rw [Nat.succ_mul]; omega
      unfold E at *
      rw [period_step h hp hg hl hn, bill_step hp, Nat.cast_succ]
      linarith
  by_contra! hb
  obtain ⟨m,hm⟩ := exists_nat_gt (E k / (bill x G k - cycleTest x G k))
  have ht := (div_lt_iff₀ (sub_pos.mpr hb)).mp hm
  have hn : 0 ≤ E ((m+1)*k) := sub_nonneg.mpr (scaled_bound h (by norm_num [circleWidth]) hg _)
  rw [he] at hn
  linarith

end
end PoissonGaps
