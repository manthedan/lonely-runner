# Capped triples after splitting a class

[Main results and proof index](README.md)

Use the [finite approximations and cores](README.md#3-applying-the-lemma). All estimates here are in the limiting law of one fixed approximation. A label is retained at a given time if it wins its center in its class or, for the sparse labels, in the sparse list.

## 1. Product rules

At a single endpoint we use the centered interval $`[-1,1]`$. At a displacement use the three disjoint categories common, departing and arriving, specified by the two scaled intervals

```math
[-1,1],\qquad [-1,1]-Nvh_s.
```

Here $`v`$ denotes the speed. In either version we may split by layer. Use the [product rules of the shape proof](../rank-cutoff/counts.md#2-moment-proof), which apply to arbitrary sublists of the retained labels using the same elections. We recall the precise facts.

1. Every factorial product of degree at most two on disjoint categories and sublists has expectation equal to the product of powers of the means.
2. The same holds at degree three when more than one class occurs, counting the sparse list as an additional class. For sparse terms the structural election may be joined in the limiting law, exactly as there. For three structural hits from distinct classes or two classes the independent position formula applies.
3. For three positions in the same structural class of dimension $`d`$, if their layers have rank at least $`3-d`$, the product gives the expected count of **independent** ordered triples, by [the marked formula with elections](../three-marks/moments.md#4-elections). A dependent triple has a relation on the layer vectors with all three coefficients nonzero since each pair of distinct winners is independent. All occurrences in a factorial product are required to be distinct. In a fixed layer the product rule uses the individual mean for each specified test.

Thus at a single time, when bounding the contribution of triples within one structural class, the product always covers the nonexceptional terms. Here an exception is a dependence or a layer rank below $`3-d`$. We may assign any nonnegative weights at most one when using this upper bound.

## 2. One endpoint

At this endpoint let $`X`$ count the winners outside the chosen cores, as in the main text. Let $`c`$ be a cap used by the shape theorem, in particular $`1\le c\le9`$. Write $`B_c(n)=(n)_2\min(c,(n-2)_+)`$, with $`(n)_2=n(n-1)`$. In an outcome with $`X=n\ge3`$ give each ordered triple in $`X`$ weight $`\min(1,c/(n-2))`$. Thus the total completion weight at any fixed pair of slots is at most $`c`$.

Use the following partition of the structural labels counted in $`X`$.

* Unchosen cores in classes of dimension at most 127.
* All remaining layers in those dimensions, called the outside layers. These include the outside layers of classes whose cores were chosen.
* The classes of dimension at least 128.

Let $`r_C,r_O,r_H`$ be the limits as $`j\to\infty`$ of the corresponding sums of raw masses (twice the label proportions). Pass to further subsequences for these limits. Write $`r=r_C+r_O+r_H\le1-t`$. A subscript $`j`$ on these masses denotes the value before this last limit.

In a class with $`d\le127`$ consider an exceptional triple with at least one outside layer. Give core layers the vector zero and outside layers the projected unit vectors in (1) of [the projection lemma](README.md#2-projection-of-layer-coordinates). Let $`u_i`$ denote the vectors for the three positions. Then

```math
\sum_{i<h}|\langle u_i,u_h\rangle|^2\ge3/4.
```

Indeed for a dependence, project the full-support relation modulo $`L`$. Exactly one outside layer is impossible. With two they project to a single line. With three, their unit vectors span at most a plane, so their Gram matrix has trace 3 and trace of its square at least $`9/2`$. This proves the bound. If the layer rank is too small, $`d=2`$ would give only zero layers, all in the core. For $`d=1`$ all original layers are nonzero and they are collinear in this case. One outside forces all three outside, projecting to the same line.

For each pair of slots, the expected sum of squared inner products over ordered pairs within classes is at most $`\rho r_{O,j}`$. Indeed use the second factorial product formula and bound each winning mean by $`p_k`$. For a fixed first layer the inner sum is at most $`\rho`$ by (1), and it vanishes for a core layer. Thus the exceptional weight in question costs at most $`(4/3)3c\rho r_{O,j}=4c\rho r_{O,j}`$.

Within an unchosen core of winning mean $`z_i`$ the exceptional triples cost at most $`c z_i^2`$, by charging their first two slots. Summed over those cores this is at most $`c z r_C`$ in the limit, with $`z`$ the limiting largest unchosen mean. In the higher dimensions [the dependent bound](../adelic-triples/dependent.md#1-statement) costs at most $`e r_H^2`$ with $`e=607/100000`$ as in [the original cubic proof](../rank-cutoff/counts.md#3-a-capped-cubic).

The sparse cubic, the products from §1 and the algebra of that same proof now give

```math
\begin{aligned}
  \limsup_j \mathbb E B_c(X)
  &\le U-3(2-M)(1-t)r+c z r_C+4c\rho r_O+e r_H^2 ,\\
  U &=(2-t)^3-6(m-1)(2-M).
\end{aligned} \tag{3}
```

Indeed the sparse list in each approximation inherits the energy and pair hypotheses, and its limiting size and winning mean tend to the original ones. If $`w_0`$ denotes twice its original limiting proportion then $`w_0\le2-t-r`$, and its original winning mean satisfies $`m_0>1`$, $`m-m_0\le r`$. The sparse contribution is bounded in the limit by $`w_0^3-6(m_0-1)(w_0-m_0)`$ and the product terms by $`m^3-m_0^3`$.

## 3. Both endpoints

Use a displacement specified in a certificate. Call a hit in the union of the endpoint tests an $`X`$ or $`T`$ hit according to its group. Consider a mixed factorial product of degree three in the six counts.

If more than one class occurs, §1 gives the product formula. Otherwise there is one class with a chosen core. Its $`X`$ hits are outside and its $`T`$ hits in the core. The layer rank hypothesis always holds. At $`d=1`$ a core layer in use is nonzero and an outside layer is independent of it. At $`d=2`$ at least one layer is nonzero.

With two $`T`$ hits and one $`X`$ hit no dependence is possible. Indeed project the layer coordinates of the extended columns modulo $`L`$. Only the $`X`$ hit has nonzero image. With two $`X`$ hits and one $`T`$ hit a dependence requires that the two outside layers project to the same line.

**Unique completion.** For a given ordered pair of these $`X`$ hits there is at most one dependent $`T`$ completion. The two extended columns span a plane by the winner rule. Projection of their layers modulo $`L`$ has rank one on the plane. The plane therefore meets the kernel in one line. Every possible dependent core column must lie on this line. Distinct hits in the class cannot be proportional, even when we use the union of the two endpoint tests. The election is fixed at both times, and the union uses each original column only once.

Consequently every mixed third factorial product has expectation equal to its product value plus a nonnegative contribution. Only products with two $`X`$ slots can have an extra term. Over **all ordered triples with the two $`X`$ slots first**, the total extra contribution is at most

```math
4\rho r_{O,j}. \tag{4}
```

Indeed by the pair formula the expected number of ordered pairs on the same projected line within a class is the sum of the squared union means of the lines. Each such mean is at most twice its layer mass, hence at most $`2\rho`$. Their sum is at most $`2r_{O,j}`$. This proves (4), also giving integrability without any bound on pure third moments.
