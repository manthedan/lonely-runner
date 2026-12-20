# A determinant and a rational chart

[Main results and proof index](README.md)

Assume Theorem 1 fails. Work on subsequences, and pass to restrictions that are still dense. We may assume one fixed label position, $`x`$ or $`y`$, is always at least $`N^{1+\sigma}`$. By a dyadic restriction we may also arrange

```math
|a|\asymp_*N^\lambda,\quad 0\le\lambda\le1.
```

Write $`C\ge1`$ for a fixed bound such that $`x,y,|r_y|\le N^C`$ at all used labels. This is possible by (1).

## 1. A minor of high degree

Choose a small $`\epsilon>0`$, then a large integer $`k`$, both fixed depending on $`C,\sigma`$. Let

```math
h=\lfloor(1/2-\epsilon)k\rfloor,\qquad
\mathcal S=\{S\subseteq[k]:|S|\ge h\},\qquad
m=|\mathcal S|,\quad D=\sum_{S\in\mathcal S}|S|,\quad
l=m-2^{k-1}.
```

For fixed $`\epsilon\in(0,1/2)`$ and $`k\to\infty`$, we have

```math
\frac{m}{2^k}\to1,\qquad \frac{D}{k2^k}\to\frac12,\qquad
  \frac{h m}{k2^k}\to\frac12-\epsilon,\qquad
  \frac{k l}{k2^k}\to\frac12.
```

Indeed the proportion of omitted subsets tends to zero by the variance of a binomial variable. Choose $`\epsilon`$ so small that $`C\epsilon<\sigma/2`$ and $`(1+\sigma)\epsilon<\sigma/2`$. For all sufficiently large fixed $`k`$ we have $`l>0`$ and both strict inequalities

```math
\begin{aligned}
  D+C(D-hm)&<(1+\sigma) k l,\\
  D+C(D-k l)&<(1+\sigma) h m.
\end{aligned} \tag{5}
```

Take $`k`$ distinct labels $`y_1,\ldots,y_k`$. At each common neighbor $`x`$ put $`U_i=x a_{xy_i}=r_{y_i}+y_i b_{xy_i}`$. Use the integer matrix with these rows and $`m`$ columns

```math
x^{-h}\prod_{i\in S}U_i,\qquad S\in\mathcal S.
```

We show all order-$`m`$ minors vanish.

## 2. Using the expansion twice

For such a minor $`\Delta`$, let $`P=\prod_x x^h`$ over its rows, and $`Q=\prod_i y_i^l`$. In $`P\Delta`$ expand every column $`S`$ as the sum over $`T\subseteq S`$ of

```math
\left(\prod_{i\in S\setminus T} r_{y_i}\right)
  \left(\prod_{i\in T} y_i\right)
  \left(\prod_{i\in T} b_{xy_i}\right).
```

The determinant expansion has zero contribution unless all $`m`$ chosen $`T`$ are distinct, since otherwise two columns are proportional. For a nonzero contribution each $`i`$ belongs to at least $`l`$ of these subsets since only $`2^{k-1}`$ subsets omit $`i`$. Thus $`Q\mid P\Delta`$, with no restriction on common factors among the $`y_i`$. Since $`(x,y_i)\lesssim1`$ on these rows, $`(P,Q)\lesssim1`$ for fixed $`k`$. It follows that a nonzero $`\Delta`$ satisfies both

```math
|\Delta|\gtrsim Q,\qquad |P\Delta/Q|\gtrsim P. \tag{6}
```

If $`y_i\ge N^{1+\sigma}`$ for all $`i`$, the columns of the original determinant give

```math
|\Delta|\lesssim N^{D+C(D-hm)}
```

since their factor $`x^{|S|-h}`$ has nonnegative exponent. This contradicts (6) by the first inequality in (5).

If $`x\ge N^{1+\sigma}`$ on all the rows, bound $`P\Delta/Q`$ in the expansion. Each nonzero term before division contains at most $`D`$ factors $`b_{xy_i}`$ and precisely $`D`$ factors counted among the $`r_{y_i}`$ and $`y_i`$. Division removes $`k l`$ of these last factors term by term. Therefore

```math
|P\Delta/Q|\lesssim N^{D+C(D-k l)}.
```

The number of terms depends only on $`k`$. The second inequality in (5) contradicts (6).

The columns are thus dependent, including when there are fewer than $`m`$ rows. Multiplying each row by $`x^h`$ gives a nonzero polynomial, of degree at most one in each variable, which vanishes at $`(U_1,\ldots,U_k)`$ for all common rows. The polynomial is assigned per ordered tuple of the $`y_i`$.

## 3. Extracting a chart

There are $`\gtrsim N^{k+1}`$ tuples $`(x,y_1,\ldots,y_k)`$ of the above kind by the sum of $`k`$th powers of the degrees at $`x`$, with repeats among the $`y_i`$ costing $`O_k(N^k)`$. Choose the least $`t\le k`$ for which on some subsequence there is a dense family of tuples $`(x,y_1,\ldots,y_t)`$ with all these edges present and a polynomial relation

```math
f_{y_1,\ldots,y_t}(U_1,\ldots,U_t)=0
```

on the family. We require one nonzero rational polynomial per ordered tuple of distinct opposing labels, of degree at most one in each variable. We cannot have $`t=0`$. Coefficients can be chosen integral of polynomial height by taking a nonzero vector in the kernel of the evaluation matrix on the stated rows. Indeed its width is bounded, so solving on a maximal nonsingular minor and clearing that determinant suffices.

For this choice write $`f=P_0+U_t Q_0`$. On a dense family the evaluated $`Q_0`$ is nonzero. Otherwise there would be a dense family either where $`Q_0`$ is the zero polynomial, or where it is a nonzero polynomial evaluating to zero. In the first case take the relation $`P_0`$, and in the second take $`Q_0`$. For each fixed $`y_1,\ldots,y_{t-1}`$ use the $`y_t`$ with the most successful rows for that case. Losing a factor at most $`N`$ leaves a dense family at $`t-1`$, contrary to minimality.

Fix $`y_1,\ldots,y_{t-1}`$ so that a dense family of pairs remains, writing $`y=y_t`$. On these pairs we have

```math
x a_{xy}=-P_0/Q_0,\qquad
b_{xy}=(-P_0/Q_0-r_y)/y. \tag{7}
```

These are rational functions of fixed degree of boundedly many integer coordinates of polynomial height at each label. At $`x`$ use $`x`$ and its first $`t-1`$ values $`U_i`$, and at $`y`$ use $`y,r_y`$ and the coefficients of $`P_0,Q_0`$.
