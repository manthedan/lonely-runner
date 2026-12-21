# The lower bound for returns

[Results](README.md) · [Array estimates](array.md)

## 1. Regular primes

Use the prime array $`I\subseteq I_*`$ and $`B\ge1`$ as in [§1 of the array estimates](array.md#1-the-array). Write $`\mathcal G`$ for the event of all comparisons there, including (8), (9) through products of size two, the membership $`p\in J_{l(p)}`$, and (9) with an error tolerance $`\delta_T\downarrow0`$ sufficiently slowly. This is an [allowed test](scaling.md#1-allowed-tests) of the component by its expressed conditions. Its probability tends to one.

For $`p\in I_*`$ write $`\mathcal G_p`$ for $`\mathcal G`$ together with $`p\in I`$ and regularity (2). We have

```math
\frac1H\sum_{p\in I_*}\frac{\Pr(\mathcal G_p^c)}p\to0. \tag{12}
```

Indeed the two requirements besides regularity follow by the high probability and the reciprocal bound for omissions. For regularity use the [line comparison (8)](../phase-maps/lines.md#1-a-line-modulo-a-random-prime). Sampling with probabilities proportional to $`1/p`$ on $`I_*`$ gives the same vanishing loss. To check this, extend the upper bound to a dyadic endpoint at most twice as large. The part below the first sampled block there costs $`O(\log H)=o(H)`$ in reciprocal sum. In the remaining blocks the weights are comparable by the prime number theorem.
For a product $`d`$ of one or two distinct primes of $`I_*`$ let $`\mathcal G_d`$ denote the intersection of their events. On this event $`l(p)=p`$ at each of these primes. The enlarged lattice obeys

```math
d\Gamma\subseteq\Gamma(D_d X)\subseteq\Gamma.
```

Moreover $`w\mapsto w/d`$ bijects the rows in $`\Gamma^*`$ having returns at all factors of $`d`$ with the rows of $`\Gamma^*(D_d X)`$. Indeed the divided modules $`K_\ell(D_d X)/d`$ at places $`\ell\mid d`$ are exactly $`K_\ell(D_\ell X)/\ell`$. Elsewhere they are $`K_\ell(X)`$. These assertions follow from (8), local regularity and CRT. By (9), $`b(w/d)`$ in the enlarged component is $`b(w)`$ in the original one.

## 2. Moment comparison

Choose a continuity point $`\delta>0`$ of the law of $`a_B`$. Count rows

```math
w\in\Gamma^*,\qquad 0<\xi_w\le B,\qquad b(w)\le B,
  \qquad a_B>\delta. \tag{13}
```

Let $`Z_t`$ be their number with $`t`$ in place of $`\delta`$, so that $`Z_{\delta/2}`$ is integrable by Theorem 1. Write $`S(w)`$ for the number of primes in $`I_*`$ at which the row returns and $`\mathcal G_p`$ holds.
For each prescribed $`d`$ as above write $`R_d`$ for the number of rows in (13) on $`\mathcal G_d`$ returning at all its factors, setting it to zero off this event. The bijection in §1, stationarity, and then Theorem 1 give

```math
\mathbb E R_d
  =\frac1d\,\mathbb E\left[
  1_{\mathcal G_d}(D_{1/d} X)
1_{\{a_B(D_{1/d} X)>\delta\}} Z_{\delta/2}(X)
\right]. \tag{14}
```

In detail, after sending the original sample to $`D_d X`$ one counts on the enlarged side in $`(0,B/d]`$ with $`b\le B`$ and the indicated two tests of the smaller window. These tests force $`a_B>\delta/2`$ on the enlarged side for large $`T`$ by (9). The tests are allowed in Theorem 1 since their arguments are rescaled by a prescribed rational. Thus one can replace the interval by $`(0,B]`$ with the factor $`1/d`$.

The expectation in brackets in (14) differs from $`\mathbb E Z_\delta`$ by at most

```math
\mathbb E\left[
  Z_{\delta/2}\left(1_{\mathcal G_d^c}(D_{1/d} X)
  +1_{\{|a_B-\delta|\le\delta_T\}}\right)\right].
```

The second term tends to zero by continuity and integrability. For one prime the first term tends to zero on average with weights $`1/(pH)`$ by truncating $`Z_{\delta/2}`$ and using (12) with stationarity. For two distinct primes the same holds with weights $`1/(pqH^2)`$, by the union bound on the original sample.
Using $`\sum_{p\in I_*}1/p\sim H`$, the first and second factorial moment sums from (14) give

```math
\mathbb E\sum_{w\text{ in (13)}}\left(\frac{S(w)}H-1\right)^2
  \longrightarrow0.
```

On $`\mathcal G`$ this counts precisely the regular returns of each row. Reflect rows to cover negative frequencies and then let $`\delta`$ decrease to zero through continuity points, using $`a_B>0`$ almost surely. Every nonzero row of norm at most $`B`$ is included on the indicated events up to reflection. This proves the first limit in (3). The [upper bound](array.md#2-the-upper-bound-for-returns) gives the second.
