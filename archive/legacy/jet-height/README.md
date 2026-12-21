# Derivative determinants and an improved height bound for Lonely Runner triples

**AI-assisted preprint for independent review, 17 December 2026.** [Repository index](../../../README.md)

We improve the [upper height bound](../height-cap/README.md) for weighted triples to

```math
\boxed{\displaystyle
  \beta'=\frac{48969588}{17784445}=2.753506673950\ldots.}
```

The determinant argument uses derivatives of evaluation columns to produce equations involving fewer row positions. The equations can involve different positions at different columns. Choosing nested sets of positions lets us recover a common missing slope at three successive primes.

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
\boxed{\displaystyle\sum_{D>N^{\beta'+\xi}}w\le N^{2-\eta}.}
```

On any subfamily of weight at least $`N^{2-o(1)}`$ with uniform limits $`\log_N D\to\mu`$ and $`\log_N h\to\alpha`$, one has $`\mu\le\beta'`$. For $`\beta'-2^{-13}\le\mu\le\beta'`$ one also has

```math
1-\alpha\le\frac{17784445}{13400698}(\beta'-\mu).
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
\boxed{\displaystyle N^{1+5\cdot10^{-7}}< H(x,y)\le N^{\beta'-\epsilon}}
```

for all sufficiently large $`N`$. One may also require $`H(x,y)\ge N^{1+\kappa-o(1)}`$.

| Exponent saving $`\epsilon`$ | Weight constant $`\delta`$ |
|---:|---:|
| $`2^{-76}`$ | $`10^{-7}`$ |
| $`2^{-82}`$ | $`10^{-6}`$ |

More precisely, all conclusions of [the weighted triple theorem](../triple-heights/README.md#1-results) hold with this $`\delta`$ and upper cutoff $`D\le N^{\beta'-\epsilon}`$. Thus three disjoint subsets of $`V`$ support ordered triples of total weight at least $`\delta N^2`$. Their individual weights are at most $`1/h`$ for the shortest relation height $`h`$, and the load at either pair including the first position is at most one.

For the original raw weights of [the surplus construction](../triple-heights/central.md) in the polynomial normalization, the following holds for each fixed $`0<\epsilon\le2^{-13}`$, using natural logarithms,

```math
\sum_{D>N^{\beta'-\epsilon}}w
  \le\left(33\,\frac{\epsilon^\theta}{(\log(1/\epsilon))^{3/2}}+o(1)\right)N^2,\qquad
\theta=1-\frac{1+\log\log2}{\log2}.
```

The starting threshold in $`N`$ is ineffective and may depend on the sequence. These results constrain almost covers under the energy hypothesis. They leave the Lonely Runner conjecture open.

## 3. Proof map

1. [The derivative determinant](second.md) starts from the [rectangle determinant](../height-cap/determinant.md). Perturbing the slopes independently supplies an entire basis of coefficient vectors. The orders needed for such a basis measure the dimensions of spaces of polynomials vanishing with prescribed multiplicity. If a common irreducible factor used all rows, the order sum would be too small. Factoring and eliminating variables then covers all columns by equations each omitting at least one row position.
2. [Nested recovery](nested.md) handles singular points by further elimination. It uses the [prime and load estimates](../height-cap/main.md#1-reduction-to-a-large-family), then the derivative determinant on eight, seven and six rows. The successive supports leave a common reference and a common unknown slope. Comparing row and column counts proves Theorem 1.
3. [The endpoint calculation](endpoint.md) applies Theorem 1 to displacements from individual hits. Substituting the new divisor interval in the [Poisson walk estimate](../height-frontier/divisors.md) and tracking the [absolute score](../height-frontier/endpoint.md) proves Theorem 2.

## 4. Finite checks

Use Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_second.py
python3 -IB check_nested.py
python3 -IB check_constants.py
```

* [Derivative determinants](check_second.py) tests 11,264 finite thresholds and 137 nonzero integer determinants, including nine examples on a hypersurface and 370 input pairs with a gcd loss.
* [Nested recovery](check_nested.py) checks 40,400 strict parameter cases, 5,810 support patterns and 48,888 ordered choices of pivot and reference, together with 3,280 singular specializations.
* [Constants](check_constants.py) uses rational bounds, including outward rounding for the walk recurrences, to verify the slope, divisor parameters, two numerical savings, weight constants and uniform tail bound.

The finite tests check particular calculations. The limiting arguments and the results used from the linked preprints require independent mathematical review.
