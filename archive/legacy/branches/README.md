# Compatible algebraic branches and a height bound below 2.714

**AI-assisted preprint for independent review, 17 December 2026.** [Repository index](../../../README.md)

The height of a triple of runner speeds is the largest speed divided by the triple gcd. For families of relations of substantial weight we lower the [preceding upper exponent](../tangent-rank/README.md) to

```math
\boxed{\displaystyle
  \beta=\frac{8+c_7+c_8}{5}=2.71397957871768\ldots, \qquad
  c_7=\frac{8528094367435635}{3010511040874706},\quad
  c_8=\frac{1019577625654783815}{372499488388604182}.}
```

The proof uses ratios of the coefficients of the relations. Equations on seven or eight ratios yield equations involving two fewer ratios. One case is controlled by reconstructing an integer vector from a short dependence. In the other case, pairs of algebraic roots are grouped by conjugacy. Compatibility on triples of roots gives simultaneous binary choices that bound the total orders of derivatives in an integer determinant. The resulting estimates use at most nine final row labels.

## 1. A bound for weighted triples

Let $`V=V_N\subset[1,N^C]`$ consist of at most $`N`$ distinct positive integers for fixed $`C`$ and $`N\to\infty`$. Put

```math
H(x,y)=\frac{\max(x,y)}{\gcd(x,y)},\qquad
D(x,y,z)=\frac{\max(x,y,z)}{\gcd(x,y,z)}.
```

For each triple in any family of ordered triples of distinct elements of $`V`$ choose one primitive integer relation

```math
ax+by+cz=0,\qquad abc\ne0,\qquad h=\max(|a|,|b|,|c|).
```

Use the following [weighted hypotheses](../height-cap/README.md#2-a-weighted-bound-and-proof-map).

* For some fixed $`\lambda>0`$, $`N^\lambda\le h\le N^{1+o(1)}`$, and all three absolute coefficients equal $`hN^{o(1)}`$.
* The two largest speeds agree up to subpower factors and each pair gcd is $`\gcd(x,y,z)N^{o(1)}`$.
* The weights are bounded by $`0\le w\le1/h`$ and at each fixed $`x,y`$ and positive integer $`n`$,

```math
\sum_{z:\ n\mid c}w(x,y,z)\le N^{o(1)}/n.
```

The analogous estimates hold at the other two pairs. All subpower bounds are uniform.

**Theorem 1.** For every fixed $`\xi>0`$ there exists $`\eta>0`$ such that eventually

```math
\boxed{\displaystyle\sum_{D>N^{\beta+\xi}} w\le N^{2-\eta}.}
```

On any subfamily of weight at least $`N^{2-o(1)}`$ with uniform limits $`\log_N D\to\mu`$ and $`\log_N h\to\alpha`$, necessarily $`\mu\le\beta`$. Throughout $`\beta-2^{-13}\le\mu\le\beta`$,

```math
1-\alpha\le\frac{5(\beta-\mu)}{c_7+c_8-3}\le1.946(\beta-\mu).
```

In particular $`\alpha=1`$ is necessary at equality. No shortest-relation hypothesis is needed.

## 2. An application to almost covers

Now let $`V=V_N`$ be any set of at most $`N`$ distinct positive integers with no bound on their magnitudes. For uniform time $`t`$ on the circle, write $`\|s\|`$ for distance to the nearest integer and suppose

```math
\Pr(\|vt\|>1/N\text{ for every }v\in V)\to0,\qquad
\#\{(a,b,c,d)\in V^4:a+b=c+d\}\le N^{3-\kappa}
```

for some fixed $`0<\kappa<1`$.

**Theorem 2.** For each row of the table, for all sufficiently large $`N`$ at least $`\delta_{\mathrm{pair}}N^2`$ ordered pairs satisfy

```math
\boxed{\displaystyle
  N^{1+5\cdot10^{-7}}<H(x,y)\le N^{\beta-\epsilon},
  \qquad H(x,y)\ge N^{1+\kappa-o(1)}.}
```

| Exponent saving $`\epsilon`$ | $`\delta_{\mathrm{pair}}`$ | $`\delta_{\mathrm{weight}}`$ |
|---:|---:|---:|
| $`2^{-51}`$ | $`.00027`$ | $`.0000017`$ |
| $`2^{-59}`$ | $`.00168`$ | $`.0000100`$ |
| $`2^{-76}`$ | $`.00284`$ | $`.0000175`$ |
| $`2^{-80}`$ | $`.00295`$ | $`.0000182`$ |

All conclusions of [the triple-height theorem](../triple-heights/README.md#1-results) hold with $`\delta=\delta_{\mathrm{weight}}`$ and upper cutoff $`D\le N^{\beta-\epsilon}`$. In particular three disjoint subsets of $`V`$ support ordered triples of total weight at least $`\delta N^2`$, individual weights at most the reciprocal shortest relation height and load at most one at either pair involving the first position.

For the [original raw weights](../triple-heights/central.md) after polynomial normalization, for every fixed $`0<\epsilon\le2^{-13}`$,

```math
\sum_{D>N^{\beta-\epsilon}}w\le
  \left(40\,\frac{\epsilon^\theta}{(\log(1/\epsilon))^{3/2}}+o(1)\right)N^2,\qquad
\theta=1-\frac{1+\log\log2}{\log2},
```

with natural logarithms. The threshold in $`N`$ is ineffective and may depend on the sequence. These results constrain almost covers under the energy hypothesis. They leave the Lonely Runner conjecture open.

## 3. Proof map

Start with the [weighted reduction and choice of exponents](main.md#1-weighted-reduction). Each positive entry at a row and column has a slope. The goal at a prime is to store normalized residues of a few slopes and recover one missing slope up to boundedly many choices. Decreasing the number stored from five to four to three at successive primes gives the height bound. The local proofs are as follows.

1. [Counting configurations](packing.md) bounds the weight of tuples admitting a rational matrix of rank $`r`$ with a short dependence on every $`r+l`$ positions. Each reconstructed position costs at most $`T^l N^{o(1)}`$ choices at dependence height $`T`$.
2. [Gradients and the derivative determinant](normals.md) removes columns with a short integral vector in a span of gradients. On the remaining columns, integer directions with small projections improve the determinant inequality. The [preliminary determinant](prior.md) handles a long block of removed columns by the counting result.
3. [Algebraic branches](branches.md) treats the other case. Local compatibility under field conjugation on triples gives compatible choices of signs on many positions. The resulting multiplicity bound yields the two thresholds $`c_7,c_8`$.
4. [The middle stage](extra.md) uses gradient combinations to recover an extra position and [the initial stage](initial.md) keeps the entire construction on nine labels. The [weighted comparison](main.md#4-recovering-one-missing-position) then proves Theorem 1.
5. [Counting displacements](endpoint.md) applies the coefficient estimate in Theorem 1 to [the three-time surplus](../turnover/three-times.md) using the [earlier walk calculation](../tangent-rank/endpoint.md#2-repeated-visits-to-the-minimum). This gives Theorem 2.

## 4. Exact finite checks

Use Python 3.10 or later with assertions enabled. The width-160 calculation in the first script can take several minutes.

```sh
python3 -IB check_clipping.py
python3 -IB check_cases.py
python3 -IB check_score.py
```

* [Multiplicity bounds](check_clipping.py) checks the recurrence against 272 small direct enumerations, computes the two maxima at width 160, and verifies the preliminary and final thresholds.
* [Finite cases](check_cases.py) tests 720 short dependencies and 315 nontrivial residue kernels. It enumerates all 4,169 systems of nonempty Boolean pair constraints on four positions satisfying the required triple extension test. It also checks 247 first-stage patterns, 903 pivot choices, 48,360 final supports and 11,128 choices of the limiting exponents.
* [Endpoint arithmetic](check_score.py) verifies the uniform numerical margins and uses rational outward rounding for the walk estimates and all four explicit density bounds.

These checks cover finite identities and inequalities. The asymptotic proofs require separate mathematical review.
