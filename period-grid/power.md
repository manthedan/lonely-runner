# A power bound for unaligned translated winners

[Main results and proof index](README.md)

Let $`V\subset[1,N^C]`$ be at most $`N`$ distinct positive integers, with $`C`$ fixed. At the centers $`u/v`$ of speed $`v`$ place masks $`r_v(u)\in[0,1]`$ depending only on $`(u,v)`$ and nonincreasing under divisibility of this gcd. Assume their sum at each rational center is at most one. In particular the masks may select the winning centers in $`V`$ or any larger list. Let $`I_v(t)`$ count hits of radius $`1/(Nv)`$ in time multiplied by these masks and put $`\mu_v=\int I_v`$.

Take $`Z\to\infty`$, $`Z^{10^6}\le H=\lfloor H^*\rfloor=N^{o(1)}`$ and any $`1\le d\le Z`$. Draw $`m,m'`$ independently and uniformly in a fixed class modulo $`d`$ from $`[0,H)`$, and let $`j=m'-m`$. Write

```math
B_{vw}=\mathbb E_j\int I_v(t) I_w(t+j\vartheta)\,dt
```

and use $`B_{vw}^\circ`$ for the same average omitting [aligned overlaps](short.md) at $`j\ne0`$.

**Theorem.** Assume the strengthened far condition

```math
|v\vartheta-a/b|> Z^{10^6}/(NH^*)\qquad
(v\in V,\ a\in\mathbb Z,\ 1\le b\le N^{1/20}).\tag{P1}
```

Uniformly in the residue class,

```math
\sum_{v,w}(B^\circ_{vw}-\mu_v\mu_w)_+\ll Z^{-1/1000}.\tag{P2}
```

For $`h(v,w)=\max(v,w)/(v,w)\ge N/Z`$, one may use $`B_{vw}`$ itself. For $`h>NZ`$ the bound works at arbitrary displacements, without (P1), an upper bound on the speeds or the center-sum condition. The [comparison of translated overlaps](ideal.md) uses the estimates proved on the way to (P2), including (P7), with (P1) omitted.

## 1. Reduced prime factors

Set $`v=G A,w=G B`$ with $`(A,B)=1`$ and $`G=(v,w)`$. Write $`D=AB`$, $`\ell=GAB`$ and

```math
W(D)=\prod_{p\mid D}(1-p^{-3/4})^{-4}.
```

For $`R\to\infty`$ there are $`O(N^2 R^{-5})`$ pairs with

```math
h\le 2RN,\qquad W(D)>R^{1/1000}.\tag{P3}
```

To see this we record a variant of [Scale mass §1](../scale-mass/README.md#1-a-weighted-gcd-graph-estimate-with-structure). Take $`W_*(D)=W(D)^{20000}`$ and consider edges with $`D/W_*(D)\le B_0`$ between two dyadic speed ranges with $`n_i,n_l`$ vertices. At density $`\rho>0`$,

```math
\rho^{5/2} n_i n_l\ll B_0 .\tag{P4}
```

Use the maximizing graph argument in [Common periods §2](../common-periods/gcd.md#2-extracting-a-rectangle-of-reduced-fractions) with $`\nu=5/2,\ \xi=9/10`$, replacing $`F^\xi`$ in the objective by $`(F/W_*(F))^\xi`$ for the product $`F`$ of fixed-prime valuation differences. For fixing a prime $`p<P_0`$ include an additional objective factor $`10^8W_*(p)^\xi`$. The product of these factors is bounded absolutely since $`P_0`$ is a sufficiently large absolute constant. At an unfixed prime the edge proportions then satisfy

```math
\pi_{ij}\le
\begin{cases}
  10^{-8/\nu}p^{-|i-j|\xi/\nu}(\alpha_i\beta_j)^{1-1/\nu},&p<P_0,\\
  \lambda_p^{|i-j|}(\alpha_i\beta_j)^{1-1/\nu},&p\ge P_0,
\end{cases}\qquad
\lambda_p=p^{-\xi/\nu} W_*(p)^{\xi/\nu}.
```

Here $`\alpha,\beta`$ are the two marginal vertex proportions by valuation. The sum in the first line is less than one by Cauchy on each diagonal, so all small primes are fixed. In the second line $`\lambda_p\ll p^{-\xi/\nu}`$, and the calculation there gives exceptional edge proportion $`O(\lambda_p^{2\nu-2})=O(p^{-27/25})`$. Thus at least half the edges of the maximizing graph are good. On them, writing $`v=z_1r/s,\ w=z_2u/t`$ in lowest terms relative to the two chosen scales, one has $`D=Frsut`$.

On a dyadic speed range the number of possible endpoints with $`rs/W_*(rs)\le U`$ is $`O(U)`$. For $`rs\le U`$ use the box in [Short §1](short.md#1-choosing-two-speed-intervals). For $`2^j U<rs\le2^{j+1}U`$, $`j\ge0`$, the box has area $`O(2^j U)`$ and $`W_*(r)W_*(s)>2^j`$. The second-moment bound

```math
\sum_{n\le X}W_*(n)^2\le X\prod_p(1+(W_*(p)^2-1)/p)\ll X
```

follows by expanding and using $`W_*(p)^2-1=O(p^{-3/4})`$. Thus these boxes cost $`O(2^{-j}U)`$ each by Markov. Some good edge therefore has both $`rs/W_*(rs)\gg\rho' n'_1`$ and $`ut/W_*(ut)\gg\rho'n'_2`$ at the maximizing density and sizes. Since $`D/W_*(D)`$ is at least the product of these two quantities and $`F/W_*(F)`$, one gets

```math
(F/W_*(F))(\rho')^2n'_1n'_2\ll B_0.
```

Use $`F/W_*(F)\gg1`$ from $`W_*(p)\le p`$ for all sufficiently large primes. Comparing with the objective proves (P4).

For (P3), set $`B_0=8N^2R^{-18}2^{-|i-l|}`$ in (P4), using $`D\le 8R^2N^2\,2^{-|i-l|}`$ on the dyadic parts. Summing by the Cauchy calculation of Short §1 gives $`O(N^2 R^{-36/5})`$ as desired.

## 2. A conditional determinant estimate

We treat two regimes, using $`R`$ for the scale in the error term.

* Large heights $`NR<h\le2NR`$ with $`R\ge Z`$ allow any real shift $`s`$.
* Middle heights $`N/Z\le h\le NZ`$ use $`R=Z`$ and random $`s=j\vartheta`$. Assume for now

```math
\|q\ell\vartheta\|>R^{1000}/H
  \qquad(1\le q\le R^{1000}).\tag{P5}
```

In both regimes define

```math
w_n=N^2G\,\mathbb E_s\Phi(n/\ell-s),
```

where $`\Phi`$ is the overlap length of intervals of radii $`1/(Nv),1/(Nw)`$. We record the following properties.

1. For $`1\le b\le R^{1/2}`$, each residue class has mass $`4/b+O(R^{-1})`$ in the large regime. Indeed for fixed $`s`$ the function of the real variable $`n`$ has integral four and total variation at most $`4/R`$. In the middle regime for $`1\le b\le R^{25}`$ the corresponding bound is $`4/b+O(R^{-50})`$.
2. For every prime $`p>R^{20}`$ the sum of $`w_n`$ over $`p\mid n`$ is $`O(R^{-1})`$ in the large regime and $`O(R^{-3})`$ in the middle regime. This includes $`n=0`$. The large case follows by the same variation bound.

For the first middle bound use the progression average with $`1\le k\le R^{300}`$. The Fourier coefficient at $`k`$ of the law of $`j\ell\vartheta/b\bmod1`$ is bounded by

```math
O\left(\frac{d}{H\|kd\ell\vartheta/b\|}\right)\ll R^{-900},
```

since $`kd\le R^{301}`$ and (P5) holds. Hence its interval discrepancy is $`O(R^{-100})`$. Indeed convolve indicators of intervals enlarged or shrunk by $`R^{-100}`$ at each end with the Fejér kernel of order $`\lfloor R^{300}\rfloor`$. Its integral beyond this window is $`O(R^{-200})`$ by the bound $`O(R^{-300}/\|x\|^2)`$. This gives upper and lower bounds with additive $`O(R^{-200})`$ and Fourier errors at most $`O(R^{300}R^{-900})`$. To apply this estimate, for each residue $`a\bmod b`$ use the function

```math
F_a(y)=N^2G\sum_{n\equiv a\ (b)}\Phi((n-by)/\ell).
```

It has period one and integral $`4/b`$ over a period, since $`G\ell=vw`$ and $`\int_{\mathbb R}\Phi=4/(N^2vw)`$. At $`y=j\ell\vartheta/b`$ its expectation is precisely the mass of the residue. On $`[0,1)`$ there are $`O(R)`$ contributing terms since $`|n-by|\le2R`$, each a nonnegative trapezoid at peak $`O(R)`$. Integrating the interval discrepancies over the positive superlevel sets of each term gives the claimed bound for $`w_n`$.

For the second middle bound, a contribution requires $`\|j\ell\vartheta/p\|\le 2R/p`$, and at most one multiple of $`p`$ contributes per $`j`$, with weight $`O(R)`$. If this event has probability at least $`R^{-4}`$ then, since every $`j`$ has probability $`O(d/H)`$, at least $`H R^{-6}`$ distinct positive $`j\le H`$ obey it. Two of these differ by $`q\le R^7`$. Put $`\delta=\|q\ell\vartheta/p\|\le4R/p`$. If $`\delta>0`$ the number of such $`j`$ is

```math
O((H\delta+1)(1+qR/(p\delta)))
  \ll H R^{-12}+1+R^8/(p\delta),
```

by counting nearest integers to $`j\delta`$. Thus $`\delta\ll R^{14}/(pH)`$ also when $`\delta=0`$. This contradicts (P5) after multiplication by $`p`$.

### Common primes

Fix $`b\le K=R^{1/10}`$. Consider primes $`p\mid G`$ with $`p\nmid D b`$. In the determinant representatives

```math
u=xn+A t,\qquad u'=zn+B t,\qquad A z-B x=1,\qquad t\bmod G,
```

both numerator valuations at these primes have uniform-residue marginal laws for every $`n`$. Use $`T_p(n)`$ for the conditional expectation operator of one valuation given the other on centered functions. As in [Index colors §3](../index-colors/shifts.md#3-averaging-the-large-common-primes), the norm is at most

```math
\rho_p(n)=\mathbf1_{p\mid n}+\mathbf1_{p\nmid n}/(p-1).
```

For $`p\mid n`$ use contraction. Otherwise the events $`p\mid u`$ and $`p\mid u'`$ are disjoint with individual probabilities $`1/p`$. The covariance of two functions of the respective valuations is unchanged if each is replaced by its conditional expectation given its own divisibility indicator. The centered binary spaces have dimension one with absolute correlation $`1/(p-1)`$.

The operator depends only on the valuation of $`n`$ by local unit scaling. Its average at a uniform residue $`n`$ modulo $`p^{\nu_p(G)}`$ vanishes since the determinant-one substitution gives independence. For every nonempty set $`S`$ of such primes we claim

```math
\left\|\sum_{b\mid n}w_n\bigotimes_{p\in S} T_p(n)\right\|
  \ll R^{-1/40}/b .\tag{P6}
```

If a prime $`p\in S`$ exceeds $`K`$ use just $`\rho_p(n)`$. The constant part costs $`O(1/(bK))`$. For $`p\le R^{20}`$ the multiples of $`bp`$ cost $`O(1/(bp)+R^{-1})`$ by property 1 (using the unrestricted variation bound in the large regime). For larger $`p`$ use property 2. This proves (P6) in this case.

Otherwise let $`P=\prod_{p\in S}p`$. If $`P\ge K`$, take a subproduct $`K\le P'\le K^2`$. The product of $`\rho_p(n)`$ on this subproduct has average $`2^{\omega(P')}/P'\ll(P')^{-1/2}`$ modulo $`P'`$. Thus property 1 applied modulo $`bP'`$ bounds the norm by

```math
O\left(K^{-1/2}/b+P'/R\right).
```

Suppose $`P<K`$. Write $`z(n)=\prod_{p\mid P}p^{\nu_p(n)}`$ with $`z(0)=\infty`$. For $`z(n)\le K`$ the operator product is determined by $`z(n)`$, and a given $`z(n)=z`$ is described by at most $`P`$ residue classes modulo $`zP`$. By property 1 and CRT the weighted average restricted to these $`z`$ differs from $`4/b`$ times the independent Haar average there by $`O(KP/R)`$ in norm. For $`z(n)>K`$ some divisor $`e`$ of $`n`$ supported on $`P`$ satisfies $`K<e\le K^2`$. Indeed multiply factors until first exceeding $`K`$. For zero use a power of any prime in $`P`$. By property 1 modulo $`be`$ the cost of the omitted tail in both averages is

```math
O\left(K^2/R+b^{-1}K^{-1/2}
  \prod_{p\mid P}(1-p^{-1/2})^{-1}\right)
  \ll K^2/R+b^{-1}K^{-2/5}.
```

Here the product is $`O(P^{1/10})`$ by comparison prime by prime outside a fixed finite set. The full independent Haar average is zero by independence across primes and centering. This proves (P6).

### Combining the prime factors

On pairs outside (P3) enlarge both masks by setting valuations at primes $`p\mid D`$, $`p>K`$, to zero. By monotonicity this gives an upper bound. For either mask its mean over all numerators increases by at most

```math
\sum_{\substack{p\mid D\\p>K}}1/p
  \ll K^{-1/4}W(D)\ll R^{-0.024}.
```

Set $`b_0=\prod_{p\mid D,\ p\le K}p^{\nu_p(\ell)}`$. Let $`F(n)`$ be the joint probability distribution of the capped numerator valuations at primes dividing $`b_0`$, with the two natural caps given by the respective speed valuations. Use the determinant representatives above with $`t`$ uniform modulo $`G`$. This distribution depends only on $`(n,b_0)`$ by unit scaling. Distinct primes are independent here and also independent of the common-prime variables used in (P6). These assertions follow by taking $`t`$ uniform modulo any multiple of $`G`$, since simultaneous translation by $`(v,w)`$ preserves the masked inputs.

Apply Möbius inversion to $`F`$ on divisors of $`b_0`$ with signed-measure coefficients $`c_b`$ of total absolute mass at most $`\tau(b)`$. By the truncation argument of [Common periods §5](../common-periods/gcd.md#short-sums-of-the-mask-product),

```math
\left\|F(n)-\sum_{\substack{b\mid(n,b_0)\\b\le K}} c_b\right\|_1
  \le2\sum_{\substack{e\mid(n,b_0)\\K<e\le K^2}}\tau_3(e).
```

Here $`\tau_k`$ counts ordered $`k`$-factorizations, $`\tau=\tau_2`$. By property 1 the total error summed with weights $`w_n`$ and also with mass four times the uniform law modulo $`b_0`$ is

```math
\ll K^2(1+\log K)^2/R+
  K^{-1/4}\sum_{e\mid b_0}\frac{\tau_3(e)}{e^{3/4}}
  \ll R^{-0.024}
```

since $`W(D)\le R^{1/1000}`$ on the pairs under consideration.

Write $`\tilde r_v,\tilde r_w`$ for the enlarged masks. Unfolding the centers as in [the pair calculation](../common-periods/gcd.md#the-overlap-at-a-fixed-shift) expresses $`N^2`$ times the enlarged pair integral as

```math
\sum_n w_n\,\mathbb E_{t\bmod G}
\big[\tilde r_v(xn+At)\tilde r_w(zn+Bt)\big].
```

Here $`x,z`$ satisfy $`Az-Bx=1`$ as above. Use the truncated formula for $`F(n)`$. For each $`b`$ in it fix an outcome in the support of $`c_b`$. The two masks at that outcome have norms at most one as functions on the remaining common-prime spaces. The weighted operator sum on those spaces over $`b\mid n`$ preserves the orthogonal splitting by subsets of centered coordinates. Indeed the space of each valuation splits into constants and centered functions. On their tensor product each summand indexed by a nonempty centered set $`S`$ has the operator of (P6), tensored with identities on the other constant coordinates. The bound is uniform in $`S`$ and thus bounds the norm on the entire complement of the constants. On the constants it acts by $`4/b+O(R^{-1})`$ by property 1. Thus the cost of replacing the common inputs by independent ones and the weight by $`4/b`$ is

```math
\ll\sum_{b\le K}\tau(b)(R^{-1/40}/b+R^{-1})\ll R^{-1/50}.
```

These replacement weights are exactly the main terms for four times the uniform law in the truncated expansion for $`F`$. Restoring the full formula under that law, the numerator outputs are independent by the determinant-one substitution. Consequently the averaged pair correlation differs on the upper side from $`\mu_v\mu_w`$ by $`O(N^{-2} R^{-1/50})`$, restoring the original masks with the stated one-sided error. The pairs in (P3) contribute $`O(R^{-4})`$ altogether by the raw bound $`O(R/N^2)`$. Summation over $`R=Z\,2^i`$ proves the large-height assertion.

## 3. The middle exceptional pairs share a rational

We prove a more precise assertion applicable without (P1). Among pairs with $`N/Z\le h\le NZ`$ failing (P5), all but at most $`N^2 Z^{-2}`$ each have a rational $`r_*`$ common to both endpoints of the pair, possibly depending on that pair, with

```math
\max(v,w)|\vartheta-r_*|\le Z^{10^5}/(NH^*),
  \quad \max(\operatorname{den}(vr_*),\operatorname{den}(wr_*))\le N^{1/20},
  \quad \operatorname{den}(\ell r_*)\le Z^{5000}.\tag{P7}
```

Make the contrary edges. Suppose they number at least $`N^2 Z^{-2}`$ and use the notation and proof of [Short §§1–2](short.md), with the lcm of the chosen scales now called $`Z_*`$ and $`B=2N^2 Z^2 2^{-|i-l|}`$. The graph proof through (2) there holds with this bound. In summing over speed ranges the pairs with $`2^{|i-l|}>Z^8`$ and those with $`Z_0/B<Z^{-8}`$ each contribute $`O(N^2 Z^{-6/\nu})=o(N^2 Z^{-2})`$. Thus take a pair of ranges with

```math
B\ge2N^2 Z^{-6},\qquad Z_0/B\ge Z^{-8}.
```

By Short (2) $`F^{1/8000}\ll Z^8`$, so $`F\le Z^{65000}`$. As there, the retained good edges satisfy

```math
v=z_1 r/s,\quad w=z_2 u/t,\quad \ell=Z_* r u,\quad
1\le r\le B_1,\quad 1\le u\le B_2,\quad
1\le s\le S_1,\quad 1\le t\le S_2.
```

The count $`E'`$ in this full box is $`\gg Z_0 F^{-\xi}`$ and the density is $`\gg (Z_0/B)^2`$. In particular

```math
E'\ge N^2 Z^{-65016},\qquad E'\ge Z^{-17} B_1 B_2 S_1 S_2.
```

As $`s\mid z_1,t\mid z_2`$, we have $`S_1,S_2\le Z^{17}N^{o(1)}=N^{o(1)}`$, and $`B_1,B_2\ge N^{1-o(1)}`$ as in Short §2.

Retain only edges with each of the four entries at least $`Z^{-18}`$ times its upper bound, leaving at least half the edges. Since $`h\le NZ`$ this gives

```math
B_1 S_2,\ B_2 S_1\le N Z^{37}
```

by $`\ell/w=(Z_*/z_2)rt`$ and $`\ell/v=(Z_*/z_1)su`$. Using the product lower bound from $`E'`$ yields

```math
B_1 S_2,\ B_2 S_1\ge N Z^{-65053}.
```

Pigeonhole the denominator failing (P5). For one $`q\le Z^{1000}`$ there are at least $`Z^{-1018} B_1B_2`$ different pairs $`(r,u)`$ as above satisfying

```math
\|q Z_* r u\vartheta\|\le Z^{1000}/H.
```

For use twice, if at least $`U Z^{-a}`$ integers $`1\le i\le U`$ have $`\|i\alpha\|\le \xi`$ with $`U=N^{1-o(1)}`$ or larger, $`0<a\le3000`$ and $`\xi\le Z^{-10000}`$, then

```math
\|q'\alpha\|\le Z^{2a+3}\xi/U
  \qquad (1\le q'\le Z^{a+1}).
```

Indeed choose $`q'`$ as a gap between two of these integers, so $`\delta=\|q'\alpha\|\le2\xi`$. For $`\delta>0`$ the count is at most $`O((U\delta+1)(1+q'\xi/\delta))`$ by considering nearest integers to $`i\delta`$, proving the bound.

Apply first to the partners $`u`$ of at least $`B_1 Z^{-1020}`$ values of $`r`$ with $`a=1020`$. Pigeonhole $`q'`$ and apply to the resulting values of $`r`$ with $`a=2042`$. This gives

```math
\|Q Z_*\vartheta\|\le Z^{7200}/(H B_1 B_2),\qquad
1\le Q\le Z^{4100}.
```

Taking the nearest integer divided by $`Q Z_*`$ yields $`r_*`$. For each retained edge

```math
\operatorname{den}(\ell r_*)\le Q,\qquad
\operatorname{den}(v r_*)\le Q F S_1=N^{o(1)},
```

and

```math
v|\vartheta-r_*|
  \le\frac{Z^{7200+18}}{H B_2 S_1}
  \le \frac{Z^{10^5}}{N H^*}.
```

The analogous bounds hold for $`w`$. This is (P7), a contradiction.

Using the raw bound $`O(Z/N^2)`$ on the remaining exceptional pairs and §2 on the rest, we obtain the claimed middle estimate after omitting the pairs in (P7). Under (P1) there are no such pairs. For $`h<N/Z`$ use [the short-height bound](short.md), valid uniformly with $`T=Z\to\infty`$, for the unaligned nonzero shifts. The zero shifts contribute $`O(d/H)`$ by the bounded second moment of the masked count. Indeed this moment is at most six. At identical centers the pointwise sum of marks is at most one, and at distinct centers each ordered pair of speeds costs at most $`4/N^2`$ by [the elementary displacement bound](../short-relations/moments.md#1-two-nearby-times). This proves (P2).
