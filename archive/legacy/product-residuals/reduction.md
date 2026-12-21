# Estimates for the residuals

[Statements](README.md) · [The transverse test](transverse.md)

## 1. Randomly selected lists

To obtain the variant requiring $`(v,d)=1`$ separately in the second and third lists, color the primes independently red or blue with equal probability for each of the two roles, with independent colorings between the roles. Keep products using primes red in both colors only. In the corresponding list keep labels with all their pool prime factors blue. Weight a kept label by $`2^{b(v)}`$, where $`b(v)`$ counts those distinct factors. This weight is bounded in terms of the fixed exponents. Multiply kept product weights by $`4^k`$. For a given product and two labels the expected weight is the desired indicator, since within each role the required colors are disjoint unless the label and product share a prime. With deterministic central subtraction in those roles, the expression inside the absolute value is linear in each of those coefficient lists. Apply the triangle inequality, taking a worst choice of colors. The high-count and dispersion exclusions pass to all sublists.

In the rest of the proof take $`V_2,V_3`$ coprime to all pool primes. We use $`W\asymp_* P/q_0`$ with $`q_0`$ any subproduct, including one. The symbol $`i`$ can denote any list. All estimates tolerate passage to subsequences. For a given sequence choose a common subpower cutoff large enough throughout to make the Poisson tails below $`N^{-100}`$. Indeed for every fixed $`j`$, rapid decay gives $`|\widehat\psi_i(x)|\lesssim_j(1+|x|)^{-j}`$. One can choose the cutoff by a diagonal, taking $`j\to\infty`$ sufficiently slowly.

## 2. Central envelopes and single rows

For each role temporarily suppress $`i`$ on the functions. For every subset of the remaining prime positions let $`b`$ range over the products on that subset. Write $`Y_*=Y_i`$. We have a common nonnegative envelope $`Z^*(z)`$ with

```math
\sum_b |Z(bz;W/b)|\le Z^*(z),\qquad
\int (Z^*)^2\lesssim W/N.
\tag{4}
```

The envelope can dominate the sum over all subsets, even allowing a separate supremum over subpower changes in $`W`$ and perturbations of $`z`$ of size $`\lesssim1/(Y W)`$ in each summand, with common subpower allowances fixed in advance.

Put $`c_q=\#\{v\in V_i:q\mid v\}`$. By Poisson summation in the multiplier, a nonnegligible central part from denominator $`q`$ has size $`\lesssim W c_q/(bN)`$ and requires

```math
\|bz-a/q\|\lesssim b/(Y_*W),\qquad
q\lesssim (Y_*/N)(W/b)N^\tau.
```

Indeed (2) places all multiples within $`N^\tau b/W=o(1)`$ in label phase of the integer coming from the recorded fraction. Beyond the smaller width the common tail cutoff applies to every label, with a factor two from the band. In particular $`z`$ is within $`\lesssim1/(Y_* W)`$ of a reduced fraction of denominator $`r\le bq`$ with $`q=r/(r,b)`$. These arcs at $`z`$ are disjoint across reduced fractions by $`Y_* W N^{2\tau}/N^2\le N^{-.23+o(1)}`$.

For a given $`r`$ and $`g\mid r`$ we have $`\sum_{b:g\mid b}1/b\lesssim1/g`$. Thus an envelope on each arc, apart from negligible tails everywhere, is

```math
N^{o(1)}\frac WN\sum_{g\mid r} c_{r/g}/g.
```

Use Cauchy–Schwarz with the divisor bound, then sum over $`r=gq`$. The squared integral is

```math
\lesssim \frac{W}{Y_* N^2}\sum_{g,q}\frac qg c_q^2
  \lesssim W/N
```

since $`q c_q\le Y_*`$ and $`\sum_q c_q\lesssim N`$ by polynomial label heights. All indices are polynomially bounded. This proves (4).

For each individual row

```math
\int |R(z;W)|^2+\int |R(z;W)|^3 \lesssim W/N.
\tag{5}
```

The square follows by (4) and Parseval for $`G`$, using the divisor bound on representations of nonzero products. For the cube consider a level $`A`$ growing by a power. Whenever $`|R|\gtrsim A`$, there are $`\gtrsim NA/W`$ hits at width $`\lesssim 1/W`$ even after removing a most populated center. To see this, Poisson summation gives that many hits with the common cutoff in the residual using deterministic (2). If at least half are on one center of denominator $`q`$, then $`c_q\gtrsim NA/W`$, so $`q\lesssim Y_* W/(N A)`$. This center must be the one selected by (2), since the band ensures the required approximation. That is impossible for labels still in the sum. Choosing a smaller residual preserves the inference. The [raw count estimate](../raw-center-tail/tail.md#1-statement) thus gives measure $`\lesssim W/(N A^3)`$. Its arbitrarily small fixed losses suffice by passing to limiting exponents. This proves (5), since a power excess on the cube would require a dyadic level growing by a power by the square bound.

For (3) set

```math
H_d=R_1(dt;P/d),\qquad
B_d=\sum_{b\mid d}\mu(b)R_2(bt;P/b),
  \qquad
\mathcal S=\sum_d \zeta_d H_d B_d.
```

For any subproduct $`b`$ the sums

```math
H_{(b)}=\sum_{b\mid d}\zeta_d H_d
```

have squared integrals $`\lesssim P/(b N)`$. In fact work at $`z=bt`$ and $`W=P/b`$. Use (4) in role 1 with suffix products $`d/b`$ for the central terms. The full terms satisfy the same bound by Parseval, since a nonzero multiplier at scale $`W`$ admits only subpower many such divisors.

## 3. A weak square bound

For the first role define

```math
L_W(z)=\sum_{|m|\asymp_* W}|F_1(mz)|.
```

Take a common sufficiently large subpower range, over nonzero $`m`$. With $`Z^*`$ in the first role, put $`J_W=L_W+Z^*`$. If $`W^2/(N T^2)`$ saves a fixed power then

```math
\#\{z \text{ in a separated sample}:J_W(z)\gtrsim T\}
  \lesssim (Y W^2/N) T^{-2}
\tag{6}
```

at spacing $`\gtrsim1/(Y W)`$. Use [Transverse Products (6)](../transverse-products/levels.md#1-a-weak-square-bound) on $`L_W`$ and (4) with perturbations for the central terms. For the latter we can enlarge the sampled envelope once more to dominate it throughout these neighborhoods, since the displayed envelope in §2 allows width enlargements. A maximal separated sample also gives the corresponding measure bound.

In particular on any set of measure $`\lesssim P/N`$,

```math
\int_{\mathrm{set}}\left(\sum_d|H_d|\right)^2\lesssim P/N.
\tag{7}
```

Indeed the sum is $`\lesssim J_P(t)`$ by divisors and (4). Apply (6) above level one, summing dyadic levels. We will also use the following fact for a subproduct $`b`$ and $`z=bt`$. For any set of extensions $`d`$ of $`b`$,

```math
\sum_d |H_d|\lesssim J_{P/b}(z).
\tag{8}
```

This follows identically using the suffix products. All $`P/b`$ in a common subpower range use the same majorant in (8).

## 4. Comparable levels

Call any sequence a failure if the integral on the left in (3) is $`\gtrsim P/N`$. Work on one such sequence with fixed prime exponents. We need only subpower upper bounds on the total number of products per dyadic sum weighted by their reciprocal, immediate since these products are distinct integers.

First $`\int|\mathcal S|\lesssim P/N`$. Expand in $`b`$, grouping the $`H_{(b)}`$, and use Cauchy–Schwarz with the bounds of §2. Thus after dyadic selection on $`|R_3(t;P)|\asymp A_3`$ retaining the failure we have $`A_3\gtrsim1`$. Amplitudes smaller than $`N^{-100}`$ anywhere in this selection or subsequent ones can be omitted by the polynomial sizes. The band has measure $`\lesssim P/(N A_3^3)`$.

We can now fix a dyadic size $`A_2`$ of $`|B_d|`$ contributing

```math
\int_{|R_3|\asymp A_3}
A_2 A_3\sum_{d:\ |B_d|\asymp A_2}|H_d|\gtrsim P/N.
\tag{9}
```

By (7) and the measure bound, $`A_2\gtrsim A_3^{1/2}`$. Conversely the band $`\max_d |B_d|\gtrsim A_2`$ has measure $`\lesssim P/(N A_2^3)`$ by (5), since all the $`b`$ used in any $`B_d`$ together have $`\sum_b1/b\lesssim1`$. Applying (7) on the intersection gives $`A_3\gtrsim A_2^{1/2}`$.

Pass to limits $`a_i=[A_i]`$ for $`i=2,3`$. In particular $`a_3/2\le a_2\le2a_3`$. The same conclusions apply when passing to smaller contributions retaining (9).
