# An excess outside the captured rectangles

[Theorems](README.md) · [Local comparisons](local.md) · [Cuts](cuts.md)

## 1. A positive excess

Suppose (1) of the [statement](README.md#1-statement) fails along an almost cover. Fix a length factor tending to infinity and restrict to a subsequence with the minimum miss bounded below by a positive constant. By [the polynomial sublist theorem](../fixed-height/README.md) retain an almost-covering sublist on one $`g[N^C]`$, and divide by $`g`$. Any grid conclusion now scales back, so failure persists.

Apply [the minimal prefix and presentation reduction](../grid-blocks/cover.md#1-what-is-needed-at-arbitrary-heights), with its polynomial bound on all fixed windows. We obtain, with the original $`N`$, a sparse list $`W`$, the one-dimensional classes and the higher-dimensional classes $`P`$. After the prescribed deletions, (7) of [the local comparisons](local.md#1-a-variable-width-version-of-the-short-grid-estimate) holds on $`W\cup P`$. For uniform time use the winning counts $`x,y`$ on $`W,P`$ respectively at the centered radii

```math
r_v=(1-N\tau v/2)_+,\qquad |vt-n|\le r_v/N
```

for the displacements $`\tau`$ in [the shortened interval criterion](../raw-common/README.md#1-criterion), including zero. The elections in $`P`$ are within individual classes.

By [the one-sided criterion](../single-translate/criterion.md#1-sufficient-moments), on a further extraction in a limiting law at least one of

```math
\mathbb E (x)_3\le\left(\lim \frac2N\sum_{v\in W}r_v\right)^3,
  \qquad \mathbb E (x)_2 y\le (\mathbb E x)^2\mathbb E y \tag{9}
```

fails. The means here are limiting means and $`(x)_j=x(x-1)\cdots(x-j+1)`$. The use of one displacement at a time is justified by taking joint limits at the finitely many choices required by that criterion. No lower estimate on the mixed term is being assumed.

It follows that in one of the pure and mixed tests of [Local comparisons §2](local.md#2-the-score-comparisons-we-need) we have

```math
\mu(\mathrm{all})>\pi(\mathrm{all})+\eta \tag{10}
```

for fixed $`\eta>0`$. Here are details of passage to such a test.

* In the pure case impose the cutoff $`K`$ on the sparse winning count at enclosing radius one. In the limiting law these cutoffs increase to the whole space. Fix $`K`$ giving a strict excess and pass back to the bounded tests at finite size.
* In the mixed case first truncate the two factors in the left side of (9) at a fixed level giving a strict excess. Approximate $`y`$ by the counts in finite mergers, electing afresh on the retained parts. Changes have expected size tending to zero by the omitted raw first moment at enclosing radius one. Indeed at any center whose winner changes, a smaller entering label must hit at that enclosing radius if a previous winner hits. A newly contributing winner also requires a hit by an entering label. Thus we may fix a finite approximation retaining the strict excess, including on the product of means. Pass to a joint law including enclosing counts and impose sufficiently large fixed cutoffs on these counts in $`W`$ and each retained class. They are almost surely finite by the raw first moment. Within these cutoffs, dropping the truncations from the two factors only increases the tested product. It is now bounded. By additivity in the structural position, one class and one layer have a strict excess, keeping the election in the retained class. Common centers of a sparse hit and any raw structural hit in that layer have probability $`o(1)`$ by [progression coincidence](../progressions/coincidence.md), hence may be omitted. This yields (10) at finite size.

In both tests the score can be taken as the indicator of the prescribed hits at distinct centers, including the cutoffs. Its total at any time is bounded by $`K^3`$. Each pair projection of $`\mu`$ has atoms $`O_K(N^{-2})`$, since the raw probability of a specified pair at distinct centers is at most $`4/N^2`$. This bound follows by summing the even decreasing interval overlap over nonzero center displacements as in [the pair calculation](../polynomial-height/denominators.md).

## 2. All three pairs large

Apply [grid localization §§1–3](../grid-blocks/local.md#2-three-tests-on-rectangles) to $`\mu,\pi`$, on the union of the role lists. We verify its first two tests. For an outside position take the actual winning count $`Z`$ on the sublist with its original masks. Its total weight at any center is at most one. Inside take $`F`$ to count pairs in the indicated roles with distinct centers and their true masks, clipped at $`K^2`$. The sum of scores on the rectangle is at most $`ZF`$. Its independent bound is sufficient since $`\mathbb E Z`$ is at most the outside single mass and $`\mathbb E F`$ at most the product of the inside single masses plus $`o(1)`$. The latter follows from [the marked pair formula (6)](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers) using (7), with both orientations of the overlap kernel. In fact the total absolute pair error is $`o(1)`$ by taking arbitrary pair subfamilies in that formula as in [the inside-pair calculation](../step-separation/products.md#3-summing-the-inside-pairs).

For the fast test the correlation between $`Z,F`$ is $`o(1)`$ by [the outside calculation](../step-separation/products.md#2-treating-one-role-separately) since $`F`$ has $`O(NB)`$ boundary points when the inside speeds are at most $`B`$. For the divisibility test use [the two-stage projection](../high-steps/covering.md#3-rectangles-defined-by-divisibility) with $`M_N=D_N^2`$ there. Both inside masks are determined by numerator gcds with polynomially bounded labels. Thus one may make the same change to achieve measurability in the projected time with probability of any active change $`o(1)`$. The bounded inside statistic and bounded second moment of $`Z`$ make the change negligible by Cauchy–Schwarz. The [simultaneous projection](../projected-hits/cuts.md) gives the test.

On each fixed-index block the first local comparison bounds the mass of its cube by the corresponding product plus $`o(1)`$. Thus (10) contradicts the conclusion (5) of grid localization. Its third test must fail on a further subsequence. Hence there is a fixed $`\beta>0`$ and a rectangle $`Q`$ with

```math
\mu(Q\cap L)>\pi(Q)+\eta_0,\qquad
L=\{\min H_{jk}>N^{1+\beta}\}, \tag{11}
```

for some fixed $`\eta_0>0`$.

## 3. Removing all rectangles of the two kinds

Call a sequence of rectangles admissible if it has either configuration in [the further exclusions](README.md#2-further-exclusions), taking a fixed choice of positions and splitting by shifted status when needed. We allow passage to any subsequence. For each admissible sequence and any sequence of subrectangles $`A`$, the second and third local comparisons give

```math
\mu(A\cap L)\le\pi(A)+o(1). \tag{12}
```

Start with $`Q`$ of (11). At a fixed stage, let $`R`$ be what remains of $`Q`$, and take the supremum of the attainable upper limits of $`\mu(R\cap L\cap A)`$ over all admissible sequences $`A`$ on all further subsequences. If positive choose one giving at least half this supremum in the limit, passing to such a subsequence. Remove its intersection with $`R`$. If zero leave $`R`$ unchanged. At each fixed stage $`R`$ and the removed set split into finitely many disjoint rectangles, by the finitely many membership decisions in each role. Thus (12) applies on the removed set, and for the remainder $`R_k`$ after $`k`$ stages

```math
\liminf\big(\mu(R_k\cap L)-\pi(R_k)\big)
  \ge\eta_0.
```

The suprema tend to zero. Indeed all previously removed masses still converge on the later subsequences, and their sum is at most the common bound on $`\mu`$.

For each fixed $`k`$ apply [the speed and gcd cuts](cuts.md#1-the-comparison) with exponent $`1/k`$ on $`R_k`$, retaining the large-pair condition on the scored side. This leaves a set $`F_k\subset R_k`$ with the same lower limit $`\eta_0`$ for $`\mu(F_k\cap L)-\pi(F_k)`$. Select one sufficiently late index of the current nested subsequence at each successive stage, increasing the indices, so that this difference is at least $`\eta_0/2`$. On the diagonal write $`F=F_k`$. We have

```math
\begin{gathered}
\mu(F\cap L)\ge\pi(F)+\eta_0/2,\\
u_i=N^{o(1)},\qquad
  \frac{\text{largest speed}}{\text{second largest speed}}=N^{o(1)}
  \quad\text{on }F.
\end{gathered} \tag{13}
```

Most importantly $`\mu(F\cap L\cap A)=o(1)`$ on every admissible sequence, even on any further subsequence of this diagonal. Indeed its tail lies on each fixed earlier subsequence and $`F`$ lies in that earlier remainder. Its upper limit is bounded by every corresponding supremum. This lets the later inverse arguments use subpower allowances without any prescribed rate.
