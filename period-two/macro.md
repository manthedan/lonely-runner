# Allowing large noncore groups at $`12/25`$

[Main results and proof index](README.md)

Under the hypotheses of [the $`17/36`$ result](scalar.md), the conclusion holds with $`12/25`$ in place of $`17/36`$. Thus we need the direction count in (2) of [Small near groups](variance.md) and the individual $`o(N)`$ size bound on the groups in (1) there. The other groups in (2) can have positive limiting proportions.

We extend [the argument counting large centers as hits](threshold.md). There are two issues in a large direction. Several large centers might occur together, and the remaining weights in that direction need not be independent of their occurrence. We bound the first error by promoting only the largest weights up to a fixed count budget. For the second, we fill in the remaining weight on a hit by its conditional mean off the hit.

## 1. Selecting the large centers

Suppose towards a contradiction that the missed measure tends to zero. Use the preparation and notation of [the $`17/36`$ result](scalar.md), including [the heavy centers](profiles.md), $`\beta`$ and $`B=1-\rho`$. Write

```math
b=24/25,\quad d=1/25,\quad \theta=1-\beta,\quad u=1/B.
```

Here $`\theta`$ denotes a mass parameter only. In subsequential limits we have $`d\le\theta\le1/18`$ by the proof of the $`17/36`$ result. In fact that proof uses just the upper bound on the prepared far mass. We also have $`1\le u\le1/\theta`$ in the limit.

Order the heavy centers by $`t=w/B`$, largest first, using smaller radial distance from the respective center to break ties. Select from $`t\ge4/5`$ up to an expected count $`H`$ of $`1/10`$. More explicitly, if the expected count of all such centers exceeds $`1/10`$, impose a common threshold in $`t`$ and, on the level of equality, a common cutoff in radial distance to obtain expected count $`1/10`$. This is possible by continuity of the expected count on a tie as the radial cutoff varies. Each event at a center remains an interval with radius depending only on the reduced denominator on that direction.

Let $`K_i`$ count the selected centers in direction $`i`$, $`h_i=\mathbb E K_i`$, so $`H=\sum_i h_i\le1/10`$. On every remaining heavy center set

```math
z=
\begin{cases}
  t-Bt^2(1-t)(1+Bt^2/2),&t\le1,\\
  1,&t\ge1.
\end{cases}
```

Let $`W_i`$ sum these weights in direction $`i`$ and put

```math
S_i=\mathbb E W_i,\qquad S=\sum_i S_i,\qquad v=\mathbb E\sum z^2.
```

Let $`Y_i`$ indicate either a core hit or $`K_i>0`$, with $`c_i=\mathbb E Y_i`$. Since the largest core group is $`o(N)`$, we have $`c_i\le h_i+o(1)\le1/10+o(1)`$ uniformly. Put

```math
\mu_i=\mathbb E[W_i\mid Y_i=0],\quad
Z_i=(1-Y_i)W_i+Y_i\mu_i,\quad Z=\sum_i Z_i,\quad
s=\mathbb E Z=\sum_i\mu_i,\quad V=\operatorname{Var}Z.
```

Write $`n=\sum_iY_i`$, adding independent Bernoulli indicators with individual means at most $`1/N`$ so that

```math
c=\mathbb E n=2-\beta+H=1+\theta+H.
```

This is possible by the union bound, and the added indices have no weights. They are used only to simplify the scalar estimates.

We have

```math
\mathbb E[\mathbf1_{n=0}(1-Z)_+]=o(1). \tag{1}
```

Indeed on $`n=0`$ there is no selected center. If some $`t\ge1`$, its weight already suffices. Otherwise use the proof of [the counting argument §1](threshold.md#1-two-parts-of-the-profiles), where inequality (3) and the resulting bounds apply throughout $`0\le t\le1`$.

## 2. Variance after filling in on hits

First, the variance rule (2) of [the profile estimates](profiles.md) applies also to signed multipliers, including

```math
\sum_i\operatorname{Var}(W_i-l_i K_i)
  \le v+\sum_i l_i^2 h_i+o(1) \tag{2}
```

for any uniformly bounded real $`l_i`$. We give details of the extension.

* For nonnegative multipliers, the proof there only uses a uniform bound on their size and their variation in radial distance, and dependence on the numerator through its gcd class at fixed distance. Thus it allows dependence on the direction and the stated radial tie cutoff. Both $`z/w`$ and $`1/w`$ on the selected portion, extended by zero outside their respective portions, satisfy these requirements. For $`z/w`$ this uses bounded $`1/B`$, and for $`1/w`$ the restriction $`w\ge4B/5`$.
* For multiplier one we have equality up to $`o(1)`$ in the variance rule on all the chosen rows, before passing to heavy centers. For a single direction this is the equality following (7) of [the cyclic comparison §3](cyclic.md#3-the-full-approximation), applied with the winning masks within its sublist. Each such sublist retains the far and gap hypotheses of that comparison. This proves equality for any bounded number of directions. On directions with at most $`\eta N`$ rows the deficit in the sum is at most $`O(\eta)`$, since the same-center terms occur in full in the second moments and the sum of squared means is $`O(\eta)`$. Let $`\eta\downarrow0`$.
* For a signed multiplier $`g`$, apply the upper bound to $`M+g`$ and $`M-g`$ with a common constant $`M\ge\sup|g|`$. Sum and subtract twice the equality for $`M`$. For (2), selected and remaining weights have disjoint supports at a given center, so there is no cross term in the sum of individual squares.

For any fixed bounded nonnegative $`\alpha`$, we obtain

```math
V+\alpha(s-S)\le v+\alpha^2 H^2/(4(1-H))+o(1). \tag{3}
```

To see this fix $`\eta>0`$. Call a direction large if it has at least $`\eta N`$ grouped rows. Set $`l_i=\alpha/2`$ on the large directions and $`l_i=0`$ elsewhere.

On $`Y_i=0`$ the count $`K_i`$ vanishes. By conditional variance, for $`c_i>0`$,

```math
\operatorname{Var}(W_i-l_iK_i)
  \ge \operatorname{Var} Z_i+
  \frac{1-c_i}{c_i}(\mu_i-S_i+l_i h_i)^2.
```

Indeed $`\operatorname{Var} Z_i=(1-c_i)\operatorname{Var}(W_i\mid Y_i=0)`$, and the second term is the variance of the two conditional means. At $`c_i=0`$ use zero for that term.

On large directions we may therefore add $`\alpha(\mu_i-S_i)`$ to $`\operatorname{Var}Z_i`$ at the cost, above $`\operatorname{Var}(W_i-l_i K_i)`$, of at most

```math
\alpha^2 c_i/(4(1-c_i))-\alpha l_i h_i
```

by completing a square. Including the $`l_i^2 h_i`$ from (2) gives $`\alpha^2(c_i/(1-c_i)-h_i)/4`$. There are boundedly many large directions for fixed $`\eta`$, and $`c_i\le h_i+o(1)`$, so the sum of these costs is at most

```math
\frac{\alpha^2}{4}\sum_i\frac{h_i^2}{1-h_i}+o(1)
  \le \frac{\alpha^2 H^2}{4(1-H)}+o(1).
```

On the other directions $`c_i=O(\eta)`$ by the threshold and the group sizes. Thus $`\mu_i-S_i\le c_i\mu_i`$ sums to at most $`O(\eta)`$ since $`\sum\mu_i=O(1)`$. Also $`\operatorname{Var} Z_i\le\operatorname{Var}W_i`$ there. Use pairwise independence to sum and let $`\eta\downarrow0`$ in (2). This proves (3), also for bounded varying $`\alpha`$.

## 3. Mixed moments

Take subsequential limits of all scalar parameters, including $`Q=\sum_i c_i^2`$. Thus $`0\le Q\le H^2`$ since the core and added indicators have uniformly vanishing means. Write $`\delta=H^2/2`$. The following relations hold in the limit, interpreting upper bounds on moments as bounds on limsups.

```math
\begin{aligned}
  \mathbb E(n)_2 &= c^2-Q,&\qquad
  \mathbb E(n)_3 &\le c^3-3cQ+2H Q+\delta H^2,\\
  \mathbb E nZ &=cs,&
  \mathbb E(n)_2Z &\le(c^2-Q+\delta H)s,\\
  &&\mathbb E nZ^2&\le c(s^2+V)+\delta s^2.
\end{aligned} \tag{4}
```

The equalities follow by pairwise independence and $`\mathbb E Y_i Z_i=c_i\mu_i`$.

For the other bounds use $`C_i`$ counting one interval per center for the union of the core and the selected-center events in direction $`i`$, as in [the counting argument §2](threshold.md#2-mixed-moments-with-the-enlarged-hit-indicators). Then

```math
d_i=\mathbb E(C_i-Y_i)\ge0,\qquad
\sum_i d_i\le \tfrac12\sum_i\mathbb E(C_i)_2\le H^2/2+o(1). \tag{5}
```

Indeed $`\sum_i\mathbb E(K_i)_2\le \sum_i h_i^2+o(1)`$ by the variance rule for the selected counts. The extra distinct-center pairs involving a core label cost $`o(1)`$ in all by the $`O(1/N^2)`$ bound per pair in that same section and the individual core group bound. Moreover the sum of $`d_i`$ on directions of fewer than $`\eta N`$ rows is $`O(\eta)`$ by the distinct-center bound. For added independent indicators take $`C_i=Y_i`$.

The Fourier estimate of the cited section applies to $`C_i`$ unchanged. The radial cutoff in ties respects denominator classes and only decreases the radius bound. Also $`\sum_i\int C_i^2=O(1)`$ by (5), and $`\sum_i\int Z_i^2=O(1)`$ by (3) with $`\alpha=0`$ and pairwise independence. All functions at actual directions have polynomial variation as before. In a sum of products over distinct directions, majorize one $`Y_i`$ factor by $`C_i`$. By [the Fourier argument of Small near groups](variance.md#2-mixed-moments) we can replace expectations in the resulting sum by products of means at total error $`o(1)`$. This uses the Fourier coefficient bound only on the chosen $`C_i`$. The error estimate sums absolute values, so the chosen position can depend on the tuple of directions, by separating its at most three choices. Products with an added independent indicator factor exactly.

The added cost in products of means is $`d_i`$ times the two other means. Whenever possible choose the $`Y_i`$ from a direction with fewer than $`\eta N`$ rows, costing $`O(\eta)`$ in all. Otherwise every $`Y`$ factor is on a large direction. On these the sum of the $`c_i`$ is at most $`H+o(1)`$ for fixed $`\eta`$ by the core size bound. Choosing the first $`Y`$ factor in such tuples therefore costs at most $`\delta H^2`$, $`\delta Hs`$, $`\delta s^2`$ respectively in the limit, according as there are three, two or one $`Y`$ factors. Let $`\eta\downarrow0`$.

For $`(n)_3`$ the sum of products of means on distinct indices is $`c^3-3cQ+2\sum_i c_i^3`$ and $`\sum_i c_i^3\le H Q+o(1)`$. In $`(n)_2 Z`$ the coincident-index terms factor exactly since $`\mathbb E Y_i Z_i=c_i\mu_i`$. In $`nZ^2`$ they are bounded by the corresponding independent contributions since also $`\mathbb E Y_i Z_i^2=c_i\mu_i^2\le c_i\mathbb E Z_i^2`$. This proves (4).

## 4. Cost and variance bounds

Separate three cases according to the selection in §1. Pass to a subsequence in one case.

| Case | Condition | $`\alpha`$ | $`\chi`$ |
|---|---|---|---|
| I | all $`t\ge4/5`$ selected | $`\max(10u/7-1,2u/3)`$ | $`(1-du)/b`$ |
| II | truncated at $`t\le9/10`$ | $`5u/3-1`$ | $`(1-du)/b`$ |
| III | truncated at $`t>9/10`$ | $`2u-4/3`$ | $`1.21-.05u`$ |

Cases II and III have $`H=1/10`$. In each row

```math
-\log(1-w)/B\ge
\begin{cases}
  \chi,&\text{selected},\\
  z+z^2/\alpha,&\text{remaining heavy}.
\end{cases} \tag{6}
```

Case I is exactly [the counting argument §3](threshold.md#3-cost). For the remaining weights in case II the same proof reduces to nonnegativity of

```math
(5/3-B)(1+q h)-q(1-Bt h)^2,\quad
q=2-4Bt/3,\qquad h=(1-t)(1+Bt^2/2)
```

on $`0\le B\le1`$, $`0\le t\le9/10`$. The Bernstein coefficients in bidegree $`(5,9)`$ on this rectangle are all nonnegative by the [rational check](check_macro.py).

In case III the remaining weights are bounded by the transformed weights of [the $`17/36`$ result](scalar.md), so its inequality (2) gives the lower bound. On the selected part use $`-\log(1-w)\ge w+w^2/(2-4w/3)`$ at $`w=.9B`$. After division by $`B`$ this gives at least $`.9+.405/(u-.6)\ge1.21-.05u`$ by a quadratic with negative discriminant.

Sum (6), apply the profile cost bound, and use (3). This gives

```math
V\le \alpha(1-\theta u-\chi H-s)+e\alpha^2,\qquad
e=H^2/(4\cdot .9). \tag{7}
```

Put $`P-D_0 u=1-\theta u-\chi H`$ as affine functions of $`u`$. Thus $`(P,D_0)=(1-H/b,\theta-dH/b)`$ in I and II, and $`(1-1.21H,\theta-.05H)`$ in III. In every case $`D_0\ge.035`$, $`P-D_0\le b-H`$, and $`\alpha\le 2u`$. By (7),

```math
s\le P-D_0u+e\alpha\le P-D_0+2e\le b-.9H.
```

Here $`u\ge1`$, $`2e\le H/18`$, and $`\alpha>0`$. Write $`s=r(b-.9H)`$ with $`0\le r\le1`$.

For fixed $`r`$ we give explicit upper bounds for $`V`$. When $`\alpha=a u-k`$ is the first alternative in I or the indicated expression in II or III, maximize the right side of (7) over real $`\alpha`$, obtaining

```math
U=\frac{(P-s-kD_0/a)^2}{4(D_0/a-e)}. \tag{8}
```

The denominator is positive. For the second alternative in I we have $`1\le u\le21/16`$. Write $`w_0=D_0-2e/3>0`$. The right side of (7) is $`(2/3)u(P-s-w_0 u)`$. Its tangent at one is an upper bound. Thus in I replace $`U`$ by the maximum of (8) and

```math
\tfrac23(P-s-w_0),\qquad
\tfrac78(P-s-2w_0)+\tfrac23 w_0.
```

Use these upper bounds only at the endpoints $`d,1/18`$ of the $`\theta`$ interval and, in I, the endpoints $`0,1/10`$ of the $`H`$ interval. Let $`\widehat U`$ be their linear or bilinear interpolation. Then $`V\le\widehat U`$ throughout. Indeed, for fixed $`r,u`$ the right side of (7) is convex separately in $`\theta`$ and $`H`$, so is bounded by interpolation from these endpoints. The maximizations giving the bounds there used no relationship between $`u`$ and $`\theta`$ beyond $`u\ge1`$. Also $`\widehat U`$ is convex in $`r`$.

## 5. Exact certificate

Use the same polynomials as in [the counting argument §5](threshold.md#5-the-remaining-scalar-inequality),

```math
R(n)=A+B_1 n+C(n)_2+D(n)_3,\qquad
L(n)=-A+H_1 n+J(n)_2.
```

Use the first six rows of that table on $`[.77,1]`$, shortening the first interval to $`[.77,.8]`$. For the rest use these two additional rows.

| $`r`$ | $`A`$ | $`B_1`$ | $`C`$ | $`D`$ | $`H_1`$ | $`J`$ |
|---|---|---|---|---|---|---|
| $`[0,.70]`$ | $`100`$ | $`-100.01`$ | $`41.64873`$ | $`-8.32437`$ | $`77.95827`$ | $`-22.17856`$ |
| $`[.70,.77]`$ | $`20.64326`$ | $`-20.644`$ | $`7.99599`$ | $`-1.41759`$ | $`18.30608`$ | $`-4.93444`$ |

Every row has $`4nR(n)+L(n)_+^2\le0`$ on positive integers, checked through sixteen and by first and second differences thereafter. By (1) the limiting upper expectation of $`R(n)+L(n)Z-nZ^2`$ is nonpositive. Therefore (4) and $`V\le\widehat U`$ imply

```math
\begin{aligned}
  0\ge{}& A(1-s)+B_1 c+C(c^2-Q)
    +D(c^3-3cQ+2H Q+\delta H^2)\\
  &+H_1 c s+J(c^2-Q+\delta H)s-c(s^2+\widehat U)-\delta s^2.
\end{aligned}
```

The right side is affine in $`Q\in[0,H^2]`$ and concave in $`r`$ on each row. At their endpoints it is polynomial of degree at most four in $`H`$ and three in $`\theta`$. Cases II and III use $`H=1/10`$. The [exact arithmetic check](check_macro.py) evaluates all 896 Bernstein coefficients by solving the interpolation systems over the rationals on the indicated intervals. Their minimum is $`711296030951/530000000000000>0`$. Products of the one-variable Bernstein bases are nonnegative and sum to one on the rectangle. This contradicts the preceding inequality and proves the result.
