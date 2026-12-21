# Passing from signed rectangular tests to the support

[Main results and proof index](README.md)

## 1. A weighted first-hit argument

Use the bounded kernel $`K`$ of [the theorem](README.md#2-the-restriction), always with respect to the product measure there. Suppose $`E_p`$ are events, each a disjoint union of at most two cylinder rectangles, and for every cylinder rectangle $`Q`$ and all sufficiently large $`p`$,

```math
\left|\int_Q K 1_{E_p}\right|\ll p^{-\delta}
```

for a fixed $`\delta>0`$, uniformly in $`Q`$. Then

```math
\sum_p \frac{\log p}{p}1_{E_p}<\infty
  \quad\text{almost everywhere on }\{K\ne0\}. \tag{10}
```

Take $`\lambda_p=\epsilon(\log p)/p`$ with $`\epsilon>0`$ small. For any finite prime interval $`R<p\le S`$ use

```math
1-\prod_{R<p\le S}(1-\lambda_p1_{E_p})
  =\sum_{R<p\le S}\lambda_p1_{E_p}
\prod_{R<q<p}(1-\lambda_q1_{E_q}).
```

When testing the right side against $`K1_Q`$, expand the product preceding each $`p`$. The absolute coefficient sum on the resulting rectangles is at most

```math
\prod_{q<p}(1+2\lambda_q)\le
  \exp\!\left(2\epsilon\sum_{q<p}\frac{\log q}{q}\right)
  \ll p^{\delta/2}
```

for small enough $`\epsilon`$. For the elementary estimate used here, $`\log(n!)\ge\sum_{q\le n}\lfloor n/q\rfloor\log q\ge(n/2)\sum_{q\le n}(\log q)/q`$ for primes $`q`$. The integrated sum is bounded by $`O(\sum_{p>R}\lambda_p p^{-\delta/2})`$, tending to zero. Take $`S`$ and then $`R`$ to infinity. The left side converges pointwise in this order to the indicator of divergence in (10), and is bounded by one. The integral of $`K`$ on that event intersected with every $`Q`$ therefore vanishes. Cylinder approximation gives (10). Uniformity in rectangles avoids any sign assumption on the kernel.

Apply (10) first to $`E_p=\{a_p=b_p=1,\ u_p=0\}`$, using [the two-high estimate](shifts.md#2-two-high-labels-and-a-unit-after-normalization). Since $`\sum_p(\log p)\mathbb E u_p/p<\infty`$, this proves the first assertion of (1). Apply (10) also to $`E_p=\{c_p\ne c'_p\}`$, using [the high-low estimate](shifts.md#3-one-high-label-and-one-low-label) separately in each order. This gives (2). Countably many sequences are allowed by intersecting full-measure sets.

## 2. Random extra divisibility in the progression

Take $`E_p=\{a_p\ne b_p,\ u_p=1\}`$ on $`p\in\mathcal P`$. Use the same finite product identity now with $`\lambda_p=1`$. Keeping the factor $`\theta(C)`$ in [the high-low estimate](shifts.md#3-one-high-label-and-one-low-label) bounds the absolute integral of each summand against $`K1_Q`$ by

```math
O\left(p^{-3/2}\prod_{q<p,\ q\in\mathcal P}(1+2/q)\right).
```

Indeed every additional event used in expanding the preceding product has two choices of opposite bits and forces $`u_q=1`$. The total progression measure for any fixed set of such events is at most $`1/p`$ times the product of their $`1/q`$ factors by independence, even with a further rectangle restriction.

The product is $`O((1+\log p)^C)`$ for an absolute $`C`$. For instance partial summation of $`\sum_{q\le x}(\log q)/q\le2\log x`$ gives $`\sum_{q\le x}1/q\le 2\log\log x+O(1)`$. Thus the bound is summable. Taking the same two limits gives only finitely many $`E_p`$ almost everywhere on $`\{K\ne0\}`$.

For any fixed $`a,b`$ with $`\sum_{p\in\mathcal P}|a_p-b_p|/p=\infty`$, independence under $`\theta`$ gives infinitely many such events almost surely. Indeed on this set of primes the product of $`(1-1/p)`$ beyond every cutoff vanishes. Fubini now gives $`\sum_{p\in\mathcal P}|a_p-b_p|/p<\infty`$ almost everywhere where $`K\ne0`$. Together with the common-divisibility bound already proved, this gives the remaining assertion of (1).
