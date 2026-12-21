# A short vector supplied by a new prime

[Overview](README.md) · [Change of scale](lattice.md)

## 1. Three lattice estimates

Use Euclidean balls in $`\mathbb R^r`$, $`r\ge2`$ fixed. Write $`V(\epsilon)`$ for their volume at radius $`\epsilon`$, and put

```math
B(\epsilon)=\frac{V(\epsilon)}{2\zeta(r)}.
```

For a unimodular lattice $`\Gamma`$ let $`A_\epsilon`$ denote the event of a nonzero vector of length below $`\epsilon`$. For Haar probability,

```math
\mathbb P(A_\epsilon)=(1+o(1))B(\epsilon)
  \qquad (\epsilon\downarrow0). \tag{4}
```

Indeed use the [primitive unfolding](../relative-affine/cusp.md#1-a-test-on-the-target-lattice) at a primitive vector $`w`$ of length below $`\epsilon`$. The perpendicular lattice has covolume $`1/\|w\|`$ and Haar shape. Its minimum exceeds $`\epsilon`$ with probability tending uniformly to one by scaling to covolume one. Then the only short primitive vectors are $`\pm w`$. Count primitive vectors in expectation by Siegel's formula, and divide by two. We will also use the immediate upper bound $`B(\epsilon)/p`$ when the ball is compressed by a factor $`p`$ in the physical coordinate only.

Let $`H`$ be **any** lattice of covolume a large prime $`q`$. Adjoin a uniform line in $`H/qH`$, divided by $`q`$, obtaining an index-$`q`$ extension $`\Lambda`$ of $`H`$. Call vectors in $`\Lambda\setminus H`$ new. Put $`d=\lambda_r(H)/q`$, where $`\lambda_r`$ is the smallest radius containing $`r`$ linearly independent vectors. Denote by $`P(H,q,\epsilon)`$ the probability of a new vector of length below $`\epsilon`$. We claim

```math
\begin{array}{ll}
  P(H,q,\epsilon)\ll_r 1/q & \epsilon<d,\\
  P(H,q,\epsilon)\ll_r B(\epsilon) & \epsilon\ge d,\\
  P(H,q,\epsilon)\le (1+o(1))B(\epsilon)
  & \epsilon/d\to\infty,\ q\to\infty.
\end{array} \tag{5}
```

For the first bound, the candidates in $`q^{-1}H`$ lie in a proper real subspace. Their multiples by $`q`$ have rank less than $`r`$ also modulo $`q`$ in the basis of $`H`$, by vanishing of the determinants. This subspace contains at most a proportion $`1/q`$ of the possible lines. For the other two bounds note that $`q^{-1}H`$ has covolume $`q^{1-r}`$ and covering radius at most $`rd`$, by rounding in a basis of a sublattice of $`r`$ independent short vectors. Volume comparison with its nearest-point cells bounds the number of candidates by $`q^{r-1} V(\epsilon+rd)`$. Each candidate outside $`H`$ occurs with probability $`(q-1)/(q^r-1)`$.

For the last bound, only count primitive candidates in $`q^{-1}H`$. If there is a new vector $`w`$ then the primitive vector on its ray in $`q^{-1}H`$ is also new and belongs to the chosen extension. Indeed writing $`w=n w_0`$, we have $`q\nmid n`$ and the two vectors give the same line. Sieve out multiples of primes up to a fixed bound $`M`$ using inclusion-exclusion. For each fixed squarefree product $`j`$ of these primes, the number of points of $`j q^{-1}H`$ in this ball, including zero, is

```math
(1+o(1))q^{r-1} V(\epsilon) j^{-r}
```

by the same cell comparison on both sides when $`\epsilon/d\to\infty`$. Thus the upper factor for the proportion of primitive vectors is $`\prod_{\ell\le M}(1-\ell^{-r})+o(1)`$, over primes. Let $`M\to\infty`$, and count a pair of opposite primitive vectors just once. This proves (5).

For $`0<u<1/2`$ write

```math
\mathcal A_u f=\frac1{\log(1/u)}
\int_{u^2}^{u}f(\epsilon)\frac{d\epsilon}{\epsilon}.
```

Then (5) gives

```math
\limsup_{q\to\infty}\sup_H
\mathcal A_u \frac{P(H,q,\epsilon)}{B(\epsilon)}
  \le 1+o_{u\downarrow0}(1). \tag{6}
```

For $`\epsilon<d`$ use $`O_r(1/(q B(u^2)))`$. For $`d\le\epsilon\le dT`$ the proportion of the integral is at most $`\log T/\log(1/u)`$, so the cost is $`O_r(\log T/\log(1/u))`$. The last bound of (5) applies with arbitrarily small relative error for $`\epsilon>dT`$ after taking $`T`$ large enough. This proves (6) in the indicated order of limits.

## 2. Averaging on pairs

Take one color's flag from [the marked law](lattice.md#1-the-data-in-a-real-component). For an interval of real gaps $`I(b,b')`$ depending measurably on the two marks, bounded uniformly in a fixed compact interval, use the measure $`\mu`$ of [ordered pairs](lattice.md#3-change-of-scale-for-ordered-pairs). We may restrict the two points to any colors. Let

```math
C_I=\int 1_{\{s\in I(b,b')\}}\,d\mu.
```

In uses below the intervals have endpoint boundaries of zero measure, as follows here from the product formula. For primes $`q`$, call the lattice event

```math
E_{q,\epsilon}
  =\{\exists w\in\Gamma,\ \|w\|<\epsilon,\ \lambda(w)\notin qK\}.
```

We have the upper bound, with $`L(X)=\sum_{q\le X}1/q`$ over primes,

```math
\limsup_{X\to\infty}
  \frac1{L(X)}\sum_{q\le X}
\mathcal A_u\frac{\mu(s\in I(b,b'),\ a\in qK,\ E_{q,\epsilon})}
{B(\epsilon)}
\ \le\ (1+o_{u\downarrow0}(1)) C_I. \tag{7}
```

Here are the transfer and concentration details. Fix $`\sigma>0`$ small. Partition the primes into successive blocks
$`[P,(1+\sigma)P)`$ with $`P=(1+\sigma)^j`$. Ignore any fixed initial set of blocks. Use complete blocks since the contribution in one final block, at fixed $`u`$, is bounded by a constant times its reciprocal sum divided by $`L(X)`$. This tends to zero by the pair law. A block at large $`P`$ contains $`n\gg_\sigma P/\log P`$ primes by the prime number theorem.

Average each term for $`q`$ over all $`p\ne q`$ in the same block. Write it on source pairs with $`a\in pK`$ using (3), at ratio $`q/p`$ from source to target. Thus the source gap must lie in $`I^\sigma(b,b')`$, obtained by enlarging the two endpoints of $`I`$ by $`O(\sigma)`$ each, using the common compact bound. The transferred event $`E_{q,\epsilon}`$ requires a **new** short vector in the random extension of $`H_p D(q/p)`$ by the line at $`q`$, using [the random lines](lattice.md#4-the-random-lines). At fixed $`p`$ and source flags, let $`J_p`$ be the mean over $`q\ne p`$ in this block of

```math
\mathcal A_u
  \frac{1_{\{E_{q,\epsilon}\text{ holds at }T_{q/p}\mathcal L\}}}
{B(\epsilon)}.
```

Under the original probability law, conditional on $`\Gamma,H_p`$, this is a mean of independent variables bounded by $`1/B(u^2)`$. Its conditional expectation has upper limit at most $`1+o_{u\downarrow0}(1)`$ uniformly by (6). Almost surely every $`J_p`$ satisfies this upper limit as $`p\to\infty`$. For example the centered mean has fourth moment $`O_u(n^{-2})`$ by independence. Sum the fixed-tolerance exceptional probabilities over all $`p`$ in each block and then over blocks, and exhaust the tolerances.

This almost sure assertion also holds at $`\mu`$-almost every source pair. Although weighting by pairs may destroy the independence, it cannot give mass to an exceptional set of samples of probability zero. To perform the integration, the normalized sums

```math
\frac1{L(X)}\sum_{p\le X}1_{\{a\in pK\}}
```

tend to one in $`L^2`$ on the source gap range by the product pair measure, since the indicators are independent under Haar on $`K`$ with means $`1/p`$. Consequently inserting $`J_p`$ in the summands gives an integral of upper limit at most $`(1+o_{u\downarrow0}(1)) C_{I^\sigma}`$. Indeed one can discard finitely many primes, then bound the excess by the supremum of the positive excess over the remaining primes times the displayed normalized sum. Use Cauchy–Schwarz and bounded convergence for that supremum at fixed $`u`$.

The coefficient on each switched pair of primes is $`1/(n-1)`$ in either order of summation. Thus we have bounded the left side of (7). Letting $`\sigma\downarrow0`$ proves the claim.
