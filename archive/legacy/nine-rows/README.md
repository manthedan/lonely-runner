# Nine rows and a height bound below $`11/4`$ for Lonely Runner triples

**AI-assisted preprint for independent review, 17 December 2026.** [Repository index](../../../README.md)

We improve the [derivative determinant bound](../jet-height/README.md) for weighted triples to

```math
\boxed{\displaystyle
  \beta=\frac{78718438967}{28679389425}=2.74477387926469\ldots.}
```

We use integer combinations of derivatives to strengthen the determinant estimate. A further count on seven or eight positions produces equations involving two fewer positions. With nine original rows there are enough such equations to recover the same unknown slope at three successive primes. The sign count used for two omissions is a finite part of the proof, with a reproducible exact calculation below.

## 1. A bound for weighted triples

Let $`V=V_N\subset[1,N^C]`$ consist of at most $`N`$ distinct positive integers, for fixed $`C`$ and $`N\to\infty`$. Put

```math
H(x,y)=\frac{\max(x,y)}{\gcd(x,y)},\qquad
D(x,y,z)=\frac{\max(x,y,z)}{\gcd(x,y,z)}.
```

On any family of ordered triples of distinct elements choose one primitive integer relation per triple,

```math
ax+by+cz=0,\qquad abc\ne0,\qquad
h=\max(|a|,|b|,|c|).
```

Use the same assumptions as [the preceding weighted theorem](../height-cap/README.md#2-a-weighted-bound-and-proof-map).

* For fixed $`\lambda>0`$, $`N^\lambda\le h\le N^{1+o(1)}`$. The three absolute coefficients equal $`hN^{o(1)}`$.
* The two largest speeds differ by a subpower factor, and each pair gcd is $`\gcd(x,y,z)N^{o(1)}`$.
* The weights satisfy $`0\le w\le1/h`$ and for every fixed pair $`x,y`$ and integer $`n\ge1`$,

```math
\sum_{z:\ n\mid c} w(x,y,z)\le N^{o(1)}/n.
```

Require the analogous bounds at the other two pairs. The subpower bounds are uniform.

**Theorem 1.** For every fixed $`\xi>0`$ there is $`\eta>0`$ such that for all sufficiently large $`N`$,

```math
\boxed{\displaystyle\sum_{D>N^{\beta+\xi}}w\le N^{2-\eta}.}
```

On any subfamily of weight at least $`N^{2-o(1)}`$ with uniform limits $`\log_N D\to\mu`$ and $`\log_N h\to\alpha`$, one has $`\mu\le\beta`$. For $`\beta-2^{-13}\le\mu\le\beta`$ one also has

```math
1-\alpha\le\frac{28679389425}{15623782232}(\beta-\mu).
```

In particular $`\alpha=1`$ is necessary at the endpoint. This theorem does not require that the chosen relations be shortest.

## 2. An application to almost covers

Suppose $`V=V_N`$ is any set of at most $`N`$ distinct positive integers, with no bound on the speeds. Assume that with uniform time $`t`$ on the circle,

```math
\Pr(\|vt\|>1/N\text{ for every }v\in V)\to0,\qquad
\#\{(a,b,c,d)\in V^4:a+b=c+d\}\le N^{3-\kappa}
```

for fixed $`0<\kappa<1`$.

**Theorem 2.** For either row of the table, at least $`\delta N^2`$ ordered pairs satisfy

```math
\boxed{\displaystyle N^{1+5\cdot10^{-7}}< H(x,y)\le N^{\beta-\epsilon}}
```

for all sufficiently large $`N`$. One may also require $`H(x,y)\ge N^{1+\kappa-o(1)}`$.

| Exponent saving $`\epsilon`$ | Weight constant $`\delta`$ |
|---:|---:|
| $`2^{-77}`$ | $`10^{-7}`$ |
| $`2^{-83}`$ | $`10^{-6}`$ |

More precisely, all conclusions of [the weighted triple theorem](../triple-heights/README.md#1-results) hold with this $`\delta`$ and upper cutoff $`D\le N^{\beta-\epsilon}`$. Thus three disjoint subsets of $`V`$ support ordered triples of total weight at least $`\delta N^2`$. Their individual weights are at most $`1/h`$ for the shortest relation height $`h`$, and the load at either pair including the first position is at most one.

For the original raw weights of [the surplus construction](../triple-heights/central.md) in the polynomial normalization, the following holds for each fixed $`0<\epsilon\le2^{-13}`$, using natural logarithms,

```math
\sum_{D>N^{\beta-\epsilon}}w
  \le\left(38\,\frac{\epsilon^\theta}{(\log(1/\epsilon))^{3/2}}+o(1)\right)N^2,\qquad
\theta=1-\frac{1+\log\log2}{\log2}.
```

The starting threshold in $`N`$ is ineffective and may depend on the sequence. These results constrain almost covers under the energy hypothesis. They leave the Lonely Runner conjecture open.

## 3. Proof map

1. [Integer tangent directions](tangent.md) begins from [the derivative determinant](../jet-height/second.md) and the [coefficient and load bounds](../height-frontier/frontier.md#1-varying-the-number-of-rows). A weighted counting argument excludes short relations among certain products of coefficients. Lattice projection then gives integer directions whose transverse components are small. The radial components disappear in the determinant by homogeneity.
2. [Two omitted positions](compatible.md) first studies equations on all but one position. If these do not already reduce further, they may be taken multiaffine. Elimination forces compatibility among their leading monomials. The resulting sign patterns can be enumerated by rooted forests, giving the [finite bound on multiplicities](compatible.md#5-the-finite-count).
3. [The nine-row comparison](nine.md) obtains a system of equations allowing recovery at three successive primes. The argument uses [the earlier nested recovery](../jet-height/nested.md) for preparation of the equations, and uses six or eight rows for the other ranges of coefficient sizes. The strengthened [cofactor bounds](../prime-cells/cells.md) allow the column comparison below $`11/4`$. This proves Theorem 1.
4. [The new endpoint calculation](endpoint.md) applies the linear coefficient estimate near $`\beta`$ to the [displacement count](../height-frontier/divisors.md), then uses [the absolute score calculation](../height-frontier/endpoint.md) to prove Theorem 2.

## 4. Exact computation and checks

Use Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_tangent.py
python3 -IB check_nine.py
python3 -IB check_nine_constants.py
```

* [The directional check](check_tangent.py) verifies 39 lifts, 333 radial identities, 12 integer determinants and 2,972 cases of recovering a missing signed coefficient by divisibility.
* [The nine-row calculation](check_nine.py) uses [the signed forest recurrence](forest_signs.py). **The two maxima at width 20 are part of the proof.** The calculation covers 263 and 1,584 forest representatives respectively. It checks the other threshold fractions, compares the recurrence to direct summation on 1,885 smaller instances and tests 52,416 recovery choices.
* [The endpoint check](check_nine_constants.py) verifies the coefficient slope, the divisor parameters and the numerical constants by rational arithmetic with outward rounding in the walk recurrences.

The remaining mathematical arguments, including the reduction to the finite computation, require independent review.
