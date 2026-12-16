import DoubleGap.Setup

/-! Weighted speeds after removing the common scale. -/

noncomputable section
namespace LonelyRunner.DoubleGap

def mass (n : ℝ) (M : ℝ) (T : Finset ℕ) : ℝ := (∑ x ∈ T, wt M x)/n

structure Budget (n : ℝ) (M : ℝ) (T : Finset ℕ) : Prop where
  pos : 0 < M
  speed : posSpeeds T
  card : (T.card:ℝ) ≤ 1.02*n
  cap : ∀ x ∈ T, (x:ℝ) ≤ 5*M/2
  good : 0.8 ≤ mass n M T
  cost : pairCost n T M ≤ 0.094
  loss : negJ n T M ≤ 0.15
  freq : ∀ p : ℕ, p.Prime → ((T.filter (fun x => p ∣ x)).card:ℝ) ≤ primeCap p * n

def primesTo (N : ℕ) : Finset ℕ := (Finset.range (N+1)).filter Nat.Prime

def localUpper (p : ℕ) : ℝ :=
  (1 - 1/(p:ℝ)) / (1 - (p:ℝ)^(-1 + 4.5*primeCap p))

def firstCost (p : ℕ) : ℝ :=
  if p ≤ 19 then 4.5*(primeCap p)^2/0.8 else 0

def smallFactor (p : ℕ) : ℝ :=
  if p ≤ 19 then (1+(localUpper p-1)/p)*(p:ℝ)^(4.5*(primeCap p)^2/0.8 : ℝ)
  else localUpper p

def SmallEulerBound : Prop := (∏ p ∈ primesTo 2000, smallFactor p) ≤ Real.exp 4.45

def PrimeSquares : Prop :=
  (∑ p ∈ primesTo 6, (primeCap p)^2) ≤ 0.0461 ∧
  (∑ p ∈ primesTo 16, (primeCap p)^2) ≤ 0.112 ∧
  (∑ p ∈ primesTo 700, (primeCap p)^2) ≤ 0.394

def TailBound : Prop :=
  ∀ P : Finset ℕ, (∀ p ∈ P, p.Prime) → (∀ p ∈ P, 2000 < p) →
    (∑ p ∈ P, Real.log (p:ℝ) / ((p:ℝ)^(1.62:ℝ) - 1)) ≤ 0.048

/-- Index j corresponds to the divisor p^(j+1). -/
def rate (q : ℕ → ℕ → ℝ) (p j : ℕ) : ℝ :=
  Real.exp (4.5 * Real.log p * (∑ i ∈ Finset.range j, q p i))

def jump (q : ℕ → ℕ → ℝ) (p j : ℕ) := rate q p (j+1) - rate q p j

def euler (q : ℕ → ℕ → ℝ) (J p : ℕ) : ℝ :=
  1 + ∑ j ∈ Finset.range J, jump q p j / (p:ℝ)^(j+1)

def energy (q : ℕ → ℕ → ℝ) (P : Finset ℕ) (J : ℕ) : ℝ :=
  ∑ p ∈ P, ∑ j ∈ Finset.range J, (q p j)^2 * Real.log p

def muted (q : ℕ → ℕ → ℝ) (p j : ℕ) :=
  if p ≤ 19 ∧ j = 0 then 0 else q p j

def EulerBound : Prop :=
  ∀ (q : ℕ → ℕ → ℝ) (P : Finset ℕ) (J : ℕ),
    (∀ p ∈ P, p.Prime) →
    (∀ p ∈ P, ∀ j : ℕ, 0 ≤ q p j ∧ q p j ≤ primeCap p) →
    Real.log (∏ p ∈ P, euler (muted q) J p) +
      (∑ p ∈ P, firstCost p * Real.log p) ≤ 5.26 + 0.3 * energy q P J

end LonelyRunner.DoubleGap
