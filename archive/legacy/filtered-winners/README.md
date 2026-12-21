# A centered rank-two progression or many solutions of a bounded equation

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

We study sets of positive integer speeds for which, at almost every time, some runner is within $`1/N`$ of the starting point. At reduced height up to $`N^{4/3+\xi}`$ the alternatives below give either a large subset in a centered progression of rank at most two, or quadratically many triples satisfying the same bounded equation. The constants, including the height gain $`\xi>0`$, depend on the tolerance in the progression bounds.

A [further result](turnover.md#1-result) shows that in the absence of the progression, the energy lower bound persists after **any deletion of up to $`(2/7+\eta)N`$ labels**. The [proof index](#4-dependency-order) includes the auxiliary estimates used for both results.

## 1. Statement

For a set $`V`$ of at most $`N`$ distinct positive integers put

```math
p_N(V)=\Pr_{t\in\mathbb R/\mathbb Z}
(\|vt\|>1/N\ \text{for every }v\in V).
```

The reduced maximum is the maximum after dividing all labels by their gcd. A centered symmetric integer progression of rank at most two is a set

```math
\{n_1 u_1+n_2 u_2: |n_i|\le M_i,\ n_i\in\mathbb Z\}
```

with integer steps $`u_i`$ and nonnegative integer bounds $`M_i`$. Its volume is $`(2M_1+1)(2M_2+1)`$, with no properness requirement.

**Theorem.** For every $`0<\kappa<.01`$ there are $`\xi,\eta,c>0`$ and integers $`B,N_0`$, depending only on $`\kappa`$, with the following property. Let $`N\ge N_0`$ and let $`V`$ have reduced maximum at most $`N^{4/3+\xi}`$. If $`p_N(V)<\eta`$, at least one of the following holds.

1. A centered symmetric integer progression of rank at most two and volume at most $`N^{1+\kappa}`$ contains at least $`N^{1-\kappa}`$ labels.
2. A single primitive integral equation $`a x+b y+c' z=0`$ with $`abc'\ne0`$ and $`\max(|a|,|b|,|c'|)\le B`$ holds on at least $`cN^2`$ ordered triples of labels. On these triples every pair satisfies $`\min(x,y)/(x,y)\ge N^{1+\kappa/30}`$ and its analogous bounds.

In the second case the additive energy

```math
E(V)=\#\{(x,y,z,w)\in V^4:x+y=z+w\}
```

is at least $`c^2N^3`$. Thus when $`E(V)=o(N^3)`$ the progression conclusion holds along any almost-cover sequence in the stated range, meaning $`p_N(V)\to0`$. In particular for reduced maximum $`N^{4/3+o(1)}`$ and energy $`o(N^3)`$ we obtain volume $`N^{1+o(1)}`$ capturing $`N^{1-o(1)}`$ labels, by diagonal selection of $`\kappa\downarrow0`$. For a fixed larger exponent the dependence $`\xi=\xi(\kappa)`$ matters. The theorem alone leaves the bounded-equation alternative open.

## 2. From the filtered estimate to normalized weights

Division by the common gcd preserves the probability by Haar invariance. It also preserves all equation counts, energy and pair heights. A progression on the divided labels scales to one of the same volume on the original labels. We work henceforth on divided labels.

Choose $`\xi`$ small enough both for [the filtered transfer theorem](filter-transfer.md#1-statement) and for [the weighted theorem at growing heights](freeze-short.md#1-weighted-statement). In particular in the latter use $`C_*=100/\kappa`$, fix $`\tau_0>0`$ sufficiently small in its shorter coefficient count, and require $`1/(1/3+\xi)\ge3-\tau_0/200`$. These choices are independent of any short equation bound.

First consider a sequence with $`p_N(V)\to0`$ along which alternative 1 fails. By [filtered transfer](filter-transfer.md#8-returning-to-the-winners), after deleting labels at most $`N`$ and retaining the slowest remaining interval at each rational center, there is expected score at least $`.46`$ on ordered triples of active winners with distinct centers and the pair minima of alternative 2. At $`X(t)\ge3`$ active winners each such triple has score $`\min(1,13/(2(X(t)-2)))`$, subject also to the restriction

```math
\mathbf a\cdot\mathbf v=\mathbf a\cdot\mathbf m=0,\qquad
0<|a_i|\le K_N=N^{o(1)},\qquad (a_1,a_2,a_3)=1.
```

Here $`\mathbf m`$ are the hitting numerators for a common real lift of time. Each score vanishes otherwise. The primitive relation on a triple is unique up to sign for large $`N`$. Indeed two independent relations would give reduced label height at most $`2K_N^2`$ by their cross product, contrary to the pair minima. Choose one sign per triple. The second identity and score are periodic by the first identity.

Divide the score by $`52=(13/2)\cdot 8`$ and call the result $`W`$. For each pair of labels in any two positions the unscaled score summed over all completions is at most $`13/2`$ pointwise. Hence $`8W`$ has pointwise pair sums at most one. Apply [Primitive congruences §2](../xi/test.md#2-a-fixed-slope-and-the-vector-bound) with $`K=1`$ to $`8W`$. It gives, with $`h=\max_i|a_i|`$,

```math
\begin{gathered}
w=N^2\mathbb E W\le 1/h,\qquad
\sum_{\mathbf v} w\ge (.46/52)N^2,\\
\sum_{z:\ d\mid c'/u_z} w(x,y,z)\le 1/d,\qquad
u_z=(x,y)/(x,y,z),
\end{gathered}
```

and the analogous bounds at the other pairs. For the last inequality use the one-dimensional vectors consisting of the labels themselves. The extra prime exponents removed in that result have product exactly $`u_z`$. All bounds persist under further restriction.

## 3. Removing growing equations

On every subfamily for which the least $`h`$ tends to infinity the total normalized weight is $`o(N^2)`$. Indeed for $`\log h\le(\log N)^{1/2000}`$ use [Small relations at three distinct centers](../rescaled-triples/README.md#1-statement) with the periodic scores $`W`$ above and $`\epsilon=\kappa/30`$. For $`\log h>(\log N)^{1/2000}`$ use [the weighted theorem](freeze-short.md#1-weighted-statement) with the three roles equal. Its label and structural hypotheses hold also after deletion. All coefficients are subpower uniformly by §2. This proves the claim including when one subfamily is empty.

To deduce uniform constants suppose the theorem were false at this $`\kappa,\xi`$. For each integer $`j\to\infty`$ choose a counterexample with $`N\ge j`$, $`p_N(V)<1/j`$, no progression as in 1, and fewer than $`N^2/j`$ of the specified triples for each equation of height at most $`j`$. Apply §2 along this sequence. Equations of height at most $`j^{1/5}`$ contribute only $`O(j^{3/5}N^2/j)=o(N^2)`$, by $`w\le1`$. All higher equations contribute $`o(N^2)`$ by the preceding paragraph. This contradicts the positive lower bound. Thus the stated constants exist.

Finally for one equation as in 2 let $`r(t)=\#\{(x,y)\in V^2:ax+by=t\}`$. The number of solutions is at most $`(N\sum_t r(t)^2)^{1/2}`$ by Cauchy since $`c'\ne0`$. The sum of squares counts equal scaled differences $`a(x-x')=b(y'-y)`$ and is at most $`E(V)`$ by Cauchy on the two scaled difference functions, since $`ab\ne0`$. This gives the energy assertion.

## 4. Dependency order

The analytic input is [the cubic estimate](filter-local.md) including [projected rows](projected-rows.md). Its main use is [filtered transfer](filter-transfer.md), yielding the scores of §2. Its shorter range, together with the three-residual and one-center arguments in that transfer, gives [the count below the physical height](shorter-count.md). This last count bounds equations formed by multiplying along the frozen paths in [the growing-height argument](freeze-short.md). The argument uses preparation and counting in [Freeze](../freeze/README.md), replacing the height-dependent step of recovery. No conclusion about almost covers is used to prove the shorter count or the growing-height theorem.

The structural input consists of [paired peaks](../paired-peaks/README.md), [spectral rows](../spectral-rows/README.md) and the [ordinary incidence graphs](ordinary-rows.md). The cubic estimate modifies several local arguments of [Prime windows](../prime-window/README.md). All applications of that work here use its component estimates. The proof does not assume an energy bound on the list in §1.

The [deletion theorem](turnover.md) first derives a [mixed cubic bound for scores with a pair cap](turnover.md#2-mixed-cubic-upper-bounds). It then uses an integer inequality at two nearby times.

## 5. Finite checks

From this directory run the following with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_filter.py
python3 -IB check_paths.py
python3 -IB check_turnover.py
```

* [Filter checks](check_filter.py) compare determinant filters before and after changes of variables, signed sums with full and central terms, exact conductor projections in cyclotomic fields, and rational phase twists. These include 36,914 determinant filters and 107,810 conductor masks.
* [Path checks](check_paths.py) test 712,160 edge congruences and gcd recursions and 114,187 endpoint records. They include repeated prime powers, interior products divisible by the complete modulus, vanishing coefficients and multiple arrival lists giving one record.
* [Turnover checks](check_turnover.py) certify the finite part of the integer inequality. They test the tail differences, 151,200 states, 447,230 pairs of maxima, the capped extensions and the rational margin.

These tests check finite identities and comparisons. The asymptotic arguments are in the proofs.
