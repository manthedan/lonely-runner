# Balancing the projective directions

[Main results and proof index](README.md)

Use the hypotheses and notation of [the counting estimates](packing.md). There is a choice of rational basis and real matrix still satisfying $`\max B_x\le N^{1+o(1)}`$ for which

* every prime cell of positive depth has $`P`$-mass at most $`1/2`$,
* every real interval of length at most $`1/16`$ has mass at most $`3/5`$.

## 1. Finite places

Whenever a direction class modulo a prime $`p`$ has mass more than $`1/2`$, replace the coordinate lattice by the index-$`p`$ sublattice whose reduction modulo $`p`$ lies on that line. The coordinates are then taken in a positively oriented integral basis of the sublattice. Primitive vectors are recalculated in this basis. The change respects all the partitions at other primes up to relabeling, since it is invertible there and primitive rescaling uses only powers of $`p`$.

For this prime take coordinates initially so that the selected branch has $`u=(a,pb)`$ with $`p\nmid a`$. Its new primitive vectors are $`(a,b)`$. All other directions, with $`u=(a,c)`$ and $`p\nmid c`$, become $`(pa,c)`$, and so occupy one complementary branch of mass less than $`1/2`$. Any next majority branch therefore corresponds to a single depth-two class of the original tree. More generally inside the selected branch the determinant of any two primitive vectors is divided by $`p`$, so all positive depths there decrease by one. Iteration keeps moving inside the nested original majority classes.

Apply (5) in [the counting estimates](packing.md) to the initial coordinates, say at $`\epsilon=1/5`$. The procedure terminates and its cumulative index $`D`$ satisfies $`\log D=O(T)=o(\log N)`$. Let $`M`$ be the integral basis matrix, of determinant $`D`$, and replace $`S`$ by $`S'=S M/\sqrt D`$. Each new primitive vector is $`u'_x=d_x M^{-1}u_x`$ with $`d_x`$ a positive divisor of $`D`$, since the adjugate of $`M`$ sends $`u_x`$ to a vector of content dividing $`D`$. In particular

```math
B'_x=\|S'u'_x\|^2=d_x^2 B_x/D\le N^{1+o(1)}.
```

## 2. The real place

Choose $`g\in\mathrm{SL}_2(\mathbb R)`$ minimizing

```math
\sum_x P(x)\log\|g S'u'_x\|.
```

The minimum exists for each sufficiently large $`N`$. For fixed $`N`$ only one direction can lie in a sufficiently small neighborhood of the contracting singular axis. Every other point gains at least a fixed positive multiple, depending on $`N`$, of the largest singular value, while the exceptional point loses by at most its reciprocal factor. Since each point has mass below $`1/2`$, the objective tends to infinity as the largest singular value tends to infinity.

With $`w_x=g S'u'_x/\|g S'u'_x\|`$, differentiation along $`e^{tA}g`$ for symmetric traceless $`A`$ gives

```math
\mathbf E_P w_x w_x^{\mathsf T}=\tfrac12 I.
```

Consequently any interval of length at most $`1/16`$ has mass at most $`1/(2\cos^2(\pi/16))<3/5`$, by projection along an endpoint.

The loss in squared size is at most $`R=\|g\|^2`$ in the operator norm. At least $`1/3`$ of the mass has final absolute component at least $`1/2`$ along the image of the contracting singular axis. Those preimage directions of $`S'u'_x`$ lie within angular distance $`O(1/R)`$ of the contracting axis by the singular value decomposition. Thus (1) of [the counting estimates](packing.md) yields

```math
N\ll1+\max_x B'_x/R,\qquad R\le N^{o(1)}.
```

Take the new real matrix to be $`g S'`$. This proves the stated normalization.
