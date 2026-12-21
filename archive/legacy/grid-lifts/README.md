# Three-grid mixing at the square-root threshold

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

We extend [mixing three narrow grids](../grid-fibers/README.md) to include steps at the square-root scale. The proof uses a path count with affine permutations on the lifts of a circle coordinate. These permutations give two independent congruences on the path data. They permit the rational reduction well beyond the range of the one-step count. The remaining issue at higher scales is a shorter Fourier sum at the original modulus.

## 1. Product upper bound

Take the marked hits, scores and disjoint products of [Grid fibers §1](../grid-fibers/README.md#1-marked-hits). In particular the score is bounded by the product of decreasing marks, requires three distinct centers and has a fixed cap at every pair of positions. Require uniform integrability of the total score when using unrestricted common factors. For each of $`N^{o(1)}`$ disjoint products $`U_1\times U_2\times U_3`$ suppose

```math
\begin{gathered}
U_i\subseteq G a_i[1,N^{1+o(1)}],\qquad
N^\delta\le H\le N^{1/2+o(1)},\\
a_i\le H N^{o(1)},\qquad
(a_i,a_j)=N^{o(1)}\quad(i\ne j),\qquad
\text{at least two }a_i\ge H N^{-o(1)}.
\end{gathered}
```

Here $`\delta>0`$ is fixed, $`G,a_i`$ are positive integers and all subpower bounds are uniform. All data including $`H`$ can vary across products. There is no upper bound on $`G`$.

**Theorem.** With $`\mu`$ denoting the single means in that result, the expected total score on these products is

```math
\le\sum_{U_1\times U_2\times U_3}
\mu(U_1)\mu(U_2)\mu(U_3)+o(1).
```

As there, if all $`G=1`$ throughout then no uniform integrability hypothesis is needed.

Indeed for every fixed $`j`$ sufficiently large the earlier result applies to the products with $`H\le N^{1/2-1/j}`$, giving the bound with $`o(1)`$ error for these products. By taking $`j`$ to infinity sufficiently slowly this remains true. The other products have $`H=N^{1/2+o(1)}`$, for which [the endpoint calculation](hits.md) proves the bound.

## 2. Proof guide

Use $`N^\delta\le H\le N^{1-\delta}`$, $`d=H N^{o(1)}`$, $`P=N^{p+o(1)}`$ with fixed small $`p>0`$ and $`M=H/P`$. The essential operator is

```math
G(\theta)=\frac1N\sum_{u\asymp Nh}f(u)\sum_m\psi(m/M)e(m u\theta),
  \qquad B(\theta)=\sum_{\pi\asymp P} b_\pi G(\pi\theta)
```

for primes $`\pi`$, a smooth multiplier test $`\psi`$, a subpower $`h^{\pm1}`$ and subpower weights. For the explanation take $`\pi,m,u`$ coprime to $`d`$.

1. [Paths](paths.md) follows $`j`$ pairs of prime dilations and inverse branches with $`P^j`$ just below $`N`$. On the $`d`$ lifts of $`x=d\theta`$ each edge acts by an affine permutation. Concentration of an operator on these lifts forces a large family of paths with the same affine data. A rank calculation produces rational assignments. Uniqueness on a prefix then leaves a nonempty segment preserving the denominators in both directions.
2. [Rational arcs](rational.md) rules out the resulting concentrations for the signed sum. It uses a high moment bound on the prime multipliers and a Gram estimate for the exceptional characters. The ordinary multiplier estimate uses [the character bound](../prime-window/operator.md#3-a-character-estimate).
3. [Transfer](transfer.md) proves that if the lift means of $`|B|`$ have size at least $`N^{-o(1)}`$ on a set of measure at least $`H N^{-o(1)}/N`$, then those of $`|G|`$ have such size on a set of measure at least $`M N^{-o(1)}/N`$. The modulus remains $`d`$.
4. [The shorter sum](short.md) excludes this alternative for $`H=N^{1/2+o(1)}`$. At this threshold the smaller multiplier length $`M`$ allows a single step, and $`M/d`$ supplies a power saving in the sum of the rational estimates.
5. [The tensor calculation](tensor.md) uses a prime weight in just one multiplier. Separate central arcs can overlap across roles. The lift mean of a central factor has a small enough square integral to control all mismatching centers.
6. [Marked hits](hits.md) uses a common prime window of arbitrarily large fixed reciprocal mass. Disjointness of the products permits a single application of the pair cap before any changes of time.

This argument leaves the full product estimate for larger steps open.

## 3. Finite checks

Run `python3 -IB check.py` here. The checks cover the modular lift action and its orthogonality, propagation of exact path assignments, the lattice index used for rank two, and the projected central fractions. They do not replace the asymptotic arguments.
