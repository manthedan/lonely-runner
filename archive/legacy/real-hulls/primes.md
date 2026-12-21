# Overlap of many changes of scale

[Concentration](coding.md) · [Consequences of unipotent symmetry](groups.md)

We contradict the hypothesis of [Lemma 3](coding.md#1-the-observation). It suffices to use one lattice factor of any nonempty subtuple.

## 1. Two inputs in the original law

For almost every sample, all sufficiently large primes $`q\in P`$ outside

```math
\{q:q\in J_\ell\text{ for some }\ell\le\sqrt{2q}\}
```

have the following property. For a prime $`l(q)\in[q/2,2q]`$ with $`q\in J_{l(q)}`$ the local modules of $`D_q\omega`$ contain $`qK_\ell(\omega)`$, with index one except at $`\ell=l(q)`$ and index $`l(q)`$ there.

This is the single-extension case of the [array lemma (4)](../phase-lists/windows.md#1-the-array). To clarify the almost sure form, the simultaneous high probability conclusion there applies on any sequence of deterministic finite sets with least prime tending to infinity. Indeed [the input for larger windows](../prime-layers/choices.md#2-large-primes-appearing-together) explicitly allows these sets, and the common-parent argument in [the array comparison](../phase-lists/windows.md#2-a-random-comparison) uses only their finiteness and that lower cutoff. Use the low cutoff increasing sufficiently slowly and below the square root of the least prime. The extra omission of users of the joint low set is harmless. One may fix the low cutoff first, since that set of users is then finite almost surely, and let it grow sufficiently slowly that the chance of any such user in the prime set tends to zero. Equivalently, if the assertion of this paragraph failed with positive probability one could choose finite intervals starting arbitrarily far out and meeting a failure with probability bounded below, a contradiction. The two-sided range for $`l(q)`$ uses the ratio-to-one assertion for the index immediately before (5) of the cited larger windows proof.
The excluded primes cost $`O(\sqrt Q)`$ in $`[Q,2Q]`$ by the sizes of the user lists. At fixed $`\ell`$ only boundedly many $`q`$ have $`l(q)=\ell`$. In the finite right matrix of (3) for $`D_q`$ the module condition says that all entries are integral, all factors are invertible integrally except at $`l(q)`$, and there the determinant has valuation one. Indeed the rows of $`q^{-1}K_\ell(D_q\omega)`$ form a superlattice of the original. Its change of basis in (3) is used with the inverse.

The second input concerns $`u_0=e_1^{\mathsf T} g_\infty^{-1}`$ in an integral representative. Fix any positive rational $`a`$. Almost surely for all large integers $`n`$,

```math
0\ne v\in\mathbb Z^r,\quad |v|\le e^{a n}
  \quad\Longrightarrow\quad |u_0 v|>e^{-(r+1)a n}. \tag{10}
```

Use column vectors $`v`$ here. Indeed $`v^{\mathsf T}g_\infty^{-\mathsf T}`$ belongs to the normalized dual lattice. On bounded representatives with $`\Delta`$ bounded above and away from zero, its unnormalized first coordinate would be $`O(e^{-(r+1)a n})`$ and its other coordinates $`O(e^{a n})`$. The [dual first moment](../phase-siegel/README.md#2-mean-counts) on an overlap cut $`a_1>\delta`$ bounds the probability by $`O_\delta(e^{-2a n})`$ with constants allowed to depend on the bounds. Then use Borel–Cantelli and countable exhaustion. Both inputs hold under domination as well.

## 2. A typical center for every large scale

Choose a small positive rational $`b`$ and put $`Q=e^{bn}`$. We will choose $`b`$ in terms of the dimension and $`c`$ of Lemma 3. Use that lemma with $`0<\zeta<b/5`$. Take a typical fiber of the observation $`B`$ giving $`A`$ positive conditional measure. All countably many conditional preservation identities in [the observation step](coding.md#1-the-observation) can be imposed. Restrict $`A`$ within this fiber to a positive-measure set $`A'`$ on which the first property of §1 holds with a common starting threshold. Also impose (10) with sample-dependent thresholds and [the drift map conclusion](../prime-ratios/maps.md) that every rational self-map preserving the line of $`u_0`$ is a scalar.

For almost every center $`x_0\in A'`$, at every sufficiently large $`n`$ the set in $`A'`$ satisfying (9) with this center has conditional mass at least $`e^{-2\zeta n}`$. Indeed the set of centers failing this bound is measurable. In each group of Lemma 3 containing such a center the whole group in $`A'`$ is covered by the corresponding measurable set of mass less than $`e^{-2\zeta n}`$. Thus the conditional mass of failure is at most $`e^{-\zeta n}`$ by using one such center per group. Use Borel–Cantelli. Fix one center, hence one integral representative with real part $`g_0`$ for all $`n`$. Write $`u_0=e_1^{\mathsf T}g_0^{-1}`$.

Use primes $`q\in[Q,2Q]`$, omitting the exceptions of §1 and the finite lists in $`B`$. The omissions use only the recorded user lists for primes present in $`B`$ and possibly further user lists depending on the sample.
Choose any reference prime $`q_0`$ in the interval outside the fixed finite lists in $`B`$. For each $`q`$ use the partial map of (8) with multiplier $`q/q_0`$ on the part of the center set where that prime was retained. All images stay in the allowed scale interval. Summed over primes, their conditional masses total at least

```math
\gg (Q/\log Q)e^{-2\zeta n}
```

by conditional preservation and the prime number theorem, since every source sample has that many primes before the mass factor. This tends to infinity. Hence some common image has preimages for two primes $`q_1,q_2`$ with distinct $`l_1=l(q_1),l_2=l(q_2)`$. Indeed at the common image the invariant list $`J_\ell`$ still has bounded cardinality for each $`\ell`$. The common map by $`D_{1/q_0}`$ can now be canceled, leaving equal images under $`D_{q_1}`$ and $`D_{q_2}`$ respectively.

Use the initial representatives $`g_1,g_2`$ of those sources. There is a rational matrix $`M`$ of positive determinant identifying their two transformed representatives. The finite parts give

```math
\det M=l_1/l_2,\quad l_2 M\text{ integral},\qquad
\operatorname{rank}_{l_1} M=r-1. \tag{11}
```

Indeed the common-image identity writes $`M`$ locally as the first transformed finite matrix times the inverse of the second. At infinity it gives

```math
M=(l_1/l_2)^{1/r}
g_{1,\infty}\operatorname{diag}(q_1/q_2,I)^\circ
g_{2,\infty}^{-1}.
```

All matrices here are bounded with bounded inverses. In $`g_0^{-1} M g_0`$ the upper-right block is $`O(e^{-cn})`$ by (9), since bounded invertible matrices with this property retain it under inversion and bounded products of fixed length.
In particular the rational entries have heights at most $`e^{2bn}`$ for large $`n`$, and for a bounded scalar $`\sigma`$ we have

```math
u_0 M=\sigma u_0+O(e^{-cn}). \tag{12}
```

## 3. Stabilizing an algebraic line

Take $`b`$ sufficiently small throughout in terms of $`r,c`$ alone. There is an eigenvalue $`\alpha`$ of $`M`$ within $`O(e^{-cn/r})`$ of $`\sigma`$ by expanding the determinant in (12) after the bounded basis change. Its monic irreducible polynomial $`P_\alpha`$ has rational coefficients of height $`e^{O_r(bn)}`$. Indeed $`l_2\alpha`$ is an algebraic integer and all conjugates of $`\alpha`$ are bounded. Thus

```math
u_0 P_\alpha(M)=O(e^{-cn/r}).
```

After clearing denominators of size $`e^{O_r(bn)}`$, each column of the matrix after $`u_0`$ must be zero by (10). Choose there a rational $`a`$ a sufficiently large fixed multiple of $`b`$.

It follows that the characteristic polynomial is $`P_\alpha^j`$ and every eigenspace has dimension $`j`$, by separability. Some root reduces to zero at a place over $`l_1`$ by (11) and local integrality. Subtract this root times identity from $`M`$ in the local splitting field. The resulting matrix has rank $`r-j`$, hence at most that rank upon reduction by vanishing of minors. This forces $`j=1`$ by (11).

Therefore the left eigenline is simple. By [the algebraic approximation and height estimates](../prime-directions/eigenvalues.md#2-simultaneous-approximation), or directly by cofactors, the line of $`u_0`$ in a fixed chart is within $`e^{-cn/(2r)}`$ of this algebraic line for large $`n`$.
Indeed a nonzero minor of size $`r-1`$ of $`M-\alpha I`$ has absolute value at least $`e^{-O_r(bn)}`$ by the field norm after clearing denominators. Using those coordinates to solve (12) costs that inverse bound times $`O(e^{-cn/r})`$. Normalizing in a fixed nonzero coordinate of $`u_0`$ gives the assertion. The coordinates of the algebraic point in this chart have heights $`e^{O_r(bn)}`$ and bounded degrees, also by cofactors.

The points for consecutive integers $`n`$ must agree by [height separation](../prime-directions/eigenvalues.md#1-height-and-separation), decreasing $`b`$ once more if necessary. Thus the line of $`u_0`$ itself is the common eigenline. By the rational self-map result used in §2, $`M`$ is scalar, contrary to (11).

We have proved that for some finite $`S`$ a unipotent line occurs with positive probability. In fact almost surely one occurs for **some** finite $`S`$. Otherwise restrict to the positive event where all initial sets fail, preserved by (5)–(6). Keep the original profiles as measurable functions satisfying (6) on this restriction. The concentration and overlap arguments use only (6), stationarity, the absence of lines and domination, all still valid. This gives the same contradiction.
