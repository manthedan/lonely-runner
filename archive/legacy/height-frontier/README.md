# A height frontier and explicit constants for Lonely Runner triples

**AI-assisted preprint for independent review, 17 December 2026.** [Repository index](../../../README.md)

The [upper height bound](../height-cap/README.md) gives the exponent $`\beta_*=11366405/4097082`$ for weighted triples and an unspecified absolute improvement for triples forced by almost coverage. We give a piecewise linear lower bound for the relation height throughout the range above $`5/2`$. Near $`\beta_*`$ this confines a divisor of each displacement to a short exponent interval. Counting these displacements and tracking individual hit scores gives two explicit choices of constants for almost covers.

## 1. The relation height

For distinct positive integers $`x,y,z`$, write

```math
H(x,y)=\frac{\max(x,y)}{\gcd(x,y)},\qquad
D=\frac{\max(x,y,z)}{\gcd(x,y,z)}.
```

On each ordered triple choose one primitive integer relation $`ax+by+cz=0`$ with $`abc\ne0`$, of height $`h=\max(|a|,|b|,|c|)`$. For this first statement assume [the weighted hypotheses of Theorem 2](../height-cap/README.md#2-a-weighted-bound-and-proof-map). In detail, take at most $`N`$ distinct positive integer speeds in $`[1,N^C]`$ for fixed $`C`$. For some fixed $`\lambda>0`$, suppose $`N^\lambda\le h\le N^{1+o(1)}`$ and all three coefficients have magnitude $`hN^{o(1)}`$. The two largest speeds agree up to subpower factors, and $`D/H=N^{o(1)}`$ at each pair. Require $`0\le w\le1/h`$ and at every fixed $`x,y`$ and integer $`n\ge1`$,

```math
\sum_{z:\ n\mid c}w(x,y,z)\le N^{o(1)}/n
```

with the analogous bounds at the other two pairs. The subpower bounds are uniform.

**Theorem 1.** If a family of weight at least $`N^{2-o(1)}`$ satisfies $`\log_N D\to\mu>5/2`$ and $`\log_N h\to\alpha`$ uniformly, then

```math
\mu\le\beta_*,\qquad \boxed{\alpha\ge F(\mu)}
```

where $`F`$ is the [ten-piece function](frontier.md#3-the-exact-envelope-of-these-restrictions). In particular

```math
\alpha\ge5\mu/16,\qquad
1-\alpha\le1.1(\beta_*-\mu),\qquad
\mu-\alpha\le66/37.
```

For $`\mu\ge10425877/3759298`$ one has $`1-\alpha\le1.063(\beta_*-\mu)`$. The endpoint $`\beta_*`$ comes from the preceding upper height bound. The function $`F`$ is the exact bound given by the row-count inequalities proved here. Attainability is open.

## 2. An application to almost covers

Suppose $`V=V_N`$ is any set of at most $`N`$ distinct positive integers. For uniform time $`t`$ on the circle assume

```math
\Pr(\|vt\|>1/N\ \text{for every }v\in V)\to0,\qquad
\#\{(a,b,c,d)\in V^4:a+b=c+d\}\le N^{3-\kappa}
```

as $`N\to\infty`$, for fixed $`0<\kappa<1`$. Here $`\|\cdot\|`$ is distance to the nearest integer. There is no upper bound on the original speeds.

**Theorem 2.** For either row below, at least $`\delta N^2`$ ordered pairs satisfy

```math
\boxed{\displaystyle N^{1+5\cdot10^{-7}}<H(x,y)\le N^{\beta_*-\epsilon}}
```

for all sufficiently large $`N`$. One may require $`H(x,y)\ge N^{1+\kappa-o(1)}`$ as well.

| Exponent saving $`\epsilon`$ | Weight constant $`\delta`$ |
|---:|---:|
| $`2^{-74}`$ | $`4\cdot10^{-8}`$ |
| $`2^{-80}`$ | $`10^{-6}`$ |

More precisely, all conclusions of [the weighted triple theorem](../triple-heights/README.md#1-results) hold with the indicated $`\delta`$ and upper cutoff $`D\le N^{\beta_*-\epsilon}`$. Thus three disjoint subsets of $`V`$ support ordered triples of total weight at least $`\delta N^2`$, with individual weight at most $`1/h`$, first and second and first and third pair loads at most one, and remaining pair load at most $`N^{o(1)}`$. Here $`h`$ is the shortest relation height, allowing zero coordinates in the minimization. If $`h_2`$ is the least sup norm bound allowing two independent relations, then for every fixed $`\nu>0`$ the triples with $`D>N^{5/2+\nu}`$ may also be required to satisfy $`h_2\le N^{66/37+o(1)}`$.

The starting threshold in $`N`$ is ineffective and can depend on the sequence. The conclusions give necessary structure under the energy hypothesis. The Lonely Runner conjecture and the existence of such almost covers remain open here.

## 3. Proof map

1. [The relation height](frontier.md) extends the [determinant and class argument](../height-cap/main.md) to variable numbers of rows and primes. It proves Theorem 1 by evaluating the resulting inequalities.
2. [Counting the possible displacements](divisors.md) bounds integers with a divisor near exponent one, containing a large prime and having a prescribed complementary size. A Poisson walk gives both a uniform rate and finite numerical bounds.
3. [From individual hits to explicit constants](endpoint.md) applies these estimates to the original weights of [the raw surplus proposition](../triple-heights/central.md). For fixed $`0<\epsilon\le2^{-13}`$ the weight on $`D>N^{\beta_*-\epsilon}`$ is at most

```math
\left(28\,\frac{\epsilon^\theta}{(\log(1/\epsilon))^{3/2}}+o(1)\right)N^2,
  \qquad \theta=1-\frac{1+\log\log2}{\log2}.
```

The proof then uses two adjusted turnovers in [the mixed moment](../short-relations/moments.md) and the [slice estimate](../triple-heights/central.md#1-a-slice-estimate) to keep track of the surviving weight. This proves Theorem 2.

## 4. Finite checks

Use Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_frontier.py
python3 -IB check_poisson.py
```

[The frontier check](check_frontier.py) uses exact rationals for five determinant thresholds, ten affine pieces, 5,050 comparisons with the integral formula, the turnover identity and both absolute weight constants. [The divisor check](check_poisson.py) tests the cyclic shift and insertion calculations on 97,655 paths. It verifies the numerical inequalities by rational bounds including outward rounding in the finite recurrences. The asymptotic arguments require independent mathematical review.
