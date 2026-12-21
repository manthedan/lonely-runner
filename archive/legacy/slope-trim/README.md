# Conditional sparse pairs from two-dimensional slices

**AI-assisted research preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

We give an explicit shape exponent $`11/6+\epsilon`$ in [the conditional pair theorem for moving speeds](../slope-shift/README.md), valid in every fixed horizontal dimension at least two. The method removes rare terms before using a cubic moment. Two small integer linear forms then reduce the count of congruences to a problem about lines in the plane. We bound the contribution of different hyperplanes that induce the same line on a slice by using the primitive normal of the equation for their coincidence.

## 1. Statement

Use the hypotheses of [the sparse pair criterion](../cusp-pairs/README.md#1-statement) without condition (T). Thus $`W_N`$ contains at most $`N`$ distinct positive integer speeds, with $`o(N)`$ in any generalized arithmetic progression of bounded rank and volume $`O(N)`$, uniformly for fixed bounds. Use uniform time $`t`$ modulo $`N!`$. At each rational center $`m/v`$ elect the least speed with this center. The election can be in a given containing list.

Take two families of intervals $`I_v,J_v`$ in a fixed bounded range. Count ordered pairs of winning hits from $`W_N`$ at distinct centers, with errors $`N(vt-m)`$ in the respective intervals. Write $`Y_{I,J}`$ for this count and $`m_I,m_J`$ for the limiting first means on a joint limiting subsequence.

Write $`Z`$ for the joint limiting observation of the ordinary lattices, offsets and fixed principal levels of finitely or countably many pairwise noncomparable presentations. Assume the bounded horizontal dimensions $`d`$ are at least two, and impose the no-bounded-relation hypothesis with offsets of the cited criterion. The underlying linear lattice at each factor is

```math
\{(Bj,N((aB j)t+n)):j\in\mathbb Z^d,\ n\in\mathbb Z\},
```

where $`B`$ shrinks, $`\det B=1/N`$ and $`aB`$ is integral.

**Theorem.** Suppose $`W_N\subset[M/C,CM]`$ for fixed $`C`$, with $`X=M/N\to\infty`$. At each factor require

```math
\|a\|\ll M,\qquad X^s\|B\|\ll1
  \quad\text{for some fixed }s>11/6. \tag{1}
```

Then

```math
\mathbb E[Y_{I,J}\mid Z]=m_I m_J. \tag{2}
```

In particular the conditional variance of the winning count for one interval family equals its ordinary mean.

For general sparse lists (2) holds under the local form of (1). At each factor separately, on every subsequence with $`M\ge\|a\|`$ and $`|W_N\cap[M/C,CM]|\gg N`$ for fixed $`C`$, require (1) for that factor. The constants and exponent may depend on the factor, subsequence and range.

In particular, for one balanced factor with $`\|B\|\ll N^{-1/d}`$, (2) holds whenever

```math
\max W_N\ll N^{1+\alpha},\qquad \alpha<6/(11d).
```

Indeed a range in the local condition has $`M\ll N^{1+\alpha}`$. This gives every $`\alpha<3/11`$ for $`d=2`$ and every $`\alpha<2/11`$ for $`d=3`$. The method leaves the endpoint $`s=11/6`$ and arbitrary relative growth open.

## 2. Proof

Follow [the return to the signed comparison](../slope-shift/inputs.md), decreasing $`s`$ if necessary to have $`11/6<s<2`$. We give the changes for this fixed choice. The shape estimates in §§1–2 there remain valid. They use the local divisor cutoff $`X^{3/2}`$, the error $`O(X\|B\|)`$ for the prime-square count, and the lower bound $`\gg X^s/J_0`$ for a restricted dual kernel, with the index $`J_0=X^{o(1)}`$. The cleared vectors in small and middle heights have exponents strictly below one for the indicated small parameters. In the transverse calculation $`1+\sigma<s`$ and $`2\sigma<s`$ for the small height exponent $`\sigma`$, so both the separation and the final off-diagonal bound still hold.

For high ratios use [the signed and positive sums](../slope-common/beta-high.md#2-the-signed-and-positive-sums). The additional work concerns (9) there with a nonzero vector $`j_*`$, for both two and three frequencies. We need a power saving averaged over first speeds $`v`$ with measure $`1/N`$ per label. Use dyadic ranges for $`H_0`$ and $`U=U_v`$, with $`H`$ the upper endpoint for $`H_0`$. As there, $`X^{1/10}\ll H\ll U\ll X`$. In a contradiction sequence let the small exponents $`\lambda,\rho`$ in that argument tend to zero, with the order of choices specified below. For each term multiply (9) by $`J_0`$, as in [the change to the original lattice](../slope-shift/inputs.md#3-high-ratios). For two or three fractions this gives

```math
g\sum_i (m/c_i)a_i\xi_i=B^{-\top}j+r m\nu_v,
  \qquad  m=\operatorname{lcm}_i c_i,\quad j\ne0
```

in the original dual lattice at $`v`$. Here $`g,|r|\le X^{o(1)}`$ are the coefficients after multiplication, $`\nu_v=a^\top/v`$, and $`(c_i,C_v)\le X^{o(1)}`$ by (3) of the high-ratio proof. The matrix $`B`$ and the row $`aB`$ are the same at all labels. This multiplication works at **every** size of $`U`$ in the stated interval. For the original lattice the local cuts give the divisor and shortest-length bounds used below. The short-kernel condition follows from the no-bounded-relation assumption.

By (5) of the high-ratio proof the total coefficient per fraction and vector is at most $`X^{o(1)}/(UH)`$, after summing over repetitions in the prescribed band. Completion costs $`UX^{o(1)}`$. Thus a power saving against $`H^2U`$ in the square and $`H^3U^2`$ in the cubic suffices. We use the following estimates.

1. [Two frequencies](two.md) gives the saving for the square at each label without any lower bound on $`c_i`$. This applies to the two signed slots, whose vectors are off the first axis.
2. [Removing rare terms](trim.md) uses the square to discard short fractions from all three positions and rare vectors from the two signed positions. The latter omissions need not have bounded cubic moment. The proof splits off a small first moment and controls the remaining cubic by the modified square times a positive sum. In the terms with $`j_*=0`$ we can still use [the earlier estimates](../slope-common/beta-high.md#4-the-zero-frequency-term), including cancellation in the sieve before taking absolute values.
3. In the cubic with three nonzero frequencies the remaining denominators have exponent $`h=[H]`$ in base $`X`$. The signed vectors have subpower content and are not parallel to $`\nu_v`$. [A parallel third vector](parallel.md) gives the saving at each label when the third vector is parallel to $`\nu_v`$.
4. Otherwise use [the slice estimate](slices.md) with [its sharper coincidence bound](sharpen.md). The total is at most $`N H^3 U^2 X^{-c}`$ for some fixed $`c>0`$ in each dyadic range. Here $`U`$ denotes its dyadic upper endpoint. The proof fixes common denominators and moves the first speed. A choice of two integral forms allows recovery of the normal from its two projected coordinates and the projected frequency directions. The number of distinct lines and the sum of squared repetitions across slices are then controlled simultaneously.

The power savings are uniform for sufficiently small fixed cut exponents. Indeed first apply the arithmetic arguments with the omission exponent $`\sigma'`$ of [the signed cuts](trim.md#1-permitted-omissions) tending to zero, taking all smaller parameters to zero as well. Failure of a uniform positive saving would give a sequence with no limiting exponent gap. This contradicts the strict comparisons in the counts above. Fix $`\sigma'`$ sufficiently small, then take $`\lambda,\rho`$ sufficiently small for the savings on the omissions and on the remaining counts to absorb the auxiliary multiplicities. For example the truncated mask sums cost at most $`O(X^{6\lambda+o(1)})`$ as in [the preceding completion](../slope-shift/inputs.md#4-completion). The other choices, including the dyadic bands and the coefficients $`g,r`$, cost subpower factors in the limit $`\lambda,\rho\to0`$. The estimates allow these choices to depend on the first label. Finally choose the small-height exponents $`\mu,\sigma`$ as in [the setup](../slope-common/setup.md#4-masks). All size thresholds may depend on the fixed narrowing prime $`q`$ and tests.

Consequently the averaged power errors tend to zero, also after taking cube roots by Jensen's inequality as in the preceding completion. The high-ratio estimate remains $`O(q^{-1/3})+o_q(1)`$, the last term tending to zero at fixed $`q`$. Apply [the signed comparison and witness argument](../slope-common/README.md#2-proof-and-dependence-of-the-estimates) with the same cutoffs chosen before the translation distance $`T`$. These power errors vanish at fixed $`T,q`$, before the prime block limit and then $`T\to\infty`$. This proves (2). The reduction to a single factor and a comparable range there gives the local statement without changing the original election.

## 3. Finite checks

Run [the exact checks](check_slices.py) with Python 3.9 or later and assertions enabled.

```sh
python3 -IB check_slices.py
```

There are 7,488 residue tests on 326,976 lifted normals and 114,660 projected hyperplane pairs, including 35,904 single coincidences in the examples. The script checks 186,156 general and 102,726 planar incidence bounds on grids of exponents. It also checks 34,450 single-direction, 1,404 small-volume and 474,308 short-normal comparisons, and 1,831 sharpened incidence comparisons. Some of the limiting inequalities attain equality at $`s=11/6`$. The asymptotic arguments above use a strict margin.

OpenAI Codex and collaborating AI agents developed the argument and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
