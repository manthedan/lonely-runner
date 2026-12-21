# Two observations at a random rational separation

[Main results and proof index](README.md)

## 1. The relative Haar law

We use [the presentations and observations of Bases §1](../progressions/bases.md#1-presentations), with no restriction on one-dimensional zero layers. Here is the notation needed for the argument. On each of finitely many factors take a fixed dimension $`d\ge1`$, a horizontal lattice $`B\subset\mathbb R^d`$ of covolume $`1/N`$ admitting a basis tending to zero, a real linear form $`a`$ integral on $`B`$, and $`r`$ fixed offset slots with integral values $`h_1,\ldots,h_r`$. The values of the offsets may vary with $`N`$, as may $`a,B`$. Require every nonzero relation

```math
a(b)+h\cdot k=0,\qquad b\in B,\quad k\in\mathbb Z^r
```

to have $`|b|+|k|`$ tending to infinity, in the sense that no bounded nonzero relation persists on any subsequence. Write $`g>0`$ for the positive generator of $`a(B)`$, well defined eventually.

The observations at $`t`$ are the extended lattices

```math
(b,N((a(b)+h\cdot k)t+n),k),
  \qquad b\in B,\ n\in\mathbb Z,\ k\in\mathbb Z^r,
```

including the original integer column coordinates modulo any fixed positive integer $`m`$, with horizontal columns taken in a specified oriented basis of $`B`$. At level one this remembers the linear lattice at $`k=0`$ and the $`r`$ offsets modulo this lattice. At level $`m`$ it remembers a principal frame and offsets modulo $`m`$ times the linear lattice. All factors are assumed pairwise noncomparable on every further subsequence in the sense of [Bases (1)](../progressions/bases.md#1-presentations). Thus in equal dimension we exclude bounded, boundedly invertible linear identifications preserving the horizontal forms and taking the lattices into one another up to a common bounded denominator in both directions.

Let $`G=G_N`$ be any positive integer. Require on **each** factor

```math
G/\gcd(G,g)\to\infty. \tag{1}
```

Take $`T_N`$ a positive integer eventually divisible by every fixed integer, and $`t`$ uniform modulo $`T_N`$. For any finite levels denote the joint observation by $`L_N(t)`$ and its product Haar limit from [Bases §2](../progressions/bases.md#2-joint-haar-law) by $`\nu`$. Write $`x=Gt\bmod1`$.

**Theorem.** Let $`J`$ be uniform on the integers modulo $`T_N G`$, independently of $`t`$. The pair

```math
L_N(t),\quad L_N(t+J/G)
```

converges in law to $`\nu\otimes\nu`$. Consequently for every fixed bounded test $`F`$ continuous outside a $`\nu`$-null set,

```math
\mathbb E[F(L_N(t))\mid x]\longrightarrow\int F\,d\nu
  \qquad\text{in }L^2. \tag{2}
```

In particular one can multiply by an arbitrary measurable function of $`x`$ bounded by one, varying with $`N`$, and take expectations with an error tending uniformly to zero. The finite-level result gives the joint convergence of all fixed levels by tightness.

## 2. Proof

In each factor choose a shrinking basis of $`B`$. One of its vectors $`b_N`$ has

```math
G/\gcd(G,a(b_N))\longrightarrow\infty,
```

since the lcm for all the basis vectors is the left side of (1) and the dimension is fixed. For each fixed positive integer $`l`$ we therefore have

```math
N\,\|l a(b_N)J/G\|\longrightarrow\infty
  \quad\text{in probability}. \tag{3}
```

Here $`\|\cdot\|`$ denotes distance to the nearest integer. Indeed a uniform point of a cyclic subgroup of growing order $`q`$ has probability at most $`2C/N+1/q`$ of lying within $`C/N`$ of zero. This holds simultaneously for every fixed finite selection of factors and $`l`$.

First take a deterministic sequence of shifts $`j/G`$ satisfying (3) as a limit for every fixed $`l`$ and every factor. Apply the joint orbit argument of [Bases §2](../progressions/bases.md#2-joint-haar-law) to the doubled system, with these starting shifts for the second copies. We explain precisely where the hypotheses of that argument are used.

* The two lists have the original marginal laws since the shift is constant and the periods divide $`T_N`$. Thus tightness, the primal and dual exclusions and the offset exclusions there apply to any limiting support point outside the same null sets in each copy.
* We still have a periodic orbit of the very same simultaneous unipotent generators. Their time-one maps preserve the underlying lattices at every starting time. Hence the conjugation and rationality argument in [Bases §2](../progressions/bases.md#2-joint-haar-law) applies, giving full affine projection of the tail Lie algebra to each factor. In particular there is no need for boundedness of the shift in the unipotent flow parameter.
* For a pair from different original factors the exclusion in [Separating the factors](../progressions/bases.md#separating-the-factors) applies unchanged. The primitive vertical vector and primitive horizontal covector, the horizontal projection of the lattice and the generator are all unchanged by a time shift. These same data exclude the transpose alternative in horizontal dimension at least two. In dimension one every Lie algebra isomorphism in question is inner, as in that proof.

It remains to exclude an inner identification of the two copies of a single factor. In physical coordinates the transported intertwiner of the linear actions has bounded norm and inverse norm and maps the first lattice into a fixed denominator enlargement of the second, and conversely for the inverse. In the notation of the cited argument it sends the primitive vertical vector to $`c_N`$ times that vector for a nonzero rational $`c_N`$ with bounded numerator and denominator. Take the unshifted copy first, inverting the intertwiner if necessary. Its form is

```math
(b,z)\longmapsto(D_N b,\,\sigma_N b+c_N z),
  \qquad a D_N=c_N a,
```

where $`\sigma_N`$ is a bounded linear form. With a fixed positive integer $`l_0`$ we have $`l_0 D_N B\subset B`$. At the support-approximating times $`s_N,s_N+j/G`$ of the orbit argument, apply this map to the vector $`(b_N,N a(b_N)s_N)`$. Multiplication by $`l_0`$ puts the image in the second lattice. The vertical coordinate condition is

```math
l_0 c_N a(b_N)\,j/G-l_0\sigma_N b_N/N\in\mathbb Z.
```

This computation is unaffected by a period in the second time. Clear the bounded denominator of $`c_N`$. The resulting nonzero multiplier of $`a(b_N)j/G`$ is a bounded integer, in contradiction to (3).

The linear projection is therefore the full product, and the final translation-ideal argument of [Bases §2](../progressions/bases.md#separating-the-factors) gives the full joint Haar law. This proves convergence for the deterministic sequences. For any fixed test, a failure in probability for the conditional integral over $`t`$ would furnish a sequence of failing shifts satisfying all the countably many conditions (3) by a slow diagonal choice. Averaging over $`J`$ proves the theorem's joint convergence.

Finally the two times are conditionally independent uniform lifts of $`x`$ in the circle of length $`T_N`$. Applying joint convergence to $`F`$ times its complex conjugate gives convergence of the squared norm in (2), and the marginal supplies the mean. This proves (2).
