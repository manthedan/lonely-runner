# Two copies of the first position

[Main results and proof index](README.md)

Use the dense family of pairs with [chart (7)](chart.md#3-extracting-a-chart). Take two copies of the $`x`$ list, with labels $`x,u`$, and use common $`y`$ in the third position. At every such triple put

```math
a=a_{xy},\quad d=a_{uy},\quad b=b_{xy},\quad e=b_{uy}.
```

There are $`\gtrsim N^3`$ triples by the sum of squared degrees at $`y`$. They satisfy

```math
a x-d u+(e-b)y=0. \tag{8}
```

## 1. Removing common factors

At fixed $`y`$, each value of $`b`$ determines the nonzero product $`x a=r_y+y b`$, hence $`\lesssim1`$ labels $`x`$ by the divisor bound. In particular triples with $`e=b`$ cost only $`\lesssim N^2`$. Discard them.

All pair gcds among the three speeds can be taken subpower. This is given for pairs with $`y`$. For $`x,u`$, fix $`x,y`$ and a divisor $`D`$ of $`x`$ above $`N^\rho`$, for fixed $`0<\rho<1`$. If $`D\mid u`$ then

```math
e\equiv b\pmod{D/(D,y)}.
```

As $`(D,y)\lesssim1`$, this allows only $`\lesssim N^{1-\rho}`$ values for $`e`$, and thus as many $`u`$. Sum over the subpower many $`D`$ and decrease $`\rho`$ to zero sufficiently slowly, losing only a negligible fraction of the dense family.

We can likewise require $`(a,d)\lesssim1`$. Indeed for a fixed $`x,y`$ and $`D\mid a`$ above $`N^\rho`$, we have

```math
\#\{u:D\mid d\}
\ \lesssim\ \sum_{\substack{0<|j|\lesssim N\\D\mid j}}
N/|j|\ \lesssim\ N/D
```

by (2) and the harmonic sum. Again use the divisor bound and let $`\rho`$ decrease slowly. In particular primitive normalization of (8) divides its coefficients by a subpower integer.

## 2. Reusing the projective argument

On a further dense family there are rationals $`x',u',y'`$ of polynomial height depending separately on the three labels (with separate choices for the two copies), satisfying

```math
a x'-d u'+(e-b)y'=0,\qquad
x'/x,\ u'/u,\ y'/y\ \text{pairwise distinct}. \tag{9}
```

Here the height of a rational is the maximum absolute numerator or denominator in lowest terms.

We give the input check for this consequence of [Dense planes, Solution §§2–3](../dense-planes/solution.md#2-the-input-from-the-dense-quadratic-theorem). We start there with the projective representation already available. The primitive normal of (8) has nonzero entries $`\lesssim N`$ in absolute value. By (7), clearing the nonvanishing denominators in $`(a,-d,e-b)`$ gives a nonzero scalar multiple of this primitive normal. Expansion gives a bounded sum of products of functions on the three separate lists of polynomial height. The lists have distinct speeds in each position and there are $`\gtrsim N^3`$ retained triples with pairwise subpower speed gcds. In one fixed position all speeds are at least $`N^{1+\sigma}`$.

These inputs give the two conclusions at the start of Solution §2 by [pair factorization](../cube-charts/pair.md), [metric comparison](../cube-charts/metric.md) and [modular sampling](../cube-charts/sample.md). Use the speed itself among the coordinates in each position when choosing the minimal-dimensional models. The factorization uses primitivity of the whole coefficient vector, and the sampling uses the gcd bound on speeds on the retained triples. In particular it also applies to the two copies here. The earlier exponent inequality (3) of Solution was used to construct the projective representation and deduce the presence of a speed of exponent greater than one. We have both properties directly. If desired, pass first to uniform limiting exponents of the speeds and absolute primitive coefficients by dyadic restriction.

For clarity, if the only rational rescalings of the speeds on the three individual models preserving the equation were a common scalar, [descent](../cube-charts/descent.md) and [the affine ratio calculation](../cube-charts/fraction.md) would give an integral relation of subpower height on a sampled triple. It annihilates the three sampled scalar parameters as well. The integral vector of size $`\lesssim N`$ supplied by Solution §2 at that sample is orthogonal to the speeds but does not annihilate the parameters. The nonzero cross product has size $`\lesssim N`$ and must be a multiple of the primitive speed vector. This contradicts the fixed large position and the subpower triple gcd in the sample.

There is therefore another rational rescaling on these models. No two rescaling functions can agree identically, since then both would be constant by separation of the variables and the third would be the same constant by the equation. Discard poles and pairwise equalities by [nonconcentration](../cube-charts/pair.md#1-choosing-the-geometric-setting), obtaining (9) as in [Solution §3](../dense-planes/solution.md#3-directions-in-each-mode). Multiplying back any primitive normalization preserves both (8) and (9).

## 3. The two denominators

Let $`m_x,m_u,m_y`$ be the positive reduced denominators of $`x',u',y'`$. Put $`\delta=1/100`$. As in [denominator normalization](../cube-charts/rigidity.md#1-controlling-the-denominators), we may take their pair gcds at most $`N^\delta`$ on the retained triples, after a common scaling in (9).

Indeed if a given pair violates this on a dense family along a subsequence, prune the violating family to minimum degree $`\gtrsim N^2`$ on used labels by removing degrees below the initial size divided by $`6N`$. Fix a used label in one position of the pair and retain all pruned triples at its $`\gtrsim N`$ neighbors in the other position. Multiplying the replacements by the denominator at the fixed label decreases the maximum denominator in the neighbor position by a factor greater than $`N^\delta`$, and the other maxima do not increase. This process has bounded length and preserves polynomial heights. When violations have power-saving count discard them.

Eliminate the last coefficient from (8) and (9). We obtain

```math
a(x'y-x y')=d(u'y-u y'),\qquad
  \frac{a}{(a,m_x)}\ \bigm|\ d\,m_um_y(u'y-u y').
```

The divisibility follows by clearing denominators. The right-hand side is a nonzero polynomially bounded integer by (9) and depends only on the fixed labels $`u,y`$. In particular $`d=a_{uy}`$ is fixed. Thus there are $`\lesssim1`$ choices of the quotient on the left. If $`m_x<N^{\lambda-\delta}`$ this allows only $`\lesssim N^{\lambda-\delta}`$ values of $`a`$, and then by (2) only $`\lesssim N^{1-\delta}`$ choices of $`x`$. Discard these triples, and likewise those with $`m_u<N^{\lambda-\delta}`$. When the threshold is below one the deletion is empty.

Equation (9) gives $`m_x\mid a m_um_y`$, so

```math
\frac{m_x}{(a,m_x)}\le N^{2\delta},\qquad
  \frac{|a|}{(a,m_x)}\lesssim N^{3\delta}.
```

For the second inequality use $`m_x\ge N^{\lambda-\delta}`$ and $`|a|\asymp_*N^\lambda`$. Thus the ratio $`a/m_x`$ takes only $`\lesssim N^{5\delta}`$ values. Since $`m_x`$ depends only on $`x`$, at this label $`a`$ has at most that many choices. The same applies to $`d`$ at $`u`$.

For fixed $`x,u`$ we now have $`\lesssim N^{10\delta}`$ choices of $`(a,d)`$. For each, $`y`$ divides the nonzero integer $`a x-d u`$ by (8), so there are $`\lesssim1`$ possibilities. The resulting $`\lesssim N^{2+10\delta}`$ triples contradict density, proving Theorem 1.
