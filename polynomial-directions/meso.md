# Additional points in the surrounding cell

[Main results and proof index](README.md)

Use the [two nested partitions](angular.md#1-two-nested-partitions), with only their population and line-crossing bounds. Fix $`C_0\ge1`$ large enough that after a common integer translation all coordinates have absolute value at most $`Y^{C_0}`$. Write $`\lesssim,\gtrsim,\asymp`$ for comparisons allowing factors $`Y^{o(1)}`$. We show that a large number of additional points on the selected lines removes the scalar in a sumset estimate.

## 1. Input and goal

Fix $`0<\eta<1/1000`$ and then take $`0<\delta<\eta/10`$ sufficiently small given $`C_0,\eta`$. The [selection of positions](steps.md) in a final cell gives sets $`A,B`$ of size $`\asymp Y`$ with

```math
|A-A|,\ |B-B|,\ |A+c B|\lesssim Y \tag{1}
```

for a nonzero rational $`c`$ of polynomial height. Here $`c B`$ is scalar dilation. We have $`\gtrsim Y^2`$ selected ordered pairs

```math
x\in A,\qquad y=x+t j\in B
```

with one fixed positive integer $`t`$ and primitive integer vectors $`j`$ oriented consistently on each line. At any given $`x`$ each line has at most one such pair, since it determines $`j`$. In the surrounding cell is a set $`W`$ of $`\lesssim Y^{1+2\delta}`$ integer points, with $`\gtrsim Y^\delta`$ of them on every selected line.

We claim that

```math
|A-B|\lesssim Y^{1+O_{C_0}(\eta)}. \tag{2}
```

The exponent constant is independent of $`\eta,\delta`$. Thus by taking $`\eta\downarrow0`$ sufficiently slowly and choosing the corresponding $`\delta`$ in the partition, the cost above $`Y`$ is subpower. As in [the smaller squares](../slope-kakeya/meso.md), uniformity over cells follows by contradiction, selecting one cell at each index and passing to convergent exponents whenever needed.

For each pair choose the same number $`\asymp Y^\delta`$ of additional points $`z`$ from $`W`$, excluding $`x,y`$. Write

```math
z=x+i j,\qquad 0\ne i\ne t.
```

The integer $`i`$ is signed. The endpoints $`x,z`$ determine the selected line and $`y`$, giving a simple bipartite graph of $`\gtrsim Y^{2+\delta}`$ edges from $`A`$ to $`W`$. Each $`x`$ has degree $`\lesssim Y^{1+\delta}`$, with at most $`\lesssim Y^\delta`$ neighbors on any one line through $`x`$. The label $`|i|=\gcd(z-x)`$ is the positive gcd of the two coordinate differences.

## 2. Few labels suffice

Call an edge rare if, at its first endpoint $`x`$, its label occurs on fewer than $`Y^{1+\delta-\eta}`$ edges. All other labels belong to a common list of size

```math
\lesssim Y^{2\delta+2\eta}.
```

Indeed such a label puts at least $`Y^{1+\delta-\eta}`$ points of $`W`$ in one residue class in both coordinates. Each ordered pair of distinct points of $`W`$ can contribute to this count for only subpower many labels by the divisor bound on its nonzero difference.

We show that the rare edges cannot number $`\gtrsim Y^{2+\delta}`$. Otherwise $`\gtrsim Y`$ first endpoints each have $`\gtrsim Y^{1+\delta}`$ rare neighbors. On uniform sampling from these neighbors of a given endpoint, every label has probability $`\lesssim Y^{-\eta}`$. Take $`h=h(C_0,\eta)`$ as in [the interpolation lemma](interpolate.md), using its bound $`Y^{-\eta/2}`$ on an atom, and choose $`\delta`$ so that $`h\delta<1/10`$. Draw $`h`$ independent uniform points of $`W`$. For any of these endpoints $`x`$, with probability $`\gtrsim Y^{-h\delta}`$ they all belong to its rare neighbors and force $`x`$ onto the zero set of the nonzero bounded-degree polynomial determined by the sample. Indeed conditional on being neighbors the draws still have the specified independent uniform law. By expectation one such polynomial vanishes on $`\gtrsim Y^{1-h\delta}`$ of these endpoints.

It follows that a line contains $`\gtrsim Y^{1-h\delta}`$ such endpoints. To justify this, factor the polynomial over $`\mathbb C`$. A nonlinear irreducible factor of bounded degree has only $`O(1)`$ common points with any nonzero translate of its zero set. Indeed coincidence would make its polynomial invariant under that translation, by comparing leading parts. Restricting along the translation vector would then give a periodic polynomial, hence a constant, which would make the polynomial univariate after a linear change of coordinates. Otherwise the intersection bound follows by elimination. After a generic change of coordinates the two polynomials have constant nonzero leading coefficients in the second variable and nonzero resultant in the first. The resultant has bounded degree by its determinant formula, and each root gives boundedly many common points. Thus on a nonlinear factor the number of such endpoints is $`\lesssim\sqrt Y`$ by counting pairs for each difference in $`A-A`$. A linear factor with two real points gives a real line containing all its real points. This proves the assertion.

Let $`E\subset A`$ consist of these endpoints on one line $`\ell`$, with $`m=|E|\gtrsim Y^{1-h\delta}`$. The rare edges from them to $`z\notin\ell`$ still number $`\gtrsim mY^{1+\delta}`$, by the bound of $`\lesssim Y^\delta`$ neighbors on $`\ell`$ at each endpoint. For fixed $`z\notin\ell`$ there are only subpower many possible labels on these edges. Each divides the same nonzero integer

```math
\det(z-x,w),\qquad x\in E,
```

where $`w`$ is the difference of two distinct points of $`E`$. Its absolute value is polynomial. Discard the labels used at this $`z`$ fewer than $`mY^{-2\delta}`$ times on these rare edges. Summed over $`z`$ this costs $`\lesssim mY`$. Every remaining label puts at least $`mY^{-2\delta}`$ points of $`E`$ in a single residue class. The same pair count as before gives only $`\lesssim Y^{4\delta}`$ labels in total. But rarity at each first endpoint then bounds the surviving edges by $`\lesssim mY^{4\delta+1+\delta-\eta}`$, a contradiction. This proves the claim about rare edges.

## 3. Use the number of labels as the scale

Keep the nonrare edges. Group by the signed rational step $`q=i/t=R/D_1`$ in lowest terms, $`D_1>0`$. We use the dyadic selection of [the surrounding-square argument](../slope-kakeya/meso.md#1-a-sumset-for-a-frequent-step). In detail take one $`D_1\mid t`$ and one dyadic range each of $`|R|`$, number of edges per step, and height of $`\lambda_q=\gamma_q/c`$, where $`\gamma_q=q/(1-q)`$. The divisor bound and polynomial heights permit keeping $`\gtrsim Y^{2+\delta}`$ edges. Along a subsequence let $`\beta`$ be the exponent to base $`Y`$ of the number of distinct retained steps and $`\alpha`$ that of the height of $`\lambda_q`$. Then

```math
\delta\le\beta\le 2\delta+2\eta.
```

Indeed each step occurs at most once per selected pair. Also $`\beta\le\alpha`$, since for $`c=v/u`$ in lowest terms the factor $`|R|/\gcd(R,v)`$ divides the reduced numerator of $`uR/(v(D_1-R))`$, and $`v`$ has subpower many divisors.

For each retained $`q`$ there are $`\gtrsim Y^{2+\delta-\beta}`$ pairs with $`(1-q)x+qy\in W`$. Thus some $`x+\gamma_q y`$ has $`\gtrsim Y^{1-\delta-\beta}`$ representations. Using (1) and [the difference injection and triangle inequality](../slope-kakeya/meso.md#2-bounding-the-rational-heights) gives

```math
|A+\gamma_q B|\lesssim Y^{1+\delta+\beta},\qquad
|A-\lambda_q^k A|\lesssim Y^{1+k(\delta+\beta)}
```

for each fixed positive integer $`k`$. Take $`k=\lfloor C_0/\alpha\rfloor+1`$. The height of $`\lambda_q^k`$ then exceeds the diameter of $`A`$ by a power. The second set has $`|A|^2`$ elements by unique representation, so

```math
1\le (1+C_0/\alpha)(\delta+\beta),\qquad
\alpha\le4 C_0\beta.
```

By [comparing two distinct numerators](../slope-kakeya/meso.md#3-removing-the-fixed-scalar) this gives $`|R|,D_1\lesssim Y^{8 C_0\beta}`$. Apply [scalar recovery](../slope-kakeya/reciprocal.md#1-the-statement) with its base variables $`X=\sqrt Y`$ and $`X^{2\beta}=Y^\beta`$. There are $`\gtrsim Y^\beta`$ distinct numerators, the common denominator and numerators are bounded up to subpowers by $`(Y^\beta)^{8C_0}`$, and the sumset bounds are at most $`Y(Y^\beta)^2`$ up to subpowers. The version with these fixed exponents therefore gives $`|A-B|\lesssim Y^{1+O_{C_0}(\beta)}`$. This proves (2). Using the actual step count as the scale keeps the exponent constant independent of the choice of $`\delta`$ after $`\eta`$.
