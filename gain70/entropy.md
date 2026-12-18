# The Euler product and final contradiction

[Statement and proof map](README.md)

Continue with (H5) and (H8) in [high](high.md). We work along an almost-cover sequence. The parameter rectangles and their fixed parameters form a finite list, so pass to a subsequence in one rectangle. The error terms below are uniform in the remaining choices.

## 1. Summing over distinct integers

In (H8) include (M) from [the median estimate](median.md), wherever specified there. Take a subsequence on which $`s\to s_*>0`$, using (H5). Choose $`Z`$ and $`a(x)`$ as in [(R3)](ratios.md#2-averaging-over-reference-positions) at $`s_*`$ with the density specified below. For each reference position $`y`$ use

```math
W_{*,y}(x)=a(x)^{u_*} W(x)\exp\left(-q_*T\Delta_*(x,y)/\kappa\right).
```


Allow $`\theta_p\in\mathbb R`$ fixed for $`p\le P_s`$, and $`0\le\theta_p=O(\log p)`$ for larger primes. For independent random variables $`\nu_p`$ with laws $`\Pr(\nu_p=j)=(1-1/p)p^{-j}`$ put

```math
V(x)=\sum_{p\le P_s}\widetilde H_{p,\nu_p}(x).
```

By [the periodic majorant](spectrum.md), for every real $`b`$ we have

```math
\mathbb E(b+V(x))_+\le e^{b-1}Y_*(x).
```

Use the upper bound $`Y_*`$ from that chapter with [the uniform factors](median.md#2-a-uniform-local-factor) for primes using (M), and use the density $`W(x)Y_*(x)`$ in (R3). It is integrable since $`d_0>1`$ and (H3) gives convergent geometric tails. Thus we may require

```math
\int_{4/3}^\infty W_{*,y}(x)Y_*(x)\,dx\le Za(y).
```

For $`p>P_s`$ the exponential moment of $`\widetilde H_{p,\nu_p}`$ is independent of position. Summation gives

```math
V_p=1+\frac{B_p e^{\theta_p}-1}{p},\qquad
B_p=1+\frac{(p^{\gamma\alpha_p}-1)p^{-d_p^*}}{1-p^{\gamma\alpha_p-1}}.
```

For integers $`u`$ use the truncated valuations $`\nu_p(u)`$ in [high](high.md). Put

```math
F_u(x)=W_{*,y}(x)\exp\left(\sum_{p\le D_N}
  \widetilde H_{p,\nu_p(u)}(x)\right).
```

For any $`c_*>0`$ bounded away from zero,

```math
\frac1N\sum_{u>4N/3}\log_+(F_u(u/N)/c_*)
  \le\frac{Za(y)}{e c_*}\prod_{P_s<p\le D_N} V_p+o(1). \tag{E0}
```

Indeed let $`M_N=\operatorname{lcm}(1,\ldots,D_N)`$, so $`M_N\le\exp(O(D_N\log D_N))=N^{o(1)}`$. On each residue class modulo $`M_N`$ the truncated valuations are fixed. The function $`\log_+(F_u(x)/c_*)`$ is bounded by $`N^{o(1)}`$, since each prime contributes $`O(1+\log D_N)`$ and $`W`$ is bounded. It is nonincreasing between a bounded number of breakpoints. Split at $`x_0`$, $`2P_s-2`$, the bins of $`r`$, the finitely many boundaries of the ratio discount for the given $`y`$, the jumps of $`a`$, and the possible prime steps at $`0.74p,2p^{\nu_p(u)},4p^{\nu_p(u)}`$ for each small prime with fixed positive valuation. At median primes choose $`C_p`$ among the costs actually present, or take $`A_{p1}`$ for zero mass. Its size is $`O(1+\log D_N)`$. On the resulting intervals $`B`$ is nondecreasing. The far tail is integrable. Thus the sum on this class divided by $`N`$ is its integral divided by $`M_N`$ with error $`N^{-1+o(1)}`$ by left and right sums, handling endpoints separately.

Sum over classes and use the Chinese remainder theorem. The valuation laws are the independent ones above, capped at the truncation exponents. Extending them to all $`j`$ before applying the majorant can only increase the positive logarithm, since $`\widetilde H_{pj}`$ is nondecreasing for $`j\ge1`$. This comparison requires no sign condition at $`j=1`$. Now condition on the valuations for $`p>P_s`$ and take

```math
b=\log(W_{*,y}(x)/c_*)+\sum_{P_s<p\le D_N}
\widetilde H_{p,\nu_p}(x).
```

Apply the majorant and then average these larger primes to get (E0).

Choose $`c_*=Za(y)\prod_{P_s<p\le D_N} V_p/(es)`$, bounded below since $`V_p\ge1`$ and $`s\le1`$. By distinctness of the selected integers and $`0\le w_u\le1`$ we have

```math
\begin{aligned}
  \frac1N\sum_{u\in S}w_u\log F_u(u/N)
  &\le s\log c_*+\frac1N\sum_{u>4N/3}\log_+(F_u(u/N)/c_*)\\
  &\le s\log(Z/s)+s\log a(y)+s\sum_{P_s<p\le D_N}\log V_p+o(1).
\end{aligned}
```

Average this inequality over $`y`$ with law $`\mathcal A`$ in [the ratio bound](ratios.md#2-averaging-over-reference-positions). The average of $`s\log a(y)`$ on the right is at most the term $`u_*\int\log a\,d\sigma`$ on the left. The other new term on the left averages to

```math
-\frac{q_*T}{\kappa}\iint\Delta_*(x,y)\,d\sigma(x)d\mathcal A(y)
  \ge -T\left(m^2-\lambda m-\mathcal D/\kappa-b_0+\Xi_{\mathrm{raw}}\right)-o(1).
```

The errors are uniform in $`y`$ since the number of breakpoints is bounded and $`a`$ is bounded above and away from zero. Consequently (H8) and (H5), with the improvement (H9), imply

```math
Tb_0+T\mathcal P\le s\left(\log(Z/s)-T\lambda\right)+\sum_{p\le P_s}R_p^*
  +\sum_{P_s<p\le D_N} U_p(s,q_p,\theta_p)+o(1), \tag{E1}
```

where $`U_p(s,q,\theta)=G_{p1}q^2-\theta q+s\log(1+(B_p e^\theta-1)/p)`$.

## 2. Rectangles and the admissible interval

A row of [boxes.txt](boxes.txt) gives, in order,

```math
10^6J_0,\ 10^6J_1,\ 10^6\ell_0,\ 10^6\ell_1,\
1000\lambda,\ T,\ 100d_0,\ Y,\ P_s,\ 1000\tau
```

followed by $`1000\theta_p`$ and then $`1000\tau_p`$, each in increasing order of primes $`p\le P_s`$ whenever the upper comparison is needed. The [verifier](verify.py) checks coverage of $`[0,0.07]\times[0,0.49]`$ by checking the active intervals between successive $`J`$ endpoints.

For $`\ell_0>0`$, use [(M5)](force.md) to obtain

```math
z\ge Z_*(\ell)=\mu-\ell-
  \frac{0.07107(\mu-\ell)+\eta+0.045\ell+0.0108+\Delta}{0.626\ell}.
```

This function is concave. Let $`z_0=\max(0,\min(Z_*(\ell_0),Z_*(\ell_1)))`$ for $`\ell_0>0`$, and take $`z_0=0`$ otherwise. Discard the rectangle if $`z_0>0.168400`$.

To avoid ambiguity, write $`b_p=.084171`$ for the constant $`b`$ from the prime calculation in this section. Write $`b=m^2-\lambda m-\mathcal D/\kappa`$. Put

```math
\begin{aligned}
  W(z)&=.0146\min(1,z^2/b_p^2),\quad \sigma_0=1-\tau c+.174,\\
  m&=\min(1,\mu-\ell-\tau(.140001-J)-(1-\tau c)z-W(z)),\\
  m_{\mathrm{lin}}&=\min(1,\mu-\ell-\tau(.140001-J)-\sigma_0 z),\\
  m_{\max}&=\min(1,\mu-\ell_0-\tau(.140001-J_1)).
\end{aligned}
```

Then $`m_{\mathrm{lin}}\le m\le m_{\max}`$ by the bound on deleted weight. For each main column separately bound $`b`$ from below using just this column in $`A_*`$. We check $`m_{\mathrm{lin}}>\lambda/2`$ throughout the rectangle and $`0\le z\le.168400`$. The expression is nondecreasing in $`J`$. The $`z`$ derivative of $`\mathcal D`$ with the chosen column equals

```math
-.070428+.4746(\mu-\ell-2z)-c+(P-r_0)\ell
  \le -c-.070428+.4746\mu-.9492 z,
```

since $`P-r_0\le.4504`$.

Let $`L=2m_{\max}-\lambda`$, $`D_0=(c+.070428-.4746\mu)/\kappa`$, $`D_2=.4746/\kappa`$ and $`A=D_0-\sigma_0 L`$. Set $`J=J_0`$. There are two cases.

* When $`A\ge0`$, replace $`m`$ by $`m_{\mathrm{lin}}`$ to get a lower bound. Its slopes in $`z`$ are at least $`A`$, since $`m_{\mathrm{lin}}`$ has slopes $`0`$ and $`-\sigma_0`$. Use $`z=z_0`$ in this lower bound and take loss zero. In fact we retain the additional term $`A(z-z_0)`$.
* When $`A<0`$, we verify $`z_0=0`$ and $`\ell_1\le.16`$. The decrease of $`m`$ from its value at zero is at most $`(1-\tau c)z+W(z)`$. Integrating the derivative bound for $`\mathcal D`$ gives

```math
b(z)-b(0)\ge D_1 z+D_2 z^2-L W(z),\qquad D_1=D_0-(1-\tau c)L.
```

The code checks $`D_2 b_p^2\le.0146L`$ and $`D_1+2b_pD_2\ge0`$, so this lower bound is concave through $`b_p`$ and nondecreasing thereafter. We use the value of $`b`$ at zero with loss $`\max(0,.0146L-b_p(D_1+D_2b_p))`$.

In both cases the formula used at $`z_0`$ has $`m_{\mathrm{lin}}`$ since $`m(0)=m_{\mathrm{lin}}(0)`$. The expression $`m_{\mathrm{lin}}^2-\lambda m_{\mathrm{lin}}`$ is the lesser of the values using the two branches. Minimize the two resulting quadratics separately over $`[\ell_0,\ell_1]`$ using endpoints and any interior minimum, and take the lesser answer.
Take the largest bound over the four columns, subtract the indicated loss and round down to a millionth to obtain $`b_0`$. Thus $`b\ge b_0+\max(0,A)(z-z_0)`$.

For the [ratio calculation](ratios.md) use $`H=0`$ at $`\ell_1>0.16`$. Otherwise take

```math
H=\begin{cases}
  \mu-\ell_1-z_0 & A\ge0.1m_{\max}/\kappa,\\
  \mu-\ell_1-(0.140001-J_0)/c & \text{otherwise}.
\end{cases}
```

In the first case $`H-h\le z-z_0`$ and $`s\le m_{\max}`$. In the second $`H\le h`$ since $`C_0\ge0`$. Hence $`b-b_0\ge0.1 s(H-h)_+/\kappa`$ as required.

The [core calculations](core.py) and [verifier](verify.py) check $`b_0>0`$ and use (H5) to restrict the limiting value $`s_*`$. Use the positive root of $`s^2-\lambda s=b_0`$ rounded down to a millionth for the lower endpoint and $`m_{\max}`$ rounded up to a millionth for the upper endpoint. Discard empty intervals. This exclusion does not depend on the auxiliary cost parameters. Even without (H3), the first test on the high rows with $`K\le P`$, (L2) and no extra mixed saving gives $`\mathcal D\ge-o(1)`$ since $`C_L\ge0`$. Thus $`m^2-\lambda m\ge b_0-o(1)`$, and every limit of $`m`$ belongs to the indicated interval. The verifier checks (H3) wherever (E1) is required, including the comparison for arbitrarily large primes via the common cap below.

## 3. The infinite tail

For $`p>P_0=2048`$ take the common cap $`a`$ from [caps](caps.md) evaluated at $`2048`$. Enlarging the cap increases $`B_p`$. Write $`G(x)=T+\gamma\log(x/Y)`$, so $`G(p)=G_{p1}`$. The verifier checks

```math
\begin{aligned}
  \gamma a&\le0.42,&G(P_0)&\le9\log P_0,&P_0a&\ge4,\\
  4G(P_0)/P_0+1&<\log(4/1.016),&
  aG(P_0)+1&<\log(P_0a/1.016),&8G(P_0)/P_0&<0.27.
\end{aligned}
```

They persist at larger arguments since $`G(x)/\log x=\gamma+b'_0/\log x`$ is nonincreasing and $`\gamma a<1`$. Use $`2010^{0.58}>82`$ to obtain $`B_p\le1+1.016p^{-0.58}\le1.016`$.

For $`4/p\le q\le a`$ choose $`\theta=\log(pq/(sB_p))>0`$. Then

```math
U_p(s,q,\theta)\le q\big(G(p)q+1-\log(pq/1.016)\big)\le0
```

by convexity of the factor in parentheses and the two endpoint tests. For $`0\le q\le4/p`$ take $`\theta=2G(p)q\le0.27`$. Both choices are $`O(\log p)`$ since $`s`$ is bounded below on each retained rectangle.

On $`[0,0.27]`$, $`e^\theta\le1+1.15\theta`$ by convexity and the endpoint check. [The prime tail calculation](tail.md) uses this to bound the whole sum over $`p>P_0`$ by $`0.0089`$.

## 4. Calculating the integral

The finite arithmetic in [verify.py](verify.py) uses integer intervals with unit $`1/Q=10^{-14}`$ and exact rational operations. Except for the primes using (M), for each $`p\le P_s`$ take exponents through the first $`j_*`$ for which $`p^{j_*}\ge2^{38}`$. Use the three branches of $`F_{pj}(x)`$ and the steps at $`2p^j,4p^j`$ to form the upper bounds on $`g_j`$ of [the periodic majorant](spectrum.md). On the third branch, for $`x>4p^j`$ round $`x/p^j`$ down to the largest of

```math
4,10,16,20,24,28,32,36,40,44,48,54,60,68,76,88,104,128,160,240,400,800
```

not exceeding it. Use the resulting upper price, including on the unbounded final part. This introduces additional jumps at the listed multiples of $`p^j`$. At each step the old rounded term is removed exactly from the local sums and replaced by the new rounded term.

In addition to these jumps, split at $`0.74p`$, $`i/12`$ for $`16\le i\le192`$, $`16(1.1)^i`$ for $`1\le i\le84`$, and $`x_0,2P_s-2`$. On each interval $`r`$ is constant. For each prime use the rounded upper bound on $`h`$ from the majorant, which accounts for the two deductions involving $`r`$ and $`\tau_p`$. Compute the certified bound $`Y_*`$ by (S1)–(S2), using all 128 frequencies. Use the right limit at the left endpoint for $`B`$, a lower bound on the interval. For the primes using (M), include all price jumps through the powers below $`2^{62}`$. At each such prime apply [the median estimate](median.md) using the first power at or above $`2^{62}`$ as the start of its tail. Before the ratio discount, the only remaining position dependence in the upper bound on $`W Y_*`$ is $`\exp(-d_0 L(x))`$, with primitive

```math
I(t)=\begin{cases}
  t&t\le x_0,\\
  \displaystyle\frac{x_0}{d_0-1}
  \left(d_0-(x_0/t)^{d_0-1}\right)&t>x_0.
\end{cases}
```

Use an upper bound on $`I`$ at the right endpoint and a lower bound at the left, including $`I(\infty)=x_0 d_0/(d_0-1)`$ for the last interval.

Apply the [positive vector calculation](ratios.md#3-upper-bounds-by-positive-vectors) to the resulting cell bounds. For $`\ell_1\le0.16`$ divide the admissible interval into nine equal pieces with endpoints rounded down to millionths. On each piece use one certificate with the common lower bounds on $`q_*,u_*`$ proved there. In each final comparison use the largest bound among the pieces covering that comparison, allowing either certificate at a common endpoint. For $`\ell_1>0.16`$ compute certificates at the two endpoints of the admissible interval of $`s_*`$ and its two trisection points rounded down to millionths. Interpolate linearly in $`s_*`$ as proved there, ignoring zero-length pieces. For each final piece in Section 5 use the interpolated bound at its lower endpoint. This is valid on the entire piece by the last observation in that calculation.

## 5. Remaining finite comparisons

For $`p\le P_s`$ use the fixed parameters in the rectangle. Compute the sum of the upper bounds on $`R_p^*`$, subtracting a lower bound on $`T\mathcal P`$ by (H9) with each of the four terms rounded down separately. For $`p>P_s`$ use the tail estimate beyond $`2048`$ and the finite comparisons below otherwise. We can pass to $`s=s_*`$ before checking the finite inequalities, since at each of these finitely many primes the maximum over $`q`$ in a fixed compact interval of a minimum of finitely many continuous functions of $`s,q`$ is continuous.

For $`P_s<p\le2048`$, allow $`\theta=i/8`$ with $`0\le i\le56`$. To bound $`\log V_p`$ at this choice, set $`v=e^{i/8}`$ and use

```math
\log((p-1+v)/p)+(B_p-1)\frac{v}{p-1+v}
```

as an upper bound by $`\log(1+t)\le t`$. Denote its rounded upper bound by $`l_i`$. The verifier checks that $`l_i`$ are nonnegative and that the consecutive crossings $`8s(l_{i+1}-l_i)`$ of the lines $`s l_i-iq/8`$ are nondecreasing. Thus the lower envelope follows these lines in order. Adding an upper bound for $`G_{p1}q^2`$ gives a convex function between consecutive crossings. Use its maximum on the cap interval by testing zero, the cap rounded upwards and every crossing in range.

These finite bounds are nonnegative by the test at zero and nondecreasing in $`s`$. Hence we can use all such primes, even those beyond $`D_N`$. Split the interval of $`s`$ into pieces of length at most $`0.004`$. For these prime bounds use the right endpoint of each piece, using the right endpoint of the whole interval for $`p>601`$. For $`s(\log(Z/s)-T\lambda)`$ first replace $`Z`$ by its upper bound and take the maximum of the tangent at the left endpoint on each piece.

The functions for logarithms and exponentials in [core.py](core.py) use the interval calculation in Section 8 of gain55.md. After extracting powers of two, logarithms use

```math
\log\frac{1+t}{1-t}=2\sum_{j=0}^{17}\frac{t^{2j+1}}{2j+1}+\mathcal R,
  \qquad 0\le\mathcal R\le\frac{2t^{37}}{37(1-t^2)}<10^{-14}
```

for $`0\le t\le1/3`$. Exponentials at nonnegative arguments use repeated halving to at most one, the Taylor sum through degree twenty with tail at most $`2/21!`$, and repeated squaring. For negative arguments use reciprocals, reversing endpoints.

The [replay](replay.out) covers 586 rectangles. The geometry and interval tests exclude 42. In each of the remaining 544, the upper bound on the explicit terms on the right of (E1) after subtracting $`T\mathcal P`$, dividing by $`T`$ and rounding up to a millionth, is strictly below $`b_0`$. The smallest gap is $`0.001568`$ on

```math
0.050\le J\le0.0525,\qquad 0.04\le\ell\le0.06.
```

The $`o(1)`$ in (E1) tends to zero, giving a contradiction.
