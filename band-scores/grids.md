# Two of the lists on grids

[Results](README.md) · [Reduction](reduction.md) · [Large divisor](divisor.md)

We work on any $`N^{o(1)}`$ disjoint products in $`\mathcal U`$ where, after relabeling the positions, the second and third sublists lie in

```math
b_0[1,N^{1+o(1)}],\qquad c_0[1,N^{1+o(1)}]
```

respectively. Both positive integer steps can vary with the product and all bounds are uniform. We show that on the union $`\mathcal V`$ of these products,

```math
\mu'(\mathcal V)\le \pi(\mathcal V)+o(1). \tag{11}
```

We use the individual comparisons of [Two Grids](../two-grids/README.md#4-the-remaining-step-ranges) after obtaining their height conditions from the restricted score. This avoids assuming that $`b_0,c_0`$ themselves are polynomial.

## 1. Relative steps

Write $`x,y=b_0 m,z=c_0 n`$ for the labels in the product and

```math
d=(b_0,c_0),\qquad b_0=d B,\qquad c_0=d C,\qquad B\ge C,
```

permuting as needed. The integers $`B,C`$ are coprime and polynomially bounded. Indeed take one pair of labels of a nonempty product and use $`B/C=(y/z)(n/m)`$. The ratio $`y/z`$ is of polynomial height by the common reference.

At cost $`o(1)`$ in total score we can require

```math
m,n=N^{1+o(1)},\qquad
(m,n),(B,n),(C,m)\le N^{o(1)}. \tag{12}
```

In fact the number of pairs per product with an index below $`N^{1-\sigma}`$ or one of these gcds above $`N^\sigma`$ is $`O(N^{2-\sigma+o(1)})`$ for each fixed $`\sigma>0`$. For the gcds, fix one index or step, sum over its divisors larger than $`N^\sigma`$ and count multiples. Use the pair cap and decrease $`\sigma`$ slowly to zero. In particular

```math
(y,z)/d=(Bm,Cn)\le (B,n)(C,m)(m,n)=N^{o(1)}.
```

In each remaining product split $`x`$ by $`r=d/(d,x)`$. Since $`r\mid (y,z)/G`$, we need only subpower many $`r`$. Put

```math
g=d/r,\qquad b=rB,\qquad c=rC,\qquad w=x/g.
```

Here $`b`$ denotes the step after division, local to this argument. We have $`g\mid G`$ and $`G/g\le(y,z)/g=N^{o(1)}`$, so

```math
(b,c)=r=N^{o(1)},\qquad
(w,bc)\le \frac{(x,y)}g\frac{(x,z)}g=N^{o(1)}.
```

The pair height of $`y,z`$ is at most $`b N^{1+o(1)}`$, hence $`b\ge N^{\epsilon-o(1)}`$. By the condition on the largest two speeds, $`w\le Nb N^{o(1)}`$ and $`w=Nb N^{o(1)}`$ if $`c\le b N^{-\sigma}`$ for fixed $`\sigma>0`$. The restrictions on $`w`$ are single-label tests. Impose them on the first sublist, leaving the other two on their grids.

## 2. Applying the comparisons

* For fixed $`\sigma>0`$ on $`b\ge N^{1+\sigma}`$, use [the divisor estimate (10)](divisor.md) with the original steps $`b_0`$ as the family of divisors. Indeed $`b_0/(b_0,G)\ge b/(G/g)\ge N^{1+\sigma/2}`$ eventually. It follows that the expectation on these products is at most their product charge up to $`o(1)`$. Let $`\sigma`$ decrease slowly, so $`b\le N^{1+o(1)}`$ remains.
* On $`c\le b N^{-\sigma}`$ at fixed $`\sigma>0`$, use [Unequal Rectangles](../unequal-rectangles/README.md#1-statement) with common factor $`g`$, height $`\min(b,N)`$ and unit marks. The bounds in §1 give the required conditions, with a possibly smaller fixed exponent. Letting $`\sigma`$ decrease slowly leaves $`c=bN^{o(1)}`$.
* For fixed $`\sigma>0`$ and $`b\le N^{1-\sigma}`$, use [Interior Lifts](../interior-lifts/README.md#1-product-upper-bound) with common factor $`g`$ and height $`b`$. A final slow decrease leaves $`b,c=N^{1+o(1)}`$ and $`w\le N^{2+o(1)}`$. Use [Rectangle Transfer](../rectangle-transfer/README.md#1-product-upper-bound).

The three grid estimates allow unrestricted common factors varying with the products. All are applied to the original restricted scores, setting the score to zero on discarded triples. Uniform integrability is inherited. Each diagonal choice uses successive fixed exponents, with sufficiently late starting indices for the total error at each exponent. Thus the product charges are on disjoint sets, proving (11).
