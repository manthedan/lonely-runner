# The very slow regime and the failure of uniform prime support

Further draft in the notation of [U](blueprint.md), [J](optimum.md) and [K](transition.md). The first result concerns the best bound uniform in N. The second shows that the corresponding pointwise optimization at prescribed N can require primes outside any fixed list. No independent mathematical review yet.

## V1. Sharp lower envelope when $`h_N\to\infty`$

Suppose $`k\to\infty,\ h_N=H_*/k\to\infty,\ k\le m=o(k\sqrt{R e^{-h_N}})`$, where $`R=\log(N/k)`$, $`B=k^2R/N^2`$. Then

```math
\frac{p_N}{B}\ge (K_\infty-o(1))e^{-h_N},\qquad
C e K_\infty =
\begin{cases}
  7/(3+2\sqrt2)&\text{all Q},\\
  56/39&\text{odd Q}.
\end{cases} \tag{5}
```

Both lower limits are achieved on sequences of primitive $`N-1`$-speed races with $`m=k`$. Steps 6 and 15 respectively suffice. Precision here is relative to a quantity tending to zero. The same values follow for $`\lim_{h\to\infty}e^h F(h)`$ by the diagonal argument in V7.

## V2. Uniform reduction on a larger interval

It suffices for the lower bound to consider $`p_N=O(B e^{-h_N})`$. For any k unpaired holes S, (L) implies $`\sum_S\log_+(d/k)=O(k)`$, since $`12mk/N^2=o(B e^{-h_N})`$. Thus all of S lies at $`d\le L=k\exp(O(k))=(\log\log N)^{o(1)}`$, because $`k=o(H_*)`$. On all these sites J2–4 give

```math
\frac{p_N}{B}\ge\frac2k\sum_S x Y_q A_{n_q}-o(e^{-h_N}),
  \qquad x=d/k,\quad \sum_S n_q\le k. \tag{6}
```

For precision, U5 and dropping integral tests cost $`O(kL/N^2)`$. The harmonic sum differs from $`Y_q R`$ by $`O(1+\log L+\log k+\log\tau(q))=O(\log N/\log\log N)`$. The uniform divisor estimate follows by splitting the prime factors at $`\sqrt{\log N}`$. Smaller primes cost $`O(\sqrt{\log N}\log\log N)`$ in log divisor count, larger ones $`O(\log N/\log\log N)`$ by counting factors with multiplicity. Multiplication by $`L/k`$ and by $`e^{h_N}=(\log\log N)^{1/k}`$ still gives $`o(R)`$. Replacing q by N in the prefactor also fits the error. Conversely the assigned prime construction has the upper version of (6) on such a chosen S when $`m=k`$, by U2 and J3. This estimate via the central sum works for all the lifts.

## V3. Separate the exceptional log charge

Use $`Y'_q,z_q`$ of K3. On the selected k sites, possibly at the larger distances in V2, we have

```math
\sum_S z_q\le H_*+o(k),\qquad
  \lim_{T\to\infty}\limsup_{N\to\infty}
  \frac1k\sum_{q\in S,\ d>Tk}(-\log Y'_q)=0. \tag{7}
```

Repeat U8 with $`j=k`$. Pay the first occurrence globally, at most $`H_*+O(1)`$ for primes through $`\log N`$, and only $`O(\log\log(3+k))`$ for those through k. Larger primes than $`\log N`$ cost $`o(k)`$ in total. For $`d\le Tk`$, subsequent occurrences of primes greater than k cost $`O(T)`$ in total. On the remaining bins, the charge of all subsequent occurrences divided by k is $`O_\epsilon(1/\log T)+O(\epsilon)`$ by the last bound in U8, entropy there and $`\sum\log_+(d/k)=O(k)`$. First take T large, then $`\epsilon`$ small. This proves both claims.

## V4. Optimize the geometric mean

Take $`\rho=1/\sqrt2`$ for all Q, $`\rho=4/5`$ for odd Q. In the limiting prime law let

```math
M=\min_{n\ge0}A_n/\rho^n,\qquad b=\big(\mathbb E[1/(YM)]\big)^{-1}.
```

Use $`M_q`$ for the same minimum with actual prime eligibility. Only eligible 2 and 3 matter in the first case. In the second case take eligible 3 with eligible 5 optional since its factor is one. For any n,

```math
\log(xY_q A_n)\ge \log(xY'_q M_q)+n\log\rho-z_q.
```

The selected average of the first term is at least $`\log b-1-o(1)`$. To see this, subtract $`\log b`$ and bound the loss by the integral of the negative part over **all** positions in a fixed compact $`x\le T`$, and the selected tail. The tail is negligible by (7) and a uniform positive lower bound on M. On the compact, the law of $`Y'_q`$ from K3 applies also to $`\log_+(b/(xY'_qM_q))`$. Truncating prime factors above D costs $`O(T/D)+o(1)`$ in this integral by the 1-Lipschitz positive part applied to logarithms. The small-x log singularity costs $`O(\delta(1+\log(1/\delta)))`$ on $`x\le\delta`$ for the x term by summing distinct depths. The full limiting loss is
$`\mathbb E\int_0^\infty\log_+(b/(xYM))\,dx=b\mathbb E[1/(YM)]=1`$.

Use the arithmetic-geometric mean inequality in (6), (7) and $`\log\rho<0`$. This yields $`K_\infty=2b\rho/e`$.

## V5. Why this choice of $`\rho`$ is exact

Select the sites $`xYM<b`$ in the limiting law. Their mass is one. Conditional on selection, the prime data are weighted by $`1/(YM)`$, so remain independent. For a used prime the eligibility probability is $`(p-1)\rho/(1+(p-1)\rho)`$. For 2 and 3 in the all-prime case these sum to one since $`2\rho^2=1`$. In the odd case use every eligible 3 and a fraction $`105/208`$ of eligible 5, giving $`8/13+(105/208)(16/21)=1`$. These choices minimize $`A_n/\rho^n`$ pointwise. Thus the mean n is exactly one. Also $`xYM`$ is uniform on $`[0,b]`$ conditional on selection, giving mean $`\log(xYA_n)=\log b-1+\log\rho`$.

For a used prime its contribution to $`\mathbb E[1/(YM)]/C`$ is $`p(1+(p-1)\rho)/(p^2-p+1)`$. Substitute 2 and 3, or just 3, to obtain (5). The [verifier](verify.py) checks the resulting quadratic-field identity and the rational mixing fraction.

## V6. Equalization at integer sites

Take $`m=k,\ h_k\to\infty`$. As in K7 choose $`P_0\le N<2P_0`$ with $`\log\log Y_0=kh_k+o(k)`$ and $`N=0`$ modulo primes through $`k^2`$. Implement V5 on $`d\le Tk`$ with the small-prime data. First keep T fixed, then grow it sufficiently slowly, $`T<k`$, using the K7 approximation and adjustment of both counts. Set $`l_d=\log(x Y'_q A_{n_q})`$ at the k chosen sites. Their mean tends to $`\bar l=\log b-1+\log\rho`$ and their negative tails are uniformly integrable. In detail, before adjustments the truncated limiting log integrals converge by V4's compact argument. The limiting distribution on selected sites has finite absolute log moment by V5. A diagonal gives convergence also of the absolute first moments. Changing a vanishing fraction of row counts costs $`o(1)`$ in the mean since at most two rows per site occur before changes. New sites at $`d\le3k`$ have the same uniform log integrability by V4. The $`l_d`$ are bounded above since $`xY'_qM_q\le b`$ before adjustments and M is bounded below.

The available charge per site from primes $`k^2<p\le Y_0`$ is $`h_k+o(1)`$. Choose $`\lambda`$ so that $`\sum (l_d-\lambda)_+`$ is this total charge less $`3/k`$ to allow rounding. Then $`\lambda\to-\infty`$, and uniform log integrability gives $`\lambda=\bar l-h_k+o(1)`$ by expanding the positive part. Allocate primes successively as in K7, overshooting by at most $`2/k^2`$ per site, using the $`3/k`$ buffer. All actual $`xY_q A_{n_q}`$ are then at most $`\exp(\lambda)`$. With $`Q=6`$ or 15 the J10 construction, reserving a row for 1, realizes these costs. The upper version of (6) proves attainment.

## V7. Consistency at the transition

If $`e^h F(h)`$ fell below (5) by a fixed amount on a sequence $`h\to\infty`$, choose one sufficiently large K7 example with $`m=k`$ for each h, approximating both its normalized value to $`o(e^{-h})`$ and its $`h_N`$ to $`o(1)`$. This would violate V1. Conversely for every sufficiently large fixed h use V5 and set $`z=(\log(xYA_n)-\lambda)_+`$ on selected sites, choosing its mean h. The same integrability gives $`\lambda=\bar l-h+o(1)`$ as h increases. The inequality defining D in K3 integrates to a lower bound $`F(h)`$ on *every* such feasible continuum cost. This cost is at most $`2e^\lambda`$. This proves convergence in both directions.

## V8. No finite prime list works pointwise for every N

Fix any nonempty finite set of allowed primes $`\mathcal S`$ for the support of Q. Write $`D=\prod_{p\in\mathcal S}p`$ and choose an allowed prime $`p_0\notin\mathcal S`$. There are sequences $`m=k\to\infty,\ h_N=k+o(1)`$ on which restricting Q to $`\mathcal S`$ raises the infimum by a factor at least $`1/(1-1/p_0)-o(1)`$. This assertion compares two infima at the **same** N.

Let $`X=\lceil\exp(k^2)\rceil`$. Take the K7 construction with $`\log\log Y_0=k^2`$ and $`N=0\bmod p`$ through X. Choose the k target positions $`d_i=D(1+i p_0)`$, $`0\le i<k`$. Assign primes in $`(X,Y_0]`$ in balanced batches to the targets. By Mertens and the greedy balancing bound of U11, each target has charge $`k+o(1)`$ from its batch. Targets have $`D\mid q,\ p_0\nmid q`$. Thus no restricted nonintegral row has central contact at a target. Put $`W=(2/k)\sum_{\mathrm{target}}xY_q`$. We have $`W\asymp_{\mathcal S,p_0}e^{-k}`$, by the upper bound on $`\beta`$, (U) with the prime construction and the lower bound (5), or by unit densities of the arithmetic progression. In detail the restricted race with these holes and k arbitrary distinct outsiders has central cost $`W+o(e^{-k})`$ by V2, giving the lower order of W by (5). It may include 1.

Any competing sequence with cost $`O(e^{-k})`$ has every depth $`\le k\exp(O(k))<X`$ by V2. At a nontarget depth below X, the primes in $`(X,Y_0]`$ cannot occur and the primes through X give exactly $`\beta(d)`$. Larger primes cost $`o(1)`$ in log. Hence $`Y_q\gg1/\log(2k)`$. Even all restricted tests together leave at least $`\prod_{p\in\mathcal S}(1-1/p)>0`$ of the central interval at that site. The restricted analogue of (6) gives a lower bound, up to negligible errors, of $`2(1+o(1))\varphi(d)k^{-2}\prod_{p\in\mathcal S}(1-1/p)\gg_{\mathcal S} k^{-2}`$ from one such site. Indeed $`x=d/k`$ and $`d\beta(d)=\varphi(d)`$. Even this order, attained up to constants at depth one, rules out costs $`O(e^{-k})`$. This analogue follows directly from J3 by selecting the distinct prime divisors in the finite list. Thus the restricted optimum is $`W+o(e^{-k})`$. With $`Q=p_0`$ assign $`q/p_0`$ to every target, realizing at most $`(1-1/p_0)W+o(e^{-k})`$. If desired reserve one row for 1 at additional cost $`O(e^{-k}/k)`$. This proves the obstruction.
