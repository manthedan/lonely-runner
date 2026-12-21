# Prime comparisons for the finite pair integrals

[Main results and proof index](README.md)

Use $`B=\mathcal P_L`$, $`A=\mathcal P_{L/4}`$ or $`\mathcal P_{L/8}`$, and $`h=\sum_{q\in A}1/q\asymp L`$. The pair integral $`\mathcal E_s`$ and the tests $`I_q`$ are from [projection](projection.md).

## 1. Counting prime factors on one pair

Write $`\omega_A(d)`$ for the number of primes in $`A`$ dividing $`d\ne0`$. For specified distinct speeds $`v,w`$ put $`H=\max(v,w)/\gcd(v,w)`$. At width $`s`$ any corresponding pair with distinct centers has displacement

```math
0<|D|\le W=2sH/N
```

and its integral for each specified $`D`$ is $`O(1/(N^2W))`$, including the normalization $`s^{-2}`$. Indeed the centers solving the displacement equation move together by $`1/\gcd(v,w)`$, and each intersection length is at most $`2s/(N\max(v,w))`$. See also [the displacement estimate](../distinct-tails/transport.md#3-two-estimates-on-the-target).

For $`b>0`$,

```math
\frac1W\sum_{1\le d\le W}\exp(b\omega_A(d))
  \le \prod_{q\in A}(1+(e^b-1)/q)
  \le\exp(h(e^b-1)). \tag{1}
```

Expand the product of $`1+(e^b-1)1_{\{q\mid d\}}`$ and bound multiples of a product by $`W`$ divided by that product. Thus for any choice of individual representatives of the distinguished centers, writing $`M=\omega_A(D)`$,

```math
\mathcal E_s M^2\ll h^2,\qquad
\mathcal E_s[M^2 1_{\{M>2h\}}]\ll h^2 e^{-c_0 h} \tag{2}
```

for an absolute $`c_0>0`$, uniformly in $`s`$. Use (1) with $`b=1/h`$ for the first bound and a small positive constant for the second, absorbing the polynomial factor into the exponential. In both estimates one may count all individual pairs, using $`|V|\le CN`$. The same estimates hold with $`B`$ and its reciprocal sum. The ordinary second moment in (2) follows directly from expansion as well.

A two-sided estimate uses the average over $`p\in B`$. For every choice of representatives at $`s=T/p`$,

```math
\sum_{p\in B}\frac1p\,\mathcal E_{T/p}|M-h|
  \ll L^{3/2}. \tag{3}
```

For $`W\ge(\max A)^4`$, expansion gives

```math
\frac1W\sum_{1\le d\le W}(\omega_A(d)-h)^2
  \ll h+\frac{(|A|+h)^2}{W}\ll h.
```

Indeed the product of any two different divisibility indicators has average $`1/(q_1q_2)+O(1/W)`$, with the corresponding single-prime formula on the diagonal. Cauchy therefore bounds the absolute first moment by $`O(\sqrt h)`$ for this range. For $`1\le W<(\max A)^4`$ the crude bound $`O(h)`$ suffices. For fixed $`v,w`$ the possible later primes here lie in an interval of log-length at most $`4\log\max A\le4e^{L/2}`$ inside $`[e^L,e^{2L}]`$ in log coordinates. Their total reciprocal mass is $`O(e^{-L/2})`$ by the prime estimate in §2. For $`W<1`$ there are no pairs. Summing first for each speed pair and then over the speeds proves (3), even if the representatives use the entire configuration.

## 2. Shifting the average over later primes

Let $`F(s)`$ be nonnegative on $`0<s\le T`$ with $`s^2 F(s)`$ nondecreasing in $`s`$. Suppose $`F(Te^{-u})\le U`$ for $`e^L\le u\le e^{2L}+e^{L/2}`$. Uniformly for $`q\in A`$,

```math
\left|\sum_{p\in B}
  \frac{F(T/p)-F(T/(pq))}{p}\right|\ll U e^{-L/2}. \tag{4}
```

In fact the classical prime number theorem with remainder gives by partial summation

```math
\sum_{\ell\le e^u,\ \ell\ {\mathrm{prime}}}\frac1\ell
  =\log u+c_*+O(u^{-2})\quad (u\ge1).
```

On any interval of length at most one, $`G(u)=F(Te^{-u})`$ has variation $`O(U)`$ within the stated range, since $`e^{-2u}G(u)`$ is nonincreasing. The same applies to the translated function on the integration range. On a unit interval starting at $`j`$ replace the reciprocal-prime measure by $`du/u`$ at cost $`O(U/j^2)`$ by summation by parts. This works also for partial unit intervals and costs $`O(U e^{-L})`$ in total. The two resulting integrals on $`[e^L,e^{2L})`$ with integrands $`G(u)`$ and $`G(u+\log q)`$ differ by $`O(U(\log q)e^{-L})`$, integrating the change of density on their overlap and the two end intervals after translation. This proves (4).

## 3. Arbitrary changes of representatives

For each distinguished center pair set

```math
m^+=\sum_{q\in A} I_q,\qquad
m^-=\min_{v,w}\omega_A(D_{vw}),\qquad
G_A=|m^+-h|+(m^+-m^-).
```

The minimum is over individual returns at the two centers. The same pair of representatives need not attain the individual maxima at every $`q`$. The important feature is that enlarging the sets of representatives can only increase each $`I_q`$ and decrease $`m^-`$.

We have

```math
\sum_{p\in B}\frac1p\mathcal E_{T/p}G_A
  \ll L^{3/2}. \tag{5}
```

Indeed (3) applies to $`m^-`$. By [projection (6)](projection.md#3-exact-change-of-variables) and (4) for $`F(s)=\mathcal E_s1`$, bounded with $`s^2 F(s)`$ nondecreasing,

```math
\sum_{p\in B}\frac1p\mathcal E_{T/p}(m^+-h)
  =\sum_{p\in B,\ q\in A}
  \frac{\mathcal E_{T/(pq)}1-\mathcal E_{T/p}1}{pq}
  \ll L e^{-L/2}
```

in absolute value. Subtract the corresponding expression for $`m^-`$ to control the nonnegative difference. The triangle inequality gives (5).
