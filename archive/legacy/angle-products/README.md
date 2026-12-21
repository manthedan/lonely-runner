# Three masked hits on distinct directions

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Take three lists of at most $`N`$ distinct nonzero integer rows each in a common dimension $`d`$. The lists may coincide and $`d`$ may depend on $`N`$. On each row $`X`$ write $`X=k_X P_X`$ with positive content $`k_X`$ and primitive row $`P_X`$. Rows that are rational multiples of one another have the same direction.

## 1. The comparison

Take $`t`$ uniform on the $`d`$-dimensional torus. On each row choose a fixed radius parameter $`r_X\in[0,K]`$, and at a hit

```math
|X\cdot t-m_X|\le r_X/N,\qquad m_X\in\mathbb Z,
```

use a mask $`f_X(m_X)\in[0,1]`$ depending only on $`\gcd(m_X,k_X)`$. In particular it is independent of the choice of lift. Write $`\alpha_X`$ for the mask mean modulo $`k_X`$ and $`h_X=2r_X\alpha_X/N`$ for the masked hit mean. Choose one primitive orientation per direction and change signs of rows and numerators as needed, leaving all tests unchanged.

In each list impose the following election on every direction. At any one center $`m_X/k_X`$ modulo one, at most one row has positive mask. Keeping the slowest speed at each center on each line is an example.

**Theorem 1.** Suppose at least one list has additive energy $`o(N^3)`$, counting ordered solutions $`X_1+X_2=X_3+X_4`$ before any sign changes. Let $`\mathcal T`$ be any family of ordered triples, one row from each list, in three distinct directions.

Use nonnegative measurable scores on these triples, supported on three hits and bounded by the product of the three masks. Suppose that at fixed time and any two fixed rows the sum of scores over completions is at most $`K`$. For fixed $`K`$ and $`N\to\infty`$ we have

```math
\sum_{(X,Y,Z)\in\mathcal T}\mathbb E\,\mathrm{score}(X,Y,Z;t)
  \le\sum_{(X,Y,Z)\in\mathcal T} h_X h_Y h_Z+o(1).
```

There is no bound on the heights, the number of rows in a direction or the number of directions.

In particular if each direction has $`o(N)`$ rows and we count occupied directions $`n`$ on a single sparse list, using the widest interval at each center and taking any one representative per occupied direction, then $`n^2`$ is uniformly integrable. Every limiting law with $`\mathbb E n\to c`$ has second factorial moment $`c^2`$ and third factorial moment at most $`c^3`$. [The application](angular-return.md#4-the-moments) gives the details of this argument, including mixed moment variants.

## 2. Why rational coordinates enter

[The two-dimensional estimate](angular-masks.md) first uses the [central theorem for arbitrary heights](../central-unbounded/README.md#2-a-raw-estimate) to remove the zero integer level of the primitive relation. At other levels the Fourier calculation for the masks gives a uniform error unless the primitive relation is short. [The inverse theorem](angular.md) is the main geometric step. For $`N`$ rational two-vectors with $`o(N)`$ on every line through zero, suppose a positive proportion of triples have primitive normal $`a`$ with

```math
\max |a_i|\le CN\exp\left(C\sum_{p\mid\prod_{i<j}\gcd(a_i,a_j)}
p^{-1/2}\right)
```

for a fixed $`C`$.

Then, after a common rational linear change, a positive proportion are $`q/z`$ with $`z`$ integral of size $`D`$, and $`q`$ integral in a centered ellipse of area $`O(N/D)`$ containing two independent integral points. A [local comparison](angular-local.md) and [summation over the primes](angular-sum.md) prove the bound on the product of the area and denominator scale. Bounded denominators give large energy, while growing denominators force the elected mass on this part to vanish. [The large-line argument](angular-line.md) treats a high concentration in any single direction separately by two counts of reduced ratios. This proves Theorem 1 for $`d=2`$.

Here are details for passing to arbitrary $`d`$. One can first sign-normalize the lists so the last nonzero coordinate of every row is positive. This preserves the energy upper hypothesis by the $`L^4`$ triangle inequality for the two exponential sums from the two sign classes. If opposite rows merge, their allowed gcd marks are disjoint. To keep the specified radii and the family $`\mathcal T`$ unchanged, one can instead split each list by the sign used and apply the theorem to the at most eight products separately. Their independent charges then sum to the specified right side.

For fixed $`N`$ maximize the score sum on each cell of the finite hit-and-mask decomposition, obtaining Riemann integrable scores as in [the central reduction](angular-masks.md#1-integer-levels). There is nothing to prove if $`d=1`$. For $`d\ge2`$ restrict the torus point to

```math
t_j=B^{j-1}u+B^{2d(j-1)}v\bmod1
  \qquad (1\le j\le d)
```

for independent uniform $`u,v`$ and arbitrarily large integer $`B`$. The resulting laws tend weakly to Haar, since each fixed nonzero integral character has nonzero first frequency for all sufficiently large $`B`$.

For all sufficiently large $`B`$, the projected rows are positive in lexicographic order, remain distinct within each list, and preserve all two-sum relations in both directions by the polynomial identity test. Distinct directions stay distinct, since in a projected two-by-two determinant the coefficient at exponent $`i-1+2d(j-1)`$ is the original minor on columns $`i,j`$. Within each direction the contents $`k_X`$ grow by a common integer factor $`b`$, the projected content of its primitive row. Each mask remains a gcd mask of the same mean modulo $`b k_X`$. Equality of two new centers implies equality of their old centers by multiplying by $`b`$, so the election persists. We may take $`B`$ large enough to approximate the integrated sum within $`1/N`$ and apply the planar estimate.

## 3. A consequence for returns

For at most $`N`$ distinct positive integer speeds $`V`$ let $`X\to\infty`$, $`X_0=\min(X,\log N)`$ and $`\theta`$ be a real angle. Define

```math
A=\{v\in V:\|v\theta\|\le1/(NX)\},\qquad
U_r=\{v\in V:\operatorname{den}(vr)\le X_0^{1/100},\
|v(\theta-r)|\le1/(N X_0^{1/2})\},\quad
U=\bigcup_{r\in\mathbb Q}U_r,
```

where $`\operatorname{den}`$ means reduced denominator.

**Theorem 2.** If $`|V\setminus A|\le(91/200+o(1))N`$, $`E(U)=o(N^3)`$ and $`\max_r |U_r|=o(N)`$, then

```math
\liminf\Pr_t(\|vt\|>1/N\ \forall v\in V)>0.
```

[The proof](angular-return.md) uses the comparison with both core and projected far hits. This allows the [91/200 exception fraction](../period-two/variance.md) without a bound on the number of rational directions, under the additional energy assumption. It does not constrain an almost cover whose core directions include one containing a positive fraction of the speeds.

## 4. Exact checks

Use Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_angular.py
python3 -IB check_levels.py
```

[The local verifier](check_angular.py) certifies all three polynomial inequalities of the prime comparison by rational Bernstein coefficients. [The level check](check_levels.py) tests the matching identity on 640,016 local examples, compares 351,234 Fourier entries with exact congruence counts, and checks 93,636 simultaneous requests in a finite lift. These examples illustrate the general arguments. The final scalar comparison uses [the earlier exact calculation](../period-two/check_variance.py).
