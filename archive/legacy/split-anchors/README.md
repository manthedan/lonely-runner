# A lost prime cannot separate the two anchor levels

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

At three nearby rational returns, a prime may divide the displacement at a pair without dividing the common displacement to the same order. If this prime grows and is smaller by a power than the common displacement, we prove that the two labels at the pair must have the same valuation there. There are no size or factor-count restrictions on the labels.

## 1. Result

Use at most $`CN`$ distinct positive integer labels for fixed $`C>0`$. Take uniform $`t\bmod 1`$ and hits $`|vt-n_v|\le T/N`$ with $`n_v\in\mathbb Z`$ for fixed $`T>0`$, using a single real lift. For three hits at distinct centers $`n_v/v`$, put

```math
\begin{aligned}
  D_{xy}&=(x n_y-y n_x)/(x,y),\qquad
    d=\gcd(D_{xy},D_{yz},D_{zx}),\\
  f&=|D_{xy}|/d,\qquad W=\max(x,y)/(N(x,y)).
\end{aligned}
```

Here $`(x,y)`$ denotes the gcd.

**Theorem 1.** Fix $`0<\delta<1`$ and any $`P_N\to\infty`$. The probability that any such triple has a prime $`p`$ satisfying

```math
p\mid f,\qquad P_N\le p\le d^{1-\delta},\qquad \nu_p(x)\ne\nu_p(y) \tag{1}
```

tends to zero. The same holds with $`W/f`$ replacing $`d`$, by the [small displacement bound](../late-primes/README.md#1-statement). All three choices of pair may be tested simultaneously.

Consequently, outside a vanishing event, at every prime in this range where a label has higher level than some other label, divisibility of that higher numerator forces $`p\mid d`$. Indeed it gives $`p\mid D`$ at the unequal pair. Conversely $`p\mid d`$ forces divisibility of every numerator whose label is above the least level. The higher label, when there is one and $`p\mid d`$, is unique outside a vanishing event, by the [pair estimate for two divisible hits](../common-factors/projection.md#1-windows-and-pair-integrals).

**Corollary 2.** Fix $`A,\eta>0`$. Let $`(a,b,c)`$ be the primitive integer normal to the labels and numerators of each triple. On triples with

```math
\max(x,y,z)/G\le N^A,\qquad d\ge(\log N)^{1+\eta},
  \qquad G=(x,y,z),
```

the three pairwise gcds of the normal coordinates are tight in probability. More precisely for every sequence $`B_N\to\infty`$ the probability that any one of them exceeds $`B_N`$ tends to zero.

To see this, $`k=(a,b)`$ divides $`z/G`$ by primitivity. For each prime power $`r^e`$ dividing $`k`$, choose $`w\in\{x,y\}`$ with $`\nu_r(w)=\nu_r(G)`$. Thus $`z`$ has higher valuation than $`w`$ and $`r^e\mid z/(w,z)`$. Also $`r^e\mid D_{wz}/d`$ by the [content identity](../common-factors/README.md#1-the-estimates), since $`(w,z)/G`$ is a unit at $`r`$. Take $`\delta>0`$ small enough that $`(1+\eta)(1-\delta)>1`$. Theorem 1 removes every growing $`r\le d^{1-\delta}`$. Above this cutoff the fixed pair $`w,z`$ has only $`O_A(\log N)`$ candidate primes by the bound on $`z/(w,z)`$, each costing $`O(1/(rN^2))`$ by the [individual-pair bound](../prime-gap/inputs.md#1-projection-to-a-pair). After summation their total cost is $`o(1)`$. The largest prime divisor of $`k`$ is therefore tight. At any fixed prime the largest exponent is tight as well by summing the same pair bound at $`r^e`$. This proves the corollary.

This extends [Lost prime agreements](../late-primes/README.md) on unequal anchor levels. The argument leaves open equal levels at unrestricted factor counts. It does not resolve the unrestricted single-grid question.

## 2. Proof guide

* [Truncation](truncation.md) uses a relative form of the colored pairing in [Gcd digits](../gcd-digits/README.md) on a set of measure only an inverse power of a logarithm.
* [Recovery](recovery.md) handles the prime that can increase the gcd at one anchor. If that anchor is the only divisible center, the prime itself identifies the center. Otherwise we estimate two different divisible centers. This also rules out coincident extension centers, the obstruction at equal levels.
* [Checks](checks.md) gives finite tests.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
