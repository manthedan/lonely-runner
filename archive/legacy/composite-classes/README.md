# Composite divisors and simultaneous congruences

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

The [large-prime projection estimate](../large-divisors/README.md) bounds an absolute harmonic sum at times with many hits by one list. We extend it to composite divisors when the projected counts at intermediate divisors are controlled. This removes the pruning assumption even for primes. We also obtain a strict saving for harmonics admitting projections at two distinct exponents.

## 1. Setting

Use $`[x]=\lim\log_N x`$ along subsequences and $`\lesssim,\gtrsim,\asymp_*`$ for uniform bounds up to $`N^{o(1)}`$. All scales are polynomial. Take

```math
[P]=\alpha<1/2,\quad [A]=a,\quad [D]=d,\quad
L=P/D,\qquad R=D/A,
```

where

```math
0<a<d<\alpha,\qquad d\le 2a,\qquad
\alpha+2d-a<1,\qquad 3\alpha-d-2a\le1. \tag{1}
```

Use a set $`V`$ of at most $`N`$ integers in $`(Y/2,Y]`$, where $`1<\mu=[Y]<2-\alpha+a`$. Assume along no subsequence does a translated arithmetic progression of length $`\lesssim N`$ contain $`\gtrsim N`$ of these labels.

At time $`t`$ modulo one count hits $`|vt-n|\le B/P`$, with $`v\in V`$ and $`n\in\mathbb Z`$, for $`1\le B\lesssim1`$. Write $`T`$ for the count after deleting one most populated center $`n/v`$, normalized by multiplying by $`P/N`$. Use a measurable set $`S`$ with $`T(t)\asymp_*A`$ throughout. For $`c\ge1`$ put $`T_c`$ for the corresponding count with width $`2B c/P`$ and normalizing factor $`P/(cN)`$.

At each $`t\in S`$ take any set $`\mathcal D(t)`$ of integers $`D\le b\le 2D`$ satisfying

```math
T_c(ct)\lesssim \max(1,A/c)
  \qquad\text{for every }1<c\mid b. \tag{2}
```

The condition at $`c=b`$ is the earlier test of low projected count. At smaller divisors the bound accommodates the $`T(t)/c`$ necessarily present from the original hits. We impose no condition at $`c=1`$. Use uniform bounds in (2) and all size conditions below. Every choice depending on $`t`$ is assumed measurable.

## 2. Harmonic estimates

Independently take a set $`W\subset[1,Z]`$ of at most $`N`$ integers, $`[Z]>1`$, and put

```math
F(s)=\frac1N\sum_{w\in W}b_w e^{2\pi i w s},
  \qquad |b_w|\le1.
```

**Theorem 1.** For any sets of positive integers $`m\asymp_* L`$ depending on $`b,t`$ we have

```math
I=A^2\int_S\sum_{b\in\mathcal D(t)}
\sum_m |F(mbt)|\,dt\lesssim P/N. \tag{3}
```

If $`I\gtrsim P/N`$, we may keep just one $`m`$ per $`b,t`$ with $`|F(mbt)|\asymp_*1/R`$ and retain the lower bound. Moreover

```math
|\{s: |F(s)|\asymp_*1/R\}|\gtrsim R^2/N \tag{4}
```

for suitably chosen subpower tolerances.

**Corollary 2.** Suppose $`D_1,D_2`$ each meet the conditions on $`D`$, with different exponents. For $`t\in S`$ take any positive integers $`n\asymp_* P`$ each having a divisor in $`\mathcal D_i(t)`$ for both $`i=1,2`$, with (2) for those divisors. Then for some fixed $`\eta>0`$

```math
A^2\int_S\sum_n |F(nt)|\,dt\ll N^{-\eta}P/N.
```

Indeed assume $`[D_1]<[D_2]`$, and split the sum according to whether $`|F(nt)|`$ is below $`A/\sqrt{D_1D_2}`$. If no power saving holds, on some subsequence one part contributes $`\gtrsim P/N`$. In the lower part choose $`b\mid n`$ from the first group and apply Theorem 1 to $`m=n/b`$. In the other part use the second group. In either case the allowed values of $`|F|`$ miss the required level by a fixed power.

## 3. Proof guide

* [Counting branches](overlap.md) caps the weights of primitive centers. It separates the common divisor of a label and a multiplier, then conditions on a group of congruences. The shared factors of the remaining multipliers reduce the lattice determinant but also limit the number of choices.
* [Bounds and saturation](sums.md) justify the cap, sum over common factors and transfer the argument from [prime divisors](../large-divisors/README.md#2-a-test-on-prime-dilations). The proof uses fresh auxiliary primes in the final expansion, irrespective of the factors of $`b`$.

Condition (2) need only be imposed at $`c=b`$ for prime $`b`$. The argument does not exclude larger intermediate counts for composite $`b`$, or prove the general single-grid assertion.

## 4. Finite checks

Run `python3 -IB check.py` with assertions enabled. The [script](check.py) checks the following finite calculations, with recorded output.

* 19,171 hits test 50,819 choices of a factor, including 4,181 for which $`e`$ and $`g`$ share a prime.
* 93,396 ordered triples test residue recovery with the lcm of the preceding moduli. In 4,176 cases the product of successive overlap factors exceeds the largest single modulus.
* 92 maximizing groups give 4,780 checks of the extension bound and 884 exclusions at the threshold for large factors.
* 645,668 exponent choices test the two comparisons for the tuple length $`k`$.

These diagnostics do not verify the asymptotic estimates.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
