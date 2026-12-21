# A comparison using a random common intercept

[Statement and proof index](README.md)

Let $`V`$ be a set of at most $`C N`$ distinct integers. Take independent uniform $`t,\theta`$ modulo one and count

```math
X=\#\{v\in V:|\theta+v t-n_v|\le K/N,\ n_v\in\mathbb Z\}
```

for fixed $`K>0`$ and $`N>2K`$. This is a different experiment from the common-start hits in [Theorem 2](README.md#2-three-simultaneous-returns).

## 1. Collinearity

For any distinct $`y,z`$ the errors modulo one at the two labels are independent uniform variables. Conditional on these variables, $`n_z-n_y`$ is uniform modulo $`|z-y|`$. Indeed the homomorphism of the two-dimensional torus taking $`(\theta,t)`$ to these two phases has $`|z-y|`$ inverse branches of equal weight. Increasing $`t`$ by $`1/(z-y)`$ and subtracting $`y/(z-y)`$ from $`\theta`$ permutes the branches while adding one to the difference of the integer lifts.

On three hits say that the triple is collinear if the three points $`(v,n_v)`$ in the plane are collinear. This is equivalent to $`\sum b_i n_i=0`$ for the coefficients in [Theorem 1](README.md#1-a-weighted-relation-on-the-rational-line). If $`d\mid b_x`$ then

```math
d\mid z-y,\qquad d\mid n_z-n_y,
```

since $`b_y,b_z`$ are opposite units modulo $`d`$. Give the unordered triples any nonnegative scores supported on collinear hits whose sum at fixed labels $`y,z`$ and fixed sample is at most one. Their expectations times $`N^2/(4K^2)`$ therefore satisfy (1). This gives (2) for these rescaled weights. As in [the sparse case](returns.md#3-a-sparse-list), if $`V`$ has additive energy $`o(N^3)`$, the total expected score is $`o(1)`$.

For a numerical interpretation take $`x<z`$ and let $`\Xi_{xz}`$ be the fraction of residues $`m\bmod(z-x)`$ for which there exists $`y\in V\cap(x,z)`$ with

```math
z-x\mid m(y-x).
```

If $`x,z`$ both hit and $`m=n_z-n_x`$ is such a residue, interpolation supplies an integer $`n_y`$ and a hit at $`y`$, because the error is a convex combination of the endpoint errors. Conversely an intermediate collinear hit requires that residue condition. Thus the expected number of endpoint pairs allowing such a hit is

```math
\frac{4K^2}{N^2}\sum_{x<z}\Xi_{xz}. \tag{4}
```

Under the energy hypothesis this expression tends to zero. To justify truncation in $`X`$ we record that $`X^2`$ is uniformly integrable. Indeed choose a positive integer

```math
B\ge N^{10}(1+\max_{v\in V}|v|),
```

omitting empty sets. Couple the experiment to the list $`B+V`$ at uniform time $`s`$ by taking $`\theta`$ uniform, $`j`$ uniform on $`\{0,\ldots,B-1\}`$ and $`u`$ uniform on $`[0,1)`$, independently. Set $`s=(j+\theta)/B`$ and $`t=(j+u)/B`$. The phase errors modulo one change by at most $`N^{-10}`$, so the chance of any changed hit is $`O_C(N^{-9})`$. Also every pair in the shifted list has reduced height $`\gg N^{10}`$, since the gcd divides the original nonzero difference. Two such labels hit at a common center with probability $`O_K(N^{-11})`$, by counting their common centers and using the shorter interval. Even after weighting by the maximum squared count, both exceptions are negligible. The [distinct-center tail theorem](../distinct-tails/README.md#1-the-bound) on the shifted list now gives the asserted uniform integrability.

On $`X\le M`$ give every collinear triple score $`1/M`$ and elsewhere give zero. For fixed integer $`M\ge3`$ these are allowed scores, and each endpoint pair counted in (4) on that event is represented by at least one such triple. Thus the expectation with this cutoff is $`o(1)`$. Let $`M\to\infty`$ by uniform integrability. In particular

```math
\sum_{x<z}\Xi_{xz}=o(N^2)
```

with no size bound on the integers in the list.

## 2. An upper bound away from collinearity

For completeness the centered interval has a simple comparison in this experiment. On three labels the three phases have Haar law on the torus subgroup defined by $`\sum b_i x_i=0\bmod1`$, since their joint map has rank two and $`b`$ is primitive. The subgroup is connected, as seen by completing the primitive row to a unimodular matrix. Use the same matrix for coordinates on $`\mathbb R^3`$. The last two coordinates parametrize the subgroup modulo one when the first is integral. Since $`2K/N<1`$, points in the cube $`[-K/N,K/N]^3`$ project injectively. The probability of three hits away from collinearity is therefore

```math
\sum_{j\in\mathbb Z\setminus\{0\}} F(j),
```

where $`F(s)`$ is the two-dimensional Lebesgue area in the last two coordinates of the slice with first coordinate $`s`$. Indeed at the lift of the small errors the first coordinate is $`-\sum b_i n_i`$, and the integral changes of coordinates preserve the lattice and volume.

The function $`F`$ is the convolution of the three functions

```math
|b_i|^{-1} 1_{[-K|b_i|/N,K|b_i|/N]}.
```

This holds at every slice by integrating in two of the original coordinates and solving for the third. It is even and nonincreasing on the positive axis, since the convolution of two centered interval indicators is their overlap length as one is translated, and one can use superlevel sets for the next convolution. Hence

```math
\sum_{j\ne0}F(j)\le\int_{\mathbb R} F(s)\,ds
  =(2K/N)^3.
```

Combining this comparison with §1 for scores and truncating at $`X\le M`$ gives, for any limit in distribution $`X_*`$ with $`2K |V|/N\to m`$ and with the energy hypothesis,

```math
\mathbb E[X_*(X_*-1)(X_*-2)]\le m^3.
```

Indeed at each fixed cutoff multiply the vanishing unordered score bound by $`6M`$ for the ordered collinear part, sum the noncollinear bound over all ordered triples, and then use monotone convergence in the limiting law. The centered-box comparison by itself gives no product bound in general translated boxes, as illustrated by [the affine example](../ratio-root/affine.md).
