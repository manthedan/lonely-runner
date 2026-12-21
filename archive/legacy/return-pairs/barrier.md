# Winning intervals at nearby times

[Main results and proof index](README.md)

The two-time argument uses both the number of intervals lost under a displacement and the probability that their replacements arrive on specified structural lines. We give the moment laws in §1. Section 2 illustrates what two-time inequalities can detect. Section 3 gives the opposite-sign argument used in [the last-departure estimate](last.md) and [its refinement](end.md).

## 1. Variables

Use the minimal prefix and decomposition of [the main proof](README.md), following the [progression classes](../rank-cutoff/README.md#2-reduction-and-progression-classes). Fix the original $`N`$ in choosing the prefix. On any further subsequence, deleting a final segment of positive limiting proportion must destroy almost coverage. Use the hypotheses of [line probabilities](../line-probabilities/README.md#1-setting) with [the pair exponent adopted here](threshold.md) throughout.

At each rational center $`n/v`$ modulo one use the least speed giving that center. Elect separately in the sparse list $`W`$ and in each structural class. Let $`X`$ count winning sparse intervals covering the initial uniform time and $`T`$ the total of the corresponding structural counts. Write

```math
m=\mathbb E X,\qquad t=\mathbb E T,\qquad (x)_2=x(x-1)
```

in a joint limiting law. We use the same names for finite counts when distinguishing them is unnecessary. For a deterministic shift of size at most $`2/N`$ record which **same elected intervals** contain the two times. Write $`H,B,C`$ for sparse intervals covering both, just the first and just the second time, respectively. Write $`D,E,F`$ for the corresponding structural counts. We have

```math
X=H+B,\quad X'=H+C,\qquad T=D+E,\quad T'=D+F.
```

Every interval is used at its own rational center. Another numerator at the same speed can give a different interval.

Suppose the expected total number of departures tends to $`s\in(0,1)`$. We choose this shift by [the continuous displacement rule](global.md#1-choosing-one-displacement). Pass to joint limits as needed, writing $`b,u`$ for the sparse and structural departure means, so $`s=b+u`$. Stationarity gives equal laws for $`(X,T)`$ and $`(X',T')`$. Both endpoint totals are at least one almost surely by almost coverage.

**Moment law.** The six counts have respective means

```math
(m-b,b,b,t-u,u,u).
```

Every product of their falling factorials of total degree at most two has expectation equal to the product of the corresponding powers of these means. The same holds in total degree three when both lists occur.

This is the [group count argument](../rank-cutoff/counts.md#1-two-times), with all structural classes in the second group. We detail the limiting conventions since the same calculations will also be used on partitions of a displacement.

1. Let $`\tau`$ be the magnitude of the deterministic shift. The quantities $`N\tau v`$ are tight in the empirical measures giving mass $`1/N`$ to each label. The [tightness proof](../coupled-mass/shift.md#2-two-shifts) uses only the minimal prefix, the pair hypothesis, and the fact that a global winning interval wins in its own list. Beyond a large gap all fast labels contribute their full winning mass to departures, at most $`s+o(1)`$ in total. Since $`s<1`$, the slow prefix would almost cover if a positive proportion escaped. This works when $`s`$ is only the limiting turnover. Every intermediate displacement of either sign is covered by the same tightness bound.
2. At a fixed finite collection of structural parts, use fresh elections within each retained class. Work in the enlarged observations of [the finite line argument](../line-probabilities/finite.md#1-columns-and-occupied-lines), using uniform time modulo $`N!`$. The structural scaled velocities on positive-density layers are bounded as explained in §3. First cut the sparse list to $`N\tau v\le K`$ for fixed $`K`$, keeping the original masks. The cutoff only removes a final segment in speed order. At a given numerator the three categories use disjoint tests of the scaled error in a fixed bounded window. Their endpoint conditions use the two intervals $`[-1,1]`$ and $`[-1,1]\mp N\tau v`$. Thus a label can only supply one candidate numerator for large $`N`$.
3. Apply the [moment proof for separate classes](../rank-cutoff/counts.md#2-moment-proof) to these finite lists. In particular two sparse positions and one structural position use [Theorem 1 and the election extension](../level-pairs/README.md#1-statements) on one structural class at a time, followed by addition. With two structural positions, distinct winners in one class use different rational lines. Their pair intensity factors by [the marked pair argument](../line-probabilities/finite.md#3-the-two-weighted-formulas), and positions in different classes use the product across factors. The conditional sparse first moment with these two lines observed gives the mixed cubic, by the shifted observation argument in §3. For two occurrences of the same category use distinct hits. These calculations apply also to disjoint interval tests defined by several intermediate endpoints, by finite disjoint expansion.
4. Take joint limits with increasing cutoffs and finite mergers for which the omitted proportions are summable. A change in a category requires a hit by an omitted label at a tested endpoint. The truncated counts consequently agree eventually almost surely with the full counts in this joint law. At each endpoint the truncated count is bounded by the full count, since adding labels can only enlarge the winning interval at a given center. The mean differences tend to zero by the omitted raw means. The first moments themselves pass to the limiting law by the bounded second moments on each fixed list and the same tail bound on the means.
5. For the mixed cubics write $`U=H+B+C`$ and $`V=D+E+F`$. The finite-stage identities bound the expectations of $`U^2+V^2+U^2V+UV^2`$ in those limiting laws, uniformly over the stages. Fatou gives finiteness for the full limiting law. The approximating sums are bounded by twice their full counterparts by endpoint domination. Dominated convergence gives all the claimed formulas.

We can retain a countable family of tests by joint extraction, applying the preceding bounds to finitely many at a time. The line probabilities below are sorted at the initial time, using all the observations required on that finite merger. Their limiting law and the initial counts are retained throughout.

## 2. A quadratic price on a common sparse count

Put $`a=m-b`$. Let $`\alpha\ge1/2`$ and $`k\ge3`$ an integer. Set

```math
\begin{aligned}
  Q(x)&=1-x+\alpha(x)_2,& P(x)&=1+(\alpha(k-1)-1)x,\\
  G(x)&=\min\{Q(x),P(x)\},& J(x)&=Q(x)-G(x)=\alpha x(x-k)_+.
\end{aligned}
```

Then

```math
\boxed{\displaystyle
  \mathbb E[G(X)|T-1|+J(X)T]\ \ge\
  u(1-a+\alpha a^2)-u^2[1+(\alpha(k-1)-1)a]-2bu.} \tag{1}
```

In particular for $`\alpha=1/2,k=3`$, $`G`$ is one except at one and two, where it is zero. The quadratic $`Q`$ is $`(x-1)(x-2)/2`$.

To prove this, note that $`G`$ is nonnegative on the nonnegative integers and nondecreasing from one onwards. If $`H\ge1`$, use

```math
E\le (T-1)_++1_{\{T'=0\}}+E F.
```

Indeed $`E\le T-1`$ when $`D\ge1`$, and otherwise $`T'=F`$. Multiplication by $`G(H)`$ bounds the resulting terms by $`G(X)(T-1)_+`$, $`G(X')1_{\{T'=0\}}`$, and $`P(H)E F`$, respectively. When $`H=0`$ and $`B>0`$ charge $`B E`$ instead. When $`H=B=0`$, we have $`G(X)=1`$. The same argument works if $`T'>0`$, and if $`T'=0`$ then $`C\ge1`$ by coverage, so charge $`C E`$. In all cases $`J(H)E\le J(X)T`$. Summing the bounds gives

```math
Q(H)E\le G(X)(T-1)_++G(X')1_{\{T'=0\}}
  +J(X)T+P(H)E F+(B+C)E.
```

Stationarity and the mixed factorial products prove (1).

Another price uses $`G_0(x)=x\min\{(x-1)_+,l\}`$ and $`J_0(x)=(x)_2-G_0(x)`$ for $`l\ge1`$. For any $`c\ge0`$,

```math
\begin{aligned}
  a^2u-lau^2-caut\ \le\
    \mathbb E\big[
    (G_0(X)-cX(T-1))_+(T-1)_+
    +G_0(X)1_{\{T=0\}}+J_0(X)T\big].
\end{aligned} \tag{2}
```

Indeed, with $`v=(G_0(H)-cH(T-1))_+`$, bound

```math
(H)_2 E\le v E+cH E(T-1)+J_0(X)T.
```

Only $`E>0`$ matters. Then $`T\ge1`$, $`v\le G_0(H)\le lH`$ and $`v\le (G_0(X)-cX(T-1))_+`$ since the positive part is nondecreasing as a function of the sparse count. Use the same elementary inequality for $`E`$, noting $`\mathbb E[H E(T-1)]=aut`$.

## 3. Opposite shifts and a local estimate

At the original time let $`Z`$ be the decreasing sequence of conditional probabilities $`p_i`$ from [line probabilities](../line-probabilities/README.md), padded by zeros. Put

```math
p=p_1,\qquad \lambda=\sum_i p_i,\qquad r=\lambda-p,\qquad
A=(1-p)(1-r)_+.
```

For $`k=1,2,\ldots,\infty`$ let

```math
c_k=1+\frac1{4k-2},\qquad
L_k=\mathbb E[\min\{(X-1)_+,k\}\,1_{\{T=0\}}\mid Z],
```

using $`c_\infty=1`$. If $`p=1`$ take the integrand below to be zero. Then

```math
\boxed{\displaystyle
  \mathbb E\left[\frac{2-p}{2(1-p)}
  \sup_k\big(bA-c_k b^2-L_k\big)_+\right]\le b u.} \tag{3}
```

The coefficient is useful at a profile with one large probability and small remaining mass. A bounded version valid for any constant $`h\ge1`$ is

```math
\mathbb E\sup_k
  \left(\min\!\left\{h,\frac{2-p}{2(1-p)}\right\}
(bA-c_kb^2)_+ - h L_k\right)_+\le b u. \tag{4}
```

First work at a finite structural truncation in the enlarged observation $`\mathcal Z`$ of [the finite line argument](../line-probabilities/finite.md). Write $`I_i`$ for current line occupancies. For either sign of the same shift let $`F_i^\pm`$ be the indicator that this line is occupied at the endpoint but not at the original time. Let $`F^\pm=\sum_i F_i^\pm`$, $`f^\pm=\mathbb E[F^\pm\mid\mathcal Z]`$, and $`B^\pm,C^\pm`$ the corresponding sparse departures and arrivals. We suppress the sign when it is arbitrary.

Conditionally on $`\mathcal Z`$ the first moment of $`B`$ remains $`b`$ after observing the bits on any two lines. Moreover $`\mathbb E[(B)_2\mid\mathcal Z]=\mathbb E[BC\mid\mathcal Z]=b^2`$. We justify the shifted observations below. If $`p<1`$, conditional pair independence on the lines and the first moment give

```math
\mathbb E[B1_{\{T=0\}}\mid\mathcal Z]
  \ge b(1-p)-\sum_{j>1}b(1-p)p_j,\qquad
\mathbb E[B1_{\{T=0\}}\mid\mathcal Z]\ge b A.
```

If the list has no possible lines, use the empty event of occupancy, so this bound still reads $`b`$.

At any outcome with $`T=0`$,

```math
B\le\min\{(X-1)_+,k\}+\frac{(B)_2}{4k-2}
  +BC+BF+1_{\{X'+T'=0\}}. \tag{5}
```

Here the last indicator allows a truncation to miss at the other endpoint. When $`B=X>0`$ the possible loss of one is paid by $`C+F`$ or this last indicator. Otherwise $`B\le(X-1)_+`$ or $`B=0`$. For a finite cap use $`(B-k)_+\le(B)_2/(4k-2)`$, which follows for $`B>k`$ by $`(B-2k)(B-2k+1)\ge0`$. For an infinite cap omit that term.

At a finite truncation use $`L_k`$ conditional on $`\mathcal Z`$ for now. Write $`e^\pm=\Pr(X'+T'=0\mid\mathcal Z)`$ for the miss at the respective endpoint. By (5),

```math
W:=\sup_k(bA-c_kb^2-L_k)_+
  \le \mathbb E[B F\,1_{\{T=0\}}\mid\mathcal Z]+e^\pm
  \le b f^\pm+e^\pm. \tag{6}
```

One of the two signs has no arrival on the first line, even before its bits are observed. Indeed for a fixed representative of any integral line the real vertical error is $`z`$ at the original time and $`z\pm v_*`$ at the other times for a fixed displacement $`v_*`$. All possible columns multiply these three numbers by the same respective scalar. At least one of $`|z\pm v_*|`$ is at least $`|z|`$, so no column on that line can enter on that side. This choice is $`\mathcal Z`$-measurable. For that sign all potentially arriving lines differ from the first. Bounding the event $`T=0`$ by $`I_1=0`$ and using the first moment after observing any two lines now gives

```math
W\le b(1-p) f^\pm+e^\pm. \tag{7}
```

For the other sign use (6). The positive part $`W_0=(W-e^+-e^-)_+`$ therefore satisfies, with the zero convention at $`p=1`$,

```math
\frac{2-p}{2(1-p)}W_0\le b(f^++f^-)/2.
```

At fixed finite truncation this implies (4) with $`\mathcal Z`$ instead of $`Z`$, the corresponding mean $`u`$ of truncated structural departures and an additive error $`h\mathbb E(e^++e^-)`$. In particular there is no division by a vanishing probability in the error.

Here are the shifted observation details. For a fixed finite truncation, retain just positive-density layers after merging. The tightness estimate of coupled mass §2 ensures $`N\tau v`$ is a bounded affine form of horizontal position on each fixed active layer, with bounded coefficients as $`N`$ varies. Otherwise normalize by the largest coefficient and take a limit. For every fixed error cutoff on the velocities the surviving indices on this layer would approach a null affine hyperplane in the bounded box. The shrinking mesh and tightness contradict positive density. Thus after a subsequence the displacement at any chart column is read from its position and layer. The two shifted windows use a fixed larger vertical radius. Decisions at either time use only the horizontal bits on the corresponding line. As at time zero, among hits in this bounded window independent columns with the same rational center cost zero in the limiting law. On a line the intervals are nested about their common center. This justifies reading $`F_i^\pm`$ from these tests, including candidate lines not occupied at the original time.

For sparse labels first cut $`N\tau v\le R`$. The tests for $`B,C`$ are disjoint intervals of scaled error in a fixed enlarged window. Use [one sparse hit with two marks](../pair-sparse/README.md) for $`B`$ together with either pair of lines, including their shifted decisions. Use [two sparse hits](../marked-pairs/README.md) with just $`\mathcal Z`$ for their second factorial and mixed moments. These use the exponent update in the line probabilities setup. The countable systems of polynomial observations are handled by the increasing systems there. Removing the cutoff has vanishing probability cost by tightness. The sum of the sparse endpoint counts has an integrable square in the limiting law. Domination by this sum and its square passes the first and second moments. The two shifted structural counts have the same mean as the original one by stationarity.

Finally pass to countably many structural parts as in [line probabilities, limit §2](../line-probabilities/limit.md). Truncation misses at either endpoint tend to zero by almost coverage and the omitted raw means. Truncated departure means tend to $`u`$ since any change of category requires a change at an endpoint, with the endpoint additions monotone. For (4) first use finitely many finite caps. Test each entry in the maximum by a continuous nonnegative coefficient depending on finitely many sorted probabilities, with sum of coefficients at most one. These linear tests pass to the limit. For $`r`$ one may truncate the sum of the probabilities first, by the uniform expected tail bound there. The remaining terms are bounded continuous functions of the coordinates and the discrete counts, using the continuous extension of the clipped coefficient. Bounded measurable choices of the coefficients then follow by measure determination or $`L^1`$ approximation. Maximizing over these choices proves (4) in the limiting law. The infinite cap follows by integrability, and countably many caps by monotone convergence of the maxima.

For the exact version (3), in the finite-stage inequality use the clipped coefficient multiplying $`W_0`$ itself with $`h`$ fixed. Replace $`W_0`$ by $`W`$ at cost at most $`h\mathbb E(e^++e^-)`$. The same linear tests prove the inequality with this clipped coefficient multiplying the entire maximum in the limit. Now let $`h\to\infty`$. These tests also explain why passing from the enlarged data to the sorted probabilities is legitimate despite the conditional expectations in $`L_k`$.
