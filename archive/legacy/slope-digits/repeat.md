# Repeated sums of the structural labels

[Main results and proof index](README.md)

We use positive integers $`v,w`$ in two sparse roles of [the central score problem](../central-unbounded/polynomial.md), and positive integers $`z`$ in a third role. The weights $`w_0(v,w,z)`$ are nonnegative, with total at least $`N^{2-o(1)}`$, and supported on one primitive integer relation per triple

```math
a v+b w=c z,\qquad c>0.
```

All labels are polynomially bounded and each list has $`O(N)`$ labels. Suppose for fixed $`\mu>0`$ and $`0<\alpha\le1`$ that

```math
\begin{gathered}
v,w=N^{\mu+o(1)},\qquad \gcd(v,w)\le N^{o(1)},\\
|a|,\ |b|,\ c=N^{\alpha+o(1)},\qquad
\sum_{z:\, r\mid c} w_0(v,w,z)\le N^{o(1)}/r
  \quad\text{for all fixed pairs and all integers }r\ge1.
\end{gathered} \tag{1}
```

All exponent errors are uniform. Assume for every fixed positive integer $`k`$ the set of sums of $`k`$ labels from the third list has cardinality at most $`N^{1+o(1)}`$. This holds for $`\{|b_*j|:j\in\mathbb Z^d,\ \|Bj\|\le R\}`$ at an integral row $`b_*`$, shrinking horizontal basis $`B`$ of determinant $`1/N`$ and fixed $`d,R`$. Indeed all sums occur in the ball of radius $`kR`$ after choosing the signs, and the disjoint cells of volume $`1/N`$ lie in its enlargement by $`o(1)`$.

**Claim.** For every positive integer $`k`$ with $`k\alpha>1`$ one has

```math
\mu\le 1+k\alpha. \tag{2}
```

Thus at $`\mu>5/2`$ we must have $`\alpha\ge(\mu-1)/2`$. In fact if $`\alpha\le1/2`$, use $`k=\lfloor1/\alpha\rfloor+1`$ to obtain $`1<k\alpha\le3/2`$. Otherwise use $`k=2`$.

## 1. Entropy of the slopes

Fix any pair $`v,w`$ on which the total weight is at least $`N^{-o(1)}`$. Such a pair exists by the total lower bound and the list sizes. Normalize the weights over $`z`$ to a probability law. For every integer $`r\ge1`$ the probability that $`r\mid c`$ is at most $`N^{o(1)}/r`$. Also

```math
(a,c)\mid w,\qquad (b,c)\mid v.
```

Indeed a prime power dividing $`a,c`$ is coprime to $`b`$ by primitivity and must divide $`w`$. A prime power dividing $`b,c`$ must divide $`v`$.

Draw $`k`$ independent labels by this law. With probability $`1-o(1)`$ the resulting denominators $`c_i`$ have all pairwise gcds at most $`N^{o(1)}`$ and satisfy $`(a_i,c_i),(b_i,c_i)\le N^{o(1)}`$. Indeed for any prescribed polynomially bounded positive integer $`d`$,

```math
\Pr((c,d)>N^\epsilon)
  \le \tau(d)N^{-\epsilon+o(1)}
```

by (1). Apply this with $`v,w`$ and with independent copies of $`c`$, and take $`\epsilon`$ to zero sufficiently slowly.

On these tuples set

```math
C=\prod_{i=1}^k c_i,\qquad
A=\sum_{i=1}^k a_i/c_i,\qquad B'=\sum_{i=1}^k b_i/c_i.
```

The reduced denominator of $`A`$ is $`N^{k\alpha+o(1)}`$. In fact

```math
(C,CA)\le\prod_i(c_i,CA)
  =\prod_i(c_i,a_i C/c_i)
  \le\prod_i(c_i,a_i)\prod_{i\ne j}(c_i,c_j)=N^{o(1)}.
```

Given $`A`$, the possible integers $`C`$ are multiples of its reduced denominator with subpower quotient. Each such $`C`$ has subpower many ordered factorizations into $`k`$ factors. For each ordered choice of the $`c_i`$ the probability of the tuple of denominators is bounded by $`N^{o(1)}/C`$, by independence and (1). Therefore there are at least $`N^{k\alpha-o(1)}`$ different values of $`A`$ on the indicated tuples.

## 2. Spacing above each sum

Write $`S=\sum_i z_i`$. We have $`v A+w B'=S`$. For two tuples giving the same $`S`$ and distinct values of $`A`$, their difference has

```math
CC'(A-A')\in\frac{w}{(v,w)}\mathbb Z\setminus\{0\}.
```

Here $`C'`$ is the product of the denominators in the second tuple. All $`A`$ have absolute value at most $`N^{o(1)}`$, so above each sum there are at most

```math
N^{(2k\alpha-\mu)_++o(1)}
```

different values. Comparing with §1 gives $`k\alpha\le1+(2k\alpha-\mu)_+`$, which proves (2).

## 3. Application to central scores

Suppose the two sparse lists are the sublist after the integral common division in [the residual selection](../slope-standard/residual.md#4-the-common-divisor), and $`z`$ is a label in the structural list for the divided speed row. Work at fixed narrowing parameter and compact window. Assume the original hit scores satisfy a fixed completion cap at each pair and the distinct-center conditions. Normalize as in [the fixed slope estimate](../xi/test.md#2-a-fixed-slope-and-the-vector-bound). Outside $`o(N^2)`$ exceptional pairs the reduced sparse speeds have gcd at most $`N^{o(1)}`$ by (2) of the residual selection and the uniform divisor conclusion of [the order reduction](../slope-orders/README.md#1-the-reduction). The exceptional pairs have negligible weight by the completion cap and the distinct-center bound.

On any family of positive limiting normalized weight one may impose that all three coefficient magnitudes are within a subpower factor of the largest, by the displacement cut in [the central normalization](../central-unbounded/anchored.md#2-application-to-central-scores). Indeed the two sparse labels are comparable and the structural label is at most a constant times their maximum. By the vector bound for the actual scalar labels, the opposite coefficient $`c`$ after removal of $`(v,w)/(v,w,z)`$ has the divisor estimate in (1). To restore this factor, for every $`r\mid c`$ use $`r/(r,u)\mid c/u`$ with $`u=(v,w)/(v,w,z)`$ and sum over $`(r,u)\le N^{o(1)}`$. This gives (1). Pigeonholing the coefficient heights in a dyadic range above any fixed positive power and up to $`N^{1+o(1)}`$ now gives the hypotheses of the claim on a subsequence. Thus the only possible such range for $`\mu>5/2`$ is

```math
(\mu-1)/2\le\alpha\le1.
```
