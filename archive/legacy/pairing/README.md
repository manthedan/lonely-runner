# A divisor gap from pairing two extensions of the same returns

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

Suppose three simultaneous hits have a primitive relation on the labels that also annihilates the numerators. We prove a restriction on every divisor of its coefficients after the pair gcds have been removed. For the shorter relations in the [obstruction to a single grid](../critical-triples/README.md#1-statement) this gives the upper exponent $`1+2\alpha`$ on the reduced speed height at relation exponent $`\alpha`$. It also forces large prime factors in the interior of that range.

## 1. The divisor gap

Let $`N\to\infty`$. Use at most $`C N`$ distinct positive integer labels of size at most $`N^C`$, where $`C>0`$ is fixed. Take uniform $`t`$ modulo one with any common real lift. A hit at label $`x`$ is a numerator $`n_x\in\mathbb Z`$ with $`|x t-n_x|\le T/N`$, for fixed $`T>0`$. Its center is $`n_x/x`$.

Assign measurable nonnegative scores to ordered triples of hits at three distinct centers with distinct labels $`x,y,z`$. Each scored triple has a primitive integral relation

```math
a x+b y+c z=0,\qquad a n_x+b n_y+c n_z=0,\qquad abc\ne0.
```

The sign is chosen by $`c>0`$. The relation is unique, since the two rows are independent. Its entries have size at most a fixed power of $`N`$, by taking the cross product using $`t\in[0,1)`$. Suppose the sum of all scores at a time is uniformly integrable. In particular any fixed cap on that sum suffices.

For the ordered pair $`x,y`$ put

```math
\gamma=(x,y),\qquad u=\gamma/(x,y,z),\qquad
c_*=\frac c u,\qquad W=\frac{\max(x,y)}{N\gamma}.
```

Here and below parentheses around integers denote a gcd. We have $`u\mid c`$ by the relation on labels after dividing by their common gcd.

**Theorem 1.** Fix $`\delta>0`$. The expected total score on triples for which there exists a positive integer $`d`$ satisfying

```math
d\mid c_*,\qquad d\ge N^\delta,\qquad
d c_*\le W N^{-\delta} \tag{1}
```

tends to zero. This applies simultaneously at all three choices of the pair.

No comparability of the three coefficients or of the three labels is assumed. The result uses the numerators of genuine hits.

## 2. Consequences for the single-grid question

Use the [shorter obstruction](../critical-triples/README.md#1-statement) with [positive lower exponent](../harmonic-projections/README.md). Precisely, if for at most $`N`$ distinct positive integer speeds $`V`$ the miss

```math
p_N(V)=\Pr\{\|v t\|>1/N\text{ for all }v\in V\}
```

tends to zero but for some prescribed $`L_N\to\infty`$ we do not have

```math
\min_{g\ge1}p_N(V\cap g[N L_N])\longrightarrow0,
  \qquad [s]=\{1,\ldots,\lfloor s\rfloor\},
```

there are weighted records of the two types in that obstruction on a subsequence. Use its actual scores on the polynomially bounded labels after the common division. Write $`D`$ for the largest label divided by the triple gcd and $`h`$ for the maximum absolute coefficient. In the shorter type, all three coefficients have magnitude $`hN^{o(1)}`$, all $`u`$ are $`N^{o(1)}`$, $`NW=D N^{o(1)}`$ at each pair, $`h\ge N^\eta`$ for fixed $`\eta>0`$, and $`D\ge Nh/2`$. The total weight is a constant times $`N^2`$ times expected score.

**Corollary 2.** One can retain all the conclusions of that obstruction and in addition impose on the shorter type

```math
D\le N^{1+o(1)} h^2. \tag{2}
```

For each fixed $`\rho>0`$ one may further impose that every divisor $`d`$ of any absolute coefficient with $`d\ge N^\rho`$ satisfies

```math
d\ge \frac D{N h}\,N^{-o(1)}. \tag{3}
```

The two losses are uniform on the retained family.

Indeed (1) with $`d=c_*`$ gives (2). To obtain (3) replace a divisor of $`c`$ by its gcd with $`c_*`$, losing at most a factor $`u`$. For any fixed positive exponent gap in (2) or (3), violations cost $`o(N^2)`$ weight by Theorem 1 with sufficiently small fixed $`\delta`$. Send the gap to zero sufficiently slowly. One can take $`\rho`$ tending to zero sufficiently slowly as well, by the same diagonal argument.

For example, on restrictions with uniform limits $`\log_N h\to\alpha`$ and $`\log_N D\to\mu>1+\alpha`$, we have $`\mu\le1+2\alpha`$. Every coefficient in absolute value is a product of at most

```math
\left\lfloor\frac{\alpha}{\mu-1-\alpha}\right\rfloor
```

primes counted with multiplicity, apart from a subpower factor. Indeed extract the prime factors of exponent at least $`(\mu-1-\alpha)/3`$. Each has exponent at least $`\mu-1-\alpha-o(1)`$ by (3). If the remaining part had positive exponent on a subsequence, first use the absence of intermediate prime exponents, then multiply its subpower prime factors until reaching a sufficiently small fixed positive exponent. This would violate (3). In particular each coefficient has a single prime factor of exponent $`\alpha+o(1)`$ when $`\mu>1+3\alpha/2`$. The remaining ranges, the unrestricted single-grid question and the exact Lonely Runner conjecture are open.

## 3. Proof guide

1. [Coordinates at two hits](state.md) encode the small prime factors of a displacement, a residue and a continuous parameter. The same state permits simultaneous realization of two extensions even when the original scores are supported on disjoint time sets.
2. [Pairing](transfer.md) fixes the part of the large primes left after the chosen divisor is removed. The remaining factors can be accommodated simultaneously with an additional large prime. A rank bound at the two input centers controls the total cost of transferring the pairs.
3. [Prime coincidences](collisions.md) shows that two independent extensions must often agree in direction modulo earlier primes. The transfer then forces too many noncommon prime factors of a new displacement.
4. [Finite checks](checks.md) test the identities and estimate components.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
