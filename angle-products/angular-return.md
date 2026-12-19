# Sparse return groups with many exceptions

[Main results and proof index](README.md)

Take at most $`N`$ distinct positive integers $`V`$, with no height bound, a real angle $`\theta`$ and $`X\to\infty`$. Let $`N\to\infty`$, set $`X_0=\min(X,\log N)`$ and put

```math
A=\{v\in V:\|v\theta\|\le 1/(N X)\},\qquad
U(r)=\{v\in V:\operatorname{den}(vr)\le X_0^{1/100},\
|v(\theta-r)|\le 1/(N X_0^{1/2})\}
```

for rational $`r`$, with $`\operatorname{den}`$ the reduced denominator, and $`U=\bigcup_r U(r)`$.

**Theorem.** Suppose that

```math
|V\setminus A|\le(91/200+o(1))N,\qquad
\max_r |U(r)|=o(N),\qquad
E(U)=\#\{v+w=y+z:\ v,w,y,z\in U\}=o(N^3).
```

Then

```math
\liminf\Pr_t(\|vt\|>1/N\ \forall v\in V)>0.
```

This uses the same exception threshold as the stronger bound of [the small-group argument](../period-two/variance.md), replacing its hypotheses on numbers of directions by energy sparsity. It needs no collision assumption in the groups.

## 1. Profiles

Suppose instead there is an almost cover along a subsequence. Reduce first to speeds at most $`N^C`$ for fixed $`C`$ by [the fixed-height theorem](../fixed-height/README.md). Indeed restrict to the sublist there, divide its speeds by their gcd $`g`$ and multiply $`\theta`$ by $`g`$. This preserves all hypotheses, since a group at $`r`$ came from the group at $`r/g`$.

Apply the [preparation](../period-two/lift.md#1-preparing-the-rational-directions) with $`X_0`$ and then use [the projected profiles](../period-two/profiles.md) on the chosen far sublists. Index prepared rational directions by $`i`$ with $`r_i=p_i/s_i`$ reduced, $`s_i>0`$. The core includes $`A`$ and each of its groups lies in $`U(r_i/D)`$ for the same integer $`D`$ of the preparation. The ungrouped and grouped far labels have limiting raw mass $`\beta\le .91`$, at $`2/N`$ per label. Use subsequences giving all the scalar limits below.

On the uniform two-torus of $`(t,x)`$ use primitive phases $`u_i=s_i t+p_i x`$ modulo one and let $`Y_i`$ indicate at least one core hit $`\|(v/s_i)u_i\|\le1/N`$ on direction $`i`$. Set

```math
n=\sum_i Y_i,\qquad c_i=\mathbb E Y_i,\qquad c=\lim\sum_i c_i.
```

In particular $`\max c_i=o(1)`$ and $`c+\beta\le2`$. For the selected far labels use projected centers $`z`$ and weights $`w_{iz}`$ as in the cited profiles. The denominators $`q_v=\operatorname{den}(v r_i)`$ of these labels satisfy $`q_v>P\to\infty`$, with the prime-power condition (3) of the preparation, and $`q_v\le Q=N^{o(1)}`$.

For a small fixed $`\delta>0`$ use $`w_{iz}\ge\delta`$ as the heavy cutoff. We take $`N\to\infty`$ before $`\delta\downarrow0`$. Write

```math
M_i=\sum_{z:\ w_{iz}\ge\delta} w_{iz},\qquad
F_i=(1-Y_i)M_i,\qquad F=\rho+\sum_i F_i
```

where $`\rho`$ is the unchosen constant plus the mean of the light sum. Put $`\mu=\lim\mathbb E F`$, $`V_F=\lim\operatorname{Var}F`$ in the iterated limits. The profile proof gives

```math
\mathbb E\mathbf1_{n=0}(1-F)_+=o(1),\qquad
\rho+\mathbb E\sum_{i,z:\ w_{iz}\ge\delta}-\log(1-w_{iz})
  \le\beta+o(1). \tag{1}
```

Here $`o(1)`$ first allows a vanishing error in $`N`$ at each fixed cutoff and then one in $`\delta`$. Equivalently one may diagonalize the heavy cutoff sufficiently slowly, respecting any countable list of estimates at fixed cutoff, as in [the profile proof §2](../period-two/profiles.md#2-proof-of-the-two-constraints).

The variance rule gives $`\sum_i\mathbb E M_i^2=O(1)`$ by pairwise independence. As in [the small-group argument §1](../period-two/variance.md#1-the-two-counts), $`\max_i\mathbb E Y_i M_i=o(1)`$ by Cauchy. Thus the sum of the squares of the directional means decreases by $`o(1)`$ on passing to $`F_i`$, while second moments can only decrease. It follows that

```math
V_F\le \lim\mathbb E\sum_{i,z:\ w_{iz}\ge\delta}w_{iz}^2.
```

Hence (1) implies $`0\le\mu\le\beta`$ and

```math
\beta\ge(1-t^2/3-t^3/2)\mu+(1/2+2t/3+3t^2/4)V_F
  \qquad(0\le t\le2/5), \tag{2}
```

by the same tangent inequality as in the small-group argument. We do not assume the **sum** of $`\mathbb E Y_i M_i`$ is negligible.

## 2. Lifting the tests

Choose $`L`$ divisible by all $`s_i`$. Take $`x=Lx'\bmod1`$ with $`t,x'`$ independent uniform. The rows

```math
X_v=(v,L v r_i)
```

are integral with primitive directions $`(1,Lr_i)`$ and contents $`v`$. The core has energy $`o(N^3)`$ by projection on the first coordinate. Hits on this lift test $`\|vT_i\|\le1/N`$ for $`T_i=t+Lr_i x'`$. The core indicators depend just on $`u_i`$.

At each actual center elect the least core speed on that line, and separately elect the least selected far speed on that line among the far labels giving that center. Each election is a mask depending only on the gcd of the center numerator with the speed.

For a heavy site $`(i,z)`$ let $`Z_{iz}`$ indicate success of at least one active far label at this site. Conditional on $`t,x`$, write $`x'=(x+j)/L`$ with $`j`$ uniform modulo $`L`$. Write $`s_i t+p_i x=u_i+y_i`$ for a fixed real lift $`y_i\in\mathbb Z`$. For $`z=d/k`$ in lowest terms each active label requires

```math
q_v\mid k(y_i+p_i j)+d. \tag{3}
```

This is the same calculation as in [the joint hit formula](../period-two/overlap.md#1-setting-and-conclusion). The actual center of a success is $`(y_i+p_i j+z)/s_i`$, using real lifts. Hence $`\mathbb E_j Z_{iz}=w_{iz}`$. Each successful site has exactly one elected actual far hit, since the least speed giving the center has the widest interval. Distinct active $`z`$ on a line give distinct actual centers, since they lie within $`Q/N`$ of the phase and cannot differ by a nonzero multiple of $`s_i`$.

At two heavy sites on distinct lines

```math
\mathbb E_j Z_{iz} Z_{i'z'}\ge
  w_{iz} w_{i'z'}-\epsilon_P,\qquad
\epsilon_P=P^{-11}+\sum_{p>P}p^{-2}=o(1).
```

Indeed the same coordinate proof as [the estimate (H3)](../period-two/overlap.md#2-a-single-direction) applies. Replace shared prime coordinates of $`j`$ by independent copies one at a time.

With the other coordinates fixed, each request is constant or supported on one residue class modulo $`p`$ for $`p>P`$, or modulo a power greater than $`P^6`$ otherwise, by (3) and preparation. The increase on making that coordinate independent is thus at most $`p^{-2}`$ or $`P^{-12}`$ respectively.

## 3. Suppressing same-center overlaps

Define a *far test* on an elected actual far hit. Require its site to be heavy and require no active core hit at that same actual center. Its expected count on line $`i`$ lies between $`\mathbb E F_i`$ and

```math
\mathbb E F_i+O(|U_i||V_i|/N^2),
```

where $`U_i,V_i`$ are the core and selected far lists of that line. Indeed $`F_i`$ is the conditional expected heavy count when the entire line is excluded on $`Y_i=1`$. A difference requires a core and a far hit at distinct actual centers on the same line. Use the [distinct-center bound](../torus-lines/packing.md#4-all-speed-scales) on $`T_i`$. Summed over lines the error is $`o(1)`$ since $`\max_i |U_i|=o(N)`$. The core elected count has mean $`c_i+O(|U_i|^2/N^2)`$ on each line by the same bound.

These far tests can be used in [the three-list comparison](angular-line.md), with their own means on the right. To check this, at a fixed actual center $`h/v`$ the denominator of the projected site is $`v/\gcd(v,s_i h)`$, and the displacement is $`s_i|T_i-h/v|`$. The weight $`w_{iz}`$ depends only on this denominator and displacement. It is nonincreasing in the displacement. The longest core interval at that actual center depends only on $`\gcd(h,v)`$. Thus after the election these tests depend on that gcd and on $`Nv|T_i-h/v|\in[0,1]`$, and for each gcd their radial set is an interval, possibly empty.

Round the radial interval outwards to a fixed mesh of step $`1/J`$. This adds $`O(1/J)`$ to the sum of the means. Split by the finitely many resulting intervals per role, giving ordinary gcd masks, with separate applications of the comparison to each choice of intervals. A fixed radial shell in place of a centered interval is allowed directly in its proof. The central estimate still tests only for a hit, while the function $`w(s)`$ of signed error levels there is a bounded signed sum of the centered-box functions by inclusion-exclusion. Only this unmasked kernel is differenced, so its integral uses the shell lengths and its support and variation bounds are unchanged up to constants. All score estimates are upper bounds for nonnegative scores. Let $`J\to\infty`$ at each fixed cutoff. This proves the assertion on far tests.

## 4. The moments

Use a joint weak limit of $`n,F`$ and denote the limiting variables by the same letters. Then

```math
\begin{aligned}
  \mathbb E n&=c,& \mathbb E(n)_2&=c^2,& \mathbb E(n)_3&\le c^3,\\
  \mathbb E F&=\mu,& \mathbb E nF&=c\mu,& \mathbb E(n)_2 F&\le c^2\mu,\\
  \mathbb E F^2&\le\mu^2+V_F,&&&\mathbb E nF^2&\le c(\mu^2+V_F).
\end{aligned} \tag{4}
```

At each occupied core direction choose one elected actual hit in fixed order. Score triples of such representatives by $`\min(1,k/(n-2))`$ for $`n\ge3`$ with fixed integer $`k\ge1`$. By §3

```math
\mathbb E(n)_2\min(k,(n-2)_+)\le c^3+o(1).
```

This proves uniform integrability of $`n^2`$ by considering $`n\ge k+2`$, and the limiting third-moment upper bound by truncation and then monotone convergence. Pairwise independence gives the first two factorial moments of $`n`$. For $`nF`$ it gives the stated expectation up to a vanishing error since $`F_iY_i=0`$ and $`\max c_i=o(1)`$. The product is uniformly integrable by the tail bound on $`n^2`$ and bounded second moments of $`F`$, first truncating $`n`$ by Cauchy and then $`F`$. This proves the equalities.

Write $`\mu_h=\lim\sum_i\mathbb E F_i`$, so $`\mu=\lim\rho+\mu_h`$. For the remaining two estimates first take the event $`n,F\le T`$ for fixed $`T`$. At fixed $`\delta`$ there are at most $`T/\delta`$ heavy sites on lines with $`Y_i=0`$ on this event. Thus triples with two core representatives and one successful heavy far site on such a line have a bounded completion cap. Give each such ordered triple score one, using the elected far hit. These hits pass the far tests, and the exact conditional success probabilities give

```math
\limsup\mathbb E\mathbf1_{n,F\le T}(n)_2\sum_i F_i
  \le c^2\mu_h
```

by the three-list comparison. The cap is fixed before passing to the limit in $`N`$. The event and the occupations are visible before choosing the uniform lift $`j`$.

Next take one core representative and two successful heavy sites on distinct lines with $`Y_i=0`$, still under the same cutoffs. Pass to a subsequence with $`D_h=\lim\sum_i(\mathbb E F_i)^2`$. By the lower bound on joint success in §2 and the comparison on the specified family of distinct directions,

```math
\limsup\mathbb E\mathbf1_{n,F\le T}\,n\sum_{i\ne j}F_i F_j
  \le c(\mu_h^2-D_h).
```

The joint error is at most $`T^3\epsilon_P/\delta^2`$ at the first limit. The subtraction on the right uses the restriction on the pair of far directions only, and §3 allows their test means to be replaced by the means of $`F_i`$ with $`o(1)`$ total error. For equal far directions, independence and $`F_iY_i=0`$ give

```math
\limsup\mathbb E\,n\sum_i F_i^2
  \le c\lim\sum_i\mathbb E F_i^2=c(V_F+D_h).
```

Adding the constant terms from $`\rho`$ by the previously proved equalities yields the two missing upper bounds of (4), first on open truncations and then by monotone convergence. All fixed-$`T`$ bounds may be taken simultaneously at integer $`T`$ by diagonalization.

By (1), $`F\ge1`$ on $`n=0`$ almost surely in the limit. Moreover $`\Pr(n=0)>0`$ by the [common-start torus theorem](../torus-lines/README.md#1-the-result), since all core directions have $`o(N)`$ labels. Now (2) and (4) give exactly the scalar contradiction of [the small-group argument §§3–4](../period-two/variance.md#3-the-scalar-constraints) at $`\beta\le91/100`$. Only upper bounds on $`\mathbb E F^2`$ and $`\mathbb E nF^2`$ are used there, and the contradiction remains unchanged if $`V_F`$ is the limiting prelimit variance, as it is here.
