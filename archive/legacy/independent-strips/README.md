# Avoidance in independent directions

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

For a finite or countable family of strips, suppose every $`d`$ or fewer directions are independent. On compact connected abelian groups a cover by proper strips then requires total density at least $`d`$. With arbitrary dependencies there must be a subfamily carrying at least its rank in density. The same threshold governs countably many line events in lattice observations after one conditions on polynomial nilmanifold marks of degree at most $`d-2`$. In particular, using only degree one in addition to ordinary lattice data gives a threshold of three. The finite quantitative bounds depend on the number of strips. For $`d=2`$ the earlier [line-blocking theorem](../line-blocking/README.md) gives a stronger density estimate.

## 1. The strip estimate

Take $`d\ge2`$ and $`k\ge1`$. For $`w\in[0,1]^k`$ put

```math
\Psi_d(w)=\frac1{d!}\left(
  \min\left\{1-\max_i w_i,\
  \frac{d-\sum_i w_i}{\max(k-d+1,1)}\right\}_+
\right)^d,\qquad x_+=\max(x,0).
```

**Theorem 1.** Take a compact connected abelian group $`G`$ and $`m\ge d`$ independent Haar variables $`x=(x_1,\ldots,x_m)`$ in $`G`$. Use integral linear forms $`A_1,\ldots,A_k`$ such that every at most $`d`$ of their coefficient vectors are linearly independent over $`\mathbb Q`$. For measurable $`f_i:G\to[0,1]`$ of Haar means $`w_i`$,

```math
\mathbb E\prod_i(1-f_i(A_i x))
  \ge\Psi_d(w).
```

In particular a cover up to a null set by strips $`\{x:A_i x\in B_i\}`$ with each $`B_i`$ of measure $`w_i<1`$ requires $`\sum_i w_i\ge d`$.

The qualitative threshold also holds for countably many rows under the same independence assumption. In full,

```math
\mathbb E\prod_i(1-f_i(A_i x))=0
  \quad\Longrightarrow\quad
\text{some } w_i=1\quad\text{or}\quad \sum_i w_i\ge d.
```

The threshold is sharp on the circle. Use the $`d`$ coordinate forms and their sum. In the first $`d`$ tests take the complement of $`[0,\epsilon)`$ and in the last take $`[0,d\epsilon)`$, where $`0<\epsilon<1/d`$.

The proof uses [differentiation in a truncated polynomial ring](finite.md) and [sampling on prime grids](limits.md). Over $`\mathbb F_p^d`$ a cover by proper strips in $`k\ge d`$ directions with every $`d`$ independent requires at least $`dp-k+2`$ individual hyperplanes. With $`k=d+1`$ equality holds by taking each coordinate nonzero and the sum zero as alternatives.

For countably many rows we use [a dilation on a subspace](flats.md) in the polynomial ring for a prime power. This allows arbitrary additional directions of small total weight. A [fixed torus quotient](compact.md) then supplies the dispersion needed for the first few rows.

**Rank extension.** Even without the independence assumption, a zero expectation implies that some nonempty subfamily $`J`$ has

```math
\sum_{i\in J} w_i\ge
  \dim_{\mathbb Q}\operatorname{span}\{A_i:i\in J\}.
```

This permits countably many variables as well when the total density is finite and the rows have finite support. [The rank proof](rank.md) uses the fixed-arrangement theorems of Teitler and of Mustaţă, Takagi and Watanabe. The independent case above has its own proof without this input.

## 2. Line events

Use one or countably many presentations under [the hypotheses of Colored factors](../colored-factors/README.md#1-presentations) on each finite subfamily. Work in any limiting observation law there, including arbitrary horizontal colors. The ordinary data $`Z`$ consist of all frames with their congruence levels. A rational line is a line through the origin in the column coordinates of one chart, including offset coordinates. Lines in different factors count as distinct.

A degree-$`s`$ mark is an observation at original horizontal indices on a fixed nilmanifold of filtration degree at most $`s`$, with a polynomial map whose coordinate degrees are at most the corresponding weights. We allow arbitrary real coefficients depending on $`N`$ and separate tests on each fixed layer. Use the [nilsequence conventions](../nil/inputs.md#1-one-integer-variable) with total polynomial degrees in the case of several variables. Degree zero adds no data and degree one allows linear phases.

**Theorem 2.** On an extension of the law one can observe a countable family of degree-$`(d-2)`$ marks, including any prescribed countable family of such marks. Let $`\mathcal A`$ comprise these data and $`Z`$. For every finite list of $`k`$ distinct rational lines chosen from $`\mathcal A`$, take events $`A_i`$ readable from $`\mathcal A`$ and the colors on line $`i`$, allowing all rational multiples there. Then almost surely

```math
\Pr\left(\bigcap_i A_i^c\,\middle|\,\mathcal A\right)
  \ge\Psi_d(w),\qquad w_i=\Pr(A_i\mid\mathcal A).
```

For $`k\le d`$ the events are conditionally independent. The bound also applies with $`k`$ finite almost surely and specified by $`\mathcal A`$, using the trivial avoidance probability one at $`k=0`$.

For **countably many** distinct lines, under the same measurability conditions,

```math
\Pr\left(\bigcap_i A_i^c\,\middle|\,\mathcal A\right)=0
  \quad\Longrightarrow\quad
\text{some }w_i=1\quad\text{or}\quad\sum_i w_i\ge d
```

almost surely.

The [proof for arbitrary colors](colors.md) uses [sampling on coefficient groups](limits.md#3-freezing-low-degree-polynomial-coefficients). Once we hold the low degrees fixed, all remaining homogeneous degrees are at least $`d-1`$. This permits a family of commuting variations parametrized by $`d`$ variables. On distinct rational lines the resulting directions form a Vandermonde system.

The [countable proof](countable.md) uses a fixed prime $`p`$ and cyclic tables modulo arbitrarily high powers $`q`$ of that prime. Rows remain separate throughout sampling. We [combine directions modulo $`p`$](powers.md#1-effective-degrees) only in the lowest homogeneous term of a polynomial after cyclotomic reduction. The [higher derivative estimate](powers.md#3-a-uniform-rank-bound-at-a-fixed-prime) thus involves at most $`p+1`$ directions, however many rows enter a table.

There is also a [rank extension for the colors](veronese.md). Represent each line by a primitive integral column $`c_i`$ and take as its row $`R_i`$ all monomials of degree $`d-1`$ evaluated at $`c_i`$, with separate blocks for distinct factors. Independent rows give conditionally independent events. Where the conditional miss probability vanishes and the weights are summable, some nonempty subfamily in a single factor satisfies

```math
\sum_{i\in J} w_i
  \ge \dim_{\mathbb Q}\operatorname{span}\{R_i:i\in J\}.
```

## 3. A certain hit in a tight grid

Suppose $`V_N`$ consists of at most $`N`$ distinct positive integer speeds and

```math
\Pr_t(\|v t\|>1/N\text{ for all }v\in V_N)\to0
```

for uniform time modulo one. Suppose for some positive integers $`g_N`$ that

```math
D_N(C)=\{v:v\le C N g_N,\quad g_N/\gcd(g_N,v)\le C\},
  \qquad \lim_{C\to\infty}\limsup_N |V_N\setminus D_N(C)|/N=0.
```

Put

```math
M=\liminf_N\frac2N\sum_{v\in V_N}\omega_v,
```

where $`\omega_v`$ is the fraction of centers $`n/v`$ at which $`v`$ is the smallest speed having that center.

Use a limiting law on a subsequence attaining this liminf. Observe the grid of step $`g_N`$ with the selection colors, as in [the tight-grid application](../line-blocking/README.md#3-application-to-a-tight-grid). For each fixed integer $`C\ge1`$ there are almost surely only finitely many candidate lines from $`D_N(C)`$ in the limit. Indeed look at columns

```math
\left(j/N,\ N(g_N j t+n)\right)
\in(0,C]\times[-1,1]
```

with $`n`$ integral, $`j`$ rational of denominator at most $`C`$, and selection bit $`1_{\{g_N j\in V_N\}}`$. Candidate column denominators divide $`C!`$ and the integrality restrictions can be checked at that level. The ordinary lattice in a fixed chart is discrete, with window boundaries of probability zero. Omitting speeds outside the cutoff costs at most $`2|V_N\setminus D_N(C)|/N`$ in coverage. Thus taking the union of the limiting tests over all cutoffs gives at least one selected hit almost surely.

Let $`H`$ count the lines with selected hits. At finite $`N`$ such lines group together the hits at each real center. These centers all have a winning hit in the full list since the elected interval contains all its competitors there. By truncation of the counts, passage to the limit at each cutoff and monotone convergence $`\mathbb E H\le M`$. With $`\mathcal A`$ as in Theorem 2, let $`B`$ be the event that some line has conditional hit probability one. Outside $`B`$ the conditional mean count is at least $`d`$ by the theorem, so

```math
\Pr(B)\ \ge\ \frac{d-M}{d-1}.
```

For $`d=3`$, this gives $`\Pr(B)\ge1/2`$ since $`M\le2`$. Thus for at least half the observations, the ordinary data together with the indicated linear phases certify a line with a selected hit. In any other limiting law the same deduction uses the liminf along its defining subsequence.

## 4. Finite checks

Run these checks with assertions enabled, using Python 3.10 or later.

```sh
python3 -IB check_flats.py
python3 -IB check_strips.py
python3 -IB check_powers.py
```

[The prime script](check_strips.py) tests vanishing and low-degree injectivity for 34,889 exponent lists in dimensions two through four. It also counts missed points directly on 1,123,648 systems of strips, including all subsets in the chosen directions.

[The prime-power script](check_powers.py) checks 18,370 exponent lists. In 323 cases the degrees tested extend beyond the reach of iterated ordinary derivatives. It also counts missed points directly in 1,687,681 tables whose combined loads are below the modulus. These include nonprimitive rows and different rows that agree only after reduction modulo the prime.

[The subspace script](check_flats.py) tests 20,384 products, checking 16,777 sequences of subspaces through 34,592 enlargements. It includes all exponent lists below four on the seven projective directions in three variables over the field of two elements, with truncation at fourth powers.
