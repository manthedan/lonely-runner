# Lost prime agreements at finite speed pairs

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

A pair of hits can agree at a prime even when a third hit does not share the agreement. We test such a prime against the common displacement of the triple. We allow arbitrary heights, requiring a restriction only on how many different primes occur in the three reduced speeds. For polynomial reduced heights this gives a gap starting just above $`\log N`$.

## 1. Statement

Use at most $`C N`$ distinct positive integer labels, with fixed $`C,T>0`$ and $`N\to\infty`$. At a uniform time $`t\bmod1`$ take hits $`|vt-n_v|\le T/N`$ with $`n_v\in\mathbb Z`$. Use a single real lift for all numerators. On any three hits at distinct centers $`n_v/v`$ set

```math
\begin{aligned}
  D_{xy}&=(x n_y-y n_x)/(x,y),\qquad d=(D_{xy},D_{yz},D_{zx}),\\
  G&=(x,y,z),\qquad D_0=\max(x,y,z)/G,\qquad
    W=\max(x,y)/(N(x,y)).
\end{aligned}
```

Parentheses denote greatest common divisor. Take the primitive integer relation $`(a,b,c)`$ on the labels and their numerators with $`c>0`$. This normal exists uniquely and has no zero entry, by distinctness. Set $`u=(x,y)/G`$. Then

```math
f=c/u=|D_{xy}|/d \tag{1}
```

by [the content identity](../common-factors/README.md#1-the-estimates). Write $`\omega(m)`$ for the number of distinct prime factors of $`m\ne0`$.

**Theorem 1.** Take any $`P_N\to\infty`$ and fixed $`0<\epsilon,\delta<1`$. The probability that any such triple has a prime $`p`$ with

```math
p\mid f,\qquad P_N\le p\le d^{1-\delta},\qquad
\omega((x/G)(y/G)(z/G))\le p^{1-\epsilon} \tag{2}
```

is $`o(1)`$. The same holds with $`W/f`$ in place of $`d`$, and simultaneously over all permutations.

**Corollary 2.** For fixed $`A,\delta,\eta>0`$ with $`\delta<1`$, outside an event of probability tending to zero, all triples with $`D_0\le N^A`$ satisfy

```math
p\mid f\quad\Longrightarrow\quad
p<(\log N)^{1+\eta}\quad\text{or}\quad p>d^{1-\delta}.
```

We can again use $`W/f`$ instead. Indeed the number of distinct factors in (2) is $`O_A(\log N)`$, so use any fixed small $`\epsilon>0`$ with $`(1+\eta)(1-\epsilon)>1`$.

For the variant of Theorem 1 discard pairs with $`0<|D_{xy}|<\lambda W`$ at cost $`O(\lambda)`$ by the [pair count](../prime-gap/inputs.md#1-projection-to-a-pair). Then $`p\le(W/f)^{1-\delta}`$ implies $`p\le d^{1-\delta/2}`$ for sufficiently large $`N`$ at fixed $`\lambda>0`$. Let $`\lambda`$ decrease to zero after taking the limit.

The proof combines [Prime gap](../prime-gap/README.md) with [Gcd digits](../gcd-digits/README.md). The two selected primes play the roles of two exceptional primes in [the stationary pairing](../finite-poles/pairing.md). Here multiplying by them changes the real scale of the output. We sum over the resulting windows using a factor present in the original displacement count.

## 2. Guide

* [The scales](scales.md) choose a factor of the common displacement of controlled size and project at a smaller prime.
* [The state](state.md) matches two extensions using the unit part of a multiplier separately at each prime. This allows the common factor of the speeds to be arbitrarily large.
* [Pairing](pairing.md) uses the product of just the two selected primes as the new multiplier, with a variable window width.
* [Window estimates](windows.md) sum the output costs using the harmonic normalization of the state.
* [Earlier agreements](finish.md) force the new pair of extensions to agree too often.

The prime count in (2) is used in excluding anchor valuation differences at the selected prime, controlling the interaction with $`u`$ and ruling out coincidence of the two extension centers. The unrestricted single-grid question and the Lonely Runner Conjecture remain open.

## 3. Checks

Run [the finite tests](check.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check.py
```

The recorded output tests 48,300 states with 31,520 deletions, including shifts at common prime powers with positive valuation. It checks 33,560 integral extensions and 25,420 strict drops of an anchor gcd. The real-coordinate tests check 6,768 normalized density comparisons over dyadic windows. The final tests check 8,880 inherited agreements and 376,704 comparisons of normalized digits, including 55,392 matches. The tests address the arithmetic identities and do not replace the asymptotic argument.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
