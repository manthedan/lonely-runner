# Prime factors from paths with varying divisibility data

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

For many relations $`ax+by+cz=0`$ at reduced height at least $`N^{2+\nu}`$ we improve the [lower bound on a necessary prime factor](../prime-threshold/README.md) from exponent $`\nu^3/4096`$ to order $`\nu/(1+\log(1/\nu))^2`$. If the coefficients are sufficiently short relative to $`\nu`$ we obtain exponent $`\nu/2`$.

## 1. The prime bound

Use the [two-cap graph hypotheses](../tagged-paths/README.md#1-setup) with $`0<\nu\le1`$, $`\mu\ge2+\nu`$ and $`0<\alpha\le1`$. Thus there are at most $`N`$ positive integer labels in each position, bounded by a fixed power of $`N`$. The edges, possibly parallel, carry

```math
aX+bY+cZ=0,\qquad X=x/G,\quad Y=y/G,\quad Z=z/G,
```

where $`G`$ is a common positive integer divisor of the three labels. Write $`[u]`$ for the limiting exponent $`\log_N|u|`$, taken uniformly on the edges considered.

* We have $`|a|\le N^{\alpha+o(1)}`$ and $`[b]=[c]=\alpha`$. A common scale $`M`$ satisfies $`[M/G]=\mu`$, $`x,y,z\le M N^{o(1)}`$. If $`[x/M]<0`$ then $`[y/M]=[z/M]=0`$.
* The gcds $`(X,Y),(X,Z),(b,c),(b,XZ),(c,XY)`$ are $`N^{o(1)}`$.
* At each $`x,y`$ the total weight with $`n\mid c`$ is at most $`N^{o(1)}/n`$, for all $`n\ge1`$. At each $`x,z`$ use the same bound with $`n\mid b`$. The weights are nonnegative and have total $`N^{2-o(1)}`$, called a large family.

Take common limiting exponents for the largest prime factors of $`|b|,|c|`$ as well. As usual, fixing finitely many dyadic bands and passing to further large restrictions and subsequences is permitted.

**Theorem 1.** For either of the two prime exponents $`t`$ we have

```math
t\ge\frac{\nu}{2(1+\log(2/\nu))^2},\qquad
t<\nu/2\quad\Longrightarrow\quad
t(1+\nu-t)\ge\nu(1+\nu-\alpha).
```

If the other coefficient is a product of at most $`m`$ primes apart from a subpower factor, then also

```math
t<\nu/2\quad\Longrightarrow\quad
mt\ge1+\nu-\alpha.
```

Thus $`t\ge\nu/2`$ whenever $`\alpha\le1/2+3\nu/4`$ or $`m\le2`$. The first implication here uses that $`t(1+\nu-t)`$ is strictly increasing through $`[0,\nu/2]`$. For $`\nu>1/2`$ there is already the stronger [bound from the two-cap theorem](../one-anchor/README.md#2-statements). Natural logarithms are used.

## 2. Counting distinct coefficients

Use [the ordinary triple hypotheses](../prime-threshold/README.md#1-counting-distinct-coefficients), including all pair gcds equal to the triple gcd $`G`$ up to subpowers, and $`\max(x,y,z)/G\ge N^{2+\nu}`$. Require $`\max(x,y,z)`$ at most a subpower times the second largest label. Use primitive nonzero coefficients of maximum absolute value $`h`$ with $`[a]=[b]=[c]=\alpha\in(0,1]`$. Let $`\mathcal C(x,y)`$ consist of the **distinct** absolute values $`|c|`$ from these completions all of whose prime factors are at most $`N^\eta`$.

**Theorem 2.** For every fixed $`0<\eta<\nu/2`$ such that

```math
\eta<\frac{\nu}{2(1+\log(2/\nu))^2}
  \quad\text{or}\quad \eta(1+\nu-\eta)<\nu(1+\nu-\alpha),
```

there is $`\xi>0`$ along the sequence with

```math
\sum_{x,y}\sum_{j\in\mathcal C(x,y)}\frac1j
  \le N^{2-\xi}.
```

The upper bound also holds for total weight when there is one assignment per triple, $`w\le1/h`$ and only the cap at $`x,y`$ on $`c`$ is assumed. The first choice of $`\eta`$ allows all heights $`N^\kappa\le h\le N^{1+o(1)}`$ with fixed $`\kappa>0`$ and each coefficient of absolute value $`h N^{o(1)}`$.

Indeed use [the quotient proof](../prime-threshold/quotients.md). In its first step a failure of recovery gives a large anchored graph where **both** multipliers divide values of $`|c|`$, and have a common positive exponent at most $`\alpha`$. Their largest prime exponents sum to at most $`2\eta<\nu`$, impossible by [the sum bound](../tagged-paths/factors.md#2-two-large-prime-estimates). The second step therefore supplies the other cap for the original triples after restriction. Theorem 1 now gives the contradiction for the multiplier $`c`$. Choosing one witness per distinct value with weight $`1/h`$ gives the unweighted formulation as in §3 of that proof. Any failure of a power saving gives a further subsequence with total weight $`N^{2-o(1)}`$ and common limiting exponents, so the same argument covers the indicated range of $`h`$.

These results leave open triples with three large prime coefficients. No almost-cover hypothesis is imposed, and we do not resolve unrestricted single-grid concentration.

## 3. Proof and a prediction estimate

* [Even paths](even.md) allows the omitted factors of $`|c|`$ to grow along a path. When new primes enter a product, a coloring separates them from the old primes. The endpoint factors are removed from the slope and retained in the count.
* [Which factors require each block?](factors.md) uses the resulting inequalities for a covering problem on the large primes of $`|b|`$. A small family of omitted blocks generating the same union as a larger family can be extended one block at a time. This proves the height-dependent bounds.
* [Missing one prime](covering.md) shows that each family with at least half a unit of exponent must need many blocks to cover its union. Independent sampling would then allow repeated removal of primes with very little loss, giving the uniform bound.
* [Odd paths](odd.md) allows decreasing omissions and a fixed assignment of an opposite tag in the other position. [The prediction estimate](prediction.md) bounds the portion of the smooth part of $`|c|`$ that can remain unspecified at $`x,z`$ after withholding an entire prime from $`|b|`$.

## 4. Finite checks

Run with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_paths.py
python3 -IB check_covering.py
```

The finite path checks illustrate the two telescoping identities with different tags, endpoint factors and charging bounds. The finite set systems check the comparisons of omissions and repeated sampling estimates. The proofs are independent of the ranges checked.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
