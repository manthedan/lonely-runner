# Which sets support many copies?

[Main results and proof index](README.md)

We use the notation of [the construction](scales.md#1-a-common-set-of-speeds). Suppose $`|E|\le N^d`$. We prove the energy criterion in [the theorem with several scales](README.md#2-several-scales-satisfying-a-linear-system) on the chosen subsequence. Constants implicit below are fixed as $`N`$ grows.

## 1. From energy to a translated box

If $`\mathcal E(E,A^d)\gg N^{3d}`$ then at least a constant times $`N^{2d}`$ pairs of elements of $`E`$ have difference in $`(A-A)^d`$, since each difference has at most $`|A|^d\le N^d`$ representations in $`A^d`$. Fixing a suitable second element $`z\in E`$ gives

```math
|E\cap (z+(A-A)^d)|\gg N^d. \tag{1}
```

This also holds if $`|E\cap A^d|\gg N^d`$, by taking $`z`$ to be any point of $`A^d`$. In either case the box containment [in (1) of the construction](scales.md#1-a-common-set-of-speeds) gives the required translated piece. It follows that $`C_{P,L}(E,A)\gg N^{d+r}`$ with the specified refinements.

## 2. From copies to energy

Assume $`C_{P,L}(E,A)\gg N^{d+r}`$ without requiring colors or any other refinements, and suppose

```math
W_M=M U,\qquad m_M=\dim W_M,\qquad
\sum_{M\in P} W_M=\mathbb Q^d.
```

Each anchor $`x\in E`$ has at most $`N^r`$ possible scale vectors $`y`$ since $`r`$ coordinates determine the vector. Consequently there is a set $`X\subseteq E`$ of size $`\gg N^d`$ such that every $`x\in X`$ has $`\gg N^r`$ such vectors.

For each $`M`$ we construct a finite set $`G_M\subset W_M`$ such that

```math
\begin{aligned}
  &My\in G_M &&(y\in A^s\cap U),\\
  &|G_M+G_M-G_M|\ll N^{m_M},\qquad &&
    A^d\subseteq\sum_{M\in P}G_M.
\end{aligned} \tag{2}
```

Fix a rational basis map $`B_M:\mathbb Q^{m_M}\to W_M`$ and a rational left inverse, taking $`G_M=\{0\}`$ if $`m_M=0`$. The sum map on the $`W_M`$ has a rational right inverse by the spanning assumption. Thus the coordinates of $`My`$ in its basis, and the coordinates of the summands from that right inverse on any vector in $`A^d`$, are among fixed rational linear combinations of entries of $`A`$. Since $`A\subseteq\Phi(\mathcal B(c_0))`$, each such combination belongs to

```math
H=D^{-1}\Phi(\mathcal B(c_2))
```

for a sufficiently divisible fixed positive integer $`D`$ and sufficiently large fixed $`c_2`$. Take $`G_M=B_M(H^{m_M})`$. This gives (2), since $`|H+H-H|\le|\mathcal B(3c_2)|=O(N)`$.

For each $`x\in X`$ we now have

```math
|E\cap(x+G_M)|\gg N^{m_M}. \tag{3}
```

Indeed the scale vectors at $`x`$ giving a particular $`My`$ lie in a translate of a subspace of dimension $`r-m_M`$. Choose $`r-m_M`$ coordinate projections that are injective together on this subspace. There are at most $`N^{r-m_M}`$ such vectors, proving (3).

Take a maximal disjoint subfamily of the translates $`x+G_M`$ for $`x\in X`$. By (3) there are $`O(N^{d-m_M})`$ chosen translates. Since every translate meets one of them, $`X+G_M`$ is covered by the same number of translates of $`G_M+G_M-G_M`$. Consequently

```math
|X+G_M|\ll N^d,\qquad
|X+G|\ll |X|,\qquad G=\bigcup_{M\in P}G_M.
```

Here is the short minimal-growth argument of Petridis. Take a nonempty subset $`X'\subseteq X`$ minimizing $`K=|X'+G|/|X'|`$, so $`K=O(1)`$. For every finite $`C`$,

```math
|X'+G+C|\le K|X'+C|.
```

Add the points $`c`$ of $`C`$ one by one. For a new point let $`Z\subseteq X'`$ consist of the $`x`$ with $`x+c`$ in the previous union of translates of $`X'`$. The increase on the left is at most $`|X'+G|-|Z+G|`$, since $`Z+G+c`$ was already present. By minimality this is at most $`K(|X'|-|Z|)`$, exactly $`K`$ times the increase of $`|X'+C|`$. This proves the inequality.

Iterate with $`C`$ successive sums of copies of $`G`$, starting with $`\{0\}`$. By (2),

```math
|X'+A^d|\le K^{|P|}|X'|.
```

It follows that $`|X'|\gg N^d`$ since $`|A|\gg N`$. Cauchy–Schwarz on representations of sums gives

```math
\mathcal E(E,A^d)\ \ge\ \mathcal E(X',A^d)
\ \ge\ \frac{|X'|^2 |A|^{2d}}{|X'+A^d|}
\ \gg\ N^{3d}.
```

## 3. Heights and quantifiers

Suppose the [theorem with several scales](README.md#2-several-scales-satisfying-a-linear-system) fails. Take failures with $`\delta=1/j`$, $`C=j`$ and $`N\to\infty`$ as $`j\to\infty`$. As in [the reduction for partition-regular systems](../rado-speeds/counting.md#3-original-speeds-and-heights), take a sublist still almost covering and divide it by its common gcd to obtain polynomial height. In this reduced list only $`o(N^2)`$ pairs have height at most $`N^{\mu-1/j}`$. Otherwise a speed with $`\gg N`$ partners and the divisor bound give the grid after restoring the scale, contrary to failure of the first alternative.

Pass to the subsequence with the set $`A`$ from (1) of [the construction](scales.md#1-a-common-set-of-speeds). It has size $`\gg N`$ and doubling bounded by a fixed constant. Use its image in the original list as the candidate in the second alternative.

For the simultaneous versions of the two implications for large energy, include both the original pattern and the one used in [the argument on the span](affine.md#3-from-energy-to-many-copies) in [the uniform scale selection](scales.md#6-one-color-and-exponent-before-choosing-the-points). The density parameter $`a>0`$ can be fixed before the offending sets are chosen. Indeed (1) of §1 provides a uniform positive lower bound on the required density from the original two sufficient tests. For the additional test on the span the corresponding bound follows from $`\mathcal E(E,D)\ge\epsilon N^{d+2m}`$ and $`|F_z|=O(N^m)`$ there, taking only $`z`$ with $`|F_z|\ge aN^m`$ when $`m>0`$. At $`m=0`$ use $`|A|\gg N`$.

A failure of the converse uses only one set and contradicts §2 or [its extension](affine.md#2-from-many-copies-to-energy). Otherwise each failure gives one coloring for which every permitted choice of exponent and color has an offending set $`E`$, possibly with a different sufficient test. Divide all such sets by the same common factor to work in reduced coordinates, preserving both the energy and the counts. Keep the coloring by restriction. Use the uniform choice in the preceding paragraph and then take its offending set for each $`N`$. Its exponent is bounded along the subsequence and so eventually at most $`j`$. Pass to a subsequence fixing the failed test. The additional test on the span is treated in [that argument](affine.md#3-from-energy-to-many-copies). For each original sufficient test, §1 gives $`\gg N^{d+r}`$ copies, even with the chosen color and exponent and all the power, divisibility and winning conditions. The labels certifying the winning condition are in the reduced list. Multiplying all speeds by the same integer preserves numerator fractions, since every original numerator class acquires the same number of lifts. Adding other competitors in the color cannot raise the winning fraction. The remaining conditions persist on restoring the original scale.

There is an extra point when $`E`$ lies in the power of the **original** list. Its entries may lie outside the polynomial-height sublist. We give the argument for those labels too. Write $`g_0`$ for the common multiplier restoring the original scale. In the constructed copies, all the distinct coordinate forms have values in a union of at most $`d+1`$ sets of the form

```math
V\cap(z_0+g_0[-N^{C_0},N^{C_0}]_{\mathbb Z}) \tag{4}
```

for some fixed $`C_0`$. Indeed in the normalized coordinates all points lie in the same translate $`z+\Phi(\mathcal F)`$ of (2) of [the construction](scales.md#1-a-common-set-of-speeds), with integer entries before the translation bounded by the polynomial heights in $`A-A`$ when choosing $`\mathcal F`$ in §1. The powered scales are in $`A`$ and can use $`z_0=0`$.

Each set (4) has only $`o(N^2)`$ pairs of the prescribed small height with the entire original list. Otherwise some $`v\in V`$ has $`\gg N`$ such neighbors in one set. Write $`w_i=v a_i/b_i`$ for them with positive integers $`a_i,b_i\le N^\mu`$ and take two distinct ones. Since $`w_1-w_2=g_0 m`$ for a nonzero integer $`m`$ of polynomial size,

```math
\frac{v}{g_0}=\frac{m b_1 b_2}{a_1 b_2-a_2 b_1}
```

also has numerator and denominator of polynomial size. Let $`D_0`$ be that reduced denominator times $`b_1`$. Then $`D_0 v/g_0`$ and all $`D_0 w_i/g_0`$ are positive integers of polynomial size, using $`w_i-w_1\in g_0\mathbb Z`$ and (4). Group these neighbors by gcd with the anchor in the last normalization. By the divisor bound some group has size at least $`N\exp(-O(\log N/\log\log N))`$. The common gcd multiplied back by $`g_0/D_0`$ is integral, since it is the gcd of the corresponding original pair by Bézout. The reduced quotients are at most $`N^{\mu-1/j}`$. This gives the grid and the many pairs of the first alternative, a contradiction.

Finally, each pair of nonproportional forms can be completed to a basis of the dual of $`\mathbb Q^d\times U`$ by $`d+r-2`$ of the ordinary coordinate projections. In original coordinates these projections on $`(x,y)`$ take values in $`V`$, since $`0\in P`$. Thus each forbidden pair of values costs at most $`N^{d+r-2}`$ copies. By (4) and the preceding argument the total cost is $`o(N^{d+r})`$, also excluding equal values at different nonproportional forms. Distinct proportional forms already have distinct values since every speed is positive. No displayed form is identically zero, by the columns condition for the scale coordinates and the free anchor variables for all others.

The surviving count contradicts failure for large $`j`$. This proves both theorems.
