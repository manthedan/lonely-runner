# A fourth stage in the triple-height bound

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

We add a six-row step to the [algebraic branch argument](../branches/README.md). To pass between successive auxiliary primes we extend a recovered interval by solving an equation in an exterior variable. This keeps the final number of row labels at nine. The new height exponent is

```math
\boxed{b=\frac{5+c_6+c_7+c_8}{5}=2.70997420427112\ldots <2.71,}
```

where

```math
c_6=\frac{23023254528755}{7725994007874},\qquad
c_7=\frac{8528094367435635}{3010511040874706},\qquad
c_8=\frac{1019577625654783815}{372499488388604182}.
```

We also give the resulting thresholds for sparse pair heights, conditional moments and modular lifting.

## 1. Weighted triples

Let $`V\subset[1,N^C]`$ consist of at most $`N`$ distinct positive integers for fixed $`C`$ and $`N\to\infty`$. Write

```math
H(x,y)=\frac{\max(x,y)}{\gcd(x,y)},\qquad
D(x,y,z)=\frac{\max(x,y,z)}{\gcd(x,y,z)}.
```

Take a family of ordered triples of distinct elements of $`V`$, assigning to each triple a weight $`w`$ and one primitive integer relation

```math
ax+by+cz=0,\qquad abc\ne0,\qquad h=\max(|a|,|b|,|c|).
```

Assume the [weighted hypotheses](../height-cap/README.md#2-a-weighted-bound-and-proof-map).

* For some fixed $`\lambda>0`$ we have $`N^\lambda\le h\le N^{1+o(1)}`$ and all three absolute coefficients equal $`hN^{o(1)}`$.
* The two largest speeds agree up to subpower factors and each pair gcd is $`\gcd(x,y,z)N^{o(1)}`$.
* We have $`0\le w\le 1/h`$ and at every fixed $`x,y`$ and positive integer $`n`$,

```math
\sum_{z:\ n\mid c}w(x,y,z)\le N^{o(1)}/n,
```

with the analogous bounds at the other two pairs. All subpower bounds are uniform.

**Theorem 1.** For every fixed $`\xi>0`$ there is $`\eta>0`$ such that eventually

```math
\boxed{\sum_{D>N^{b+\xi}}w\le N^{2-\eta}.}
```

On any subfamily of weight at least $`N^{2-o(1)}`$ with uniform limits $`\log_N D\to\mu`$ and $`\log_N h\to\alpha`$, we have $`\mu\le b`$. For $`b-2^{-13}\le\mu\le b`$ we have

```math
1-\alpha\le\frac{5(b-\mu)}{c_6+c_7+c_8-5}\le 1.409(b-\mu).
```

In particular equality at $`\mu=b`$ forces $`\alpha=1`$. With the additional pointwise displacement bounds for actual hits, [the endpoint estimate](displacement.md#1-the-qualitative-endpoint) gives negligible central weight already for $`D\ge N^{b-o(1)}`$.

## 2. Almost covers

Let $`V`$ now be a set of at most $`N`$ distinct positive integers of arbitrary size. For a uniform point $`t`$ on the circle write $`\|s\|`$ for distance to the nearest integer and suppose for some fixed $`0<\kappa<1`$ that

```math
\Pr(\|vt\|>1/N\text{ for every }v\in V)\to0,\qquad
E(V)=\#\{(a,b,c,d)\in V^4:a+b=c+d\}\le N^{3-\kappa}.
```

**Theorem 2.** For each row in the table, for all sufficiently large $`N`$ there are at least $`\delta_{\mathrm{pair}}N^2`$ ordered pairs satisfying

```math
\boxed{N^{1+5\cdot10^{-7}}<H(x,y)\le N^{b-\epsilon},\qquad
  H(x,y)\ge N^{1+\kappa-o(1)}.}
```

| Exponent saving $`\epsilon`$ | $`\delta_{\mathrm{pair}}`$ | $`\delta_{\mathrm{weight}}`$ |
| --- | --- | --- |
| $`2^{-50}`$ | $`.000069`$ | $`.00000043`$ |
| $`2^{-51}`$ | $`.000317`$ | $`.00000195`$ |
| $`2^{-59}`$ | $`.001703`$ | $`.00001050`$ |
| $`2^{-76}`$ | $`.002845`$ | $`.00001756`$ |
| $`2^{-80}`$ | $`.002955`$ | $`.00001824`$ |

All conclusions of [the triple-height theorem](../triple-heights/README.md#1-results) hold with $`\delta=\delta_{\mathrm{weight}}`$ and upper cutoff $`D\le N^{b-\epsilon}`$. In particular three disjoint subsets of $`V`$ support ordered triples of total weight at least $`\delta N^2`$, individual weights at most the reciprocal shortest relation height and load at most one at either pair involving the first position.

For the [original raw weights](../triple-heights/central.md) after polynomial normalization, for every fixed $`0<\epsilon\le2^{-13}`$ we have

```math
\sum_{D>N^{b-\epsilon}} w
  \le \left(38\frac{\epsilon^\theta}{(\log(1/\epsilon))^{3/2}}+o(1)\right)N^2,
  \qquad \theta=1-\frac{1+\log\log2}{\log2},
```

with natural logarithms. The threshold in $`N`$ is ineffective and may depend on the sequence. These results leave the Lonely Runner conjecture open.

## 3. Proof and consequences

* [Recovering one slope](recovery.md) proves Theorem 1. The four stages use five, four, three and two residues. The first and last stages use a rank argument and a multiplicity calculation, respectively. At the intermediate stages a gradient on a larger support can supply the extra position needed at the next prime.
* [Counting displacements](displacement.md) proves Theorem 2 and the qualitative endpoint for actual hit weights.
* [Consequences for pair heights and moments](applications.md) states the resulting changes in the dense equation alternative and the conditional moment theorems.
* [Modular ratios and additive orders](modular.md) gives the extension to arbitrary composite moduli and the resulting order tests. These results retain a fixed positive margin in the order exponent.

## 4. Exact checks

Use Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_displacement.py
python3 -IB check_stages.py
```

The [first calculation](check_displacement.py) uses rational bounds for the displacement tail and the five pairs of density constants. The [second calculation](check_stages.py) checks the six-row multiplicity maximum at width 160, compares the recurrence against 272 small direct computations, checks the support and pivot counts, and verifies all schedule costs. These checks supplement the asymptotic proofs, which require separate mathematical review.
