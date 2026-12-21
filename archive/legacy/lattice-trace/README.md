# Interpolation on interior lattice points of translated zonotopes

**AI-assisted preprint for independent review, 17 December 2026.** [Repository index](../../../README.md)

How many lattice points are forced inside a sum of segments, and how can they be positioned? For balanced vectors with enough total weight we prove that the interior points in **every** translate determine all polynomials up to a prescribed degree. For less balanced lists we identify a subspace of moments that is still forced.

## 1. Two consequences

Let $`\Gamma`$ be a lattice of rank $`r`$ and let nonzero lattice vectors $`v_i`$ span its real vector space. Give the vectors positive weights $`\lambda_i`$. For a linear subspace $`U`$, write $`\lambda(U)`$ for the sum of weights of columns in $`U`$. The list may be finite, or countable with $`\sum_i\lambda_i\|v_i\|<\infty`$. For an arbitrary real vector $`z`$ take

```math
S_z=\Gamma\cap\left(z+\sum_i(0,\lambda_i)v_i\right).
```

For finite lists this is exactly the set of lattice points in the interior of the translated closed zonotope. Indeed the open sum is open by spanning, and any interior point can be expressed with open counts by first moving slightly farther from the center and then mixing with the center.

**Polynomial interpolation.** For any integer $`d\ge0`$, suppose that

```math
\sum_i\lambda_i>r+d,\qquad \lambda(U)\le\dim U
  \quad\text{for every proper linear subspace }U.
```

Then every polynomial of degree at most $`d`$ vanishing on $`S_z`$ is zero. In particular

```math
|S_z|\ge\binom{r+d}{d}.
```

For example, in dimension three, total mass above five with all line masses at most one and plane masses at most two forces at least ten interior lattice points. They cannot all lie on any quadric.

**Directions in rank three.** Suppose $`r=3`$, the total exceeds four, each line has mass at most one and each plane through zero has mass at most three. Then

```math
\operatorname{span}(S_z-S_z)\supseteq
\bigcap_{\dim U=2,\ \lambda(U)>2} U.
```

The empty intersection is the whole space. Thus if no plane exceeds two, the points span affinely. If just one exceeds two, their differences span at least that plane. If exactly two exceed two, their intersection line lies in the span of differences.

## 2. Proofs

* [The general moment theorem](moments.md) gives both statements, including a precise inclusion of rational subspaces of every symmetric power. We pass from multiplier ideals of hyperplane arrangements to test ideals and use the resulting coefficients in a finite-field calculation. For degree zero the underlying covering result is already in [Gao, Geroldinger, Wang and Zeng, Lemma 4.3](https://arxiv.org/pdf/2611.24775v5#page=8).
* [An elementary rank-three proof](trace.md) proves the statement on directions directly for finite lists. The key step interpolates polynomial differential forms on a line arrangement, including at multiple intersections. [Section 4 of the general proof](moments.md#4-an-elementary-proof-of-b-in-rank-three) adapts it to every degree in rank three. [Section 5](moments.md#5-countably-many-columns) handles countable lists by truncation.

## 3. Finite checks

Use standard Python 3.10 or later with assertions enabled from this directory.

```sh
python3 -IB check_trace.py
python3 -IB check_moments.py
```

* [Coefficient tests](check_trace.py) compute the rank of the three distinguished coefficients over 5,832 systems. They also check 2,612 Fermat quotient identities and 20 Laurent products with nonzero trace.
* [Direct moment tests](check_moments.py) use rational linear algebra and integer facet tests in ranks one through five and degrees zero through four. Of 414 systems meeting the hypotheses, 166 require the entire symmetric power and 46 a nonzero proper subspace. Three translates for each of those 212 systems give 1,011 target vectors in total.

These are finite consistency checks. The proofs are independent of the computations.
