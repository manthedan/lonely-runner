# Three preliminary bounds

[Statement and proof index](README.md)

Use the [counts, moment laws and notation](setup.md). Assume $`g<1`$ and hence $`m\ge1`$. Write $`Y=(X)_2`$, $`C(X)=(X)_3`$. By (6) there,

```math
\mathbb E C(X)\le w^3-6(m-1)(w-m)\le
  U(m,t):=(2-t)^3-6(m-1)(2-m-t).
\tag{9}
```

The cubic on the right of the first inequality has positive derivative in $`w\ge m`$. In particular $`t\le1`$.

## 1. An upper bound on the one-dimensional hit probability

We prove $`g<3/5`$. We use $`\mathbb E[YT]=m^2r`$ and the conditional formulas (7) of [Setup §2](setup.md#2-counts-and-conditioning).

On $`e=1`$ use

```math
C(X)+2YT\ge -2X+2Y+2XT-(T)_2.
\tag{10}
```

Indeed the difference is $`X(X-2)(X-3)+2X(X-2)T+(T)_2`$, nonnegative when $`X\ne1`$ and equal to $`(T-1)(T-2)`$ at $`X=1`$.

On $`e=0`$ we have $`X+T\ge1`$. For any real $`a`$,

```math
C(X)+2YT\ \ge\
(2a-2)Y-a^2(X-1+T)+(3a-9/4)XT-X(T)_2/4.
\tag{11}
```

The difference is exactly

```math
X(X-a+T/2)^2+(T-1)(X-a)^2.
```

At $`T=0`$ use $`X\ge1`$. At $`a=4`$ we can also use

```math
C(X)+2YT\ \ge\
6Y-16(X-1+T)+10XT-X(T)_2/3.
\tag{12}
```

This subtracts $`XT(4-T)/12`$ from the difference in (11). For $`T=1,3`$ the first square times $`X`$ is at least $`X/4`$. For $`T=2`$ use $`X(X-3)^2+(X-4)^2\ge X/3`$, by separating $`X=3`$. The other cases follow directly.

Suppose $`g\ge3/5`$. Put

```math
h=1-g=(2/5)x,\qquad m=1+hy,\qquad r=h(1-y)z,
  \qquad 0<x\le1,\quad 0\le y,z\le1.
```

These ranges suffice by $`m+r+g\le2`$. Use (11) with

```math
A=ha=1+h\big(3/2+(1-y)(1-z)\big).
```

The result of averaging (10) and (11), subtracting $`2m^2r`$ and then $`U(m,t)`$, is

```math
\begin{aligned}
  &-\big(y+(1-y)z\big) A^2+2(A-h)m^2
    +(3A-9h/4)mr-hmr^2/4\\
  &\quad+g(-2m+2m^2+2mr-r^2)-2m^2r-U(m,t).
\end{aligned}
```

By (9) this is nonpositive. Yet it is positive if $`x\le9/10`$ or $`z\le3/4`$. In the remaining corner, apply (12) in place of (11), replacing the first line by

```math
h(16-16m+6m^2-16r+10mr-mr^2/3).
```

The result is again positive. The rational polynomial checks are detailed in §5. This proves $`g<3/5`$.

## 2. Room for displacements

Define

```math
S_0=\begin{cases}
  2/5& t\le4/25,\\
  11/40&4/25<t\le5/9,\\
  1/5&t>5/9.
\end{cases}
```

We claim

```math
w+r>1+S_0. \tag{13}
```

Suppose otherwise. On $`e=0`$, at $`T=0`$ use

```math
C(X)\ge 9Y-30(X-1).
```

This is $`(X-1)(X-5)(X-6)\ge0`$ for integral $`X\ge1`$. We have

```math
\begin{aligned}
  \mathbb E[Y\,1_{\{e=T=0\}}]&\ge (1-g-r)m^2,\\
  \mathbb E[(X-1)1_{\{e=T=0\}}]&\le
    (1-g)\big((m-1)(1-r)+mr^2/2\big).
\end{aligned}
```

The first line subtracts the entire $`\mathbb E[YT]`$ from $`(1-g)m^2`$. The second uses

```math
(X-1)1_{\{T=0\}}\le (X-1)(1-T)+X(T)_2/2
```

and the conditional laws. On $`e=1`$ use $`C(X)\ge 2Y-2X`$ by $`X(X-2)(X-3)\ge0`$. Hence

```math
\mathbb E C(X)\ge
  9m^2(1-g-r)+2gm(m-1)-30(1-g)\big((m-1)(1-r)+mr^2/2\big).
```

By §5 this exceeds $`U(m,1-S_0+r)`$ for $`m+r\le1+S_0`$ in each of the three ranges. By $`w\le1+S_0-r`$ and monotonicity this contradicts (9), proving (13).

## 3. Choosing the times

At two times separated by $`\tau\in[0,2/N]`$ count winning intervals in $`W`$ covering both, just the first, or just the second time, by $`H,B,C`$ respectively. Use $`D_0,E_0,F_0`$ in $`P`$. Write $`e,e'`$ for the two indicators from $`G`$. Use

```math
D=D_0+ee',\qquad E=E_0+e(1-e'),\qquad F=F_0+e'(1-e).
\tag{14}
```

In particular $`ee'`$ can be one even if different labels supply the two hits. Let $`b_N,u_{0,N},k_N`$ be the means of $`B,E_0,e(1-e')`$. By stationarity the corresponding opposite changes have the same means. Take subsequences with limits $`b,u_0,k`$ and put $`u=u_0+k`$, $`s=b+u`$, $`\rho=s-k`$.

For $`t\le5/9`$ we need the shifts of [the two-displacement certificates](../coupled-mass/counts.md#1-using-a-certificate), each with fixed prescribed $`s\le S_0`$. Solve $`b_N+u_{0,N}+k_N=s`$. For $`t>5/9`$ solve

```math
2b_N+u_{0,N}+k_N=1/5.
\tag{15}
```

Then $`s=1/5-b\le S_0`$. The functions are continuous, by the intervals and continuity of translation in measure. They vanish at zero and at $`\tau=2/N`$ the full sparse winning mean is included, tending to $`m\ge1`$. Thus all needed choices exist for large $`N`$.

For each such displacement, $`N\tau v`$ is tight in the empirical measures of mass $`1/N`$ per label. Otherwise as in [the prefix argument](../coupled-mass/shift.md#2-two-shifts) take $`a_N,b_N^*\to\infty`$ with $`a_N/b_N^*\to0`$, passing to a subsequence.

The fast labels $`N\tau v>b_N^*`$ have positive limiting proportion, while only $`o(N)`$ labels lie between the two cutoffs. This follows by making a gap just below the atom at infinity in a subsequential limit on the compactified half-line. Let $`J`$ be the event of missing every slow label $`N\tau v\le a_N`$. Its boundary has size at most $`2a_N/\tau`$ and the fast intervals have length at most $`2\tau/b_N^*`$.

On the fast labels of $`W\cup P`$ count the intervals won globally in $`V`$. This total mean is at most $`b_N+u_{0,N}`$, since a global winner wins separately, and the fast intervals are shorter than the displacement. By (4) of [Setup §1](setup.md#1-lists-and-presentations), [Scale mass Lemma 2](../scale-mass/README.md#4-averaging-inside-a-set-with-few-boundary-points) applies to these fast winners inside $`J`$. For fast $`G`$ labels simply count raw hits. For a single label $`v`$ the integral over $`J`$ differs from $`(2/N)|J|`$ by $`O(\#\partial J/(Nv))`$ by integrating over full periods and boundary pieces. The total error is $`o(1)`$. The raw mean of the fast $`G`$ labels is at most $`2-w-r+o(1)`$. Thus

```math
|J|\le |J|(S_0+2-w-r)+o(1),
```

by almost coverage and the vanishing cost of the intermediate labels. By (13) the slow prefix almost covers. This contradicts minimality.

## 4. The smaller structural means

Put $`R=(H,B,C,D,E,F)`$ and

```math
\mu=(m-b,b,b,t-u,u,u),\qquad
\nu=(m-b,b,b,g-k,k,k).
```

For any nondecreasing tuple $`\alpha`$ on indices $`0,\ldots,5`$ write $`(R)_\alpha`$ for the product of falling factorials with orders the respective multiplicities, and $`\mu^\alpha`$ for the product of powers.

Use degrees through two and mixed degrees three involving both groups $`0,1,2`$ and $`3,4,5`$. Let $`j(\alpha)`$ count entries from the second group. Then

```math
\mathbb E (R)_\alpha=\mu^\alpha-1_{\{j(\alpha)=2\}}\nu^\alpha.
\tag{16}
```

In fact the residual categories with $`D_0,E_0,F_0`$ give products of their means by [Setup §3](setup.md#3-displacements-and-mixed-products). Terms with just one added indicator also factor by the conditional rules there. Two occurrences of the added indicator would require distinct categories supplied simultaneously, or a repeated factorial hit. Both are impossible. This gives the subtraction shown, also after the simultaneous swaps $`B\leftrightarrow C`$, $`E\leftrightarrow F`$.

Suppose $`t\le5/9`$. Apply the two endpoint inequalities (1) of [Coupled mass](../coupled-mass/counts.md#1-using-a-certificate) at their prescribed shifts, with $`M=m+t`$ and endpoint laws $`(X,T+e)`$. Almost coverage gives positive total at each endpoint, and stationarity cancels the table terms. In all seven certificates every coefficient with $`j(\alpha)=2`$ is nonpositive. Thus (16) can only increase the left-hand sides compared with the products of the means. The same strict contradiction to (9) follows. The original parameter checks use $`3/2\le M\le2`$. For $`1+t\le M\le3/2`$ the supplementary rectangles in §5 give the same contradiction. Consequently $`t>5/9`$.

## 5. Exact checks

[The checker](check_edges.py) uses tensor Bernstein interpolation. On a rectangle of fixed separate degrees $`n_i`$, rescale each axis to the unit interval. On each axis use the $`n_i+1`$ equally spaced nodes, including the endpoints. The checker verifies its interpolation directly at every node. The basis functions are nonnegative and sum to one. Hence strictly positive coefficients suffice. In §1 at the face $`x=0`$ we allow zero coefficients there, since $`x>0`$.

* In §1 use degrees $`(4,3,3)`$ in $`x,y,z`$, by the displayed substitutions. The two checks for (11) have minimum coefficients with positive $`x`$ index $`387/62500`$ and $`117/2000`$. The corner check for (12) has minimum $`1/375`$.
* In §2 put $`m=1+S_0 x`$, $`r=S_0(1-x)y`$ on the unit cube. In order of the three cases of §2 put $`g=(4/25)z`$, $`g=(5/9-r)z`$ and $`g=(3/5)z`$, respectively. These boxes include all required triples. Subtraction of $`U(m,1-S_0+r)`$ gives separate degrees at most $`(4,3,1)`$, with respective minimum coefficients $`118/125`$, $`221327/192000`$ and $`14/25`$.
* In §4 the checker reads [the earlier certificates](../coupled-mass/check_coupled.py) and verifies the signs just used. For the extension in $`M`$ partition the $`t`$ interval at

```math
0,\ 4/25,\ 1/3,\ 19/40,\ 5/9.
```

For each resulting interval $`[l,h]`$, extend to $`1+l\le M\le3/2`$. Use cards numbered $`1,4,4,5`$ respectively, numbering from one. The same [Bernstein calculation](../coupled-mass/counts.md#3-checking-continuous-parameters) gives strictly positive lower bounds in these four additional rectangles. All required displacements are within the limits of §2.
