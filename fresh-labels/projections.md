# Three primes and one marked edge

[Main results and proof index](README.md)

## 1. Projecting occurrences

Use the notation and the band of [Paths](paths.md). We give a common counting rule for two constructions in [Choices](choices.md).

Take a collection of occurrences. Each gives a triple $`(p,r,s)`$ from an ordered pair of distinct tags $`r,s`$ in a single class. We call $`(r,p)`$ the first system and $`(s,p)`$ the other system. At a specified position, the two paths give rows $`u,u'`$ in the two systems, called the tagged row. Their first original rows and the digits modulo $`p`$ agree, so they differ on the circle by $`\lesssim1/T`$. A label $`q`$ is marked at both rows, giving an edge from $`u`$ in the first system and one from $`u'`$ in the other. The mark can be an actual path label there or a fresh choice. Assume one edge per left vertex and label, as in the paired systems. Write $`v`$ for the right vertex of the marked edge in the first system.

Suppose the number of occurrences is $`\asymp_*P^N`$. We use the following upper bounds on their multiplicities.

```math
\begin{array}{c|c}
  \text{given data} & \text{upper bound up to subpowers}\\ \hline
  (p,r)\text{ or }(p,s) & P^{N-w}\\
  (p,r),\ u,\ q & P^{N-w-s_0-j}
\end{array} \tag{5}
```

In either row of (5) the data are from the systems already chosen in Paths.

Use the four projections

```math
(p,r,s),\qquad (p,r,s,u,u'),\qquad (p,r,s,u,u',q),\qquad(p,r,s,v).
```

Here and below vertex symbols include the actual vertices even if their representatives coincide.

For each projection retain a common dyadic multiplicity band, simultaneously for these and any bounded number of other such projections. Use the multiplicities in the original collection **before** cutting it to these bands. Keep the count exponent $`N`$. Denote the sizes of the four projections, up to subpower factors, by

```math
P^{w+c},\qquad P^{w+s_0+A},\qquad P^{w+s_0+j+L},\qquad
P^{w+s_0+j-\rho+L+b}. \tag{6}
```

At different marked positions $`c`$ is common. For any projection of exponent $`a`$, a projected item in its band originally has $`\asymp_*P^{N-a}`$ occurrences. Indeed the number of items times the common multiplicity bounds the retained count from above and is at most the full count up to subpowers. From the same estimates the sizes (6) still hold after any further cuts preserving $`N`$.

## 2. Graph parameters

In each retained triple take the graph of projected marked edges. The left vertices are tagged rows, the right vertices are from the first system. Set

```math
e=c-A,\qquad l=A-L,\qquad F=c-L-b=e+l-b.
```

The following bounds are all uniform, using the support after the cut.

* There are $`\lesssim P^c`$ possible $`s`$ for a given $`(p,r)`$, and the same holds with $`r,s`$ interchanged. A fixed marked edge in the first system occurs with $`\lesssim P^L`$ tagged choices in these graphs. Use (5) divided by the original lower multiplicities of the relevant projections.
* The left and right counts per triple are at most $`\lesssim P^{s_0-e}`$ and $`\lesssim P^{s_0+j-\rho-F}`$. Use the upper multiplicity of the triple divided by the lower multiplicity of the vertex.

* Degrees on the left and right are bounded by $`\lesssim P^{j-l}`$ and $`\lesssim P^{\rho-b}`$ respectively, by the same division with the two vertex projections and the edge projection. We have $`e,l,b\ge0`$ by the original bounds on counts and degrees in one system. Indeed in one triple $`u`$ fixes $`u'`$ up to subpower choices by the local bound at scale $`1/T`$. Thus counts of tagged rows or edges in a triple are bounded by the counts of rows or edges in its first system up to subpowers, including at a given right vertex. Compare these bounds with the successive count ratios in (6).
* We may regularize this one graph on $`\gtrsim P^{w+c}`$ triples so all these vertex and degree bounds are attained up to subpowers on the vertices retained. Indeed the total edge exponent in (6) equals the predicted sum over triples with all counts at their upper bounds. Keep triples with enough edges, then iteratively remove vertices of too small degree on either side, using sufficiently small subpower cutoffs. The two vertex upper bounds make the lost edge count negligible. This regularization is needed only when applying the comparison to a single marked position.

At a right vertex $`v`$, the label $`q`$ at $`u'`$ in the other system gives a right vertex within $`\lesssim1/X`$. Thus $`p v',r v',s v'`$ all belong to $`B`$ for every $`v'`$ in the interval of radius $`1/X`$ around $`v`$. Both systems' bounds (2) apply throughout this interval by the chosen slack. In particular $`D(v)`$ bounds the choices of $`s`$ at a fixed first system and right vertex. That system has $`\lesssim P^{s_0+j-\rho}`$ such vertices. Comparing with (6) yields

```math
L+b\le z. \tag{7}
```

## 3. The rectangular estimate

We claim in the **outer limit** that

```math
F\ge z/3. \tag{8}
```

Pass to a diagonal sequence of sufficiently late instances preserving the subpower factors in all estimates to this point. Use the regularized graph at the specified mark. Take the union $`V`$ of these right intervals in each triple. By the local count at resolution $`X`$ we have, using (3),

```math
|V|\gtrsim P^{k+z-2t-F}/X\asymp_*\alpha^2 P^{-F}.
```

The fiber bounds give $`|V|\lesssim\alpha^2`$, as in [Rectangles §2](../rectangles/products.md#2-a-product-of-two-fibers). There are $`\asymp_*P^{2+c}`$ triples, with the required two multiplicity bounds by §2 above. The loss $`(3\beta-1)_+`$ in [the fourth moment](../rectangles/energy.md#1-a-majorant-by-images) tends to zero. Thus [Rectangles, Lemma 4](../rectangles/products.md#2-a-product-of-two-fibers) applies and proves (8).
