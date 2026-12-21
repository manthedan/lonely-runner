# An upper height bound for Lonely Runner triples

**AI-assisted preprint for independent review, 17 December 2026.** [Repository index](../../../README.md)

A set of speeds which covers almost every time, and whose additive energy is below cubic by a fixed power, must have many pairs of speeds of intermediate height. We obtain the following explicit upper exponent by counting congruence classes in rectangles of short relations.

```math
\boxed{\displaystyle \beta_*=\frac{11366405}{4097082}=2.7742683695\ldots.}
```

The height here is the larger speed divided by the pair gcd. The bound concerns many pairs. It does not bound every speed or establish the Lonely Runner conjecture.

## 1. Application to almost covers

Let $`V=V_N`$ be a set of at most $`N`$ distinct positive integers. Suppose that, with uniform time on the circle and distance to the nearest integer denoted by $`\|\cdot\|`$,

```math
\Pr\big(\|vt\|>1/N\text{ for every }v\in V\big)\to0,\qquad
\#\{(a,b,c,d)\in V^4:a+b=c+d\}\le N^{3-\kappa}
```

for fixed $`0<\kappa<1`$ as $`N\to\infty`$. No bound on the speeds is assumed. For pairs and triples put

```math
H(x,y)=\frac{\max(x,y)}{\gcd(x,y)},\qquad
D(x,y,z)=\frac{\max(x,y,z)}{\gcd(x,y,z)}.
```

**Theorem 1.** There are absolute $`\delta,\eta_*>0`$ such that for all sufficiently large $`N`$ at least $`\delta N^2`$ ordered pairs in $`V`$ satisfy

```math
N^{1+5\cdot10^{-7}}<H(x,y)\le N^{\beta_*-\eta_*}.
```

We may also require $`H(x,y)\ge N^{1+\kappa-o(1)}`$. The same upper cutoff $`N^{\beta_*-\eta_*}`$ for $`D`$ is available with all the conclusions of [the weighted triple theorem](../triple-heights/README.md#1-results), decreasing the absolute weight constant if needed. The constants and thresholds are ineffective.

## 2. A weighted bound and proof map

**Theorem 2.** Take $`V\subset[1,N^C]`$ of size at most $`N`$ with fixed $`C`$. On any family of ordered triples of distinct elements choose one primitive integer relation per triple

```math
ax+by+cz=0,\qquad abc\ne0,\qquad h=\max(|a|,|b|,|c|).
```

Assume the following uniform conditions as in [the one-prime theorem](../high-primes/main.md).

* For some fixed $`\lambda>0`$, $`N^\lambda\le h\le N^{1+o(1)}`$. The coefficients all have magnitude $`h N^{o(1)}`$.
* The two largest speeds agree up to subpower factors, and each pair gcd is $`\gcd(x,y,z)N^{o(1)}`$.
* Each weight satisfies $`0\le w(x,y,z)\le1/h`$. At every fixed $`x,y`$ and positive integer $`d`$ we have the opposite divisor bound

```math
\sum_{z:\ d\mid c} w(x,y,z)\le N^{o(1)}/d
```

and likewise at the other two pairs.

For every fixed $`\epsilon>0`$ there is $`\eta>0`$ such that eventually

```math
\boxed{\displaystyle
  \sum_{D(x,y,z)>N^{\beta_*+\epsilon}}w(x,y,z)\le N^{2-\eta}.}
```

Moreover on any subfamily of weight $`N^{2-o(1)}`$ with $`\log_N D\to\beta_*`$ and $`\log_N h\to\alpha`$ uniformly, necessarily $`\alpha=1`$. The result needs neither almost coverage nor shortest relations.

The [proof of Theorem 2](main.md) uses the [prime factors and load estimates](../prime-cells/) for the coefficients. For a fixed $`x`$ and triple gcd, the other speeds give rows and columns with a slope $`-b/c`$ at each occupied entry. The proof has three steps.

1. A [determinant with many forced factors](determinant.md) gives a homogeneous equation for the slopes in any eight rows at their common columns. Both large and small values of the fixed speed are allowed.
2. At [three successive primes](classes.md), equations for seven and six rows reduce the number of classes needed to group columns. After dividing every slope by the first, the first seven slopes and the row labels leave a bounded list of possibilities for the eighth slope modulo the product of the primes.
3. In [one large group](main.md#2-rectangles-of-triples), choose one possibility per last row. Two columns must then agree too often in the normalized residues. A [spacing bound on ratios](main.md#3-looking-from-the-columns) gives the contradiction.

### Deduction of Theorem 1

Apply [the polynomial height reduction](../fixed-height/) to pass to a sublist divided by its gcd and lying in $`[1,N^C]`$ with fixed absolute $`C`$. It still satisfies the assumptions of Theorem 1. Use the weights from [the raw surplus construction](../triple-heights/central.md), of total at least $`c_0N^2`$ for an absolute $`c_0>0`$.

**Power saving for the original weights.** The displayed upper-tail estimate of Theorem 2 holds also for these raw weights. Indeed, suppose that on a subsequence the tail has weight $`W=N^{2-o(1)}`$. All these triples are central since the other triples have $`D\le N^2\log N`$. Use the [reduction from individual hits](../prime-cells/raw.md#1-from-individual-hits-to-the-opposite-divisor-bounds), choosing its small-displacement cutoff to preserve this possibly smaller $`W`$.

Explicitly, at each pair let $`R=H/N`$ and $`d`$ be the absolute displacement from the construction. Discard individual hits with $`d<RN^{-\theta}`$, where $`\theta\to0`$ so slowly that $`K N^{2-\theta}=o(W)`$ for the subpower loss $`K`$ in the third pair bound. This costs at most $`K N^{2-\theta}/2`$ per pair position by the individual-hit estimate. The remaining weights satisfy all the hypotheses of Theorem 2, as shown in the linked reduction. In particular the shortest relations have $`h\ge N^{\kappa/2-o(1)}`$ and all three coefficient magnitudes are now $`hN^{o(1)}`$. This contradicts Theorem 2.

**An absolute gap at the endpoint.** For every fixed $`\xi>0`$ the weight where

```math
D>N^{\beta_*-o(1)},\qquad h\le N^{1-\xi}
```

is $`o(N^2)`$ for any specified loss tending to zero. Otherwise repeat the preceding restriction on a subsequence and take joint dyadic bands for $`D,h`$ of weight $`N^{2-o(1)}`$. Theorem 2 forces the limiting exponent of $`D`$ to be $`\beta_*`$ and that of $`h`$ to be one, which is impossible.

On the remaining near-endpoint hits we can therefore force $`\log_N h`$ arbitrarily close to one, at a cost of $`o(N^2)`$ for each fixed tolerance. But the [divisor interval lemma and its application](../triple-heights/divisors.md) give a uniform small bound on the weight in this range. Here are the quantifiers. First work on $`N^{11/4}<D\le N^3`$, discarding the upper tail at negligible cost. Perform the small-displacement deletion with cost $`o(N^2)`$. At the first and second positions the positive displacement is

```math
d=|k|p,\qquad p=|c|\frac{\gcd(x,y,z)}{\gcd(x,y)}=hN^{o(1)},\qquad
|k|=\frac{D}{Nh}N^{o(1)},\qquad d\le2R.
```

Here $`|k|\ge N^{1/2}`$ for large $`N`$, and $`N^{1/2}\le2R\le N^4`$. Choose an absolute $`0<\xi<1/8`$ sufficiently small. The proportion of $`1\le d\le2R`$ with a divisor $`p`$ satisfying $`d/p\ge N^{1/2}`$ and $`\log_N p`$ in the exponent interval $`[1-2\xi,1+\xi]`$ is at most $`c_0/8`$ for all sufficiently large $`N`$, uniformly in this range of $`R`$. Otherwise a sequence with $`\xi\downarrow0`$ and $`N\to\infty`$ would contradict the divisor interval lemma. The absolute cost per displacement at this pair is at most $`1/(2R)`$. Thus the weight with $`h>N^{1-\xi}`$ in the specified range of $`D`$ is at most $`(c_0/8+o(1))N^2`$.

For this fixed $`\xi`$, the exclusion for $`h\le N^{1-\xi}`$ applies even with $`D>N^{\beta_*-\eta_*}`$ for some absolute $`\eta_*>0`$. Indeed the [endpoint proof](main.md#5-equality-requires-full-coefficient-exponent) has a strict margin uniform for $`\alpha\le1-\xi`$ in

```math
4(3-\mu)+(\rho_6\alpha-\mu)_++(\rho_7\alpha-\mu)_+<1
```

at $`\mu=\beta_*`$. By continuity it stays strict for $`\mu\in[\beta_*-\eta_*,\beta_*]`$ with $`\beta_*-\eta_*>11/4`$. This last inequality ensures all other estimates in the proof, in particular $`\mu>\rho_8\alpha`$. Here $`\mu,\alpha`$ denote limiting exponents of $`D,h`$. Thus this exclusion only needs a threshold for $`N`$ that can depend on the particular sequence.

Removing all the triples above this cutoff costs less than $`c_0 N^2/4`$ eventually. We can also impose the [earlier simultaneous bounds](../triple-heights/divisors.md), which leave at least $`c_0N^2/2`$ before this new deletion. This leaves a positive absolute fraction of $`N^2`$ in weight. The [argument for pair and triple heights](../triple-heights/README.md#2-proof) now applies unchanged. In particular $`D/H=N^{o(1)}`$ at every pair, $`D>N^{1+10^{-6}}`$ on the support, and the first two positions have pair load at most one. Restoring the common scale in the original set preserves all these heights and relations. This proves Theorem 1.

## 3. Finite checks

Use Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_determinant.py
python3 -IB check_recovery.py
```

* The [determinant script](check_determinant.py) measures 39 successive ranks and checks 51 nonzero integer determinants by exact elimination, up to order 70. The examples include composite moduli and scaling factors sharing divisors with the anchor.
* [Recovery](check_recovery.py) checks 58,080 rational parameter choices including equality in the height exponent, 450 further determinants, 12,600 singular-point specializations after normalization, 401,280 monomials for the class count and 15,900 reduced-ratio comparisons.

These scripts test finite identities and inequalities. The asymptotic arguments require mathematical review.
