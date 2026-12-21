# Uniformity on cosets

[Main results and proof index](README.md)

## 1. Random translates

Use the [observation convention](blocks.md#1-phases-and-proportional-rows) on $`G=\mathbb T_m^d`$ and take any fixed finite family of marked tests at $`u_i x+\alpha_i`$. Write $`B_N(x)`$ for their product or any fixed linear combination of such products. No separation is required. Take a closed subgroup $`K\le G`$, possibly varying, and assume

```math
Q_i=|u_i K|\longrightarrow\infty
  \qquad\text{for every }i, \tag{3}
```

counting a full circle as infinity. Let $`z_1,\ldots,z_l`$ be random elements of $`G`$ with $`l`$ fixed, such that $`z_j-z_k`$ is uniform on $`K`$ for each $`j\ne k`$. Write $`\mathcal C`$ for complex conjugation. Then for any fixed $`\epsilon_j\in\{0,1\}`$,

```math
\int_G\prod_{j=1}^l\mathcal C^{\epsilon_j} B_N(x+z_j)\,dx
  -\prod_{j=1}^l\mathcal C^{\epsilon_j}\int_G B_N(x)\,dx
  \longrightarrow0 \tag{4}
```

in every fixed finite $`L^p`$ norm over the shifts. Use Haar probability on every group.

Indeed, apply [block independence](blocks.md#1-phases-and-proportional-rows) between the different translates. It suffices by expansion to consider a choice of one product at each translate. For proportional rows $`u_i=a w,u_{i'}=b w`$ with coprime coefficients of absolute value at most $`R`$, the phase difference in that separation criterion is

```math
b\alpha_i-a\alpha_{i'}+b u_i(z_j-z_k).
```

For a fixed positive integer $`\ell`$, the probability that $`\ell`$ times this quantity is within $`R/N^2`$ of an integer is at most

```math
\frac{2R}{N^2}+\frac{\ell mR}{Q_i}.
```

Indeed, upon reduction modulo one the random part is uniform on a subgroup of order at least $`Q_i/(\ell mR)`$. The estimate is unchanged for the full circle with $`1/Q_i=0`$. This extends the [two-copy projection argument](../grid-independence/core.md#1-the-projection).

For each fixed $`R`$ and all $`\ell\le R`$, these exceptional probabilities go to zero by (3). If the conclusion failed in probability we could select particular translates along a subsequence where the discrepancy stays away from zero while the separation test succeeds for all $`R`$ up to a sufficiently slowly growing threshold. This contradicts block independence. Boundedness gives (4).

## 2. The projection

Let $`P_K B(x)=\int_K B(x+h)\,dh`$, the conditional expectation on the quotient $`G/K`$. With $`l=2`$ and one conjugation, (4) gives

```math
\|P_K B_N-\mathbb E B_N\|_2=o(1), \tag{5}
```

since averaging the first integral over $`z_1=0,z_2\in K`$ gives $`\|P_KB_N\|_2^2`$. In particular $`B_N`$ decorrelates from any test of the quotient with bounded second moment.

For a quotient given by a list of integral rows of any length, take $`K`$ to be their common kernel on $`G`$. Then $`Q_i`$ is the order of the image of $`u_i`$ modulo the integral span of those rows, counting infinite order as before. This follows by putting the row matrix in Smith normal form.

More generally, pass to a subsequence where each $`Q_i`$ either is bounded or tends to infinity. In a product write $`B_N=B_{\mathrm{b}}B_\infty`$ according to these alternatives. Then

```math
P_K B_N=(P_K B_{\mathrm{b}})\,\mathbb E B_\infty+o_{L^2}(1).
```

Indeed let $`K'`$ be the intersection of $`K`$ with the kernels of the bounded-order rows. Its index in $`K`$ is bounded by the product of their orders, so the other rows still have growing image on $`K'`$. Use (5) there, pull $`B_{\mathrm{b}}`$ through that projection and apply $`P_K`$.

## 3. Gowers norms

Write $`F_N=B_N-\mathbb E B_N`$. For every fixed $`r\ge1`$, (3) implies

```math
\mathbb E_{x\in G}
\|F_N(x+\cdot)\|_{U^r(K)}^{2^r}\longrightarrow0. \tag{6}
```

Here we use the normalized Gowers quantity

```math
\|f\|_{U^r(K)}^{2^r}
  =\mathbb E_{y,h_1,\ldots,h_r\in K}
\prod_{\omega\in\{0,1\}^r}
\mathcal C^{|\omega|}f(y+\omega\cdot h).
```

For $`r=1`$ this is $`|\mathbb E f|^2`$. All these averages are nonnegative, as integration over the last increment and base point gives a squared absolute mean with the earlier increments fixed.

Indeed in (6) absorb $`y`$ into $`x`$. The vertex shifts $`\omega\cdot h`$ have uniform pairwise differences on $`K`$ since some coefficient is $`1`$ or $`-1`$. Use (4) on the cube, expanding out the subtracted means. The product of the means after centering vanishes.

Taking $`K=G`$ proves vanishing of all the ordinary fixed Gowers norms. For $`G=\mathbb T_1`$ and $`K`$ the subgroup of order $`D`$, the criterion is $`D/\gcd(D,u_i)\to\infty`$. For example in a single step-one grid this works for every sequence $`D\to\infty`$. In the cyclic group of the $`D`$ preimages of a point under multiplication by $`D`$ the conclusion is in probability over the point, with the global mean subtracted. Explicitly, for each fixed tolerance the proportion of points failing tends to zero. The assertion imposes no lower bound on $`D`$ relative to $`N`$.

## 4. Progressions with a specified start

Let $`j_1,\dots,j_s`$ be fixed distinct nonzero integers. Take possibly different products $`B_{a,N}`$ from the family in §1. Under the same hypothesis (3),

```math
\left\|
\mathbb E_{h\in K}\prod_{a=1}^s B_{a,N}(x+j_a h)
  -\prod_{a=1}^s\mathbb E B_{a,N}
\right\|_{L^2(x\in G)}
  \longrightarrow0. \tag{7}
```

Indeed the proof of (4) allows a different product at each translate, and a different subgroup at each pair of translates provided (3) holds on every such subgroup. To compute the mean and second moment in (7) use one and two independent draws of $`h`$, respectively. All pairwise shift differences are uniform on $`bK`$ for some fixed nonzero integer $`b`$, by Bézout's identity for the differences across the two draws. On $`bK`$ the image sizes lose at most a factor $`|b|`$. Applying (4) to each calculation proves (7).

Consequently one may insert an arbitrary test of the starting point $`x`$ of bounded second moment into the progression average. For example one may insert the retained hit count of any list of at most $`N`$ speeds on the circle with the usual fixed scaled window, by the [distinct-center estimate](../progressions/external.md#1-reducing-to-a-conditional-prime-step). The speeds in this count need satisfy no separation condition from the grids. For a set $`B_N`$ of grid hits or misses with measure bounded below, the fraction of steps giving any prescribed fixed pattern of such events is thus asymptotically the product of their probabilities even after restricting the start to $`B_N`$ and averaging.

## 5. A shorter route for one grid

For an ordinary full-group norm of a single centered marked-grid test on $`\mathbb T_m`$, the weaker [fixed rational mixing estimate](../grid-independence/rational.md#1-the-limits) suffices by itself. Here is the argument, which uses no separation of differently scaled grids.

Take increments in the cube formula one at a time and restrict each from the full circle to its subgroup of order $`H`$. This can only increase the average. Holding the other increments fixed, the relevant average is

```math
\mathbb E_{x,h} Z(x)\overline{Z(x+h)}
```

for the product $`Z`$ on the first face. On the full circle this is the squared absolute mean of $`Z`$. With $`h`$ in the subgroup it is the squared norm of the projection onto the subgroup-invariant functions, at least as large.

Now all shifts are rational. For two distinct vertices the difference of their shifts is uniform on that subgroup. It has reduced denominator below $`D`$ with probability at most $`mD^2/H`$, by counting rational points in $`[0,m)`$. From any subsequence pass further for fixed rational mixing. At fixed $`D,H`$ we have only finitely many shifts. Outside the exceptional tuples, mixing applied to the expansion of the centered product gives an upper limit tending uniformly to zero as $`D\to\infty`$. The exceptional fraction is $`O_{r,m}(D^2/H)`$. Taking $`H`$ large after $`D`$ and $`N`$ last proves (6) in this case.
