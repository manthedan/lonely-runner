# Finitely many primes suffice for the extremal density

**AI-assisted preprint for independent review, 16 December 2026.** This is a written argument with two finite certificates checked by integer and rational arithmetic. It has no proof-assistant verification.

Let $`M(n)`$ be the maximum size of $`A\subseteq\mathbb Z/n\mathbb Z`$ containing no $`x,y,x+y`$ with $`\gcd(x,y,n)=1`$. We allow equal summands and impose no symmetry on $`A`$. This is the coprime-sum-free question in [Eberhard and Mellon, Remark 5.5](https://arxiv.org/pdf/2410.06999#page=13). The symmetric variant is their Problem 1.2.

**Main result.** There exists an absolute $`P_0`$ such that

```math
\sup_{\substack{n>1\\(n,30)=1}}\frac{M(n)}n
  =
  \sup_{\substack{n>1\\p\mid n\ \Rightarrow\ 5<p\le P_0}}
  \frac{M(n)}n,
```

where $`p`$ ranges over primes. If we restrict both sides to squarefree orders the supremum is attained at a finite order. The same holds with any fixed finite exponent bound at each prime.

The underlying theorem is stronger for orders formed by taking every prime from seven up to a cutoff, with arbitrary positive exponents. Every maximizing set is a union of complete fibers of the reduction retaining only the prime powers with primes at most $`P_0`$. The same assertion holds for a list omitting any fixed finite set of primes above five, with a bound depending on the list.

The conclusion for the supremum over arbitrary orders follows by lifting to a larger order of this form. A set avoiding primitive triples continues to do so when pulled back to a multiple of its order. For orders omitting arbitrary primes we make no claim about the structure of every maximizer.

The bound on the prime divisors is ineffective. We do not determine the supremum, which is at least $`4/11`$ by taking $`4,5,6,7`$ modulo eleven. In the unrestricted case the exponents on the finitely many remaining primes are still unbounded.

## Proof and supporting results

* [Stabilization theorem](finite-prefix.md) gives the precise prime-list condition, proves the result first with fixed exponents, and then removes the dependence on the exponents in Section 6.
* [Geometric convergence](prime-powers.md) bounds the loss from truncating all exponents at $`a`$ by $`O(\rho^a)`$ for some $`\rho<1`$. It also gives a sufficient condition for exact attainment at finite order.
* [Prescribed prime lists](fixed-primes.md) proves compactness for sets approaching the maximum density on any fixed list of primes above five containing a prime congruent to two modulo three. A bound on the sum of the remaining reciprocals after dropping two primes gives exact attainment at finite exponents and containment of every sufficiently dense example in a maximizing lift.
* [Random multipliers](multipliers.md) proves an exact formula for the optimization on fractional labels that arises after passing to a quotient. The argument uses [weighted sum-free sampling](../weighted-sum-free/).
* [A gap for sets omitting the units](units/) shows that any maximizer modulo an order prime to 30 contains at least $`cn/(1+\log P)^{10}-1/3`$ units, where $`P`$ is the largest prime divisor and $`c>0`$ is absolute. This uses the [rank lemma](../coprime-thirds/rank.md).
* [Uniform removal](primitive-removal.md) shows that few primitive triples suffice to delete few points and obtain exact avoidance using only a bounded set of prime tests. This part allows arbitrary orders.

The finite certificates use 1,044 inequalities from a coloring of the edges on nine vertices. To check both and the arithmetic estimates for extending the argument to larger primes, run `python3 -IB units/check.py` from this directory. It uses only the Python standard library.
