# Moving the locations beats the complete terminal interval

Research draft, 31 December 2026. This result is conditional on the [consecutive proof](../consecutive/blueprint.md). It distinguishes exact locations from a near-terminal region of choices. It concerns the **measure of strict times**. It does not improve the ordinary existence range of [Pezzullo, Theorem 1.1](https://hexagonmath.org/pdf/2612.11205v1#page=1).

## P1. Statement

Let $`L\to\infty,\ L=o(N)`$, $`m=L-r`$, and $`r/L\to\eta`$ fixed and positive. Choose **any** m deletions from the last L terms of $`Q[1,N-1]`$, and replace them by m arbitrary distinct positive integer speeds outside that progression. Q may vary. Write F for the infimum of $`N^2p_N/L^2`$ where $`p_N`$ is strict length at radius $`1/N`$. Let $`F_2`$ be the corresponding infimum if each of the m removed terms is doubled. Put $`b=\log 2-1/2`$, $`c=4/\pi^2`$. Let X be uniform on $`[0,1]`$, independently of

```math
W=\prod_{p\ge3}(1-1/p)^{B_p},\qquad
\Pr(B_p=1)=1/p,\quad \Pr(B_p=0)=1-1/p
```

over independent prime indicators. Write $`J(\eta)`$ for the integral of $`XW`$ over its upper tail of probability $`\eta`$.

For all sufficiently small fixed $`\eta`$, and **every** fixed $`A>1`$,

```math
b(c-J(\eta))-C_A\eta^A
\ \le\ \liminf F\ \le\ \limsup F\ \le\ \lim F_2=b(c-J(\eta)). \tag{13}
```

Here $`C_A`$ is independent of the sequence and $`\eta`$. No existence of a limit of F at fixed positive $`\eta`$ is asserted.

In the original normalization $`N^2/m^2`$, put $`\delta=\eta/(1-\eta)`$. The resulting upper and lower limits both have expansion, as $`\delta\downarrow0`$,

```math
b\left(c-(1-2c)\delta+
  \frac{e^\gamma}{4}\delta^2\log(1/\delta)
  +o(\delta^2\log(1/\delta))\right), \tag{14}
```

where $`\gamma`$ is Euler's constant. Since $`2c<1`$, the new optimizer has strictly smaller leading length than even the best arbitrary replacements at the last m consecutive positions, for every sufficiently small fixed positive allowance. These are iterated limits. The proof gives no uniform expansion for a single moved site.

## P2. Which positions to leave unchanged

For each depth $`1\le i\le L`$, put $`q_i=N-i`$ and $`W_i=\prod_{3\le p\le10L,\ p\mid q_i}(1-1/p)`$. The empirical distribution of $`(i/L,W_i)`$ converges weakly to $`(X,W)`$, by fixed prime counts and truncation as in D3. In particular $`W>0`$ almost surely by summability of its mean logarithmic losses. It has essential supremum 1, by excluding finitely many primes and bounding the independent tail. The product XW has a continuous distribution with positive mass in every open subinterval of $`(0,1)`$.

Leave unchanged the r indices of largest score $`iW_i/L`$, breaking ties arbitrarily. For small fixed $`\eta`$ these all have $`i>L/2`$ eventually. Call the unchanged set B. Among an arbitrary set of m doubled sites, each removed i contributes at least the full odd-F baseline of D3, independently of which other depths are missing. Indeed those single cells clear by (9) there, and the originally failing index is removed. The sum of the baseline over the full L sites in the present normalization tends to bc. On any subset B its contribution is

```math
b L^{-1}\sum_{i\in B} (i/L) W_i+o(1)
```

by the same mean-absolute-error estimate. The maximum of this sum including b tends to $`bJ(\eta)`$ by the limiting distribution and continuity at its quantile.

For the prescribed B all smaller depths through $`L/2`$ are removed and doubled. Thus every even F in $`[i,2i)`$ has its blocking double at $`i-F/2`$, up to the endpoint errors of D2. The pair cells contribute $`o(1)`$ with two doubled endpoints. This proves the equality for $`F_2`$ in (13).

## P3. Complete a list and price its disagreements

D7 and D8 imply the following quantitative penalty for the full interval of L deletions and arbitrary insertions. If E is the set of sites missing their double, then

```math
N^2p_N/L^2\ \ge\ bc+\lambda L^{-1}\sum_{i\in E}W_i-o(1),
  \qquad \lambda=1/4375. \tag{15}
```

For prices in a bounded range take fixed T in A5 as modified by D8. At most $`u_T`$ missing doubles can be supplied in projection since all originally present ones are the smallest possible choices. The normalized error including these additions is $`O(u_T/L)+o_T(1)`$. Apply D7 with $`\beta_i(7)\ge16/35`$, then A4 (2). An unbounded sequence of prices cannot violate (15) since the displayed main terms are bounded.

Now take **any** original placement, with unchanged depths B of size r. Complete to L deletions by removing these r terms and adding their doubles. When such a double is already present, use any distinct admissible filler. This is still an honest $`N-1`$ speed list. All sites in B have their doubles. Use E for the completed list. Its extra strict time over the original can come only from cells with a failure at a site of B. On the singles there, only $`F<2i`$ matters. Odd F costs the baseline just counted. At even F, if the helper $`i-F/2`$ is outside E its double blocks up to endpoint errors. There are at most $`|E|`$ exceptional F per such i. Pairs touching B have negligible total unless the other endpoint belongs to E. The total contribution of exceptional cells is at most $`6r|E|/L^2`$ in the current normalization by the bound $`3/N^2`$ per reflected cell. Thus (15) gives a lower bound on the original normalized price of

```math
bc-bJ(\eta)- L^{-1}\sum_i(6\eta-\lambda W_i)_+-o(1).
```

The sum tends to $`\mathbb E(6\eta-\lambda W)_+`$. Every fixed negative moment of W is finite since
$`\prod_{p\ge3}(1+((1-1/p)^{-s}-1)/p)<\infty`$ for $`s>0`$. Markov's inequality with $`s=A-1`$ bounds this loss by $`C_A\eta^A`$. This proves (13).

## P4. The first two changes in the price

As $`t\downarrow0`$, the event $`W>1-t`$ requires no prime through $`1/t`$ to be indicated. Its probability is therefore at most $`(2e^{-\gamma}+o(1))/\log(1/t)`$ by the Mertens prime product. Given these exclusions the expected remaining logarithmic loss is $`O(\sum_{p>1/t}p^{-2})=O(t/\log(1/t))`$ by the prime-counting upper bound on dyadic intervals. Markov's inequality gives the matching asymptotic.

With $`Z=1-XW`$ and $`C=2e^{-\gamma}`$, integration in X gives

```math
\Pr(Z<t)=\mathbb E\,\frac{(W-1+t)_+}{W}
  \sim\int_0^t\Pr(W>1-u)\,du\sim Ct/\log(1/t).
```

The factor $`1/W`$ is $`1+O(t)`$ where active. The quantile of Z at mass $`\eta`$ is $`t_\eta\sim \eta\log(1/\eta)/C`$. By integrating the last distribution function,

```math
\eta-J(\eta)=\eta t_\eta-\int_0^{t_\eta}\Pr(Z<t)\,dt
  \sim \eta t_\eta/2.
```

Both integral asymptotics follow by rescaling to the unit interval and using dominated convergence. Multiply (13) by $`(1+\delta)^2`$ and take $`A=3`$ to obtain (14).

The analytic input here is classical. See [Rosser and Schoenfeld, 1962, Theorem 7, equations (3.25)–(3.26) and Theorem 1](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf). The site-price penalty is the new draft input. The positional freedom, first-order improvement and the small-allowance expansion are independent of any claim about the tweet.
