# A divisibility probability controlling projections

[Main results and proof index](README.md)

Use the [merged-count setting](frequency.md). For an integer $`Q\ge1`$ put

```math
a_v=\frac v{(v,Q)},\quad b_v=\frac Q{(v,Q)},\quad
\tau=\Pr_{j\bmod Q}(\text{some } b_v\mid j).
```

The residue is uniform. Let $`Y(y)=\mathbb E[X(t)\mid Qt=y]`$. For every $`0<\epsilon<1/2`$,

```math
\operatorname{Var}(Y)\ll_{C,\epsilon}
r\,\tau^{1/2-\epsilon},\qquad r=|V|/N.
\tag{1}
```

There is no restriction on the absolute sizes of the speeds, the number of distinct scales, or on the length of a projected interval relative to the center grid. The estimate is two-sided around the actual merged mean.

The CRT connection is exact. In [the projection formula](adic-frequency.md#1-counting-the-lifts), consider a projected center $`z=c/q`$ in lowest terms. At a possible contribution, $`q\mid a_v`$ so $`(q,b_v)=1`$, and $`qk+c\equiv0\bmod b_v`$ is necessary for the lift indexed by $`k\bmod Q`$. At each lift the total weight is at most one by the original center hypothesis. For $`k`$ uniform, $`qk+c`$ is uniform modulo the lcm of the participating defects. Consequently

```math
\sum_{v:\,a_vz\in\mathbb Z}\gamma_v(a_vz)\le\tau.
\tag{2}
```

In fact the bound in (1) holds with $`\tau`$ replaced by any common upper bound on the sum in (2) taken **separately within each dyadic speed band** $`2^i\le v<2^{i+1}`$. The proof through §3 only needs this assertion, and §4 gives a version using an average over centers.

## 1. Very long rows

Fix $`L\ge1`$ and consider $`b_v>LN`$. Write $`a=a_v,b=b_v`$. The projected speed count has kernel

```math
Y_v(y)=\frac1b\sum_{h\in\mathbb Z}
u(h)\,1_{Q I_v}(y-h/a),\qquad u(h)=b\gamma_v(h).
```

Here $`0\le u\le1`$ depends only on $`(h,a)`$. Its normalized discrete Fourier coefficients at frequencies of order $`d\mid a`$ on the cyclic group are equal, say to $`c_d`$, with $`\sum_{d\mid a}\phi(d)|c_d|^2\le1`$ by Plancherel. Since $`|Q I_v|\le 2 C b/(Na)`$, the continuous Fourier coefficient at $`k\ne0`$ has absolute value

```math
\ll_C \frac1N |c_{a/(a,k)}|\min(1,aN/(b|k|)).
```

For each $`\eta>0`$ with $`\eta<1`$,

```math
\sum_{\substack{j\ne0\\(j,d)=1}}\min\left(1,\frac{d^2}{L^2 j^2}\right)
  \ll_\eta \phi(d)L^{-1+\eta}.
```

For $`d\le L`$ use $`O(d^2/L^2)`$ and $`\phi(d)\gg_\eta d^{1-\eta}`$. For $`d>L`$, use the count $`z\phi(d)/d+O(\tau_0(d))`$ for positive coprime integers through $`z`$, with $`\tau_0`$ the divisor function, and sum dyadically starting at $`d/L`$. This gives $`O(\phi(d)/L+\tau_0(d))`$, sufficient since $`\tau_0(d)/\phi(d)\ll_\eta d^{-1+\eta}`$. Both elementary divisor bounds follow by treating the finitely many small primes separately in the product formulas.

Apply the estimate with $`k=(a/d)j`$. Thus $`\operatorname{Var}(Y_v)\ll_{C,\eta}N^{-2}L^{-1+\eta}`$. By the triangle inequality the entire very long part has variance $`O_{C,\eta}(r^2L^{-1+\eta})`$.

## 2. Rounding inside one dyadic band

Use the remaining speeds $`b_v\le LN`$. In one band $`A\le v<2A`$ let $`V_i`$ denote these speeds, $`r_i=|V_i|/N`$ and $`Y_i`$ the sum of their projected counts. Put

```math
\Delta=\frac{Q}{4LNA}.
```

Partition the real line into intervals of length $`\Delta`$ starting at integer multiples of $`\Delta`$. Round each $`Q I_v`$ to the union of mesh intervals contained in it, or instead to the union of those it meets. This gives lower and upper counts $`Y_i^-,Y_i^+`$ up to null sets. There are $`O_C(L)`$ relevant offsets from zero, and at each offset the projected intervals are translates of intervals of radius $`\Delta/2`$ centered on primitive grids. At each reduced denominator $`q`$ all primitive numerators have the same weights, because $`\gamma_v`$ is a gcd weight and $`q\mid a_v`$ is exactly the incidence test. Their total weight at any one center is at most $`\tau`$ by (2). Moreover

```math
q\Delta\le a_v\Delta=\frac{v b_v}{4 LNA}
  \le\frac12.
```

This verifies the short-radius restriction even if the original projected row wraps. The sum of the means at one offset is $`O(r_i/L)`$ since the mean per speed is at most $`a_v\Delta/b_v\le1/(2LN)`$. The same calculation bounds the gap between the two entire means by $`O(r_i/L)`$ since the roundings differ on at most two offsets per speed.

By [Koukoulopoulos, Maynard and Yang, Theorem 2](https://arxiv.org/pdf/2404.14628v2#page=3), for a count of unweighted primitive grids at radii $`\le1/(2q)`$ and mean $`Z`$, its variance is $`\ll_\eta Z+Z^{1+\eta}`$ for each fixed $`0<\eta<1`$. One may extend any finite choice after the cutoff to satisfy the divergence condition. For a weighted count of mean $`m`$ with weights at most $`\tau`$ per center, as in [the weighted argument](../fixed-height/scales.md), select each grid independently with probability equal to its weight divided by $`\tau`$. The random unweighted mean has first moment $`m/\tau`$ and second moment at most $`(m/\tau)^2+m/\tau`$ since each individual mean is at most one. Interpolating between them and applying Jensen to the centered count gives variance

```math
\ll_\eta \tau m+\tau^{1-\eta}m^{1+\eta}.
```

This applies at each mesh offset after undoing the common translation, so the triangle inequality gives $`\operatorname{Var}(Y_i^\pm)\ll_{C,\eta} L\tau^{1-\eta} r_i`$. Squeezing $`Y_i`$ between them and allowing for the difference of means gives

```math
\operatorname{Var}(Y_i)\ll_{C,\eta}r_i\,d,\qquad
d=L\tau^{1-\eta}+L^{-2}.
\tag{3}
```

## 3. Separation of Fourier scales

Let $`X_i`$ be the original count on $`V_i`$. For $`A=2^i`$ and $`K\ge NA`$ one has

```math
\sum_{K\le |k|<2K}|\widehat X_i(k)|^2\ll_C r_i NA/K.
```

Indeed apply Plancherel to the difference after translation by $`1/(8K)`$. Its absolute value is bounded by a count with at most two intervals of length $`1/(8K)`$ at each center, in a window of size $`O_C(1/(Nv))`$. Terms at equal centers in its second moment cost $`O_C(r_i NA/K)`$. Each speed pair at distinct centers contributes at most $`O_C(1/(N A K))`$, by the same displacement count as in [the smoothing proof](frequency.md#3-smoothing-at-the-target-resolution). The frequency multiplier of the difference is bounded away from zero on the indicated shell.

For $`K< NA`$ use the low-frequency estimate of that proof with $`\beta=1/2`$. Since $`\widehat Y_i(k)=\widehat X_i(Qk)`$, the $`L^2`$ norm of the shell $`2^h\le|k|<2^{h+1}`$ of $`Y_i`$ is at most

```math
\ll_{C,\eta}\sqrt{r_i}\min\left(\sqrt d,
  2^{-|h-i+\log_2(Q/N)|/4}\right)
```

by (3) and the two Fourier estimates. Summing over $`i`$ by the triangle inequality and then taking the $`\ell^2`$ norm in $`h\ge0`$ gives

```math
\sqrt{\operatorname{Var}\Big(\sum_i Y_i\Big)}
  \ll_{C,\eta} \sqrt r\,\sqrt d\,(1+|\log d|)
```

for $`d\le1`$. Indeed the discrete convolution kernel has $`\ell^1`$ norm $`O(\sqrt d(1+|\log d|))`$ uniformly in the real shift. For $`d>1`$ use the bound $`O_C(\sqrt r)`$ from the unprojected second moment.

Choose $`L=\tau^{-1/2}`$ and $`\eta=\epsilon/2`$ for nonempty lists. This proves (1), absorbing logarithms, including the very long part from §1.

## 4. An average over projected centers

For $`A=2^i`$, include the whole band $`A\le v<2A`$ here, including the very long part. Let $`r_i`$ be the number of these speeds divided by $`N`$. Define the mass at any one projected center of reduced denominator $`q`$ and its square sum by

```math
\Gamma_i(q)=\sum_{\substack{A\le v<2A\\q\mid a_v}}\gamma_v(a_v/q),
  \qquad
J_i=\frac{Q}{2NA}\sum_{q\ge1}\phi(q)\Gamma_i(q)^2,\qquad J=\sum_i J_i.
```

The weight is the same at every numerator coprime to $`q`$. Since

```math
\sum_{q\ge1}\phi(q)\Gamma_i(q)
  \le \sum_{A\le v<2A}a_v/b_v\le 2NAr_i/Q,
```

we have $`J_i\le r_i\sup_q\Gamma_i(q)`$ and $`J\le r`$. For $`r>0`$ and $`0<\epsilon<1/2`$,

```math
\operatorname{Var}(Y)\ll_{C,\epsilon}
r(J/r)^{1/2-\epsilon}. \tag{4}
```

Suppose $`J>0`$, as otherwise all the weights are zero. Set $`\eta=\epsilon/4`$ and $`L=(r/J)^{1/2}`$. Treat $`b_v>LN`$ by §1, with variance $`O_{C,\eta}(r^2 L^{-1+\eta})`$. Use §2 on the shorter part of each nonempty band. At a fixed mesh offset split the denominators into sets $`\tau'/2<\Gamma_i(q)\le\tau'`$ with $`\tau'=2^{-j}`$ for integers $`j\ge0`$. At each such set the mean $`m`$ is

```math
\ll \min(r_i/L,\, J_i/(L\tau')).
```

Indeed every center contributes at most $`\Delta\Gamma_i(q)`$, and the second bound follows by replacing $`\Gamma_i(q)`$ by $`2\Gamma_i(q)^2/\tau'`$. The variance of the count on this set is at most

```math
O_\eta\big((\tau')^{1-\eta}m\big)
  \ll_\eta (\tau')^\eta r_i^{2\eta}J_i^{1-2\eta}/L,
```

using the weighted primitive-grid estimate of §2, $`m\ll1`$ and a geometric mean of the two bounds for $`m`$. The square roots sum over $`j`$ by geometric decay. Summing over the $`O_C(L)`$ offsets gives (3) with

```math
d_i=L^{-2}+L(J_i/r_i)^{1-2\eta}
```

in place of $`d`$. In the Fourier shell estimate of §3 bound the minimum by the geometric mean with weights $`1-\eta`$ on $`\sqrt{d_i}`$ and $`\eta`$ on the exponentially decaying term. The latter to the power $`\eta`$ still gives a uniformly summable convolution kernel. The total variance of the shorter part is therefore

```math
\ll_{C,\eta}\sum_i r_i d_i^{1-\eta}
  \le r\left(L^{-2}+L(J/r)^{1-2\eta}\right)^{1-\eta},
```

by concavity twice. Since $`(1/2-2\eta)(1-\eta)>1/2-\epsilon`$, both costs prove (4).

## 5. Consequences

If every $`b_v`$ lies in $`[R,2R]`$ with $`R\to\infty`$, then $`\tau\to0`$ uniformly by [the elementary divisor-window estimate](../scale-mass/README.md#2-reduction-to-large-reduced-ratios), since every tested modulus divides $`Q`$. The same holds for any fixed number of such windows. The [spread example](projection-example.md) shows that $`b_v\ge R`$ alone is insufficient, even with all $`b_v`$ prime.

For a list of ordinary hits at radius $`1/N`$, take the sublist $`V`$ of outsiders to $`Q\mathbb Z`$ and elect the widest arc within that sublist. If its merged mean is at most $`1-\delta`$, then

```math
p(\text{multiples of }Q)\ll_{\delta,\epsilon}
p(\text{full list})+\tau^{1/2-\epsilon}
```

by testing (1) on the missed event of the multiples and using Cauchy. More generally one may use any covering family on the core whose missed event depends only on $`Qt`$.
