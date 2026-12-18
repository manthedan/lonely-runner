# Proof by the first forced hit

[Main results and proof index](README.md)

We prove [the theorem](README.md#1-statement) with its divisibility exception, taking $`\mathcal D_j=\varnothing`$ when there is no exception. Suppose on some subsequence at least $`\epsilon N`$ additions are needed inside $`[1,NT_N]`$, for a fixed $`\epsilon\in(0,1)`$. Discard all original labels above $`NT_N`$. Tightness shows this loses $`o(N)`$ labels and preserves almost coverage. Pass to horizontal limits as in the hypothesis. The discarded labels do not affect [the marking input](../moment-repair/input.md#2-the-marking-input), since for each fixed set of multipliers the prelimit bits agree on every fixed bounded window eventually.

## 1. A line with conditional probability one

Use the ordinary limiting law in the marking input. Write $`(x_c,y_c)=Bc`$ for the image of an integer column $`c`$ in a local frame, $`J_c=\alpha c`$ for the profinite horizontal index, and $`Z_c`$ for the restriction of the polynomial data to the column. Say that $`c`$ is active when $`x_c>0`$ and $`|y_c|<1`$. Almost surely some active point is selected. Also the expected number of such points is finite. Indeed the prelimit expected number is at most two since each label has hit probability $`2/N`$. Restrict to bounded windows away from zero and truncate the counts, pass to the ordinary law there as in the marking input, and then increase both cutoffs.

Almost surely no nonzero point has vertical coordinate zero in this law. Given the frame and its residue and polynomial data, group all active columns according to their primitive roots $`c`$, so each group consists of the first $`m_c`$ multiples of $`c`$ with $`m_c`$ the largest integer satisfying $`|m_c y_c|<1`$. The conditional probabilities that a group supplies a selected hit have finite sum almost surely by the expectation bound. The groups are conditionally independent. If all the probabilities were strictly below one, the conditional probability of no selected hit anywhere would be positive by convergence of the product. Consequently almost surely there is a primitive $`c`$ with

```math
x_c>0,\qquad L_c=L(x_c,J_c,Z_c)<\infty,\qquad |L_c y_c|<1. \tag{3}
```

This conclusion on the data alone persists under every absolutely continuous change of their joint law in frame coordinates.

## 2. Preliminary additions

Set $`\delta=\epsilon/16`$. Adjoin the two endpoint intervals in the [missed-time construction](../moment-repair/input.md#1-controlling-individual-labels) and the extra labels [excluding horizontal vectors](remote.md#1-excluding-exactly-horizontal-vectors). A missed time has no strict hit on this enlarged list. The frame $`B`$ there belongs to a compact family and satisfies

```math
c\ne0,\quad |y_c|<1\quad\Longrightarrow\quad |x_c|\ge\delta.
```

We also make additions for (2) of the statement. Choose $`J_0`$ so large that for $`j\ge J_0`$ all $`d\in\mathcal D_j`$ satisfy $`d>2^j`$ and the tail sum in (2) is less than $`\epsilon/128`$. For each such $`(j,d)`$ let $`d_*`$ be the first value of $`\gcd(d,P!)`$ for positive integers $`P`$ that reaches or exceeds $`\sqrt{2^j d}`$. Include every positive label $`v`$ with

```math
2^{j-1}<v/N<2^{j+2},\qquad d_*\mid v. \tag{4}
```

This costs at most $`4N\sqrt{2^j/d}`$ labels. Use an increasing finite exhaustion slowly enough to respect the cutoff $`NT_N`$. In any limiting input law, almost surely no active column has $`x_c`$ in this open interval and $`d_*\mid J_c`$. Indeed (4) precludes such a column at missed times for all sufficiently late stages for each fixed test. Divisibility is a clopen condition in the profinite variable. All additions together still leave more than $`\epsilon N/2`$ additions necessary for large $`N`$.

## 3. Simultaneous control of the horizontal data

Let $`B_{jk}`$ use the exception in (2). Define

```math
\begin{split}
r_{jk}&=\sqrt{2^{k-j}B_{jk}}+2^{-3j-3},\\
r(x,y)&=(1+x)^{-2}
  +\sum_{j\ge0}\sum_{k=0}^j r_{jk}
1_{\{2^{j-1}<x<2^{j+2},\ |y|<2^{-k}\}}\qquad (x>0).
\end{split}
```

For each $`j,k`$, there are $`O(1+2^{j-k})`$ primitive columns in the indicated region. Their slopes $`y_c/x_c`$ belong to an interval of length $`O(2^{-j-k})`$ and are separated by at least $`2^{-2j-4}`$, by the positive horizontal coordinates, primitivity and the integral determinant. As $`k\le j`$, condition (1) of the statement and unit-square counting on the compact family give a fixed bound

```math
\sum_{c\ {\mathrm{active,\ primitive}}} r(x_c,y_c)\le A.
```

Use the [weighted input argument](../moment-repair/weighted.md#2-a-weighted-input-law) with incidence $`r(x_c,y_c)`$ on a primitive strict hit and zero otherwise. No rounding is needed, since at each finite $`N`$ each label fixes $`x_c`$ and only finitely many vertical bands apply. For clarity, a separating price vector would have nonnegative entries $`a_v`$ with $`\sum_v a_v=N/K`$ and total weighted price greater than one at every missed time. For $`K>2A/\epsilon`$, adjoining all labels with $`a_v\ge1/A`$ would hit every remaining missed time with fewer than $`\epsilon N/2`$ additions. Therefore there is a probability on missed times giving expected incidence at each label at most $`K/N`$.

Extract a [limiting input law](../moment-repair/input.md#3-a-singular-input-law) of $`(B,\alpha,z)`$ as there. In this law almost surely no nonzero column has $`y_c=0`$. For every finite set $`D`$ of positive integers we have

```math
\mathbb E\sum_{\substack{c\ {\mathrm{active,\ primitive}}\\
a c\ {\mathrm{active}}\ (a\in D)}}
r(x_c,y_c)\delta_{(x_c,J_c,Z_c)}
\ \le\ K H_D\,d\sigma. \tag{5}
```

The unweighted argument for input (6) applies because $`r`$ is nonnegative, lower semicontinuous and locally bounded. The absence bits use the list **before** any additions. In particular $`D=\varnothing`$ gives the density bound $`K`$. Since $`r>0`$, almost surely every active primitive column satisfies

```math
H_{[m_c]}(x_c,J_c,Z_c)>0. \tag{6}
```

This follows from (5) for each of the countably many possible $`m_c`$.

## 4. Changing the law

For each $`P`$ use the [profinite and coefficient changes](../moment-repair/perturb.md) at stage $`P`$, and the independent real change given the input

```math
x'=a x+b y,\qquad y'=y/a+u x',
```

with uniform parameters

```math
1-2\eta\le a\le1-\eta,\qquad |b|\le\eta\delta/8,\qquad
|u|\le\tau,\qquad \eta=1/(100P).
```

Take $`\tau`$ measurably from $`B`$ as in the [choice of scale](remote.md#2-a-choice-of-scale). Its prescribed upper bound can be taken at most $`1/P`$ and small enough that the [probability in the first forced hit estimate](remote.md#4-a-first-forced-hit-entering-the-strip) is at most $`1/P`$. This choice is made after fixing $`P`$ and all residue and coefficient changes. Those changes have bounded conditional densities for fixed $`P`$.

The changed data have absolutely continuous law in the ordinary frame coordinates since all smoothing widths are positive. They satisfy (3) almost surely with primes on the variables. With probability at least $`1-1/P`$ there is a primitive column satisfying

```math
x'_c>0,\qquad m=L(x'_c,J'_c,Z'_c)<\infty,\qquad |m y_c|<1, \tag{7}
```

where the last test uses the original vertical coordinate. The gap in §2 ensures $`x_c>0`$, hence $`c`$ was active.

Uniformly in $`P`$ we have

```math
\mathbb E\sum_{c\ {\mathrm{active,\ primitive}}}
r(x_c,y_c)\delta_{(x'_c,J'_c,Z'_c)}
\ \ll\ d\sigma. \tag{8}
```

Indeed apply the [common kernels](../moment-repair/perturb.md#2-polynomial-coefficients) to (5) with $`D=\varnothing`$. At each old position $`x`$ the two comparison kernels for $`J'_c,Z'_c`$ preserve their reference probabilities and dominate each summand with an absolute factor, leaving its original weight intact. For active columns $`(1-3\eta)x_c\le x'_c\le x_c`$ with density at most $`1/(\eta x_c)`$ conditional on the input. Integrating this majorant for the new position $`t`$ over $`t\le x_c\le t/(1-3\eta)`$ costs a bounded factor. The scale of $`u`$ has no effect on these estimates.

## 5. No column can supply (7) with appreciable probability

First take $`x'_c\in S_j`$ for $`j\ge J_0`$, outside the exceptions in (2), and let $`k`$ be the index associated to $`m`$ in the statement. Then

```math
2^{j-1}<x_c<2^{j+2},\qquad |y_c|<1/m\le 2^{-k}.
```

By (8) the probability of any such column in this class is at most a constant times

```math
B_{jk}/r_{jk}\le\sqrt{2^{j-k}B_{jk}}.
```

These bounds are summable by (1) of the statement.

For an exception take $`d\in\mathcal D_j`$ and $`e=\gcd(d,P!)`$. The event $`d\mid J'_c`$ requires $`e\mid J_c`$. If $`e\ge\sqrt{2^j d}`$, then $`d_*\mid e`$ by the increasing divisibility chain defining $`d_*`$. This case was excluded by (4). Otherwise, given the original input, each primitive column has probability at most $`C e/d`$ of passing $`d\mid J'_c`$. This follows by the [uniform coset comparison](../moment-repair/perturb.md#1-profinite-change), since the uniform measure on $`J_c+P!\widehat{\mathbb Z}`$ assigns mass at most $`e/d`$ to $`d\widehat{\mathbb Z}`$.

There are only $`O(1+2^j/e)`$ eligible original primitive columns with $`e\mid J_c`$, $`2^{j-1}<x_c<2^{j+2}`$ and $`|y_c|<1`$. To see this, $`\alpha`$ is a primitive pair at every prime, so its kernel modulo $`e`$ is cyclic of order $`e`$. Two columns satisfying the congruence have determinant divisible by $`e`$. The slope argument of §3 now gives spacing at least $`e\,2^{-2j-4}`$. The conditional probability of any such exceptional column is therefore at most

```math
C'\frac{e+2^j}{d}\le 2C'\sqrt{2^j/d}.
```

This is summable by (2). The large-position bounds thus tend to zero on tails, uniformly in $`P`$.

It remains to bound (7) on $`x'_c\le T`$ at fixed $`T`$. Necessarily $`\delta\le x_c\le 2T`$, so only a fixed finite set of columns can contribute. Almost surely their original $`y_c`$ are nonzero. Thus for arbitrarily small loss of probability all the original active columns in this set have $`m_c`$ bounded by a fixed integer. For each fixed possible $`m_c=h`$, the event in (7) requires

```math
H_{[h]}(x'_c,J'_c,Z'_c)=0,\qquad H_{[h]}(x_c,J_c,Z_c)>0
```

by (6). The probability tends to zero. Indeed approximate the indicator $`1_{\{H_{[h]}=0\}}`$ on the compact horizontal window $`[\delta/2,2T]`$ times the mark spaces in $`L^1(d\sigma)`$ by continuous functions. The errors are uniformly controlled by (5) and (8), since the original weights are bounded below on the window. The continuous comparisons tend to zero as every fixed projection of the changes tends to the identity. This argument always uses the original set of active columns and original multiplier bound, including at vertical contacts.

Taking $`P`$ to infinity and then $`T`$ to infinity contradicts the probability at least $`1-1/P`$ in §4. This proves the theorem.
