# Conditional product intensities

[Theorems](README.md) · [Locality](locality.md) · [Reanchoring](origins.md)

## 1. Watching finitely many maps

Use any finitely many real charts and, for a finite set $`S`$ of primes, the local maps at $`S`$ of finitely many finite charts. Take $`B`$ a bounded continuous function of these maps in the topology of local convergence in measure. Two facts will be used.

1. The test is invariant under translations by $`H`$, the finite adèles away from $`S`$. Indeed [locality](locality.md#2-local-dependence) gives invariance of each local map for almost every reanchoring, with the change depending just on the anchor in that coordinate. For any fixed shift in $`H`$ take two such anchors differing by this shift and use composition, as in [the action argument](origins.md#1-actions-on-charts).
2. The change of $`B`$ under $`D_d`$ tends to zero sample by sample as $`d\to1`$ in the reals and at each place of $`S`$. At each observed place, dilation of a measurable map in its argument and value is continuous in this topology. This follows by approximating on compact sets by continuous functions, with the local volume changes bounded near one.

We will show that weighting the original first and pair measures by $`B`$ multiplies them by $`\mathbb EB`$. Finite products of mark indicators will be included in the two tests, without further mention.

The first assertion follows just by averaging the count on a bounded box over translations in growing compact open subgroups of $`H`$. For a coset test in $`H`$ the result, once the subgroup contains the defining subgroup of the coset, is a count on a larger box times the volume ratio. This converges in mean square to the original mean since the variance of each count equals its mean by the two intensity assumptions.

## 2. The density for a pair

The weighted ordered pair measure has bounded density with respect to position Haar measure on $`G^2`$. This follows from the unweighted formula. By the first fact its density has the form

```math
W_B(x,a),\quad
x=(s,t,z_S,w_S),\qquad a=w_H-z_H,
```

where the positions are $`(s,z),(t,w)`$. For example use invariance under a countable dense subgroup of common translations of both $`H`$ coordinates and mean continuity on compact sets. Dilation gives for every positive rational $`d`$

```math
W_B(dx,da)=W_{B\circ D_d}(x,a). \tag{2}
```

Here $`dx,da`$ in the arguments denote scalar multiples. There is no multiplier in (2), since simultaneous dilation preserves the ambient Haar measure.

We claim $`W_B`$ is independent of $`a`$ up to null sets. We detail a version of the [prime exchange](../ratio-root/palm.md#2-a-one-variable-ergodicity-argument) because (2) does not fix the test.

Use $`K_o=\prod_{p\notin S}\mathbb Z_p`$. Set $`r`$ to any positive rational which is a unit throughout $`S`$. Let $`v`$ be a unit modulo a fixed positive integer $`m`$ supported away from $`S`$. Use a continuous compactly supported test $`f(x)`$ and a residue test $`g`$ modulo $`m`$ on $`K_o`$. We prove

```math
\begin{aligned}
  &\int_{a\in K_o} f(x)g(a) W_B(x,a)\,d x\,d a \\
  &\qquad=\int_{b\in K_o} f(x)g(v^{-1}b)W_B(x,rb)\,d x\,d b.
\end{aligned} \tag{3}
```

Fix small tolerances at the real place and at the places of $`S`$. Match distinct large primes $`p`$ to distinct large primes $`q`$, all outside the fixed primes of our parameters, so that

```math
d=rq/p\ \text{ is near }1\text{ at the indicated places},
  \qquad q/p\equiv v\pmod m.
```

One can do this with $`L=\sum_p1/p`$ arbitrarily large over finite matchings. Use disjoint blocks of sufficiently short proportional intervals near $`P`$ and $`P/r`$, with the successive $`P`$ in a geometric progression of large fixed ratio. Choose fixed reduced residue classes by the Chinese remainder theorem. Each interval supplies $`\gg P/\log P`$ primes by the prime number theorem in fixed progressions. If the two intervals coincide one can still choose disjoint sublists by using half the available number.

Insert $`L^{-1}\sum_p1_{pK_o}(a)`$ on the left of (3), at error tending to zero by its mean one and variance at most $`1/L`$. In each summand replace $`B`$ by $`B\circ D_d`$. To bound the error let $`E`$ be the supremum of $`|B\circ D_d-B|`$ over all positive rationals in the specified neighborhoods. By fact 2 this decreases to zero almost surely as the tolerances decrease. The absolute density error in each term is bounded by $`W_E`$ using the same nonnegative mark tests. Thus as $`L\to\infty`$ the cost is bounded by a fixed constant times the integral of $`W_E`$ over a fixed compact box, tending to zero by dominated convergence on the pair measure. This use of a common envelope accommodates the rare restrictions $`a\in pK_o`$.

By (2) make the change of variables $`x'=dx,\,b=(q/p)a`$. Then $`b\in qK_o`$, the new density is $`W_B(x',rb)`$, and $`g(a)=g(v^{-1}b)`$. The old measure in the new variables is multiplied by $`d^{-2}q/p`$, since the two real variables scale by $`d`$, the $`S`$ coordinates by units, and $`H`$ by the modulus $`p/q`$. Replace $`d^{-2}f(x'/d)`$ by $`f(x')`$ at a uniformly vanishing cost as the tolerances decrease. Indeed the remaining insertion

```math
L^{-1}\sum_{p\mapsto q}(q/p)\,1_{qK_o}(b)
```

has mean one and variance $`O_r(1/L)`$. Let $`L`$ tend to infinity and then shrink the tolerances. This proves (3).

First take $`r=1`$. By finite cylinder tests and density of the unit actions, on $`K_o`$ the function depends on $`a`$ only through its valuations, almost everywhere for each fixed $`x`$ outside a null set. With $`v=1`$ and $`r`$ one prime outside $`S`$, (3) gives invariance under increasing that valuation by one. Independent geometric valuations therefore give constancy on $`K_o`$ by the tail zero-one law. Finally use $`v=1`$ with reciprocals of integers supported outside $`S`$ to exhaust $`H`$, proving the claim.

## 3. Identifying the constant in the difference

The density is now invariant under **separate** translations of the two $`H`$ coordinates. Average the two counts independently in that variable over the same growing subgroups as in §1. The weighted integral for distinct points does not change, and the common-point contribution to the average product of counts tends to zero. Indeed the two averaging factors have size bounded by constants divided by subgroup volume, and the expected number of common candidates before these factors is at most a constant times that volume. Both averaged counts converge in mean square to their original means. This proves the desired product identity with multiplier $`\mathbb E B`$.

Take countably many determining tests and use a monotone class argument on the charts, using their local descriptions. This proves both intensity assertions given the charts. All observations are made on the original probability law. No second moment on a potentially distorted set of random inputs has been assumed.
