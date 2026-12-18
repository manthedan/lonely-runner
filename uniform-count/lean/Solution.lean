module

public import UniformCount

public section
namespace UniformCount

theorem kernel_sums_sharp (n q m : ℕ) (hn : 0 < n) (hm : 1 ≤ m) (hmq : m ≤ q) :
    ∃ (ι : ZMod q →+ ZMod n × ZMod n × ZMod (n*q))
      (π : ZMod n × ZMod n × ZMod (n*q) →+ ZMod n × ZMod n × ZMod n)
      (a : Fin ((m+2)*n-3) → ZMod n × ZMod n × ZMod (n*q)),
      Function.Injective ι ∧ Function.Surjective π ∧ π.ker = ι.range ∧
      (∀ j : ℕ, ι j = (0, 0, ↑(n*j))) ∧
      (∀ x, π x = (x.1, x.2.1, (x.2.2.val : ZMod n))) ∧ ¬ HasNonemptyZeroSum a ∧
      (∀ c : ZMod q, (∃ s : Finset (Fin ((m+2)*n-3)), s.Nonempty ∧
        ∑ i ∈ s, a i = ι c) ↔ 0 < c.val ∧ c.val < m) :=
  sharp n q m hn hm hmq

theorem davenport_lower (n q : ℕ) (hn : 0 < n) (hq : 0 < q) :
    (n : ℝ) * q + 2 * n - 2 ≤ (davenport (ZMod n × ZMod n × ZMod (n*q)) : ℝ) :=
  real_lower n q hn hq

theorem davenport_prime_powers (p k j : ℕ) (hp : p.Prime) :
    let n := p^k
    let q := p^j
    (davenport (ZMod n × ZMod n × ZMod (n*q)) : ℝ) = (n : ℝ) * q + 2*n - 2 :=
  equal_powers p k j hp

theorem short_vector_zero (n r : ℕ) (hn : 0 < n) (hr : 2 * 10^114 * n ≤ r)
    (a : Fin r → ZMod n × ZMod n × ZMod n) :
    ∃ s : Finset (Fin r), s.card = n ∧ ∑ i ∈ s, a i = 0 :=
  short_zero n r hn hr a

theorem kernel_sums_linear (n q m : ℕ) (hn : 0 < n) (hm : 1 ≤ m) (hmq : m ≤ q)
    (G : Type) [AddCommGroup G] [Finite G]
    (ι : ZMod q →+ G) (π : G →+ ZMod n × ZMod n × ZMod n)
    (hi : Function.Injective ι) (hs : Function.Surjective π) (he : π.ker = ι.range)
    (r : ℕ) (a : Fin r → G) (hr : (m - 1 + 2 * 10^114) * n ≤ r) :
    HasNonemptyZeroSum a ∨
      ∃ A : Finset (ZMod q), m ≤ A.card ∧
        ∀ c ∈ A, ∃ s : Finset (Fin r), s.Nonempty ∧ ∑ i ∈ s, a i = ι c :=
  linear_count n q m hn hm hmq G ι π hi hs he r a hr

theorem davenport_linear (n q : ℕ) (hn : 0 < n) (hq : 0 < q) :
    davenport (ZMod n × ZMod n × ZMod (n*q)) ≤ (q - 1 + 2 * 10^114) * n :=
  linear_upper n q hn hq

theorem kernel_sums_one (ε : ℝ) (hε : 0 < ε) :
    ∃ N : ℕ, ∀ n ≥ N, CountAt n 1 ε :=
  one_asymptotic ε hε

theorem davenport_shared_power (ε : ℝ) (hε : 0 < ε) :
    ∃ D : ℕ, ∀ (p k j n : ℕ), p.Prime → D ≤ p^k → 0 < n → p^k ∣ n →
      let q := p^j
      (n : ℝ) * q + 2*n - 2 ≤ (davenport (ZMod n × ZMod n × ZMod (n*q)) : ℝ) ∧
      (davenport (ZMod n × ZMod n × ZMod (n*q)) : ℝ) ≤
        (n : ℝ) * q + 2*n - 2 + ε*n :=
  shared_power ε hε

theorem davenport_cube (ε : ℝ) (hε : 0 < ε) :
    ∃ N : ℕ, ∀ n ≥ N, 3 * (n : ℝ) - 2 ≤ (davenport (ZMod n × ZMod n × ZMod n) : ℝ) ∧
      (davenport (ZMod n × ZMod n × ZMod n) : ℝ) ≤ 3 * (n : ℝ) - 2 + ε*n :=
  cube_asymptotic ε hε

theorem kernel_sums_prime_kernel {p n r m : ℕ} (hp : p.Prime) (k : ℕ) (hn : n = p^k)
    {G : Type} [AddCommGroup G] (ι : ZMod p →+ G)
    (π : G →+ ZMod n × ZMod n × ZMod n) (hs : Function.Surjective π)
    (he : π.ker = ι.range) (a : Fin r → G) (hr : (m+2)*n ≤ r+2) :
    HasNonemptyZeroSum a ∨
      ∃ A : Finset (ZMod p), m ≤ A.card ∧
        ∀ c ∈ A, ∃ s : Finset (Fin r), s.Nonempty ∧ ∑ i ∈ s, a i = ι c :=
  prime_count hp k hn ι π hs he a hr

theorem exchange_growth {G : Type} [AddCommGroup G] {m : ℕ} (hm : 1 ≤ m)
    (a : Fin m → G) (ha : ∀ i, (m - 1).factorial • a i ≠ 0)
    (z : G) (A : Finset G) (hA : ∀ s : Finset (Fin m), z + ∑ i ∈ s, a i ∈ A) :
    m ≤ A.card :=
  shift_growth hm a ha z A hA

theorem exchange_exponent {G V : Type} [AddCommGroup G] [AddCommGroup V]
    (π : G →+ V) (S : Set G) (f g h : V → G) (b n : ℕ)
    (hp : ∀ v, f v + g (-v) = 0 ∧ f v + h (-v) = 0 ∧ g v + h (-v) = 0)
    (ht : ∀ v w, f v + g w + h (-(v+w)) = 0)
    (hs : ∀ x ∈ S, b • x + f (-π x) = 0 ∨ b • x + g (-π x) = 0 ∨ b • x + h (-π x) = 0)
    (hn : ∀ v : V, n • v = 0) :
    ∀ x ∈ AddSubgroup.closure S, (π x = 0 → b • x = 0) ∧ (b*n) • x = 0 :=
  section_exponent π S f g h b n hp ht hs hn

theorem kernel_sums_exact_sequence_of_projection
    (h : ∀ m : ℕ, 2 ≤ m → m < 2 * 10^114 → ProjectionCase m)
    (ε : ℝ) (hε : 0 < ε) :
    ∃ N : ℕ, ∀ n ≥ N, ∀ m : ℕ, 1 ≤ m → CountAt n m ε :=
  count_asymptotic h ε hε

theorem davenport_uniform_asymptotic_of_projection
    (h : ∀ m : ℕ, 2 ≤ m → m < 2 * 10^114 → ProjectionCase m)
    (ε : ℝ) (hε : 0 < ε) :
    ∃ N : ℕ, ∀ n ≥ N, ∀ q : ℕ, 1 ≤ q →
      (n : ℝ) * q + 2 * n - 2 ≤ (davenport (ZMod n × ZMod n × ZMod (n*q)) : ℝ) ∧
      (davenport (ZMod n × ZMod n × ZMod (n*q)) : ℝ) ≤ (n : ℝ) * q + 2*n - 2 + ε*n :=
  uniform_davenport h ε hε

end UniformCount
