# Conditional correlations on a short progression of multiples

[Main results and proof index](README.md)

Let $`V\subset g[CN]`$ be a set of at most $`N`$ distinct positive integers, $`C\ge1`$ fixed. Let $`H=\lfloor H^*\rfloor\to\infty`$, $`Y\to\infty`$ and suppose every $`v\in V`$ is far, meaning

```math
|v\vartheta-r/q|>Y/(NH^*)\quad
(1\le q\le Y,\ r\in\mathbb Z).\tag{1}
```

At each numerator $`u\bmod v`$ place a mask $`r_v(u)\in[0,1]`$ depending only on $`\gcd(u,v)`$ and nonincreasing under divisibility of this gcd. Write $`I_v(t)`$ for the indicator of a hit with radius $`1/(Nv)`$ in time, multiplied by the mask of the hit center. The mask may come from a larger list. In particular, keeping only the least speed of a larger list at each center is allowed. Put $`\mu_v=\int I_v`$, $`\mu=\sum_{v\in V}\mu_v`$. For fixed $`d\ge1`$ and $`c\bmod d`$, sample $`m,m'`$ independently and uniformly in the prescribed class within $`[0,H)`$, and let $`j=m'-m`$.

**Claim.** For each fixed $`\eta>0`$, with $`h(v,w)=\max(v,w)/(v,w)`$, we have

```math
\sum_{v,w\in V,\ h(v,w)\ge\eta N}
  \left(\mathbb E_j\int_{\mathbb T} I_v(t) I_w(t+j\vartheta)\,dt
  -\mu_v\mu_w\right)_+=o_{C,d,\eta}(1).\tag{2}
```

No alignment exclusion or height bound on $`g`$ is needed. The conclusion holds uniformly over all choices of $`g,V,\vartheta`$ and all residues, and has no logarithmic growth requirement on $`H`$ or $`Y`$.

## 1. Bilinear phases

First record a density bound. Given fixed $`C,\delta>0`$, suppose at least $`\delta N`$ positive integers $`a\le CN`$ satisfy $`\|a\omega\|\le\xi`$ with $`\xi=o(1)`$. Among them two consecutive values differ by $`q=O_{C,\delta}(1)`$, so $`t_0=\|q\omega\|\le 2\xi`$. If $`t_0>0`$, the number of $`a\le CN`$ with $`\|a t_0\|\le q\xi`$ is

```math
O_C((N t_0+1)(1+q\xi/t_0))=o(N)+O(q\xi/t_0).
```

Indeed there are $`O_C(Nt_0+1)`$ possible nearest integers, each giving an interval of length $`2q\xi/t_0`$. Each original $`a`$ satisfies the new condition. Hence $`t_0\ll_{C,\delta}\xi/N`$, also valid if $`t_0=0`$.

If at least $`\delta N^2`$ pairs $`a,b\le CN`$ have $`\|ab\omega\|\le\xi`$, there are $`\gg_{C,\delta}N`$ values of $`a`$ having $`\gg_{C,\delta}N`$ partners. Apply the preceding bound to the partners. Pigeonholing a bounded denominator gives one $`q`$ for which $`\|a q\omega\|\ll_{C,\delta}\xi/N`$ on $`\gg_{C,\delta}N`$ values of $`a`$. A second application gives

```math
\|Q\omega\|\ll_{C,\delta}\xi/N^2\qquad
\text{for some }1\le Q\ll_{C,\delta}1.\tag{3}
```

Set $`\alpha=g\vartheta`$. Assume $`V`$ nonempty, and fix positive integers $`e,P`$. Consider the laws $`\sigma_{ab}`$ of $`j ab\alpha/(eP)\bmod1`$ on all positive integer pairs $`a,b\le CN`$. For every fixed nonzero integer $`k`$,

```math
N^{-2}\sum_{a,b\le CN}|\widehat\sigma_{ab}(k)|\longrightarrow0.\tag{4}
```

Indeed the absolute coefficient is the squared absolute exponential average over the progression of $`m`$, hence at most

```math
\min\!\left(1,\frac{O_d(1)}{H^2\|k d ab\alpha/(eP)\|^2}\right).
```

If (4) failed, a positive fraction would have $`\|k d ab\alpha/(eP)\|\ll1/H`$. By (3), some bounded $`Q\ge1`$ would satisfy $`\|Q k d\alpha\|\ll 1/(HN^2)`$. For each $`v=ga\in V`$, multiplying the corresponding approximation to $`\alpha`$ by $`a\le CN`$ gives accuracy $`O(1/(HN))`$ at bounded denominator, contradicting (1).

Consequently the average of the interval discrepancies

```math
\Delta_{ab}=\sup_{J\subset\mathbb T\ \mathrm{interval}}
\big|\sigma_{ab}(J)-|J|\big|
```

tends to zero. Indeed (4) gives convergence to zero in averaged absolute error first for trigonometric polynomials and then for continuous functions by uniform approximation. Sandwiching the indicator of each fixed interval between continuous functions of arbitrarily close integrals gives the assertion for that interval, including either choice at its boundaries. Use this on all intervals with endpoints on a fixed fine grid. Then approximate an arbitrary interval from inside and outside by such intervals and refine the grid. We may sum the conclusion over any fixed finite set of values of $`e`$.

## 2. The weighted law of the determinant

Use $`v=ga,w=gb`$ and consider the pairs with $`h(v,w)\ge\eta N`$. Put

```math
e=(a,b)\le C/\eta,\quad A=a/e,\quad B=b/e,\quad
G=ge,\quad \ell=\operatorname{lcm}(v,w)=gab/e.
```

Thus $`h=\max(A,B)\le CN`$. Denote by $`\Phi`$ the overlap length of two intervals of radii $`1/(Nv),1/(Nw)`$ as a function of their center difference. Introduce weights on the integers

```math
W_{ab}(n)=G\,\mathbb E_j\Phi(n/\ell-j\vartheta).
```

At fixed $`j`$ only $`|n-\ell j\vartheta|\le(A+B)/N\le 2C`$ occur. The peak of $`G\Phi`$ is $`2/(Nh)\le2/(\eta N^2)`$, so $`\sum_n W_{ab}(n)\ll_{C,\eta} N^{-2}`$. Below we sum on $`(a,b)`$ only in this range of labels and pair heights.

For every fixed positive integer $`P`$ we have

```math
\sum_{a,b}\sum_{r\bmod P}
  \left|\sum_{n\equiv r\ (P)} W_{ab}(n)-\frac4{P N^2}\right|=o(1).\tag{5}
```

Indeed

```math
F_r(y)=G\sum_{n\equiv r\ (P)}\Phi((n-Py)/\ell)
```

has period one, with integral $`G\ell P^{-1}\int_{\mathbb R}\Phi=4/(P N^2)`$. The desired expectation is its integral against the law $`\sigma_{ab}`$ of §1 with this $`e,P`$. On $`0\le y<1`$ there are $`O(P+C)`$ possible terms, each a nonnegative trapezoid of height at most $`2/(\eta N^2)`$. Integrating over its interval superlevel sets bounds the total error for $`F_r`$ by $`O_{P,C,\eta}(N^{-2})\Delta_{ab}`$. Summing and using §1 proves (5).

We also have

```math
\lim_{U\to\infty}\limsup_N
\sum_{a,b}\sup_{p>U}\sum_{p\mid n}W_{ab}(n)=0,\tag{6}
```

where $`p`$ runs over primes, including divisibility of $`n=0`$. Suppose otherwise, passing to a sequence $`U\to\infty`$ and $`N\to\infty`$. A positive fraction of all $`N^2`$ pairs have some $`p>U`$ for which

```math
\Pr_j\!\left(\|j\ell\vartheta/p\|\le 2C/p\right)\gg1
```

by the support and peak bounds. Each individual $`j`$ has probability $`O_d(1/H)`$, so there are $`\gg H`$ different positive $`j\le H`$ satisfying the same condition, using symmetry. Apply the first density bound in §1 at scale $`H`$ with $`\xi=2C/p=o(1)`$. Some bounded $`q\ge1`$ gives

```math
\|q\ell\vartheta/p\|\ll 1/(Hp),\qquad
\|q ab\alpha/e\|\ll 1/H.
```

The second conclusion is independent of $`p`$. Pigeonhole $`q,e`$ and use (3) in §1 with $`\omega=q\alpha/e`$ to contradict (1), as in the proof of (4). This proves (6). The prime need not be fixed across pairs.

## 3. Removing the dependence at large primes

We adapt the conditional averaging argument in [Index colors §3](../index-colors/shifts.md#3-averaging-the-large-common-primes). For a fixed pair and fixed determinant $`n`$, choose integers $`x,z`$ with $`Az-Bx=1`$ and use the numerator representatives

```math
u=xn+Aj',\qquad u'=zn+Bj',\qquad j'\bmod G.
```

These are all representatives up to simultaneous translation by $`(v,w)`$. Unfolding the centers shows that the averaged pair integral in (2) equals

```math
\sum_n W_{ab}(n)\,\mathbb E_{j'} r_v(u)r_w(u').
```

For the inner expectation we may take $`j'`$ uniform modulo any multiple of $`G`$, as the masks have periods $`v,w`$. Thus the averaging can be performed independently at different primes.

Choose fixed integers $`y\ge2`$ and $`J\ge1`$. Enlarge each mask in the pair by setting the valuations at $`p>y`$ dividing $`AB`$ to zero, and capping valuations at $`p\le y`$ by $`J`$. Both changes increase or preserve the mask by monotonicity. The mask mean over a full numerator period increases on either side by at most

```math
\sum_{p>y,\ p\mid ab}\frac1p+\sum_{p\le y}\frac1{p^{J+1}}.
```

After multiplication by $`4/N^2`$ and summation over pairs the total increase in products of mask means costs

```math
O_C\left(y^{-1}+\sum_{p\le y}p^{-J-1}\right),\tag{7}
```

since $`\sum_{a\le CN}\sum_{p>y,p\mid a}1/p\le CN\sum_{p>y}p^{-2}`$.

Set $`P=\prod_{p\le y}p^J`$. The small-prime joint distribution of the two masked inputs depends only on $`n\bmod P`$. At the remaining active primes $`p>y`$, one has $`p\mid G`$ and $`p\nmid AB`$. Conditional on $`n`$, each of $`u,u'`$ is individually uniform modulo $`p^{\nu_p(G)}`$. Write $`\nu_p^*`$ for the resulting law of a valuation capped by $`\nu_p(G)`$. The operator on $`L^2(\nu_p^*)`$ which takes conditional expectation of the second valuation's functions given the first preserves constants and the mean-zero subspace. On the latter its norm is bounded by

```math
\rho_p(n)=\mathbf1_{p\mid n}+\mathbf1_{p\nmid n}/(p-1).
```

For $`p\mid n`$ use contraction. Otherwise the two events $`p\mid u,p\mid u'`$ are disjoint with individual probabilities $`1/p`$. Thus in a covariance one may replace the two functions by their conditional expectations given the respective divisibility indicators. The two centered indicator spaces have dimension one with absolute correlation $`1/(p-1)`$.

Fix $`r\bmod P`$ and an outcome of the small-prime inputs given $`n\equiv r\bmod P`$. Each enlarged mask is now a fixed function bounded by one on the product of the remaining valuation spaces. The conditional operator at $`n`$ is a tensor product. It preserves the orthogonal splitting according to which coordinates are centered, with the other coordinates constant. On a nonempty centered set $`S`$ its norm is bounded by $`\prod_{p\in S}\rho_p(n)`$. Hence on the full complement of the constants the norm of the weighted operator sum over $`n\equiv r\bmod P`$ is bounded by

```math
\max_{p>y,\ p\mid G,\ p\nmid AB}
\sum_{n\equiv r\ (P)} W_{ab}(n)\rho_p(n),\tag{8}
```

using zero for an empty maximum. In fact on each nonempty $`S`$ one may retain just one prime of $`S`$ in every term's bound. Thus (8) bounds the error in replacing all these large-prime inputs by independent ones, since both mask norms are at most one. Average over the small-prime outcomes.

Sum (8) over $`r`$ and the pairs. The part $`1/(p-1)`$ costs $`O_{C,\eta}(1/y)`$ by the total weight bound. Fix a further cutoff $`U>y`$. For $`y<p\le U`$ the simultaneous restrictions $`n\equiv r\bmod P`$, $`p\mid n`$ specify one residue modulo $`Pp`$. By (5) for this fixed finite set of moduli, their weight is $`4/(PpN^2)`$ up to errors with total absolute sum $`o(1)`$. Thus taking the maximum costs at most $`O(1/y)+o(1)`$ summed over pairs and residues. For $`p>U`$, discarding the restriction on $`n\bmod P`$ costs at most $`P`$ times the expression in (6) before limits. For fixed $`y,J`$ this vanishes in the successive limits $`N\to\infty`$ and $`U\to\infty`$.

Finally the conditional expectation with the large-prime inputs independent is a function of $`n\bmod P`$ bounded by one. Apply (5) again. For $`n,j'`$ independently uniform modulo $`P`$, the two outputs are independently uniform modulo $`P`$ by the determinant-one substitution. Thus the main term is exactly $`4/N^2`$ times the product of enlarged mask means. Restoring the original means costs (7). Taking the indicated limits, then $`J\to\infty`$ and $`y\to\infty`$, proves (2) with all pair errors bounded in summed positive part.
