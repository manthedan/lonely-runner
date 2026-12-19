# Small relations at the scale above the list size

[Main results and proof index](README.md)

Use [Theorem 2](README.md#2-the-remaining-scale). Put

```math
\kappa=1/(100d).
```

Fix $`q,K`$ and measure weighted pair mass by $`q^2`$ times expectation of the number of ordered winning pairs in $`A_q`$, restricted to $`A_q\le K`$. At each pair $`v,w`$ with different centers, if $`r=(v,w)`$ then

```math
1\le |(w m_v-vm_w)/r|\le 2CM/(rqN),
```

where the $`m`$ are the hit numerators. Thus $`r\le X^2`$ eventually and we may take $`r\le X^{o(1)}`$ by (2) of the statement and the distinct-center bound $`4/N^2`$ on the mass of each pair.

## 1. The cut

For every fixed $`T>0`$ we can exclude, at cost $`o(1)`$ in this mass, all occurrences of nonzero points

```math
(Bj,qN(zt-n))\in\mathcal L(t),\qquad z=b j,
  \qquad \|(Bj,qN(zt-n))\|\le T,
```

such that

```math
A v+B' w=F z,\qquad F\ne0,\qquad
|A|,|B'|,|F|\le X^\kappa \tag{1}
```

with integral coefficients. The assertion allows $`T`$ to depend on $`q`$.

As in [the original central cut](../slope-dual/geometry.md#1-a-central-relation-is-expensive), the point has nonzero speed, its horizontal index is determined by the speed and its center can be required to differ from both sparse centers. Indeed the zero-speed exclusion and uniqueness follow from the kernel hypothesis on the ball of twice the radius, and the center assertion follows by [the coincidence estimate](../progressions/coincidence.md) and the cap. Use the positive speed by reversing signs when necessary.

All relations (1) also hold on the hit numerators, since with a common lift of time the integral combination of the numerators has absolute value $`O_{q,T}(X^\kappa/N)=o(1)`$. Thus all coefficients are nonzero on the remaining occurrences. At a triple of positive labels $`x=v,y=w,z`$ with such a relation, there is only one primitive relation of this size up to sign. In fact two independent ones would give, by the cross product, a speed vector after common division of height $`O(X^{2\kappa})`$, whereas

```math
\max(x,y)/(x,y)\gg N X^{1-o(1)}.
```

Write $`a_1 x+a_2 y+a_3 z=0`$ for this primitive relation, with height $`h=\max_i|a_i|`$.

Choose one participating structural point per ordered pair at each time by a periodic measurable rule. This bounds the total number of completions at each pair of labels in any two slots by $`\max(1,K)`$ pointwise. There are $`O_T(N)`$ structural labels and each is at most $`TM`$. Select only positive labels with their actual indices $`j_z`$ satisfying $`z=b j_z`$. Normalize the weight of a triple as $`w_0=N^2`$ times its integrated score, divided by a sufficiently large fixed constant depending on the fixed parameters. By [the primitive congruences at arbitrary heights](../xi/test.md#2-a-fixed-slope-and-the-vector-bound) we have the following bounds.

```math
u_i=\frac{(x_j,x_k)}{(x_1,x_2,x_3)},\qquad
C_i=|a_i|/u_i\in\mathbb N,\qquad \{i,j,k\}=\{1,2,3\}, \tag{2}
```

where $`(x_1,x_2,x_3)`$ in the denominator denotes the common gcd.

* We have $`w_0\le1/h`$ and total weight at each pair at most one.
* At fixed $`x_j,x_k`$ the total weight with $`m\mid C_i`$ is at most $`1/m`$. At that same pair and any fixed slope $`a_j/a_k`$ the total with $`m\mid a_i`$ is also at most $`1/m`$.

We need to prove that the total weight is $`o(N^2)`$. For bounded $`h`$ this follows from [the mixed energy estimate](../xi/marked.md#2-two-kinds-of-labels) since the first list is sparse. By diagonal choice we may require the minimum $`h`$ to tend to infinity. Every participating pair now has ratio height at least $`N X^{.8}`$. Indeed the height for $`x,y`$ is at most $`2h`$ times the height for $`x,z`$ by the relation, and similarly for $`y,z`$.

## 2. Very small coefficients

We use [Small relations at three distinct centers](../rescaled-triples/README.md#1-statement) with

```math
H_*=\exp((\log X)^{1/2000}).
```

This excludes all remaining weight with $`h\le H_*`$. We detail the change because $`X`$ can grow arbitrarily slowly. If necessary first put $`N'=\lfloor N/C_0\rfloor`$ for a sufficiently large fixed $`C_0`$ so the hit radii are at most $`1/N'`$, and partition the three lists into a bounded number of pieces of at most $`N'`$ labels. Proving vanishing on each piece suffices. In this paragraph write $`N`$ for that new size parameter, retaining $`X`$ as before. Constant changes in normalization are harmless.

* In [the pair congruences](../rescaled-triples/congruences.md#1-residues-of-the-numerators) the total variation error for residues modulo $`m`$ is $`O(m X^{-.8})`$ by the pair height. This is $`o(1/m)`$ through $`H_*`$. In the fixed-slope divisor window with $`U=O(\log H_*)`$, the moduli and the count of tested terms are both $`\exp(O(U^2))=X^{o(1)}`$, so the same calculation gives the required vanishing error. This includes the prime powers truncated on first crossing as there.
* In [the selection of a scale](../rescaled-triples/classes.md#2-finding-the-scale) group labels have height at most the present $`H_*`$. The estimates use only that height bound and the preceding congruences. Its parameter, written $`T'`$ here, satisfies $`T'\le20\log H_*`$, so $`N\ge\exp((T')^{1000})`$ for large $`T'`$. The [coordinate argument](../rescaled-triples/coordinates.md) with $`n=N/m`$ for a group scale $`m\le H_*^2`$ therefore has its required size margin.
* The [nonzero minor test](../rescaled-triples/factors.md#1-prime-supports) rules out proportional vectors. The actual bound there for ratio height in the proportional case is $`N X^{o(1)}`$ since the first coordinates are at most $`n\exp((T')^{30})`$, the group-label factors are bounded by $`H_*`$ and the extra denominators by $`\exp((T')^{14})`$. This contradicts our pair height. The rest of the prime factor estimates, [entropy argument](../rescaled-triples/entropy.md) and [regrouping](../rescaled-triples/regrouping.md) use the stated ranges in $`T'`$ and the height cap $`H_*`$ on the group moves. In particular they need no further power separation of the actual speed ratios.

Thus the cited proof applies with these changes.

## 3. A band above the very small range

If total mass comparable to $`N^2`$ remains, choose a dyadic band

```math
S/2\le\log h\le S,\qquad H=e^S\le X^{2\kappa},\qquad
\log X\le S^{2000},\qquad S\to\infty \tag{3}
```

with weight at least $`N^2(\log S)^{-2}`$. This is possible by summability of these fractions over dyadic $`S`$ in the tail. We can partition lists of size $`O_T(N)`$ into a bounded number of pieces of size at most $`N`$ before selecting the band, retaining a positive proportion of the original mass in one piece.

In making this selection we first discard $`o(N^2)`$ weight using a fixed subspace at each ordinary label, as described in [Projection §1](projection.md#1-the-subspace-and-its-quotient). The remaining argument on (3) uses the two pairs of lists given by that projection and the [conditional entropy calculation](../slope-path/entropy.md). It gives a contradiction and completes the proof of the cut (1).
