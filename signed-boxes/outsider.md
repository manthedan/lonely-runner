# Additional speeds and a shifted return test

[Main results and proof index](README.md)

We use the assumptions and notation of the [kernel argument](kernel.md). In particular $`U`$ is a set of at most $`N`$ coefficient vectors in the progression, $`\kappa=P^{-3d}`$, $`\Delta=P^{-4d}`$ and $`T=P^{100d^2}`$. Let $`W`$ be an arbitrary set of at most $`N`$ additional positive integer speeds. The full speed set is

```math
V=\{|n\cdot b|: b\in U\}\cup W.
```

Assume the two parts are disjoint, deleting any repetitions from $`W`$.

**Additional speeds.** If $`|W|\le\kappa N/32`$, then $`p_N(V)\ge P^{-30d^2}`$. For the completely rough denominators just below $`N`$ the average conditional count of hits of $`W`$ is at most $`2|W|/N+O_d(\Delta)`$ under the size condition of Section 2.

**Shifted test.** Fix any $`\phi\in(\mathbb R/\mathbb Z)^d`$ and $`0<\lambda\le1/2`$. If

```math
\#\{b\in U:\ \|b\cdot\phi\|\ge\lambda-\Delta\}
\ \ge\ |V|-\lambda N+\kappa N, \tag{1}
```

then $`p_N(V)\ge P^{-30d^2}`$. For example one can take $`\lambda=1/2`$ and $`\phi=h/2`$ for any integral $`h`$. This tests whether $`b\cdot h`$ is odd on at least $`|V|-N/2+\kappa N`$ of the structured rows. There is no smallness assumption on $`|W|`$ for this implication.

## 1. Crossing a progression with an arbitrary set

Use $`S`$ and $`H`$ from [the pair bounds](ratio.md), writing $`B_*`$ for the product of the side lengths used there. In particular $`N/4\le B_*\le N^{1+\sigma}`$. For $`1\le R\le N^\sigma`$ we claim

```math
\sum_{\substack{s\in S,\ w\in W\\ H(s,w)>R}}\frac1{H(s,w)}
  \ll_d \sqrt{N B_*}\big(R^{-19/100}+N^{-\sigma}\big). \tag{2}
```

There is no assumption on the heights of the integers in $`W`$.

For $`1\le Y\le N^2`$ let $`\mathcal R_Y`$ be the positive reduced fractions with both numerator and denominator at most $`Y`$. Put

```math
d(w)=\#\{r\in\mathcal R_Y:rw\in S\},\qquad D=\sum_{w\in W}d(w).
```

The height of a reduced positive fraction is the larger of its two entries. In $`\sum_w d(w)^2`$, pairs of fractions $`r,r'`$ with $`r'/r`$ of height at most $`Y^{2/5}`$ cost at most $`Y^{4/5}D`$ by fixing $`w,r`$.

For a given reduced ratio $`u/v`$, the number of ordered pairs $`r,r'\in\mathcal R_Y`$ with $`r'/r=u/v`$ is at most

```math
\frac{Y^2 d_0(u)d_0(v)}{\max(u,v)}, \tag{3}
```

where $`d_0`$ counts positive divisors. Indeed write $`r=k/l`$ in lowest terms and put $`g=\gcd(k,v)`$ and $`h=\gcd(l,u)`$. Then $`r'`$ in lowest terms is $`u(k/g)/h`$ divided by $`v(l/h)/g`$. For fixed $`g,h`$ there are at most $`\min(Y/g,Yh/u)`$ choices of $`k/g`$ and $`\min(Y/h,Yg/v)`$ choices of $`l/h`$. The product is at most $`Y^2/\max(u,v)`$.

For $`s=rw,s'=r'w`$ the two fractions determine $`w`$ once $`s,s'`$ are given. Hence Cauchy's inequality and (3) give

```math
\frac{D^2}{N}\le Y^{4/5}D+
  Y^2\sum_{\substack{s,s'\in S\\ H(s,s')>Y^{2/5}}}
  \frac{d_0(u)d_0(v)}{H(s,s')},\qquad u/v=s'/s \text{ reduced}.
```

The sum here is

```math
\ll_d B_*\big(Y^{-19/50}+N^{-5\sigma/2}\big).
```

In fact below $`N^\gamma`$ the [small-height estimate](ratio.md#2-small-heights) gives $`O_d(B_*)`$ pairs per dyadic band of heights. Use $`d_0(u)d_0(v)\ll H(s,s')^{1/20}`$. From $`N^\gamma`$ to $`N^2`$ use the [large-height estimate](ratio.md#3-large-heights) and $`d_0(u)d_0(v)\le N^{o(1)}`$ uniformly. Above $`N^2`$ the bound with exponent $`1/20`$ and the trivial pair count $`O_d(B_*^2)`$ suffice.

Solving for $`D`$ yields

```math
D/Y\ll_d\sqrt{N B_*}
\big(Y^{-19/100}+N^{-5\sigma/4}\big).
```

Sum this estimate on dyadic bands above $`R`$ through $`N^2`$, so the logarithmic loss on the second term is absorbed. Heights above $`N^2`$ in (2) cost $`O_d(B_*/N)`$ even with no restrictions. This proves (2).

## 2. The conditional count

Write $`J_i,\mathcal B,I,f_j`$ as in [the kernel argument](kernel.md). Assume $`2^d\mathcal B\ge N/4`$. This holds whenever $`|U|\ge\kappa N/2`$, by counting the original vectors and using $`J_i\ge P^{16d} L_i`$.

Apply Section 1 to the enlarged box of lengths $`2p J_i`$ with any integer $`1\le p\le P^2`$. The required zero tests hold because $`4p J_i\le P^{20d} L_i`$. We have

```math
N/4\le B_*=(2p)^d\mathcal B
  \ll_d P^{16d^2+2d+1}N\le N^{1+\sigma}
```

for large $`N`$, with ample room to absorb constants. Let $`F`$ be any nonnegative trigonometric polynomial of positive integral $`I_F`$ with every nonzero frequency in this $`S`$ or $`-S`$.

Let $`\mathcal D`$ be any set of integers in $`[\alpha N,N]`$ of size at least $`N P^{-5d-2}`$, all of whose members have no prime factor at most $`T`$. Assume $`\alpha\ge P^{-3d}/2`$. For integers $`1\le a\le N`$ put

```math
G(y)=\mathbf1_{\{\|y\|\le1/N\}},\qquad
G_a(y)=\frac1a\sum_{j=0}^{a-1}G((y+j)/a).
```

Then

```math
\frac1{I_F|\mathcal D|}\sum_{a\in\mathcal D}
  \left|\sum_{w\in W}\int
  \left[F(at)G(wt)-F(t)G_a(wt)\right]\,dt\right|\ll_d\Delta. \tag{4}
```

Indeed in the expansion of the first integral the terms with hit frequency $`m`$ divisible by $`a`$ give exactly the second integral since $`\widehat G_a(h)=\widehat G(ah)`$. This step uses no coprimality between $`a`$ and $`w`$. The test is a trigonometric polynomial, so only finitely many Fourier coefficients are needed.

One can see the same projection directly. Changing variables to $`x=at`$ gives the average of $`G(w(x+k)/a)`$ over $`0\le k<a`$. Keeping only frequencies divisible by $`w`$ in this function of $`x`$ amounts to further averaging over $`x\mapsto x+j/w`$ for $`0\le j<w`$. The integers $`j+wk`$ run through $`0,\ldots,aw-1`$, giving $`G_a(wx)`$. The [finite checks](check_outsider.py) compare these averages on every cell and endpoint in small examples.

Each remaining contribution uses $`s\in S`$, $`w\in W`$ with $`as=|m|w`$. Write $`s/w=u/v`$ in lowest terms. Then $`v\mid a`$ and $`v>1`$, so $`v>T`$. The absolute coefficient of $`F`$ is at most $`I_F`$ and

```math
|\widehat G(m)|\le\min(2/N,1/(\pi|m|)).
```

Summing over $`a`$ costs at most

```math
\frac{2 I_F}{\alpha H(s,w)}
```

per sign, using $`a\ge\alpha N`$ and at most $`N/v`$ choices. The estimate (2) with $`R=T`$ bounds the normalized error in (4) by

```math
\ll_d P^{5d+2+3d+8d^2+d+1/2}
\big(P^{-19d^2}+N^{-\sigma}\big)\ll_d P^{-4d}.
```

This proves (4).

For $`a<N`$ we have $`G_a\le2/a`$, and for $`a<N/2`$ we have $`G_a\le1/a`$. Indeed we are counting the integers in a closed interval of length $`2a/N`$.

## 3. Allowing additional speeds

Assume $`|W|\le\kappa N/32`$. If $`|U|<N/4`$ the ordinary union bound suffices. Otherwise take $`p,\mathcal Q`$ from [the denominator calculation](denominators.md) and put $`\mathcal D=\{q/p:q\in\mathcal Q\}`$. Use

```math
F(x)=\prod_i f_{J_i}(p n_i x).
```

This polynomial has integral $`I`$ by the zero tests, and $`F((q/p)t)=W_q(t)`$. The set $`\mathcal D`$ meets the hypotheses of (4) since $`q\ge(1-4\Delta)N`$ and $`p\le P^2`$. Therefore

```math
\frac1{I|\mathcal Q|}\sum_{q\in\mathcal Q}\sum_{w\in W}
\int W_q(t)G(wt)\,dt
  \le \frac{\max(2,p)|W|}{(1-4\Delta)N}+O_d(\Delta). \tag{5}
```

This bound holds for any $`|W|\le N`$ when the size condition in Section 2 holds. In particular for $`p=1`$ it gives the stated conditional bound over the completely rough denominators. For $`p>2`$ the factor $`p`$ allows for additional speeds that are themselves $`p`$ times speeds in the original box.

On at least half the denominators the [kernel bound, Section 4](kernel.md#4-a-power-lower-bound) gives mass at least $`\kappa I/4`$ on the event of avoiding $`U`$. For $`p>1`$ the same calculation gives at least $`I(p-1)/(2p^d)`$. Subtract (5) and use $`|W|\le\kappa N/32`$. For $`p=1`$ the remaining mass averaged over all denominators is at least $`\kappa I/32`$. For $`p>1`$ this same lower bound follows from $`p^d\kappa\le P^{-d}`$ and $`p\ge2`$. The second moment and Cauchy argument of that section therefore gives $`p_N(V)\ge P^{-30d^2}`$, with the constant loss absorbed by the same final exponent.

After the [rank reduction](README.md#2-reducing-the-rank), the parameter $`Q`$ is at most $`P^A`$ and the rank $`s`$ at most $`d`$. Thus $`Q^{-3s}\ge P^{-3dA}`$, giving the same allowance of $`P^{-3dA}N/32`$ additional speeds in the general theorem.

## 4. Choosing a phase

Assume (1). Since the displayed count there is at most $`|V|`$, we have $`\lambda\ge\kappa`$. If $`|V|<(1/2-\kappa/2)N`$, the union bound proves the conclusion. Otherwise (1) implies $`|U|\ge\kappa N/2`$, so the size condition in Section 2 holds. Use all rough integers $`a`$ with prime divisors greater than $`T`$ in

```math
(\lambda-4\Delta)N\le a\le(\lambda-3\Delta)N.
```

The [elementary sieve](denominators.md#2-rough-numbers) applies to this interval of length $`\Delta N`$. Its left endpoint is at least $`\kappa N/2`$ and it supplies at least $`NP^{-5d-2}`$ such integers for sufficiently large $`P_0(d)`$.

Use (4) with $`p=1`$, $`W`$ replaced by $`V`$ and

```math
F(x)=\prod_i f_{J_i}(n_i x-\phi_i).
```

If $`|V|>N`$, apply (4) to two pieces of size at most $`N`$. This polynomial has integral $`I`$ by the zero tests. Except for $`F`$-mass $`O_d(IP^{-24d})`$ we have

```math
\|n_i x-\phi_i\|\le\Delta/(d L_i)\quad(1\le i\le d),
```

by the same estimate as in [the kernel calculation](kernel.md#2-the-kernel), since shifting individual factors does not change their constant terms. In this region every row counted in (1) satisfies

```math
\|(n\cdot b)x\|\ge\lambda-2\Delta>a/N.
```

Consequently $`G_a((n\cdot b)x)=0`$. On all remaining rows use $`G_a\le1/a`$, since $`a<N/2`$. By (4), the expected number of hits of $`V`$ under the probability density

```math
D(t)=\frac1{I|\mathcal D|}\sum_{a\in\mathcal D}F(at)
```

is at most

```math
\frac{\lambda-\kappa+O_d(P^{-24d})}{\lambda-4\Delta}
  +O_d(\Delta)\le 1-\kappa/2.
```

Thus the avoiding event has $`D`$-mass at least $`\kappa/2`$. In the second moment bound of [the kernel argument](kernel.md#4-a-power-lower-bound) the shifted Fourier coefficients have the same absolute values, so $`\int D^2\ll_d N\mathcal B/|\mathcal D|^2`$. The same Cauchy argument proves $`p_N(V)\ge P^{-30d^2}`$.

A useful special case takes $`\phi_i=n_i t_0`$ for a fixed real $`t_0`$. In that case the row condition involves only the speed itself, so this version passes through rank reduction. With the original parameters of [the main theorem](README.md), it suffices that at least $`|V|-\lambda N+P^{-3d}N`$ structured speeds satisfy $`\|v t_0\|\ge\lambda-P^{-4dA}`$ to obtain $`p_N(V)\ge P^{-30d^2 A}`$. Indeed $`Q^{-3s}\le P^{-3d}`$ and $`Q^{-4s}\ge P^{-4dA}`$ at the final rank, since either there is no reduction or already the first reduction raises $`P`$ to $`P^{30d}`$.
