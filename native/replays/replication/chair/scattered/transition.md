# Two resources for reducing the same length

Further analysis of [J](optimum.md), external draft pending independent review. One resource is the actual number of extra runners. The other is a constraint on the **sum** of atypical prime divisibilities of nearby integers. We can realize either resource on a prescribed set of missing positions. The second one requires choosing N, so sharp lower limits and statements for each fixed N must be separated.

## K1. Full range of limiting optimal values when the second budget is finite

Take the U1 and J1 conventions, $`k\to\infty,\ R=\log(N/k)\to\infty,\ m=o(k\sqrt R),\ h_N=H_*/k\to h\in[0,\infty)`$. Let $`P(N,m,k)`$ be the infimum of $`p_N/B`$ for that N,m,k with Q free in the indicated class. The set of all subsequential limiting values, varying these integers, is precisely

```math
[F(h),F(0)]. \tag{3}
```

Here $`F(0)=K`$ of J1. The lower endpoint can always be realized along a sequence with $`m=k`$ and $`Q=210`$ or 105 respectively. Even the intervening values have such examples. In both assertions "realized" refers to attaining the corresponding asymptotic value. This does not assert that those Q suffice for the optimum at every N outside J1. See [the exceptional regime](rare.md).

## K2. A finite formula

Use the tilted probabilities of J8 on the primes up to 7 in the allowed class. At each state, take the eligible primes in increasing order and include $`0\le n\le j_{\mathrm{avail}}`$ in all maxima below. Use the $`A_n`$ from J3. Set

```math
G(t)=\min_{z\ge0}(t e^{-z}+z)
=\begin{cases} t&0\le t\le1,\\1+\log t&t>1.\end{cases}
```

Take $`v_0=1-\nu_0`$, with $`\nu_0`$ the price in J8. For $`v\ge v_0,\ \nu_0\le\sigma\le1`$ put

```math
D(w)=\max\left(0,\max_n\{v+(1-n)\sigma-G(wA_n)\}\right),
  \qquad L(v,\sigma)=\overline{\int_0^\infty D(w)\,dw}.
```

The overbar averages over that finite probability table. Then

```math
F(h)=\max_{v\ge v_0,\ \nu_0\le\sigma\le1}
  \frac{(v-h)_+^2}{2 C L(v,\sigma)}. \tag{4}
```

All quantities in the maximum are independent of the integer sequence. Larger primes cannot change D. For $`p\ge11`$, decreasing t to $`t(1-1/p)`$ reduces G by at most $`-\log(1-1/p)<1/10<\nu_0`$. Earlier primes give larger savings and the savings of successive additions decrease since $`G(t)-G(ct)`$ is nondecreasing in t for $`0<c<1`$.

## K3. Arithmetic budget and the lower bound

For $`d\le Tk`$, define $`Y'_q=\prod_{p\le k,\ p\mid q}(1-1/p)`$ and $`z_q=\log(Y'_q/Y_q)`$. The marked distribution in J5 holds for $`Y'_q`$ regardless of $`h_N`$. Indeed the rounding error for primes through k totals $`O(\log\log(3+k))/k=o(1)`$. For the other primes

```math
\sum_{d\le Tk} z_q\le H_*+o_T(k).
```

When $`k\le\log N`$, count $`Tk/p+1`$ multiples up to $`\log N`$ and use U8 above it. If $`k>\log N`$, only the latter bound is needed.

Keep the sites S from J2. Its tightness still holds since h is bounded. At $`w=xY'_q/a`$, for any $`a>0`$,

```math
w e^{-z_q} A_{n_q}\ \ge\
v+(1-n_q)\sigma-z_q-D(w).
```

Apply (1) and sum over S. The n cost totals at most k, so using $`|S|/k\ge1-O(1/\log T)`$, passing first to the N limit and then to T infinity gives

```math
\liminf p_N/B\ge2a(v-h)-2a^2 C L(v,\sigma).
```

The substitution $`x=aw/Y`$ accounts for the tilted law. Optimizing a proves (4) as a lower bound. The same proof works with h replaced by any upper bound on the limiting charge per k on each compact interval. On the other hand J10 with $`Y'_q`$ gives $`\limsup P\le K`$, since prime divisibility above k only reduces the central lengths.

## K4. Existence of a balancing price

For fixed finite v and $`\sigma`$ the integrand has bounded support with bounds uniform on parameter compacts. Its positive region is $`0\le w<r`$, where r is the maximum of $`G^{-1}((v+(1-n)\sigma)_+)/A_n`$. Thus L is positive and continuous. As $`v\to\infty`$ it grows at least as fast as a positive constant times $`e^v`$ by $`n=0`$. The maximum in (4) exists and has $`v>h`$.

At $`(v_0,\nu_0)`$ all used $`wA_n`$ are at most one, so J7 gives $`L=v_0\bar r/2`$ and $`L_v=\bar r`$. The derivative in v counts the length of the positive interval since its boundary has zero length. For $`v=v_0`$, the function $`L(v,\cdot)`$ is convex and is minimized at $`\nu_0`$ by $`\bar r=\bar b`$ from J8. Hence $`F(0)=K`$ by J1 and K3. For $`h>0`$, if $`v_0>h`$ the objective at $`\nu_0`$ has strictly positive v derivative at $`v_0`$. Otherwise it is zero there. Consequently every maximizer for $`h>0`$ has $`v>v_0`$.

## K5. Why the lower boundary for the row price is inactive

At fixed $`\sigma=\nu_0`$, let $`s=v+\nu_0\ge1`$. On the selected interval a minimizing n increases with w, independently of s, by K2. There is no positive-length tie since $`-\log(1-1/p)>1/7>\nu_0`$ for $`p\le7`$. Let $`j(s)`$ be its last value and $`b(s)=\int_0^{r(s)}n(w)\,dw`$. Then $`j(s)\ge j(1)`$, with $`j(1)`$ as in J7. Off the finitely many switches

```math
\frac{d}{ds}(r-b)=(1-j(s))r'(s)
  \le (1-j(1)) e^{s-1}.
```

For $`j=0`$, $`r'=e^{s-1}`$. For $`j\ge1`$, $`r'= \max(1,e^{s-j\nu_0-1})/A_j\ge e^{s-1}`$ since every selected prime has log saving exceeding $`\nu_0`$. Both r and b are continuous. The tilted means of $`j(1)`$ are $`10895/6321,\ 280/129`$ respectively, checked in [the verifier](verify.py). Both exceed one. Since $`\bar r-\bar b=0`$ at $`s=1`$, this derivative bound gives $`L_\sigma(v,\nu_0)=\bar r-\bar b<0`$ for $`v>v_0`$. At $`\sigma=1`$ only zero rows are used, giving positive derivative. Thus for $`h>0`$ the maximizing price is interior.

## K6. Realize the optimum in the limiting integral

At a maximizer with $`h>0`$ use any maximizing n inside $`w<r`$, and let $`z=\log_+(wA_n)`$, setting $`z=0`$ at $`w=0`$. At ties use a mixture. The left and right derivatives of L in $`\sigma`$ are the integrals of $`1-n`$ with respectively the largest and smallest maximizing n. This follows directly from the finite maximum and bounded support. Since L is minimized at this price, mixing the two choices with a fixed probability gives $`\bar b=\bar r`$. The value and v derivative are unaffected. Let $`Z_*=\overline{\int_0^r z\,dw}`$. The value equation and v stationarity give

```math
2L=v\bar r-Z_*,\qquad (v-h)\bar r=2L.
```

Indeed integration by parts in w gives $`L=\overline{\int_0^r w A_n e^{-z}\,dw}`$ since $`-D'=A_n e^{-z}`$ almost everywhere inside the selected interval. The formulas imply $`Z_*=h\bar r`$.

Use $`a=1/(C\bar r)`$ and $`w=xY/a`$. In the original law, selected position mass, assigned row mass and assigned log reduction are exactly $`1,1,h`$, respectively, by the same substitution as in K3. The objective is $`2a^2 C L=F(h)`$. For $`h=0`$ use J10. This proves (4) as an exact optimum in the limiting model. The implementation in integers is important.

## K7. Prescribe the reduction with actual integer speeds

Fix $`0\le h'\le h,\ h>0`$. Take k tending to infinity, $`m=k`$, choose Y here denoted by $`Y_0`$ with $`\log\log Y_0=hk+o(k)`$, and $`P_0=\prod_{p\le Y_0}p`$. We shall set $`P_0\le N<2P_0`$ by congruences. Then $`\log N\asymp Y_0,\ H_*/k\to h`$ by Chebyshev. Prescribe $`N=0\bmod p`$ through $`k^2`$. This fixes all $`Y'_q`$, and the limiting marked law of K3 holds by the same interval count.

Use the limiting selection for $`h'`$ on $`d\le Tk`$ with these actual small-prime data. At fixed prices its decision regions are intervals in w for each prime pattern, with endpoints of measure zero. Even with ties, the two extremal choices are piecewise constant with finitely many pieces. Implement any mixture on this finite array, for example by independent choices whose bounded normalized sums converge to their means by the variance bound, then fix a realization. Adjust the site and row counts as in J10, reserving a row for 1. The log charges are bounded at fixed prices, and the normalized cost and log charge change by $`o(1)`$ in the iterated limit. The resulting k sites have assigned log reductions $`z_d`$ totaling $`h' k+o(k)`$, with zero on any added sites.

For primes $`k^2<p\le Y_0`$ the available log charge totals $`hk+o(k)`$ by Mertens. Give primes one by one to each selected site until its assigned sum reaches the desired $`z_d`$, or until the supply runs out. Set $`N=d\bmod p`$ on allocated primes, and zero on all unused primes. Overshoot per site is $`O(k^{-2})`$, total shortage is $`o(k)`$. The Chinese remainder theorem supplies N in the prescribed range. Each allocated prime affects just that position on every fixed compact for all sufficiently large k. Primes beyond $`Y_0`$ cost $`O(1/\log Y_0)`$ per position. The primes between k and $`k^2`$ contribute $`o_T(k)`$ altogether by the same interval count.

Thus every compact has total extra charge at most $`h'k+o_T(k)`$, forcing the lower bound $`F(h')`$ by K3. The constructed sites attain it by U2, J4 and J10 since $`xY'_q`$ is bounded on selected sites and $`e^{-z}`$ is 1-Lipschitz for $`z\ge0`$. Take a slow diagonal $`T\to\infty`$ with $`Tk<k^2`$. For $`h=0`$ J1 suffices. Finally (4) is continuous and nonincreasing in h, by the uniform exponential bound for large v and compactness on bounded v. This proves (3). The same prescription gives attainment of each fixed $`F(h')`$ when $`h_N\to\infty`$, $`m=k`$, by taking $`\log\log Y_0=k^2`$ and setting N to zero modulo every surplus prime.

For this last extension one must reestablish tightness before using the compact lower bound. For any k competing sites, primes up to $`Y_0`$ with nonzero prescribed residue cost at most $`h'k+o(k)`$ at first occurrence. Apply U8 to their repeats. Zero-residue primes dividing $`N-d`$ divide d. For these primes through k the first occurrences cost $`O(\log\log(3+k))`$ and U8 again bounds repeats. Those above k together cost at most $`2\log d/(k\log k)`$ per d, by counting the prime factors. The contribution beyond $`Y_0`$ is negligible as above. Hence U8 holds with $`h'k+o(k)`$ replacing $`H_*`$ and arbitrarily small fixed positive coefficient on the sum of the logarithmic location costs. By U7–9, bounded normalized cost implies $`\sum\log_+(d/k)=O(k)`$, so at most $`O(k/\log T)`$ competitors lie beyond $`Tk`$. Only now apply K3 with the compact cap. A compact cap alone would allow escaping sites.
