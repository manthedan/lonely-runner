# Moments of products, short relations and return counts

[Main results and proof index](README.md)

Use the notation of the [grid estimate](grids.md) and [mixed hit estimate](mixed.md). Let $`V`$ consist of at most $`N`$ distinct positive integers and put

```math
m_d(L)=|V\cap d[L]|,\qquad R_r=\max_{d,L\ge1}\frac{m_d(L)^r}{L}.
```

For $`r\ge1`$ we have $`R_r\le N^{r-1}`$ since $`m_d(L)\le\min(N,L)`$.

## 1. Centered trigonometric sums

For a positive integer $`H=N^{\lambda+o(1)}`$, $`\lambda>0`$ fixed, put

```math
D_H(t)=\sum_{v\in V}\sum_{1\le |a|\le H} e^{2\pi i avt}.
```

The following also holds with just the positive $`a`$. Fix any real $`p>2`$ and an integer $`k\ge p`$ with $`\lambda>1/(k-1)`$. Set

```math
\delta=\frac{p-2}{k-2}\left(\lambda-\frac1{k-1}\right)>0.
```

**Theorem 3.** At uniform $`t`$ modulo one,

```math
\boxed{\displaystyle
  \frac{\mathbb E|D_H(t)|^p}{(NH)^{p-1}}
  \le N^{o(1)}
  \left(\frac{R_{p-1}}{N^{p-2}}+N^{-\delta}\right).} \tag{9}
```

No lower bound on $`\lambda`$ in terms of $`p`$ is needed, since $`k`$ can be chosen after $`\lambda,p`$.

*Proof.* First observe that for the counts at scale $`T>2`$,

```math
Y_T^*=\max_u Y_u,\qquad Z_T=X_T-Y_T^*
```

satisfy

```math
(Y_T^*)^p\le\sum_u Y_u^p,\qquad
Z_T^k\le X_T^k-\sum_u Y_u^k.
```

Indeed $`\sum Y_u^k\le (Y_T^*)^{k-1}X_T`$, which gives the second inequality by $`a^{k-1}+(1-a)^k\le1`$ on $`[0,1]`$.

The geometric sum at $`vt`$ is bounded by $`O(\min(H,1/\|vt\|))`$. With $`T_i=H/2^i`$, summing over $`i\ge0`$ with $`T_i>2`$ gives

```math
\frac{|D_H|}{H}\ll
\underbrace{\sum_i 2^{-i} Y_{T_i}^*}_{S}
  +\underbrace{\frac NH+\sum_i 2^{-i} Z_{T_i}}_{Z}.
```

For points with $`\|vt\|\le1/H`$ use $`i=0`$. Otherwise use the first applicable index, or the term $`N/H`$ for the last range. The [coincident-center estimate (5)](grids.md#3-simultaneous-hits-at-exactly-one-center) gives

```math
\mathbb E S^p
  \le N^{o(1)}\sum_i 2^{-ip}\frac{N R_{p-1}}{T_i}
  \le N^{o(1)}\frac{N R_{p-1}}H,
```

where we allowed logarithmic losses by Hölder. The [mixed-center estimate (6)](mixed.md) gives

```math
\mathbb E Z^k\le
  N^{o(1)}\sum_{j=0}^{k-2}
  \frac{N^{k-j/(k-1)}}{H^{k-j}}
  \le \frac{N^{k-1+o(1)}}H
N^{-(\lambda-1/(k-1))}.
```

Indeed $`2^{-ik}T_i^{j-k}=2^{-ij}H^{j-k}`$, and at $`H`$ the term $`j=k-2`$ is largest for all sufficiently large $`N`$.

By orthogonality and (7), $`\mathbb E|D_H/H|^2\le N^{1+o(1)}/H`$. On $`S\ge Z`$ use the $`p`$-th moment of $`S`$. On $`S<Z`$ interpolate the second moment of $`D_H/H`$ with the $`k`$-th moment bound just proved for $`Z`$. Thus

```math
\mathbb E |D_H/H|^p
  \le N^{o(1)}\left(\frac{N R_{p-1}}H+
  \frac{N^{p-1-\delta}}H\right),
```

which is (9). $`\square`$

For a nonempty list, a grid itself forces a large moment. If $`m`$ speeds lie in $`d[L]`$, take

```math
K(t)=\sum_{a=1}^{HL} e^{2\pi i a d t}.
```

For either version of $`D_H`$, orthogonality gives $`\mathbb E D_H\overline K\ge mH`$. The same geometric sum bound gives $`\|K\|_{p/(p-1)}\ll_p (HL)^{1/p}`$ by integration after the measure-preserving dilation $`t\mapsto dt`$. Thus

```math
\mathbb E|D_H|^p\gg_p\frac{(mH)^p}{HL}.
```

For the signed sum and any integer $`p\ge3`$, integration of $`D_H^p`$ counts all ordered signed zero sums, including repetitions. This latter identity involves the ordinary power, so for odd $`p`$ it does not by itself give a lower bound on relation counts from the absolute moment.

## 2. A grid from a moment

Suppose the left side of (9) is at least $`N^{-\eta-o(1)}`$ with $`0\le\eta<\delta`$. Then

```math
R_{p-1}\ge N^{p-2-\eta-o(1)}.
```

Choose $`d,L`$ attaining this maximum, and write $`m=m_d(L)`$. We obtain the simultaneous bounds

```math
\boxed{\displaystyle
  m\ge N^{1-\eta/(p-2)-o(1)},\qquad
  L\le m^{p-1} N^{2-p+\eta+o(1)}
  \le N^{1+\eta+o(1)}.} \tag{10}
```

The first inequality uses $`L\ge m`$. The argument also works for product moments with weights $`0\le w_v\le N^{o(1)}`$ on the speeds and $`|V|\le N`$. First discard labels of zero weight. To obtain a statement in terms of the sum of weights, normalize so that $`w_v\le1`$ and pass to a dyadic layer as detailed below.

**Additive energy.** Take $`p=4`$ and write

```math
r_H(x)=\#\{(a,v):1\le a\le H,\ v\in V,\ av=x\}.
```

The fourth moment of the positive sum equals $`\sum_{x_1+x_2=x_3+x_4}\prod r_H(x_i)`$. Hence (10) holds whenever this energy is at least $`(NH)^3 N^{-\eta-o(1)}`$ and $`\eta<2(\lambda-1/(k-1))/(k-2)`$ for some integer $`k\ge4`$. This includes $`k=4`$ with the loss range $`\eta<\lambda-1/3`$ for $`\lambda>1/3`$. The same conclusion holds for the signed multiplicity and for the signed multiplicity constructed from arbitrary nonzero integer labels after merging opposite signs with multiplicity at most two.

**Short relations.** Fix an integer $`p\ge3`$ and $`H=N^{(1+\xi)/(p-1)+o(1)}`$ with $`\xi\ge0`$. Suppose at least $`N^{p-\omega-o(1)}`$ ordered $`p`$-tuples admit a relation with all coefficients nonzero of absolute value at most $`H`$. Then the signed moment is at least this large. Use (10) with

```math
\lambda=\frac{1+\xi}{p-1},\qquad \eta=\omega+\xi<\delta.
```

If zero coefficients are allowed and $`\omega+(p-2)\lambda<1`$, tuples supported on a proper set of positions have lower order. Indeed at fixed support size $`2\le i<p`$ their number is at most

```math
N^{p-i}\|D_H\|_\infty^{i-2}\mathbb E|D_H|^2
  \le N^{p-1+o(1)} H^{i-1}.
```

Summing over the finitely many possible supports proves the assertion. In particular, at $`\xi=\omega=0`$, choose any integer $`k>p`$ to obtain $`m\ge N^{1-o(1)}`$ and $`L\le N^{1+o(1)}`$.

**Weights.** More generally allow a finite support of positive integer speeds with weights $`0\le w_v\le N^{o(1)}`$ and $`\sum w_v\le N^{1+o(1)}`$, with no bound on the size of the support. Multiply each summand by $`w_v`$ and count a tuple with the product of its $`p`$ weights in the integer-order statements. The same conclusions hold with $`m=\sum_{v\in d[L]}w_v`$.

Scale all weights down by a factor $`N^{o(1)}`$ to ensure $`w_v\le1`$ and total weight at most $`N`$. The argument for (7) gives

```math
\mathbb E |D_{H,w}|^2\le H N^{o(1)}\sum_v w_v^2
```

on layers with polynomial support. For arbitrary support a variant is needed, since arbitrarily many tiny weights may occur. If $`w_v\le N^{-A}`$ throughout a remainder, one can simply use Cauchy over multipliers followed by orthogonality to get $`\mathbb E|D_{H,w}|^2\ll H^2N^{1-A}`$. With $`A`$ sufficiently large and $`\|D_{H,w}\|_\infty\le2NH`$, this part is negligible for all the conclusions.

The remaining weights have polynomial support, so (7) and its proof with weights apply. In particular $`\mathbb E |D_{H,w}|^2\le (NH)N^{o(1)}`$ globally, establishing the same bound for proper supports in the tuple application. By the triangle inequality in $`L^p`$, some layer $`u/2<w_v\le u`$ gives the required lower bound for its own $`p`$-th moment up to a logarithmic factor. On this layer the second moment and supremum give

```math
\mathbb E |D_{H,w}|^p/(NH)^{p-1}\ll u N^{o(1)}.
```

Passing to a subsequence write $`u=N^{-t+o(1)}`$, so $`0\le t\le\eta`$. For the application to additive energy or short relations all weights are nonnegative. More generally, to cover every real $`p>2`$, write $`w_v=\int_0^u\mathbf1_{s<w_v}\,ds`$ on this layer. Minkowski gives a subset with unweighted $`p`$-th moment at least $`u^{-p}`$ times the weighted $`p`$-th moment, up to an absolute factor.

Take $`N'=2N/u`$ on this subset, valid since the layer has at most this many labels, and $`\lambda'=\lambda/(1+t)`$. The lower bound for the normalized moment in (9) with $`N'`$ is $`N^{-(\eta-t)-o(1)}`$. The error term is negligible since

```math
(1+t)\frac{p-2}{k-2}
  \left(\lambda'-\frac1{k-1}\right)
  =\delta-\frac{(p-2)t}{(k-2)(k-1)}
  >\eta-t.
```

This checks also the required strict condition on $`\lambda'`$. We get a grid of unweighted occupancy $`m'`$ on this subset with

```math
(m')^{p-1}/L\ge (N')^{p-2}N^{t-\eta-o(1)}.
```

Multiplying by $`(u/2)^{p-1}`$ proves (10) for weighted $`m`$ since $`L\ge m`$ under normalization. Removing the normalization can only improve the required lower bounds. The subsequence argument works on every contrary sequence.

## 3. Raw moments and simultaneous returns

For $`T=N^{\lambda+o(1)}`$, let $`X_T`$ count all hits at radius $`1/T`$, with nonnegative weights as above if desired. The same proof gives

```math
\boxed{\displaystyle
  \mathbb E X_T^p\le N^{o(1)}\left[
  (N/T)^p+\frac{N^{p-1}}T
  \left(\frac{R_{p-1}}{N^{p-2}}+N^{-\delta}\right)\right].} \tag{11}
```

Here in the weighted case use $`R_{p-1}`$ defined with the weighted occupancy. To be precise, in (9) the multiplier coefficients may be any complex numbers whose absolute values and total variation on each of the positive and negative intervals are bounded by an absolute constant. Summation by parts gives the same pointwise geometric sum estimate, and (7) still handles the second moment. Take $`H=\lfloor T/2\rfloor`$ and use the Fejér kernel of order $`H`$, with Fourier coefficients $`1-|a|/H`$ for $`|a|\le H`$. On $`\|vt\|\le1/T`$ this kernel is at least $`4H/\pi^2`$. Summing the constant term gives the first term of (11) and applying (9) to the others gives the rest. In the weighted case, if the claimed bound failed by a fixed power, its normalized left side along a subsequence would be $`N^{-\eta+o(1)}`$ with $`\eta<\delta`$ and negligible constant term, contradicting the weighted argument in Section 2.

Thus (10) follows also from the raw moment hypothesis

```math
\mathbb E X_T^p\ge(N^{p-1}/T)N^{-\eta-o(1)},\qquad
0\le\eta<\min(\delta,\lambda(p-1)-1).
```

In particular, if for an integer $`k\ge3`$ one has

```math
\Pr(X_T\ge N^{1-\tau-o(1)})
  \ge (NT)^{-1}N^{-\eta-o(1)},\qquad
0\le k\tau+\eta<\lambda-\frac1{k-1},
```

then (10) holds with $`p=k`$ and loss $`k\tau+\eta`$. For $`\tau=0`$ and any fixed $`0\le\eta<\lambda`$, taking $`k`$ arbitrarily large and diagonalizing therefore gives

```math
m\ge N^{1-o(1)},\qquad L\le N^{1+\eta+o(1)}.
```

The dependence on $`\eta`$ in the length bound cannot be reduced in general, as seen by $`V=N^{1+\eta}+[N]`$ with the translate rounded to an integer. On $`\|t\|\le1/(2TN^{1+\eta})`$ every label hits, and any grid with $`N^{1-o(1)}`$ labels must have step at most $`N^{o(1)}`$ by the length of the interval.

For unweighted labels there is a direct concentration conclusion on this event. In the strict range above, the [mixed hit estimate](mixed.md) gives

```math
\mathbb E\left[1-\frac{Y_T^*}{X_T}\ \middle|\
  X_T\ge N^{1-\tau-o(1)}\right]
  \le N^{\,k\tau+\eta-\lambda+1/(k-1)+o(1)}.
```

Indeed $`X_T^k-\sum Y_u^k\ge X_T^k(1-Y_T^*/X_T)`$ whenever $`X_T>0`$. Thus at a typical time of such a return nearly every hit has the very same rational center. No rescaling of time or replacement of labels is involved.

## 4. A second application at the third moment

For unweighted labels, using (9) in the tuple count improves the error when bounding the whole third moment. For $`T=N^{\lambda+o(1)}`$ with any fixed $`\lambda\ge5/9`$,

```math
\mathbb E X_T^3\le N^{o(1)}
  \left(\frac{N R_2}T+\frac{N^{22/9}}{T^2}\right). \tag{12}
```

In particular at $`T=N`$ the error is $`N^{4/9+o(1)}`$.

To see this, the first term pays for tuples at a common center by (5). In the proof of (6) for the rest, rank zero costs $`O(N^3/T^3)`$, which is acceptable for this range of $`T`$. In rank one the minima have a single dyadic parameter $`H`$, paying $`O(1/(HT^2))`$ per tuple. For $`H\le N^{4/9}`$ the bound (8) suffices, and for $`H\ge N^{5/9}`$ the trivial tuple count suffices. In between, count tuples with a proper relation support at cost $`N^{2+o(1)}H`$ as in Section 2. For tuples with a relation on all three positions use the signed sum of Section 1. Taking $`p=3`$ and $`k=4`$ in (9), the tuple count is at most

```math
N^{o(1)} (NH)^2
  \left(R_2/N+N^{1/6}/\sqrt H\right).
```

The estimate holds uniformly by passing to a convergent subsequence of $`\log H/\log N`$ in the compact range indicated. Multiply by the cost per tuple. The two terms before subpower losses are $`NH R_2/T^2`$ and $`N^{13/6}\sqrt H/T^2`$, respectively. These give (12) since $`H\le N^{5/9}`$ and $`T\ge N^{5/9-o(1)}`$.

Consequently a lower bound $`\mathbb E X_T^3\ge (N^2/T)N^{-\eta-o(1)}`$ with $`0\le\eta<\lambda-4/9`$ implies (10) with $`p=3`$. At the radius $`1/N`$ this permits every loss $`\eta<5/9`$.
