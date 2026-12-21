# Small near groups with a positive fraction of outside speeds

[Main results and proof index](README.md)

Let $`V\subset[1,N^C]`$ be a set of at most $`N`$ distinct speeds, $`C`$ fixed. Use the near criterion $`\|v\theta\|\le 1/(NX)`$ with $`X\to\infty`$ arbitrarily slowly, and let $`X_0=\min(X,\log N)`$. Use real rational approximants throughout. Write

```math
\mathcal A=\{r\in\mathbb Q:\ \exists v\in V,\
\operatorname{den}(vr)\le X_0^{1/100},\
|v(\theta-r)|\le 1/(N X_0^{1/2})\}.
```

Put

```math
D_N=\max_{1\le m\le N^{20(C+2)}}\tau(m),\qquad
L_N=(1+\log N)D_N=N^{o(1)},
```

where $`\tau`$ counts positive divisors. Suppose

```math
|\mathcal A|=o(N/L_N^4),
  \qquad
\max_{r\in\mathcal A}
\#\{v\in V:\ \operatorname{den}(vr)\le X_0^{1/100},\
|v(\theta-r)|\le 1/(N X_0^{1/2})\}=o(N). \tag{1}
```

The following two assertions hold.

1. If at most $`(11/25+o(1))N`$ speeds are not near, the measure of times missed by all the tests $`\|vt\|\le1/N`$ is bounded below away from zero.
2. The same conclusion holds with $`(91/200+o(1))N`$ speeds not near, if also

```math
\#\{r\in\mathbb Q:\ \exists v\in V,\
\operatorname{den}(vr)\le N^{1/10},\
|v(\theta-r)|\le 1/(N X_0^{1/2})\}=o(N/L_N^2). \tag{2}
```

Under (2) one can drop the direction count in (1), retaining the $`o(N)`$ bound on each group there. In particular a bound of $`N^{1-\delta}`$ with any fixed $`\delta>0`$ suffices in the respective direction counts.

In (2) a direction outside $`\mathcal A`$ can carry a positive fraction of all the speeds. In the first assertion there is no restriction on their number outside $`\mathcal A`$.

## 1. The two counts

Suppose the missed measure tends to zero along a subsequence. Prepare the [weighted lift](lift.md#1-preparing-the-rational-directions) with $`X_0`$ in place of $`X`$. Its exceptional deletions cost $`o(1)`$. Its core includes all the near rows. Each prepared core direction $`r`$ gives $`r/D\in\mathcal A`$, because $`D\le X_0^{1/100}`$ and $`H\ge X_0^{1/2}`$. Under (2), all prepared grouped directions together number $`o(N/L_N^2)`$, since their original denominators are bounded by $`D N^{1/20}\le N^{1/10}`$.

Index the union of core and grouped far directions by $`i`$, writing $`r_i=p_i/s_i`$ reduced. Use the primitive phases $`u_i=s_i t+p_i x`$ of the lift on the uniform two-torus. Distinct phases are pairwise independent. Let $`Y_i`$ be the indicator of at least one core hit on direction $`i`$, a function of $`u_i`$ alone. Write

```math
n=\sum_i Y_i,\quad c_i=\mathbb E Y_i,\quad c=\sum_i c_i,\quad
\beta=\frac{2}{N}\#\{\text{far speeds}\}.
```

Thus $`c+\beta\le2`$, $`\max_i c_i=o(1)`$ by (1), and $`\beta\le b+o(1)`$ with $`b=22/25`$ or $`91/100`$ respectively.

Use exactly the projected profiles $`M_i`$ and the constant $`\mu_0`$ of [the lift §2](lift.md#2-the-necessary-inequality), before any group replacements, and put

```math
F_i=(1-Y_i)M_i,\qquad F=\mu_0+\sum_i F_i,\qquad
\mu=\mathbb E F,\qquad V_F=\operatorname{Var}F.
```

The factors $`1-Y_i`$ leave $`F`$ unchanged on $`n=0`$. Hence

```math
\mathbb E\big[\mathbf1_{n=0}(1-F)_+\big]=o(1). \tag{3}
```

Let $`m_{iz}`$ be the weights of $`M_i`$ at projected centers $`z`$, so that $`M_i=\sum_z m_{iz}`$. The [cyclic comparison §3](cyclic.md#3-the-full-approximation) gives

```math
\sum_i \operatorname{Var} M_i
  =\sum_{i,z}\int m_{iz}^2+o(1)\le2+o(1).
```

In particular $`\sum_i\int M_i^2=O(1)`$. Thus $`\max_i\int Y_i M_i=o(1)`$ by Cauchy and (1). Since the decrease in the sum of the squares of the means is bounded by $`2\max_i(\int Y_i M_i)\sum_i\int M_i`$, pairwise independence shows

```math
V_F\le\sum_{i,z}\int m_{iz}^2+o(1).
```

The [cost bound at a projected center](lift.md#3-cost-at-a-projected-center) now yields, for $`0\le t\le2/5`$,

```math
\beta\ge \alpha_t\mu+\lambda_t V_F-o(1),\qquad
\alpha_t=1-t^2/3-t^3/2,\qquad
\lambda_t=1/2+2t/3+3t^2/4. \tag{4}
```

Indeed $`\beta+o(1)\ge\mu_0+\sum_{i,z}\int-\log(1-m_{iz})`$. The quotient $`-\log(1-m)/m`$ dominates $`1+m/2+m^2/3+m^3/4`$, which dominates its tangent $`\alpha_t+\lambda_t m`$ at $`m=t`$ for $`m\ge0`$. Use $`0<\alpha_t\le1`$ and $`\mu\le\mu_0+\sum_i\int M_i`$.

## 2. Mixed moments

For $`(n)_j=n(n-1)\cdots(n-j+1)`$ we have

```math
\begin{aligned}
  \mathbb E(n)_2&=c^2+o(1),&
  \mathbb E(n)_3&\le c^3+o(1),\\
  \mathbb E nF&=c\mu+o(1),&
  \mathbb E (n)_2 F&\le c^2\mu+o(1).
\end{aligned}\tag{5}
```

Under (2) we also have

```math
\mathbb E nF^2\le c(\mu^2+V_F)+o(1). \tag{6}
```

The equalities in (5) follow by pairwise independence, $`Y_i F_i=0`$ and $`\max c_i=o(1)`$.

For triples on distinct directions first bound each $`Y_i`$ by the corresponding retained count $`C_i`$. In primitive coordinates $`u_i`$ the core speeds are the integers $`a=v/s_i`$, with phase radius $`1/N`$. Retain the least such speed at each center within that direction. Then

```math
\sum_i\int(C_i-Y_i)=o(1),\qquad
\sum_i\|C_i\|_2^2=O(1).
```

Indeed the loss between a retained count and its indicator is at most half the second factorial moment. These moments sum to $`o(1)`$ by the [distinct-center overlap bound](../torus-lines/packing.md#4-all-speed-scales) of $`4/N^2`$ per pair and the $`o(N)`$ size bound of (1).

Use Fourier series in the primitive coordinates and truncate to $`|h|\le R=N^{8(C+2)}`$. On this range

```math
|\widehat C_i(h)|\ll_C D_N(1+\log N)^2/N
  \qquad(0<|h|\le R).
```

For a given $`a`$ the retained center numerators are a union of gcd classes. The corresponding exponential sum is bounded by $`\sum_{d\mid a}\gcd(d,h)`$ using the prime-power formula for Ramanujan sums. Multiply by the interval length $`2/(Na)`$ and sum, using

```math
\sum_{a\le N^C}\frac1a\sum_{d\mid a}\gcd(d,h)
  \le (1+C\log N)\sum_{d\le N^C}\frac{\gcd(d,h)}d
  \le (1+C\log N)^2\tau(|h|).
```

All the $`C_i,F_i`$ have supremum at most $`N`$ and variation $`O(N^{C+2})`$, by counting the endpoints of the original intervals and using the product rule for variation. The cutoff hence costs $`O(N^{C+2}/\sqrt R)`$ per factor in $`L^2`$. Truncated supremum norms are $`O_C(N\log N)`$ by the Dirichlet kernel bound. Thus summing the truncation errors over at most $`N^3`$ triples costs $`o(1)`$.

On three distinct directions write $`P_i=(s_i,p_i)`$ for the primitive vectors. A nonconstant product of Fourier modes contributing to the integral requires

```math
hP_i+jP_a+kP_b=0,\qquad hjk\ne0.
```

At fixed $`(i,h)`$, if the two other directions range over a common pool of $`K`$ possibilities, there are at most $`4K D_N`$ solutions. Order them so $`s_a\ge s_b`$. For each $`a`$ the nonzero signed determinant $`\det(P_a,P_b)`$ divides $`h\det(P_a,P_i)`$. The latter has magnitude at most $`N^{20(C+2)}`$ since the $`s_i`$ are at most $`N^{C+1/20}`$ and the rational differences are bounded by one. Thus there are at most $`2D_N`$ signed choices. Any one determines $`s_b`$ modulo $`s_a`$ because $`\gcd(s_a,p_a)=1`$. As $`1\le s_b\le s_a`$, it determines $`P_b`$ exactly, hence also $`j,k`$. This proves the count.

Write $`K_0`$ for the number of core directions, $`K`$ for the number of all grouped directions. Take the coefficient supremum on one $`C_i`$ factor and use Cauchy on the other two coefficients over all tuples. By the preceding multiplicities and the bounded sums of squared norms of both families, the total absolute errors from nonconstant modes are

```math
O_C\!\left(\frac{L_N^2}{N}\right)
\begin{cases}
  K_0 &\text{for three core factors},\\
  \sqrt{K_0 K} &\text{for two core factors and one far factor},\\
  K &\text{for a core factor and two far factors}.
\end{cases}
```

The first two bounds are $`o(1)`$ under (1) since $`K\le N`$. Under (2) all three bounds are $`o(1)`$, even without the count bound of (1).

The products of means in the first two estimates sum to at most the claimed right sides of (5), including the constant $`\mu_0`$ term by the pair formula. For (6) the terms where the two far indices agree are bounded by $`c\sum_i\int F_i^2`$ by independence and $`Y_iF_i=0`$. The terms with distinct far indices are bounded by $`c\sum_{i\ne j}(\int F_i)(\int F_j)+o(1)`$ by the triple estimate. Add the $`\mu_0`$ terms by (5) to obtain (6).

## 3. The scalar constraints

Take subsequential limits of $`c,\beta,\mu,V_F`$ and the probability $`p`$ of $`n=0`$, using the same symbols. Write $`x=2-c`$. Then $`0\le\mu\le\beta\le x`$, and $`x>0`$. Indeed if $`\beta=0`$ in the limit, (3) gives $`p=0`$. This contradicts [the torus avoidance theorem](../torus-lines/README.md#1-the-result), applied to the lifted core with centered strips and maximum direction size $`o(N)`$ by (1).

At positive integers $`n`$, $`(1-n)(n-3)(n-4)\le0`$, so (5) implies

```math
p\ge\frac{x(4-x+x^2)}{12}.
```

Also $`P(n)=(n-2)(n-3)/6`$ is nonnegative on all nonnegative integers, with $`P(0)=1`$. By (3) and (5),

```math
p\le\limsup\mathbb E[F P(n)]\le\mu\frac{2+x^2}{6}.
```

In particular

```math
\mu\ge g(x)=\frac{x(4-x+x^2)}{4+2x^2}. \tag{7}
```

If $`0<x\le1/5`$, we have $`p\ge x/4`$ and $`\mu\le1/5`$. Thus (3) gives $`V_F\ge p(1-\mu)^2\ge 4x/25`$. But (4) at $`t=0`$ gives $`V_F\le2(x-g(x))\le3x^2/5`$, a contradiction.

## 4. Two explicit polynomials

Use the first row of the following table when $`\beta\le22/25`$. Under (2) we can also use the second row when $`\beta\le91/100`$ and $`x\ge4/5`$. This covers every remaining case, since $`\beta\le x`$.

| $`e`$ | $`x`$ at least | cap $`b`$ | $`A`$ | $`B`$ | $`C`$ | $`D`$ | $`G`$ | $`H`$ | $`J`$ |
|---|---|---|---|---|---|---|---|---|---|
| 0 | $`1/5`$ | $`22/25`$ | 3.7374 | $`-3.8701`$ | 1.3656 | $`-0.195`$ | $`-2.7374`$ | 3.4658 | $`-0.9695`$ |
| 1 | $`4/5`$ | $`91/100`$ | 4.986 | $`-5.181`$ | 1.45 | $`-0.145`$ | $`-4.986`$ | 5.868 | $`-1.15`$ |

The decimals are exact. For each row set

```math
R(n)=A+Bn+C(n)_2+D(n)_3,\qquad L(n)=G+Hn+J(n)_2.
```

For positive integers $`n`$ one has

```math
4 n^e R(n)+L(n)_+^2\le0.
```

Check $`n=1,\dots,6`$ directly. From six onward $`R`$ and $`L`$ are negative and decreasing, as seen by first and second differences. Hence $`R(n)+L(n)F-n^e F^2\le0`$ for $`n\ge1`$ and $`F\ge0`$. When $`n=0`$ take $`n^0=1`$. In this case the polynomial in $`F`$ is decreasing for $`F\ge0`$ and vanishes at one.

Taking expectations and using (3), (5) and for $`e=1`$ also (6) therefore gives

```math
0\ge A+Bc+Cc^2+Dc^3+(G+Hc+Jc^2)\mu-c^e(\mu^2+V_F). \tag{8}
```

We now check that the right side is strictly positive.

Write $`y=\min(b,x)`$. Then $`2y/3\le\mu\le y`$ by (7), since $`g(x)\ge2x/3`$ for $`x\le1`$ and $`g(x)\ge2/3`$ for $`x\ge1`$. The latter follows by factoring $`3x(4-x+x^2)-2(4+2x^2)=(x-1)(3x^2-4x+8)`$. Use (4) to bound

```math
V_F\le (y-\alpha_t\mu)/\lambda_t.
```

Choose $`t=0.4,0.25,0.14,0.09,0`$ on the respective closed intervals for $`\mu/y`$ with consecutive endpoints $`2/3,0.82,0.89,0.94,0.98,1`$. After the variance substitution the lower bound in (8) is concave in $`\mu`$ on each interval. At any endpoint $`\mu/y`$ it is a cubic in $`x`$ on each side of $`x=b`$, using $`c=2-x`$.

All four degree-three Bernstein coefficients on each such $`x`$ interval are positive. The minima over the 80 coefficients for each row are $`1068012961/2211230468750`$ and $`37139700211/11400625000000`$ respectively. The [exact arithmetic check](check_variance.py) evaluates the cubics at relative positions $`0,1/3,2/3,1`$ and converts to Bernstein coefficients. Since the Bernstein basis on $`[0,1]`$ consists of nonnegative functions summing to one, this proves strict positivity. It contradicts (8), proving the assertions.
