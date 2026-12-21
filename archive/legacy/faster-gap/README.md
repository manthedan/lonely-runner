# More than three quarters of the budget on the faster side

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

We give a lower bound on the size of the faster list when slower speeds have a Poisson law from varying denominators. All the slow labels can be counted at zero cost in this lower bound. The argument uses an upper bound on the conditional frequency of pairs, allowing frequencies strictly below the unconditioned values.

## 1. Consequence for speeds

Use $`p_N(V)=\Pr(\|vt\|>1/N\text{ for every }v\in V)`$ with uniform time modulo one. Call a sequence with $`p_N(V)\to0`$ an almost cover. Use at most $`N`$ distinct positive integer speeds altogether.

**Theorem 1.** Suppose $`V=H\sqcup Y`$ is an almost cover. Assume the hypotheses on the slow list $`H`$ in [Prime exchange §1](../prime-exchange/README.md#1-two-lists), with scale $`B`$, and $`\min Y/B\to\infty`$. Suppose

```math
\sup_{g\ge1}|Y\cap g[1,LN]|=o_L(N)
  \quad\text{for every fixed }L, \tag{1}
```

with integer steps $`g`$. Then there is an absolute $`\eta>0`$ such that

```math
\liminf_N \frac2N\sum_{v\in Y}\alpha_v
  \ge 3/2+\eta,
  \qquad \liminf_N |Y|/N\ge 3/4+\eta/2. \tag{2}
```

Here $`\alpha_v`$ is the fraction of centers $`n/v`$ won by $`v`$ in the **original list**, giving each center to its least speed. Thus even a list with a large slow part needs the stated mass and number of faster labels. The alternative to (1) gives a positive proportion of faster runners on a grid of length $`O(N)`$ on a subsequence.

No numerical value of $`\eta`$ is asserted. The result does not remove the slow labels from the cover.

## 2. A conditional criterion

Let $`Y`$ be a list of at most $`N`$ distinct positive integer speeds with

```math
\#\{(v,w)\in Y^2:\max(v,w)/\gcd(v,w)\le L N\}=o_L(N^2)
  \quad(L>0\text{ fixed}). \tag{3}
```

At each $`v`$ retain a set of numerators by a rule depending on the label and $`\gcd(v,n)`$, retaining at most one label at each rational center. Use $`\alpha_v`$ for the retained fraction. Assume $`Y`$ nonempty and let $`F=F_N`$ be a finite union of arcs with

```math
|F|\ge p_0>0,\qquad \#\partial F=o(N\min Y).
```

Use $`\mathbb E_F`$ for uniform expectation on $`F`$.

Assume that for any fixed $`R`$ and arbitrary intervals $`I_v,J_w\subseteq[-R,R]`$ and coefficients $`0\le c_{vw}\le1`$, we have the conditional bound

```math
\mathbb E_F\sum_{v,w,n,n'}^* c_{vw}
1_{I_v}(N(vt-n))1_{J_w}(N(wt-n'))
  \le \sum_{v,w}\frac{\alpha_v\alpha_w}{N^2}c_{vw}|I_v||J_w|+o(1).
\tag{4}
```

The star requires retained numerators and different centers, with ordered labels. Real lifts are used throughout.

**Theorem 2.** If the retained intervals of radii $`1/(Nv)`$ leave measure $`o(1)`$ in $`F`$, then the first inequality of (2) holds with $`\eta>0`$ depending only on $`p_0`$.

Two consequences used below are worth specifying.

* The conditional expectation of any single count with intervals $`I_v`$ is $`\sum_v \alpha_v |I_v|/N+o(1)`$. This is [small-boundary averaging](../scale-mass/README.md#4-averaging-inside-a-set-with-few-boundary-points). For translated intervals the proof has the same off-diagonal support and variation bounds after smoothing, and the same-center estimate is unchanged. One can also integrate the smoothed count against the inner and outer neighborhoods of $`F`$, as in that proof. Bounded nonnegative weights per label are allowed by integrating threshold tests.
* By a fixed rectangular mesh and the coefficients in (4), any uniformly bounded nonnegative integrands $`\Phi_{vw}`$ on a common bounded error box may be used if they admit upper mesh approximations with uniformly vanishing integral error. The bound then has $`\int\Phi_{vw}`$ in place of $`c_{vw}|I_v||J_w|`$. This includes piecewise Lipschitz tests with uniform bounds and a bounded number of straight line boundaries, with the bounding box interpreted as part of the test.

## 3. Deduction and proof map

To deduce Theorem 1, apply [the reduction to large ratios](../scale-mass/README.md#2-reduction-to-large-reduced-ratios) using (1), with the original assignments. It deletes labels of total retained mass $`o(1)`$ from $`Y`$, giving (3). Choose $`F`$ to be the times missed by $`H`$. One can first truncate $`H`$ at $`B L_N`$ with $`L_N`$ increasing sufficiently slowly that only $`o(N)`$ labels are lost and $`B L_N=o(\min Y)`$. Use $`F`$ for this truncated list, leaving the faster assignments unchanged. Its boundary then satisfies the required bound.

The [slow Poisson law](../poisson-rows/README.md#1-the-law) gives $`|F|\ge e^{-2}+o(1)`$, so one can take $`p_0=1/10`$. Whenever the original list hits but its slow part misses, an original winner of the faster part hits. Thus after the deletions and truncation only $`o(1)`$ of $`F`$ is missed by retained intervals. In particular the remaining faster list is nonempty eventually. The [conditional pair comparison](../prime-exchange/README.md#1-two-lists) gives (4), so Theorem 2 proves (2).

For Theorem 2 first pass to a subsequence on which the retained mass tends to a number $`m`$.

* [Spans](spans.md) proves $`m\ge3/2`$. Equality would require centered intervals shortened to mass $`1/2`$ to be asymptotically disjoint inside $`F`$.
* [Variance](variance.md) rules this out. If such intervals were disjoint, their lengths would concentrate at a single scale and value. Counts in windows of half-integer length would have the minimum possible variance, which conflicts with spreading out modulo one.

This gives the uniform positive margin by diagonal selection. Otherwise take sequences with $`m\downarrow3/2`$, and from sequence $`j`$ choose one sufficiently large $`N`$ in increasing order so that (3) divided by $`N^2`$ is at most $`1/j`$ at $`L=j`$, the boundary ratio and missed measure are at most $`1/j`$, the mass is within $`1/j`$ of its limit, and the error in (4) is at most $`1/j`$ uniformly at $`R=j`$. Uniformity follows since the tests can be chosen separately at each $`N`$. This would give one sequence attaining equality, with the same lower bound $`p_0`$ on $`|F|`$.

## 4. Finite checks

Run the [checker](check.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check.py
```

It checks the clipping identity in 27,600 cases, the variance calculation in 7,290 cases and the half-integer variance inequalities on 6,880 counts. The limiting arguments are written proofs.
