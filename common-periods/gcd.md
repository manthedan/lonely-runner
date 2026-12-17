# Shifted pairs with large reduced ratios

[Main results and proof index](README.md)

We use the notation of [the transfer](transfer.md), in the range

```math
L=\log N,\qquad R=\log L,\qquad X=N^{o(1)},\qquad
  \frac{\log Y}{R^2\log A}\to\infty,\qquad \frac{\log A}{R\log R}\to\infty.
```

In particular $`H=\lfloor H^*\rfloor`$ and $`Y^{600}\le H\le X`$. Write $`\vartheta`$ for the angle **after** the scalar multiplication in Transfer §2. A far speed satisfies

```math
|v\vartheta-r/q|> Y/(N H^*) \qquad(1\le q\le Y,\ r\in\mathbb Z).
\tag{G1}
```

All speed lists have at most $`N`$ distinct positive integers bounded by $`N^C`$, with $`C`$ fixed. The assertions of this chapter need no covering hypothesis.

## 1. Estimates for the far count

Put

```math
\mathcal H(v,w)=\frac{\max(v,w)}{\gcd(v,w)},\quad
\ell(v,w)=\operatorname{lcm}(v,w),\quad
T_0=Y^{10^{-10}/R},\quad \kappa=1/1000.
```

Thus $`\log T_0/(R\log A)\to\infty`$, so $`L^c=T_0^{o(1)}`$ and $`T_0^{-c/R}=o(A^{-M})`$ for every fixed $`c,M>0`$.

We partition the far speeds into groups and a remainder $`W`$. Count every hit on the groups, without merging. On $`W`$ keep the widest interval at each rational center, assigning it to the least speed there. With $`I_v(t)`$ the resulting indicator for speed $`v\in W`$, let $`\mu_v=\int I_v`$ and $`\mu_W=\sum_{v\in W}\mu_v`$. This rule preserves the union and $`\mu_v\le 2/N`$.

For a nonzero integer $`j`$ call a pair of centers $`m/v,n/w`$ **aligned** if for some rational $`r`$,

```math
\frac n w-\frac m v=j r,\qquad
\max\big(|v(\vartheta-r)|,|w(\vartheta-r)|\big)\le N^{-1+1/20},
  \qquad
\max\big(\operatorname{den}(vr),\operatorname{den}(wr)\big)\le N^{1/20}, \tag{G2}
```

where $`\operatorname{den}`$ is the positive reduced denominator. The centers use real lifts as in the overlap at times $`t,t+j\vartheta`$. At each endpoint the approximating rational phase, if present, is unique by spacing.

We prove the following bounds for every fixed $`M>0`$.

1. For any $`d\le A^M`$ and residue $`c`$ mod $`d`$, condition the uniform shift $`m\in\{0,\ldots,H-1\}`$ on $`m\equiv c\bmod d`$. The conditional average of the total unmerged count from the groups at $`t+m\vartheta`$ differs from its mean by $`o(A^{-M})`$ in $`L^2(dt)`$, uniformly in the class.
2. For each $`0<|j|\le H`$, sum $`\int I_v(t) I_w(t+j\vartheta)\,dt`$ over ordered pairs in $`W`$ with $`\mathcal H(v,w)\ge N^{1-\kappa/16}`$, omitting overlaps at aligned pairs of centers. Uniformly in $`j`$, the result is at most

```math
\mu_W^2+o(A^{-M}). \tag{G3}
```

In fact the bound by products of means is needed only for $`\mathcal H\ge N T_0`$. The remaining nonaligned contribution is $`o(A^{-M})`$. The same estimates on $`W`$ hold for sublists keeping the original assignment, with the corresponding sublist mean.

The estimates combine by the triangle inequality for centered $`L^2`$ norms. For the remainder the second moment of the conditional average is obtained by taking independent shifts $`m,m'`$ in the prescribed class and setting $`j=m'-m`$. Thus the terms left to control in [the argument for returns](returns.md) are $`j=0`$, the small reduced ratios and (G2). This chapter never needs weighted pair bounds between the extracted groups and the remainder.

### Divisor estimates

Use $`\tau_k(n)`$ for the number of ordered factorizations of $`n`$ into $`k`$ positive integers and write $`\tau=\tau_2`$. For $`b\le N^{C'}`$ with $`C'`$ fixed,

```math
\sum_{\substack{d\mid b\\d>U}}\frac{\tau_k(d)}d
  \le U^{-1/R}\prod_{p\mid b}(1-p^{-1+1/R})^{-k}
  \ll_{k,C'} U^{-1/R}R^{O_k(1)}
  \qquad(U\ge1). \tag{G4}
```

Indeed for primes $`p\le L`$ use $`p^{1/R}\le e`$ and $`\sum_{p\le L}1/p=O(\log R)`$ by the dyadic prime bound. There are $`O_{C'}(L/R)`$ larger prime divisors, each contributing at most $`e/L`$ to the sum of $`p^{-1+1/R}`$. We also use $`\tau(b)=N^{o(1)}`$ uniformly here. For any fixed $`\delta>0`$ the bound $`\tau(b)\ll_\delta b^\delta`$ follows by $`j+1\le p^{j\delta}`$ for sufficiently large primes and a constant factor at each smaller prime. Finally,

```math
\sum_{n\le Z}\tau_k(n)\le Z(1+\log Z)^{k-1}\quad(Z\ge1)
```

by summing over the first $`k-1`$ factors.

### The overlap at a fixed shift

For $`v=ga,w=gb`$ with $`g=\gcd(v,w)`$, put $`\ell=gab`$ and $`\mathcal H=\max(a,b)`$. Take $`m`$ in a full residue system mod $`v`$ and $`n\in\mathbb Z`$, unfolding the shared time on the line. The difference of centers is $`k/\ell`$ with $`k=an-bm`$. Each $`k`$ has exactly $`g`$ representatives since all solutions differ by integer multiples of $`(a,b)`$. For any shift $`s`$ a contributing $`k`$ satisfies

```math
|k-\ell s|\le (a+b)/N\le 2\mathcal H/N. \tag{G5}
```

Each representative contributes at most $`2/(Ng\mathcal H)`$ in length. Thus every pair contributes

```math
O\big(N^{-2}+(N\mathcal H)^{-1}\big) \tag{G6}
```

even before any merging.

## 2. Extracting a rectangle of reduced fractions

We use the GCD graph method of [Scale mass §1](../scale-mass/README.md), which adapts the argument of Green and Walker. We give the needed estimates for a density exponent close to two, including the proof of the prime concentration step.

Consider a bipartite graph on two speed sets of size at most $`N`$, with $`E>0`$ edges satisfying

```math
\frac{vw}{\gcd(v,w)^2}\le B_0,\qquad 1\le B_0\le N^3.
```

Fix

```math
\nu=2+10^{-3},\qquad \xi=1-1/8000,\qquad
Z_0=E^\nu/N^{2(\nu-1)}.
```

There are positive integers $`z_1,z_2`$, with

```math
Z=\operatorname{lcm}(z_1,z_2),\qquad
F_0=(Z/z_1)(Z/z_2),\qquad
F_0^{1-\xi}\ll B_0 L^3/Z_0, \tag{G7}
```

and a collection of $`\gg Z_0 F_0^{-\xi} L^{-4}`$ edges in a single rectangle. The rectangle has parameters $`B_1,S_1,B_2,S_2`$ which are powers of two at least one. Write the endpoint fractions in lowest terms,

```math
v=z_1 r/s,\quad w=z_2 u/t,\qquad
(r,s,u,t)\in[B_1,2B_1)\times[S_1,2S_1)\times[B_2,2B_2)\times[S_2,2S_2).
```

For every selected edge

```math
s\mid z_1,\quad t\mid z_2,\quad
\ell(v,w)=Z r u,\qquad F_0 r s u t=\frac{vw}{\gcd(v,w)^2}\le B_0. \tag{G8}
```

In particular $`z_i\le N^{C+3}`$ since $`s,t\le B_0`$. If the collection has $`E_0`$ edges, then

```math
\frac{E_0}{B_1S_1B_2S_2}
  \gg \frac{Z_0}{B_0 L^4}. \tag{G9}
```

The reduced fractions uniquely determine their endpoints in the original graph. In counting possible partners one may use the full integer intervals in the rectangle.

### Proof of the extraction

As in Scale mass, fix the valuations of each side at any subset of primes from the support of the two lists. Let $`n_1,n_2`$ be the retained sizes, $`\rho`$ the new edge density and $`F_0`$ the product of $`p^{|i_p-j_p|}`$ over the fixed primes, where $`i_p,j_p`$ are their prescribed valuations. Maximize

```math
10^{6h}\rho^\nu n_1 n_2 F_0^\xi
```

over nonempty choices of subgraph obtained this way, allowing no fixed primes. Here $`h`$ counts fixed primes below a sufficiently large absolute constant $`P_0`$. The initial objective is at least $`Z_0`$. The extra factor is bounded absolutely, so at the maximum

```math
\rho^\nu n_1 n_2 F_0^\xi\gg Z_0. \tag{G10}
```

At an unfixed prime $`p`$ denote the two vertex proportions by $`\alpha_i,\beta_j`$ according to their valuations, and the edge proportions by $`\pi_{ij}`$. Comparison with fixing this prime gives

```math
\pi_{ij}\le 10^{-6\mathbf1_{p<P_0}/\nu}
\lambda^{|i-j|}(\alpha_i\beta_j)^a,
  \qquad a=1-1/\nu,\qquad \lambda=p^{-\xi/\nu}.
```

Indeed the density on this pair of parts is $`\rho\pi_{ij}/(\alpha_i\beta_j)`$ when the parts are nonempty. Since $`2a>1`$, Cauchy–Schwarz bounds $`\sum_i(\alpha_i\beta_{i+k})^a`$ by one for every integer $`k`$, using zero extension. Also $`\lambda\le4/5`$, so summing shows that every unfixed prime must be at least $`P_0`$.

For small $`\lambda`$, the diagonal sum $`\sum_i(\alpha_i\beta_i)^a`$ is at least $`1-O(\lambda)`$ by bounding the other diagonals geometrically. Cauchy–Schwarz bounds it above by

```math
(\max_i\alpha_i\max_j\beta_j)^{a-1/2}.
```

Both distributions therefore have a point of mass $`1-O(\lambda)`$, and these points coincide. Indeed if they differed, the contribution at the maximum of the first distribution would be $`O(\lambda^a)`$, and the rest would have sum $`O(\lambda^a)`$ by Cauchy–Schwarz. Write $`k_p`$ for the common point, $`x=1-\alpha_{k_p}`$ and $`y=1-\beta_{k_p}`$. Sum the bound on $`\pi_{ij}`$ separately when both, one or neither of $`i,j`$ equal $`k_p`$ to get

```math
1\le (1-x)^a(1-y)^a+O\big(\lambda(x^a+y^a)+(xy)^a\big).
```

For the last term apply the same diagonal bound to the distributions omitting $`k_p`$ and renormalizing whenever the remaining mass is positive. Since $`1-(1-x)^a(1-y)^a\gg x+y`$ and $`2a>1`$, the term $`(xy)^a`$ is absorbed for small $`\lambda`$. Thus $`x+y\ll\lambda(x+y)^a`$, giving $`x+y\ll\lambda^\nu`$. The edge proportion with
$`|i-k_p|+|j-k_p|\ge2`$ is now

```math
\ll (xy)^a+\lambda^2(x^a+y^a)\ll\lambda^{2\nu-2}.
```

Here $`\nu\le3`$. As $`(2\nu-2)\xi/\nu>1`$, choosing $`P_0`$ sufficiently large leaves at least half the maximizing edges good simultaneously at all unfixed primes.

Define $`z_1,z_2`$ by using their prescribed valuations at the fixed primes and $`k_p`$ on both sides at the others. This gives the same $`F_0`$ as in (G7). At each unfixed prime a good edge changes at most one of these two valuations by at most one. The larger valuation is raised by a numerator factor, and lowering one valuation leaves the maximum unchanged. Thus the lcm is $`Z r u`$, and (G8) follows by comparing valuations.

The good edges number at least $`\rho n_1 n_2/2\gg Z_0 F_0^{-\xi}`$ by (G10). They number at most $`O((B_0/F_0)L^3)`$ by counting positive quadruples with product at most $`B_0/F_0`$. These inequalities prove (G7). Splitting the four factors into dyadic intervals costs $`O(L^4)`$ choices. One rectangle has the stated count. Since $`B_1 S_1 B_2 S_2\le B_0/F_0`$ and $`F_0\ge1`$, its density satisfies (G9).

## 3. Removing groups of bounded normalized size

Start with all far labels. Whenever at least $`N^2/T_0^3`$ ordered pairs in the current list satisfy $`\mathcal H(v,w)\le NT_0`$, use these pairs as edges between two copies of the list. Take $`B_0=N^2 T_0^2`$ in §2, using $`vw/\gcd(v,w)^2\le\mathcal H^2`$ and $`T_0=N^{o(1)}`$. Then $`Z_0\ge N^2 T_0^{-3\nu}`$ and

```math
F_0^{1/8000}\ll L^3 T_0^{2+3\nu}\le T_0^{9}
```

for large $`N`$, absorbing the absolute constant as well. Hence $`F_0\le T_0^{72000}`$. The selected rectangle contains at least $`N^2/T_0^{72008}`$ edges, thus at least $`N/T_0^{72008}`$ endpoints on each side. The number of possible $`(u,t)`$ in the rectangle is at most $`B_2 S_2`$, so $`B_2 S_2\ge N/T_0^{72008}`$. By (G8), each left endpoint has

```math
r s\le N T_0^{72010}.
```

There are at most

```math
N T_0^{72010}
\sum_{\substack{s\mid z_1\\s>Y^{1/1000}}}\frac1s
  \ll N T_0^{72010} R^{O(1)}
\exp\big(-(\log Y)/(1000R)\big)
  =o(N/T_0^{72008})
```

left endpoints with the indicated large $`s`$, by (G4) and the definition of $`T_0`$. Remove from the current list the selected left endpoints with $`s\le Y^{1/1000}`$, grouping them by $`s`$. There are at least $`N/T_0^{72009}`$ such endpoints. Each group consists of multiples of a single integer $`z_1/s`$, with multipliers at most $`N T_0^{72010}`$. The vertices omitted from this extraction stay on the current list.

Repeat at most $`T_0^{72009}`$ times, keeping every removed group. Since $`T_0=Y^{o(1)}`$, the total number of groups is at most $`Y^{1/500}`$ and the normalized speeds within any one group are at most $`N Y^{1/1000}`$, for large $`N`$. At termination the remainder $`W`$ has fewer than $`N^2/T_0^3`$ pairs with $`\mathcal H\le NT_0`$. In particular (G6) bounds the entire contribution from pairs in $`W`$ with

```math
N/T_0\le\mathcal H\le N T_0
```

by $`O(T_0^{-2})=o(A^{-M})`$ at every shift. No speed or center has yet been lost from the union.

### Conditional estimate for the removed groups

Fix one of these groups, with speeds $`v=g_0 a`$ where $`a\le N Y^{1/1000}`$. Use its unmerged count. Condition $`m\in\{0,\ldots,H-1\}`$ on $`m\equiv c\bmod d`$, $`d\le A^M`$. The one-row Fourier coefficient of the arc at a nonzero harmonic $`k`$ has magnitude at most $`u_k=\min(2/N,1/|k|)`$. The conditional shift average contributes a multiplier bounded in magnitude by

```math
\ll \min(1,d/(H\|k d v\vartheta\|)).
```

Use $`K=\lceil N Y^{1/16}\rceil`$. Call $`1\le k\le K`$ exceptional at $`v`$ when $`\|k d v\vartheta\|\le Y^{1/4}/H^*`$. Their number is $`O(NY^{-1/3})`$, uniformly. Indeed take a reduced Dirichlet approximation to $`dv\vartheta`$ with cutoff $`Q=\lceil N H^*/Y\rceil`$ and error at most $`1/(qQ)`$. The denominator satisfies $`q>Y^{1/2}`$, since otherwise $`qd\le Y`$ and dividing through by $`d`$ would contradict (G1). In each block of at most $`q`$ consecutive indices the phases lie within $`1/q`$ of a translate of distinct points of the $`1/q`$ grid, by anchoring the error at the first point and using $`q\le Q`$. This bounds the count by

```math
O\big((K/q+1)(1+q Y^{1/4}/H^*)\big)
  =O(NY^{-1/3}).
```

On the other indices through $`K`$ the multiplier is $`O(Y^{-1/5})`$.

After removing the constant coefficient, the multiplicity at frequency $`g_0 k a`$ within this group is at most $`\tau(|k|a)\le\tau(|k|)\tau(a)`$. At each $`a`$ we have

```math
\sum_{k\ \mathrm{exceptional}}\tau(k)
  \ll (N Y^{-1/3})^{1/2}\big(K(1+\log K)^3\big)^{1/2}
  \ll N Y^{-1/8}
```

by Cauchy–Schwarz and $`\tau(k)^2\le\tau_4(k)`$, the latter checked on prime powers. We also have

```math
\sum_{k\ge1}\tau(k)u_k^2\ll L/N,\qquad
\sum_{k>K}\tau(k)u_k^2\ll L/K
```

by dyadic summation. Parseval and Cauchy–Schwarz at each frequency now bound the variance of the conditional count by

```math
\ll \sum_{a\le N Y^{1/1000}}\tau(a)
  \left(\frac{Y^{-1/8}}{N}+\frac{L Y^{-2/5}}N+\frac LK\right)
  \ll Y^{-1/20}.
```

The argument may first be applied to finite Fourier truncations and then passed to the $`L^2`$ limit. Summing the centered norms over the groups gives at most $`O(Y^{1/500-1/40})=o(A^{-M})`$ by the triangle inequality. Their total mean is exactly twice their number of speeds divided by $`N`$. This proves the first estimate of §1.

## 4. Dense translated overlaps force alignment

Here we bound the nonaligned contribution for

```math
N^{1-1/16000}\le\mathcal H<N/T_0.
```

The argument works before the group removals as well. Take a dyadic range

```math
N/(2K)<\mathcal H\le N/K,\qquad
T_0\le K\le N^{1/16000}.
```

Fix $`0<|j|\le H`$. By (G5) at most one integer $`k`$ can contribute at each pair, and

```math
|k-\ell j\vartheta|\le 2/K. \tag{G11}
```

Make an edge when an overlap occurs which fails (G2). There are fewer than $`N^2/K^{1+\kappa}`$ such ordered pairs for large $`N`$.

To prove this, assume the opposite. Use §2 with $`B_0=N^2/K^2`$. Since $`Z_0\ge N^2/K^{\nu(1+\kappa)}`$ and $`\nu(1+\kappa)-2<0.0031`$, (G7) gives $`F_0^{1/8000}\le K^{0.004}`$, so

```math
F_0\le K^{32}.
```

The absolute constants and fixed powers of $`L`$ are absorbed uniformly since $`K\ge T_0`$. The selected rectangle has at least $`N^2/K^{35}`$ edges, and by (G9) its density is at least $`\delta=K^{-1/200}`$.

There are at least $`\delta B_1 S_1`$ different left endpoints. Since $`s\mid z_1`$, their count is at most $`B_1\tau(z_1)`$. Applying this on both sides gives

```math
S_1,S_2\le K^{1/200} N^{o(1)}.
```

Each side also has at least $`N/K^{35}`$ distinct endpoints by the edge count, so

```math
B_1,B_2\ge N^{1-o(1)}K^{-36}\ge N^{0.99}.
```

Choose an edge whose left endpoint has at least $`\delta B_2 S_2/4`$ partners and whose right endpoint has at least $`\delta B_1 S_1/4`$ partners. The discarded low degrees on each side account for at most a quarter of the lower bound on the edge count.

Fix this left endpoint $`v=z_1 r/s`$. Since $`t`$ has at most $`S_2`$ choices, at least $`B_2 K^{-1/100}`$ distinct integers $`u\in[B_2,2B_2)`$ satisfy

```math
\|u\alpha\|\le 2/K,\qquad \alpha=Z r j\vartheta,
```

by (G8) and (G11). Take a reduced Dirichlet approximation $`p/q`$ to $`\alpha`$ with cutoff $`Q=\lceil B_2\sqrt K\rceil`$. The same block count as in §3 bounds this number by

```math
O\big((B_2/q+1)(1+q/K)\big)
  =O(B_2/q+1+B_2/\sqrt K).
```

Consequently $`q\le K^{1/50}`$ and

```math
|\alpha-p/q|\le 1/(q B_2\sqrt K).
```

Put $`r_v^*=p/(q Z r j)`$. Since $`v=z_1 r/s`$, this gives

```math
\operatorname{den}(v r_v^*)\le q |j| (Z/z_1)s
  \le K^{33}N^{o(1)}\le N^{1/20},\qquad
|v(\vartheta-r_v^*)|\le 1/B_2\le N^{-1+1/20}.
```

Here $`Z/z_1\le F_0`$, $`|j|\le H=N^{o(1)}`$, and $`K\le N^{1/16000}`$. For the selected edge, $`\ell j r_v^*=up/q`$, whence

```math
|k-\ell j r_v^*|\le 2/K+2/(q\sqrt K)<1/q.
```

It follows that $`\ell j r_v^*=k`$ exactly. Starting at the right endpoint gives the corresponding rational $`r_w^*`$, also with $`\ell j r_w^*=k`$, since the contributing integer is unique. Thus $`r_v^*=r_w^*`$ and $`k/\ell`$ equals $`j`$ times that common rational. This proves (G2), contradicting the definition of the edge.

By (G6), the nonaligned contribution in this range is at most $`O(K^{-\kappa})`$. Sum over $`K=T_0\,2^i`$ to get $`O(T_0^{-\kappa})=o(A^{-M})`$ uniformly in the shift.

## 5. Quantitative correlation at large ratios

For $`\mathcal H\ge N T_0`$ we prove, uniformly in the real shift $`s`$,

```math
\int I_v(t)I_w(t+s)\,dt
  \le \mu_v\mu_w+o(A^{-M}/N^2). \tag{G12}
```

We use the displaced determinant argument of [Index colors](../index-colors/shifts.md). Here the polynomial bound on the speeds allows a quantitative truncation.

At numerator $`m`$ the decision to keep $`m/v`$ depends only on $`\gcd(m,v)`$ and is nonincreasing in the divisibility order. In fact a smaller speed $`v'`$ has this center precisely when $`v/\gcd(v,v')\mid m`$. The indicator of retaining this center will be called its mask. Write $`\alpha_v=N\mu_v/2`$ for its average over $`m\bmod v`$. Put $`U=T_0^{1/4}`$. In evaluating each mask set the valuations at primes above $`U`$ to zero. This can only increase the mask and raises its average by at most

```math
\sum_{\substack{p\mid v\\p>U}}1/p
  \ll_C L/U=o(A^{-M}).
```

Write $`\tilde\alpha_v,\tilde\alpha_w`$ for the enlarged averages.

Use $`a,b,g,\ell`$ and $`k`$ as in (G5), and let $`B=\mathcal H/N\ge T_0`$. For a given $`k`$ let $`P(k)`$ be the average product of enlarged masks over the $`g`$ representatives. Put

```math
b_0=\prod_{p\le U}p^{\nu_p(\ell)}\le N^{2C}.
```

Then $`P(k)=f(\gcd(k,b_0))`$ for some $`0\le f\le1`$, with average $`\tilde\alpha_v\tilde\alpha_w`$ over $`k\bmod b_0`$. To see this take integers $`x,y`$ with $`ay-bx=1`$ and write

```math
m=xk+ah,\qquad n=yk+bh.
```

Varying $`h\bmod g`$ gives the representatives up to simultaneous translation by $`(v,w)`$. The product is periodic in $`h`$ with periods $`g`$ and $`b_0`$, so its average also equals that over $`h\bmod b_0`$. Scaling $`k,h`$ by a common unit mod $`b_0`$ preserves the masks, and the unit orbits of $`k`$ are its gcd classes. When $`k,h`$ are independently uniform modulo $`b_0`$, the two outputs are independently uniform by the determinant condition. This proves both assertions.

### Short sums of the mask product

For every translated real interval $`J`$ of length at most $`4B`$,

```math
\sum_{k\in J\cap\mathbb Z} P(k)
  = |J|\tilde\alpha_v\tilde\alpha_w+o(BA^{-M}). \tag{G13}
```

Use Möbius inversion $`f(z)=\sum_{d\mid z} c_d`$ with $`|c_d|\le\tau(d)`$ on divisors of $`b_0`$. For the truncation $`d\le U`$, replacing divisibility counts on $`J`$ by $`|J|/d`$ costs $`O(U(1+\log U))`$. We bound the truncation error pointwise by

```math
\left| f(z)-\sum_{\substack{d\mid z\\d\le U}}c_d\right|
  \le 2\sum_{\substack{e\mid z\\ U<e\le U^2}}\tau_3(e)
  \qquad (z\mid b_0).
```

For $`z\le U`$ the error vanishes. For $`z>U`$ every $`d\mid z`$ with $`d\le U`$ extends to at least one such $`e`$ by multiplying in prime factors of $`z/d`$ until first exceeding $`U`$. All those primes are at most $`U`$. Now use $`\sum_{d\mid e}\tau(d)=\tau_3(e)`$ and $`|f(z)|\le1`$.

Apply this inequality to $`z=\gcd(k,b_0)`$ both on the interval and for the uniform law modulo $`b_0`$, scaling the latter by $`|J|`$. The combined cost is at most

```math
\ll U^2(1+\log U)^2+
  B\sum_{\substack{e\mid b_0\\e>U}}\frac{\tau_3(e)}e
  =o(BA^{-M})
```

by (G4), $`B\ge T_0`$ and $`U=T_0^{1/4}`$. This proves (G13) even when the interval contains zero.

### Integrating the overlap

Let $`\Phi(x)`$ be the overlap length of intervals of radii $`1/(Nv),1/(Nw)`$ with centers a distance $`|x|`$ apart. The original pair integral is at most

```math
g\sum_{k\in\mathbb Z} \Phi(k/\ell-s)P(k).
```

The positive superlevel sets of $`\Phi(k/\ell-s)`$ in the real variable $`k`$ are intervals of length at most $`4B`$ by (G5). Use (G13) on them and integrate over the levels. The error is at most $`g\|\Phi\|_\infty\,o(BA^{-M})=o(A^{-M}/N^2)`$ by $`\|\Phi\|_\infty\le2/(Ng\mathcal H)`$. The main term equals

```math
g\ell\tilde\alpha_v\tilde\alpha_w\int_{\mathbb R}\Phi(x)\,dx
  =\frac4{N^2}\tilde\alpha_v\tilde\alpha_w
  =\mu_v\mu_w+o(A^{-M}/N^2).
```

Here $`g\ell=vw`$ and the integral of the overlap is the product of the two interval lengths. This proves (G12). Sum over the large-ratio pairs, bound the sum of their mean products by $`\mu_W^2`$, and add the errors of §§3–4 to obtain (G3).
