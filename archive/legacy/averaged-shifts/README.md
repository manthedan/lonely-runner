# Averaging translates of colored progression observations

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Let $`V`$ consist of at most $`N`$ distinct positive integers. Write $`p_N(V)`$ for the probability that a uniform time $`t`$ on the circle satisfies $`\|vt\|>1/N`$ for all $`v\in V`$, where $`\|\cdot\|`$ denotes distance to the nearest integer.

**[Translated progressions](application.md#3-given-translated-arithmetic-progressions).** There is an absolute $`\kappa>0`$ with the following property. Let $`p_N(V)\to0`$. Suppose at least $`(1/2-\kappa-o(1))N`$ speeds lie in the union of $`k`$ progressions

```math
h_i+g_i j,\qquad 1\le j\le CN,
```

with $`k,C`$ fixed, $`g_i`$ arbitrary positive integers and $`h_i`$ arbitrary integers. For each $`D_N\to\infty`$ there is a choice of $`i`$, possibly depending on $`N`$, for which the following sublist of $`V`$ alone has miss probability tending to zero. Include all $`v`$ for which

```math
s v=g_i j+\sum_{\ell} h_\ell k_\ell,\qquad
|j|\le D_N N,\quad |k_\ell|\le D_N,\quad 1\le s\le D_N
```

with integer coefficients and denominators, using only $`\ell`$ with $`\max(g_i,g_\ell)/\gcd(g_i,g_\ell)\le D_N`$. For $`k=1`$ we use only the given step and translate. With any prescribed positive error in coverage we can take a fixed bound $`D`$ and also find a positive fraction of the full list among the first $`O_D(N)`$ multiples of a divisor of $`g_i`$ with bounded quotient. No assumptions are made on the remaining speeds. The constants in these results are qualitative.

**[Several families and a remainder](application.md#2-a-family-alternative).** Partition an almost cover into parts drawn from progression families, and a remainder having negligible intersection with every fixed rational window of each family. We require noncomparability of horizontal presentations, the individual layer hypotheses below, and tightness of both the parts and their windows. Either one part of limiting density above $`.51`$ almost covers alone, or the total length won by the remainder in the full list exceeds one by an absolute positive amount in lower limit. The selections within each window can be arbitrary. With a remainder sparse on every linear grid and limiting uncovered probability $`P>0`$ for the other parts, the [length bound](pressure.md) is at least $`1+P^2/2`$.

The problem in passing from [single-time observations](../colored-factors/README.md) to these conclusions is to control observations at several times. We prove that an average of shifted observations can be approximated by tests at one time, uniformly over all averaging lengths in a maximal norm. This lets us use the conditional first and second moments against products involving averages. In the applications we average the required inequalities over displacements.

## 1. The averaged shift theorem

Take the finite [colored presentations](../colored-factors/README.md#1-presentations) with the hypotheses of [their joint law](../colored-factors/README.md#2-joint-observations). In one presentation the physical coordinates of the column $`(j,n,k)`$ at time $`t`$ are

```math
(x,z,k)=\big(Bj,\ N((aBj+h^T k)t+n),\ k\big).
```

Observe the ordinary extended lattice with its principal congruence levels and all index colors of the original $`(j,k)`$, allowing rational columns as well. Time is uniform modulo $`N!`$. A test is a fixed bounded continuous function of the joint observations, allowing the chosen colors to vary with $`N`$. One may use compact frame charts and finitely many colors, and take bounded $`L^2`$ approximations of such tests. Additional colors may be included throughout.

For any $`b_N>0`$ and fixed real $`a_0<a_1`$ put

```math
P_N F_N(t)=\frac1{a_1-a_0}\int_{a_0}^{a_1}
F_N(t+b_N u)\,du.
```

**Theorem A.** If $`F_N`$ is a test, then on a further subsequence of every subsequence, $`P_NF_N`$ is approximable in $`L^2`$ to arbitrary fixed accuracy by tests at the original time. More precisely, for each $`\epsilon>0`$ there are such tests $`G_N`$ with

```math
\limsup_N\|P_NF_N-G_N\|_2<\epsilon. \tag{1}
```

One may add horizontal colors for these tests. The levels and the number of colors and charts can depend on $`\epsilon`$. By truncation the same uniform bound as for $`F_N`$ can be used.

In particular, if $`\sup_N\|X_N\|_2<\infty`$ and

```math
\mathbb E[(X_N-\mathbb E X_N)G_N]=o(1)
```

for all such original-time tests, then also

```math
\mathbb E[(X_N-\mathbb E X_N)H_N P_N F_N]=o(1) \tag{2}
```

for every bounded test $`H_N`$ at the original time. Indeed approximate by (1) and use Cauchy–Schwarz, starting with any subsequence of proposed failures.

## 2. The argument

At a bounded time scale the shifted tests are read directly from the same columns. At a very large scale we begin with a shorter average during which at least one presentation moves a bounded nonvanishing amount.

* [The limiting flows](flows.md) act on the lattice observations with polynomial nilmanifold data. A nonzero horizontal shear removes the whole factor by weak mixing. Pure offset translation integrates out a specific family of offsets, leaving the others along with all the horizontal data.
* [The shorter average](reduction.md) passes to arbitrary colors by removing residuals on moving lines. The only obstacle to cancellation would be a rational line occurring in two widely separated positions, and such coincidences have vanishing probability. The result for one short average removes at least one factor or offset. Iteration proves (1).
* [The application](application.md) estimates the length won by a remainder in an almost cover. The estimate uses only displacements averaged over an interval. In particular it applies to arbitrary masked translated progressions under the assumptions given there.
* [The maximal theorem](maximal.md) gives one finite partition of all averaging lengths and controls the $`L^2`$ norm of the pointwise supremum of the errors.
* [The lower bound in terms of uncovered probability](pressure.md) applies this to multiple random displacements, including measurements at ends of intervals.

## 3. Finite checks

Run the diagnostics with Python 3.10 or later.

```sh
python3 -IB check_averages.py
```

[The script](check_averages.py) tests the spanning computations for the invariant functions at degrees one through five, the rational-window substitutions and intersection estimates, and the displacement calculation with three samples. The latter compares direct enumeration with the factored sum and checks the use of whole bins in 131,200 moving-end tests. These examples supplement the limiting proofs.
