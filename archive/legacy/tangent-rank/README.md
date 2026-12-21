# Tangent spaces and a height bound for Lonely Runner triples

**AI-assisted preprint for independent review, 17 December 2026.** [Repository index](../../../README.md)

We lower the [nine-row height exponent](../nine-rows/README.md) for weighted triples to

```math
\boxed{\displaystyle\beta=\frac{9317864}{3414235}=2.7291220434\ldots.}
```

The proof uses equations in ratios of the coefficients of integer relations. A determinant gives one equation at a time. If many such equations have compatible tangent spaces, their primitive gradients force a rare configuration of integer labels. In all other cases we obtain an equation involving fewer ratios, which reduces the number of residues needed in a counting argument. An adjusted count of displacements retains the explicit [pair and triple constants from three nearby times](../turnover/README.md#2-pairs-and-weighted-triples) at this lower height.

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
1-\alpha\le\frac{3414235}{440853}(\beta-\mu).
```

In particular $`\alpha=1`$ is necessary at the endpoint. This theorem does not require that the chosen relations be shortest.

## 2. An application to almost covers

Suppose $`V=V_N`$ is any set of at most $`N`$ distinct positive integers, with no bound on the speeds. Assume that with uniform time $`t`$ on the circle,

```math
\Pr(\|vt\|>1/N\text{ for every }v\in V)\to0,\qquad
\#\{(a,b,c,d)\in V^4:a+b=c+d\}\le N^{3-\kappa}
```

for fixed $`0<\kappa<1`$.

**Theorem 2.** For each row of the table, at least $`\delta_{\mathrm{pair}} N^2`$ ordered pairs satisfy

```math
\boxed{\displaystyle N^{1+5\cdot10^{-7}}< H(x,y)\le N^{\beta-\epsilon},
  \qquad H(x,y)\ge N^{1+\kappa-o(1)}}
```

for all sufficiently large $`N`$.

| Exponent saving $`\epsilon`$ | $`\delta_{\mathrm{pair}}`$ | $`\delta_{\mathrm{weight}}`$ |
|---:|---:|---:|
| $`2^{-52}`$ | $`.00024`$ | $`.000001`$ |
| $`2^{-60}`$ | $`.00165`$ | $`.000010`$ |
| $`2^{-77}`$ | $`.00283`$ | $`.000017`$ |

More precisely, all conclusions of [the weighted triple theorem](../triple-heights/README.md#1-results) hold with $`\delta=\delta_{\mathrm{weight}}`$ and upper cutoff $`D\le N^{\beta-\epsilon}`$. Thus three disjoint subsets of $`V`$ support ordered triples of total weight at least $`\delta N^2`$. Their individual weights are at most $`1/h`$ for the shortest relation height $`h`$, and the load at either pair including the first position is at most one.

For the original raw weights of [the surplus construction](../triple-heights/central.md) in the polynomial normalization, the following holds for each fixed $`0<\epsilon\le2^{-13}`$, using natural logarithms,

```math
\sum_{D>N^{\beta-\epsilon}}w
  \le\left(51\,\frac{\epsilon^\theta}{(\log(1/\epsilon))^{3/2}}+o(1)\right)N^2,\qquad
\theta=1-\frac{1+\log\log2}{\log2}.
```

The starting threshold in $`N`$ is ineffective and may depend on the sequence. These results constrain almost covers under the energy hypothesis. They leave the Lonely Runner conjecture open.

## 3. Proof map

1. [Counting configurations with short primitive dependencies](circuits.md) treats an integer label as the value of a rational vector against a common column. If all primitive dependencies on minimally dependent sets are short, a reconstruction using the Smith normal form gives a power saving in the number of possible label tuples.
2. [Recovering a slope at the original determinant threshold](local.md) starts with the [rectangle determinant](../height-cap/determinant.md) and [its derivative version](../jet-height/second.md). At a smooth equation involving all positions, a large primitive normal vector gives an integer direction that lowers the determinant bound. Small normal vectors either give three independent gradients on adding one position or produce the configuration just counted.
3. [Sliding the supports](sliding.md) uses the [weighted reduction](../height-frontier/frontier.md#1-varying-the-number-of-rows). It recovers the same missing slope at successive primes. The equations may depend on extra row labels, so the proof keeps track of which previous residues each new equation needs. Comparison with a spacing bound proves Theorem 1, with at most eleven final row positions.
4. [Counting displacements](endpoint.md) uses Theorem 1 to restrict the opposite coefficient to a short interval of exponents. Counting consecutive visits to the minimum sharpens the [divisor estimate](../height-frontier/divisors.md). Combining it with the [three-time surplus](../turnover/three-times.md) proves Theorem 2.

## 4. Finite checks

Use Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_circuits.py
python3 -IB check_walk.py
python3 -IB check_score.py
```

* [Primitive dependencies and recovery](check_circuits.py) checks 355,484 candidate lifts over 400 matrices, 155 local rank calculations and 44,050 choices of missing and reference positions over all 842 support patterns in the three block sizes.
* [Visits to the minimum](check_walk.py) compares insertion with the consecutive-visit calculation on 7,812 finite walks with rational parameters.
* [Endpoint bounds](check_score.py) verifies the coefficient slope and the displacement parameters. It uses rational arithmetic with outward rounding in the walk recurrences for all three rows of the table.

The scripts test the finite identities and inequalities. The limiting arguments and their mathematical inputs require independent review.
