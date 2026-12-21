# A fourth moment after deleting rows

[Main results and proof index](README.md)

Use the assumptions of [Covers §1](covers.md#1-distinct-denominators-at-a-bin). Write

```math
z=\beta-2t,\qquad \alpha=R/Y\asymp_*P^{z-1}.
```

We will use the following result only when $`z>0`$. Fourier coefficients use Haar probability on the circle and the negative sign in the exponential.

## 1. A majorant by images

**Lemma 3.** We can remove a negligible fraction of rows with the following consequence. For any collection of chosen bins each receiving $`\gtrsim P^{1+t}`$ remaining edges and any sum $`f`$ of smooth nonnegative bumps of height one around these bin centers, at scale $`P^{o(1)}/Y`$,

```math
\sum_{h\in\mathbb Z}|\widehat f(h)|^4
  \lesssim \alpha^3 P^{-z+(3\beta-1)_+}. \tag{3}
```

Here $`(x)_+=\max(x,0)`$ and we use translates of a fixed compactly supported smooth bump at the indicated scale. A prescribed common subpower enlargement can be used in the deletion.

Take a common interval of positive integers $`m\asymp_*P`$ containing the labels. Use one smooth nonnegative weight $`w(m)`$ of height at least one there, with support also at this scale. It can be a sum of dyadic dilates of one compactly supported smooth function on $`(0,\infty)`$. For a subset $`\mathcal U`$ of the rows let $`F_{\mathcal U}`$ be a sum of smooth nonnegative bumps around them at width $`P^{o(1)}/X`$. Make this width sufficiently large that for each original hit $`p x`$ of a bin, for any $`y`$ in its bump in $`f`$ the preimage of $`y`$ under $`p`$ near $`x`$ is in the region where the row bump has height at least one.

Define

```math
M_{\mathcal U}(y)=P^{-1-t}\sum_m w(m)
\sum_{j=0}^{m-1}F_{\mathcal U}\big((y+j)/m\big).
```

Thus $`f\lesssim M_{\mathcal U}`$ pointwise when $`\mathcal U`$ is the collection of remaining rows in Lemma 3, by the degrees and the spacing of the bins. A fourth moment bound of the stated size for $`M_{\mathcal U}`$ suffices by positivity in the convolution identity

```math
\sum_h|\widehat f(h)|^4=\int|f*f|^2.
```

For any subset of the rows,

```math
\widehat M_{\mathcal U}(h)=P^{-1-t}\sum_m m w(m)\widehat F_{\mathcal U}(m h),
  \qquad
\|\widehat M_{\mathcal U}\|_\infty\lesssim P^t\alpha,\qquad
\sum_h|\widehat M_{\mathcal U}(h)|^2\lesssim\alpha. \tag{4}
```

The first bound follows from the integral. For the last one use $`P^{2t}\alpha\lesssim1`$ at zero, and elsewhere Cauchy on $`m`$ followed by the divisor bound on $`m h`$. The latter gives a cost
$`\lesssim P^{1-2t}K/X\asymp_*\alpha`$
since $`\int F_{\mathcal U}^2\lesssim K/X`$ by spacing. Smoothness permits cutting at $`|h|\le Y P^{o(1)}`$, with errors smaller than $`P^{-30}`$ in the sums by repeated integration by parts. More precisely every fixed power enlargement suffices, so we can take a slowly decreasing power, uniformly in $`\mathcal U`$.

## 2. Large coefficients give rational approximations

Fix $`\epsilon>0`$ and put $`\Delta=(3\beta-1)_+`$. Suppose the fourth moment for $`M_{\mathcal U}`$ exceeds $`\alpha^3 P^{-z+\Delta+\epsilon}`$. The zero term does not suffice, since $`4t+2z-1=2\beta-1<0`$. Take a band $`\mathcal H`$ of $`H`$ positive integers of one dyadic size $`V`$ with coefficients of magnitude $`\asymp\alpha P^{-b}`$, retaining at least a subpower fraction of this lower bound. Tiny coefficients below $`P^{-20}`$ can be ignored by (4). Write $`H=P^h`$, using $`h`$ for the exponent in this calculation. Then

```math
b\ge-t-o(1),\qquad
1-2z+4b+\Delta+\epsilon-o(1)\le h\le1-z+2b+o(1). \tag{5}
```

In particular $`b\le z/2+o(1)`$ and $`h\ge1-2\beta-o(1)>0`$ for large $`P`$.

There are $`\gtrsim K H P^{-t-b}`$ hits $`(x,n)`$ with $`x\in\mathcal U`$, $`n\in\mathcal H`$ and

```math
\|n x\|\lesssim1/P. \tag{6}
```

Indeed in (4) the inner sum for $`n`$ can be written as an integral against $`F_{\mathcal U}`$ of the trigonometric polynomial

```math
P^{-1-t}\sum_m m w(m)\exp(-2\pi i m n u).
```

This polynomial is $`\lesssim P^{1-t}`$ and negligible outside $`\|n u\|\lesssim1/P`$, by Poisson summation and rapid decay for the smooth weights, using the same subpower convention as in (4). Each contributing row then satisfies (6) since $`n\lesssim Y`$. Its bump has integral $`\lesssim1/X`$, giving the claimed count.

Take a band of $`\asymp_* K P^{-c}`$ rows, $`c\ge-o(1)`$, each with

```math
\gtrsim G=H P^{-t-b+c}
```

hits. This is possible by grouping rows by hit count. Here $`G`$ grows by a power, by (5) and $`b\ge-t-o(1)`$. Enlarge the radius in (6) to a common $`P^{-1+o(1)}`$ so the hits persist throughout intervals of radius $`1/X`$ around these rows. The mean $`\mu\asymp_*H/P`$ for the list of speeds $`\mathcal H`$ is smaller than $`G`$ by a power since $`t+b\le\beta/2+o(1)`$.

By [Raw Center Tail](../raw-center-tail/tail.md#1-statement), outside a set of measure $`\lesssim\mu^2/G^3`$ either a sufficiently small subpower fraction of $`G`$ hits fails or a single center supplies $`\gtrsim G`$ of the hits. Here the loss in that result is arbitrarily small and all parameters are of polynomial size. The exceptional measure is negligible even compared with $`K P^{-c}/X`$, since the ratio has exponent at most

```math
-h+3t+3b-2c-\beta
  \le -1+\beta+o(1)
```

by (5). Thus by spacing we can cover $`\asymp_* K P^{-c}`$ rows from this band by the following family.

A center in lowest terms $`a/d`$ has $`d`$ dividing $`\gtrsim G`$ of the integers in $`\mathcal H`$. There are $`\lesssim H/G`$ possible denominators by the divisor bound, each $`\lesssim V/G`$ by spacing the multiples. Take $`U\lesssim Y/V`$ large enough for the arcs to cover the original rows, including errors $`1/X`$. As in [Full Branches §2](../full-branches/frequencies.md#2-hits-and-denominators) the cost is at most

```math
\lesssim H Y/G^2
  = K P^{1-z-h+2b-2c+o(1)}
  \lesssim K P^{(1-\beta)/2-\epsilon-2c}. \tag{7}
```

The last step uses $`z-2b-\Delta\le\beta-\Delta+o(1)\le(1-\beta)/2+o(1)`$.

## 3. Deletion

Start with all rows and repeat the step above whenever the fourth moment is too large, deleting the covered rows just obtained. Uniform subpower factors in (5)–(7) follow from the displayed estimates and the fixed losses, or by taking a worst subset along a subsequence. The number of iterations is finite since each removes at least one row. Summing (7) over these disjoint deletions gives cost at most $`K P^{(1-\beta)/2-\epsilon+o(1)}`$, since a deletion of exponent $`c`$ removes $`\gtrsim K P^{-c}`$ rows.

The removed count is negligible by Lemma 2. Letting $`\epsilon`$ decrease sufficiently slowly proves Lemma 3. We can also allow all fixed subpower choices of the bump width in (3) after the deletion, provided the original row bumps were taken sufficiently large. In particular a further subpower enlargement costs only subpower factors, by covering the enlarged bumps with translates of the smaller ones and using the triangle inequality on the Fourier coefficients of their sum followed by the positive convolution comparison in §1.
