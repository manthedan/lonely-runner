# Paying for repeated differences

[Main results and proof index](README.md)

The [resolution criterion](README.md#1-the-condition-on-heights) can be relaxed. Write $`e_j=|E_j|`$. Instead of (1) assume

```math
\lim_{J\to\infty}\liminf_{k\to\infty}
\sum_{J\le j\le k}\min\left(C_{jk},(2^k e_j^3)^{1/5}\right)=0. \tag{7}
```

Keep (2) unchanged. Then the same conclusion holds. Note that (7) still implies $`\sum_j e_j<\infty`$, by taking any finite prefix of the sum starting at $`J`$ and letting $`k`$ tend to infinity first.

## 1. A bound for one shell

Use the compact family of frames in [the proof](proof.md#2-the-marked-input) with the horizontal gap $`\delta`$ on nonzero columns in $`|y|<1`$. All constants below may depend on this family. Consider the active columns of any one of the frames. Any interval of horizontal length $`A`$ receives at most $`O(1+A)`$ active columns by compactness.

For $`M=2^j`$, $`u=2^{j-k}\le1`$, let $`E_j\subseteq[M,2M)`$ have measure $`e>0`$. Set

```math
f(x)=\frac{|E_j\cap[x-u,x+u]|}{u},\qquad
f_*(x)=\frac{|E_j\cap[x-2u,x+2u]|}{u},\qquad
\zeta=(M e^3/u)^{1/5}.
```

There exists an open set $`O_{jk}\subset(0,\infty)`$ of length $`O(\zeta)`$, independent of the frame, with the implication

```math
\begin{gathered}
x_c\notin O_{jk}\text{ for every active }c
  \quad\Longrightarrow\quad
\sum_{\substack{c\ {\mathrm{active}}\\M\le x_c\le3M}}f(x_c)
  \ll\zeta.
\end{gathered} \tag{8}
```

For $`e=0`$ use the empty set.

Write $`H=\zeta^2/e`$. If $`H<1`$ then $`e<u^2/M^2`$. Bounded local counts and integration in $`E_j`$ give $`\sum f(x_c)\ll e/u\le\zeta`$ directly. Otherwise include in $`O_{jk}`$ the positive set $`f>e/\zeta`$, open by continuity and of length at most $`2\zeta`$. We may thus assume $`f(x_c)\le e/\zeta=\zeta/H`$ on active columns. If $`H\ge M`$ this already proves (8).

Suppose $`1\le H<M`$. Partition $`[M,3M]`$ into $`O(H)`$ intervals $`B`$ each satisfying

```math
|B|\le M/H,\qquad
\int_B f_*\le 4e/H.
```

Indeed superimpose a partition by length and one by accumulated integral, using $`\int f_*=4e`$. Discard from the sum in (8) all columns within distance $`u`$ of an endpoint. There are $`O(H)`$ of these, so the discarded sum is $`O(\zeta)`$.

Among remaining columns use groups given by the interval $`B`$ and the two ranges $`y_c\in(-1,0)`$, $`y_c\in[0,1)`$. If the remaining sum $`A`$ exceeds a sufficiently large constant times $`\zeta`$, the sum of $`f(x_c)f(x_{c'})`$ over distinct columns in the same group is $`\gg\zeta^2/H`$. Indeed Cauchy gives $`\gg A^2/H`$ before removing the diagonal, and its cost is at most $`A\zeta/H`$.

For every such pair we have $`|y_c-y_{c'}|<1`$. Thus $`x_c\ne x_{c'}`$ by the gap. Orient by $`x_c<x_{c'}`$. The difference column $`d=c'-c`$ is active with $`x_d\le M/H`$. There are $`O(M/H)`$ possible columns $`d`$. Some one of them therefore accounts for pair weight at least a fixed constant times $`\zeta^2/M`$.

The following function of a real displacement detects this repetition. Extend each interval restriction by zero outside its interval and put

```math
h(s)=\sum_B\int_{\mathbb R}
(1_B f_*)(t)(1_B f_*)(t+s)\,dt.
```

It is continuous by translation continuity in $`L^2`$. For a contributing pair with difference $`d`$, take $`|t-x_c|\le u`$. Then $`t`$ and $`t+x_d`$ both remain in the pair's interval and the two $`f_*`$ values dominate $`f(x_c)`$ and $`f(x_{c'})`$, respectively. For this fixed column $`d`$ the integration intervals have bounded multiplicity, since the first column determines the second and each interval of length $`2u`$ receives boundedly many columns. Hence

```math
h(x_d)\gg u\zeta^2/M.
```

Complete $`O_{jk}`$ by including all positive $`s`$ with $`h(s)>c_0 u\zeta^2/M`$, for a sufficiently small fixed $`c_0>0`$. Since

```math
\int h=\sum_B\left(\int_B f_*\right)^2
  \le16 e^2/H,
```

the cost is

```math
O\left(\frac{M e^2}{H u\zeta^2}\right)=O(\zeta).
```

This excludes the indicated $`d`$ and proves (8).

## 2. Inserting the bound

In [the choice of resolutions](proof.md#1-additional-labels) use the minimum in (7) in place of $`C_{jk}`$ and decrease the allowed right side of the first inequality of (4) by a fixed factor to account for the constants of §1. They depend only on the original compact family. In a shell $`J_n\le j\le k_n`$ where the new bound is cheaper, use $`O_{j k_n}`$ for the additional labels in place of the original cell intervals. Its entire length is charged to this shell, even though the added labels may lie well below it. The same finite exhaustion therefore applies.

For this shell, in [the proof of (6)](proof.md#4-the-selected-resolutions) any old active column with $`x'_c\in E_j`$ has $`M\le x_c\le3M`$ and $`|x'_c-x_c|<u`$. Given the input the density in $`x'_c`$ there is at most $`100/u`$. The probability is therefore at most $`100f(x_c)`$. Sum and apply (8). This supplies exactly the required cost $`O((2^{k_n}e_j^3)^{1/5})`$. The other shells and the rest of the proof are unchanged.

## 3. Interval examples

Suppose $`E_j`$ is a union of $`R_j`$ intervals, with no restriction on their locations. Assume

```math
\sum_j e_j<\infty,\qquad
  \liminf_{K\to\infty}
  \frac1K \sum_{j\le K}(2^j R_j)^{1/6}\sqrt{e_j}=0. \tag{9}
```

Then (7) holds. Indeed $`C_{jk}\le e_j+2R_j u`$ by the total lengths of the cells meeting the intervals, merging overlaps first. Thus apart from $`e_j`$ the cost in (7) is at most

```math
\min\left(2R_j u,(2^j e_j^3/u)^{1/5}\right).
```

For fixed $`j`$ its sum over $`k\ge j`$ is $`O((2^j R_j)^{1/6}\sqrt{e_j})`$ by geometric summation on the two sides of equality. Average over $`K/2\le k\le K`$ and use (9) as in [the earlier interval estimates](README.md#2-examples-of-the-height-condition).

For instance $`R_j=O(2^j)`$ and $`e_j=o(2^{-2j/3})`$ suffice. For a unit-density tail with $`e_j=2^{-2j/3}/j^2`$ for large $`j`$, the moment of order $`2/3`$ is finite but the first moment diverges. All assertions allow arbitrary selections with the stated profile bounds, including fine residue restrictions.
