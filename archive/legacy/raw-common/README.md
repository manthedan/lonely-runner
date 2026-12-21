# A criterion using shortened return intervals

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

We give a sufficient moment criterion for almost coverage by one grid. Its sparse third moment uses the raw mean, which counts even the intervals lost when coincident centers are merged. We pay for this relaxation by imposing the bound on centered intervals shortened according to the speed. We need just four positive shortenings in addition to the original intervals.

## 1. Criterion

Let $`V`$ be a set of at most $`N`$ distinct positive integer speeds and write

```math
p_N(V)=\Pr_{\theta\bmod 1}(\|v\theta\|>1/N\text{ for every }v\in V).
```

An almost cover has $`p_N(V)\to0`$. The desired conclusion, for **every** prescribed $`H_N\to\infty`$, is

```math
\min_{b\ge1} p_N(V\cap b[N H_N])\to0,
  \qquad b[L]=\{bj:1\le j\le L,\ j\in\mathbb Z\},
\tag{1}
```

with positive integer steps. We may start at any fixed polynomial height by the [sublist theorem](../fixed-height/README.md) and scale the resulting grid back. Make the [minimal-prefix and presentation reduction](../grid-blocks/cover.md#1-what-is-needed-at-arbitrary-heights). All statements concern the resulting almost cover with the original parameter $`N`$. We recall the required properties.

* No subsequence can lose a final segment of positive limiting proportion in order of increasing speed while retaining almost coverage.
* The pruned list consists of the sparse list $`W`$ of additive energy $`o(N^3)`$ and the one-dimensional and higher-dimensional presentation classes $`G,P`$, respectively. Fixed finite mergers and exhaustion are understood as in [the setup](../mixed-subcover/setup.md#1-lists-and-presentations). In $`W\cup P`$ the number of pairs of reduced height $`\max(v,w)/\gcd(v,w)\le JN`$ is $`o_J(N^2)`$ for each fixed $`J`$.
* Elect the least speed at each rational center separately in $`W`$ and within each class in $`P`$. A speed $`v`$ uses the intervals $`|N(v\theta-n)|\le1`$ at its winning centers $`n/v`$. Denote the counts by $`X,T`$ for $`W,P`$, summing the class counts in $`P`$. Let $`e`$ be the indicator of any hit from $`G`$.

For $`0\le\tau\le2/N`$ consider the two times $`\theta,\theta+\tau`$. Let $`x,y`$ count the individual winning intervals from $`W,P`$ covering **both** times. Equivalently at the uniform midpoint use the same winners with scaled radii

```math
a_v=(1-N\tau v/2)_+,\qquad
F_N(\tau)=\sum_{v\in W\cup P}\min(v\tau,2/N).
```

We take joint limiting laws and use the same variable names for them. Pass to further subsequences for all means, widths in aggregate and necessary observations. Put $`h=\mathbb E x`$, $`r=\mathbb E y`$, and use falling factorials.

**Theorem.** The following two inputs suffice for (1).

1. The [unconditional mixed identity](../mixed-subcover/setup.md#2-counts-and-conditioning) (5) for the retained classes and the interval tests of that setup, with the displacements used below. In particular $`\mathbb E (x)_2 y=h^2r`$.
2. At $`\tau=0`$, and for the choices $`F_N(\tau)=s`$ with $`s=3/8,1/4,1/8,3/20`$ when available,

```math
\mathbb E (x)_3\le \left(\lim\frac2N\sum_{v\in W}a_v\right)^3.
\tag{2}
```

It is enough to have the inputs along a further subsequence of every subsequence of the reduction. In the first input, the mixed identity for displacements need only be applied once tightness of the scaled velocities has been established. In (2) it suffices at finite size to bound each score $`(x)_2\min((x-2)_+,k)`$ for fixed positive integer $`k`$ by the corresponding raw cube up to $`o(1)`$. Indeed truncate once more to pass to a limiting law and then use monotone convergence. This score assigns at most one to each ordered triple and at most $`k`$ over completions of each ordered pair in fixed positions.

## 2. Counts and a preliminary bound

Let

```math
g=\mathbb E e,\quad m=\mathbb E X,\quad r_0=\mathbb E T,\quad
w=\lim 2|W|/N,\qquad w+r_0+g\le2,\quad m\le w.
```

If $`g=1`$, the one-dimensional classes alone almost cover. The [argument for translated progressions](../step-separation/conclusion.md) in its last paragraph gives (1). Suppose henceforth $`g<1`$. By [prime averaging](../free-colors/README.md#4-prime-averaging), $`m\ge1`$, including when $`G`$ is empty.

We use the [substitution lemma](../free-colors/README.md) for all the conditional identities of [the setup](../mixed-subcover/setup.md#2-counts-and-conditioning) other than its (5) and (6). At zero shift, given $`e`$, the expectations of

```math
(X,(X)_2,T,(T)_2,XT,X(T)_2)
  \quad\text{are}\quad(m,m^2,r_0,r_0^2,mr_0,mr_0^2).
\tag{3}
```

We claim

```math
g<3/5,\qquad w+r_0>11/8. \tag{4}
```

Write $`\ell=1-g`$, $`r=r_0`$ for this calculation. Apply [the integer inequalities (10)–(12)](../mixed-subcover/edges.md#1-an-upper-bound-on-the-one-dimensional-hit-probability) to $`(X)_3+2(X)_2 T`$. On $`e=0`$ one has $`X+T\ge1`$ by almost coverage. In (11) optimize the real parameter by taking $`(m^2+3mr/2)/(m-1+r)`$. If $`m-1+r=0`$ its linear coefficient is positive and the lower bound is unbounded, impossible. Using (3), the first input at zero and (2) gives

```math
\begin{aligned}
  w^3 &\ge \ell\max(R_1,R_2)+g(-2m+2m^2+2mr-r^2)-2m^2r,\\
  R_1&=\frac{(m^2+3mr/2)^2}{m-1+r}-2m^2-9mr/4-mr^2/4,\\
  R_2&=6m^2-16(m-1+r)+10mr-mr^2/3.
\end{aligned}\tag{5}
```

For $`0<\ell\le2/5`$ put $`a=\ell`$. For $`2/5\le\ell\le1`$ with $`w+r\le11/8`$ put $`a=3/8`$. In either case $`m=1+aY`$, $`r=a(1-Y)Z`$ with $`Y,Z\in[0,1]`$ and $`w\le1+a-r`$. In both ranges the right side of (5) exceeds $`(1+a-r)^3`$ by the [exact check](checks.md#1-the-two-preliminary-tests). This proves (4).

## 3. Common intervals

Choose the four displacements using $`F_N`$ in §1. They exist by continuity, since at the right endpoint the sum covers at least the raw sparse mean. They are ordered by $`s`$.

For each such displacement $`N\tau v`$ is tight with mass $`1/N`$ per label. Indeed use the [slow prefix argument](../mixed-subcover/edges.md#3-choosing-the-times). If tightness fails, after passage to a subsequence put slow labels below $`a_N`$ and fast ones above $`b_N`$ in the scaled variable with both cutoffs tending to infinity, $`a_N/b_N\to0`$, $`o(N)`$ intervening labels and a positive proportion fast. On the slow miss set the raw contribution of each fast label differs from its mean times the measure of that set by $`O(a_N/(Nb_N))`$, by full periods and the bound $`2a_N/\tau`$ on the number of boundary points. The total raw fast mean in $`W\cup P`$ is at most $`s`$ since each fast length is below $`\tau`$. The entire raw mean of $`G`$ is at most $`2-w-r_0+o(1)`$. By (4) the sum is bounded away from one on the low side. Almost coverage therefore forces the slow prefix to almost cover, a contradiction.

In the midpoint law retain $`e`$ **at the starting time**. Put

```math
K=2-s,\qquad t=r+g,\qquad 1-s\le h,\quad h+t\le K.
```

The first inequality follows from $`h\ge m-s`$. For the second use the raw common means of $`W,P`$, whose sum is their original raw sum less $`s`$. Consequently (2) implies $`\mathbb E(x)_3\le(K-t)^3`$. Both $`h,t`$ are nonincreasing in $`s`$ and each decreases by at most the increase in $`s`$, by nesting and the raw loss formula.

The identities (3) hold with $`x,y,h,r`$ in place of $`X,T,m,r_0`$. We also use the [line probabilities at a midpoint](../positive-grid/common.md#1-the-identities), retaining the initial $`G`$ observation. We detail this passage and the two miss estimates in [the probability argument](laws.md). In particular

```math
\begin{aligned}
  \Pr(e+x+y=0)&\le L:=(1+g)s^2/2,\\
  \Pr(e+y=0)&\ge B:=\max\{(1-g)(1-r),\
    5/8-r/2-g(1-r+r^2/2)\}.
\end{aligned}\tag{6}
```

The second bound uses unconditional turnover and a conditional two-moment estimate. It does not require $`e`$ to be independent of the event $`y=0`$.

Use the [integer polynomial of the common interval argument](../positive-grid/basic.md#3-a-lower-bound-on-the-common-structural-mean) at $`x,y+e`$. We have $`\mathbb E x(y+e)_2=h(t^2-g^2)`$ and $`\mathbb E(x)_2(y+e)=h^2t`$. Thus

```math
1-h-t+7h^2/20-(K-t)^3/20+9ht/10-h^2t/4
  -3h(t^2-g^2)/40-L\le0. \tag{7}
```

This is impossible at $`s=3/8`$ for $`0\le t\le7/20`$, or at $`s=1/4`$ for $`7/20\le t\le11/20`$, by [the preliminary tests](checks.md#1-the-two-preliminary-tests). By monotonicity $`t>11/20`$ at each of the remaining displacements.

If $`h\le21/20`$ at $`s=1/8`$, use that displacement. Otherwise use $`s=3/20`$, where $`h\ge21/20-1/40=41/40`$. We have reduced the problem to

```math
\begin{gathered}
(s,h)\in\big(\{1/8\}\times[7/8,21/20]\big)
\cup\big(\{3/20\}\times[41/40,13/10]\big),\\
11/20\le t\le K-h,\qquad 0\le g\le\min(3/5,t).
\end{gathered}\tag{8}
```

The [profile inequalities](checks.md#2-two-uses-of-the-same-local-inequality) exclude (8), completing the proof.

## 4. Exact checks

Use Python 3.10 or later with assertions enabled. From this directory run

~~~sh
python3 -IB ../positive-grid/check_common.py
python3 -IB check.py
~~~

The [first script](../positive-grid/check_common.py) verifies the local inequalities we reuse. The [second](check.py) verifies the new polynomial comparisons over all parameters, as detailed in [the certificate](checks.md).

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
