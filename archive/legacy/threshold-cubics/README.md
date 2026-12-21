# A third moment beyond the cubic threshold

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

We obtain the third moment at distinct centers for lists of speeds up to $`N^{4/3+\xi}`$ under a power saving in additive energy. The exponent $`\xi>0`$ may depend on the energy saving. We use no hypothesis on the Fourier norm or pair gcds.

## 1. Statement

Fix $`0<\kappa<1/10`$ and $`C>3`$. Write $`E(V)`$ for the additive energy, the number of ordered solutions of $`x+y=z+w`$ in $`V`$. Use a uniform time $`t`$ modulo one and a real lift. For a positive integer speed $`v`$ a hit is a pair $`(v,n)`$ with $`n\in\mathbb Z`$ and $`|vt-n|\le1/N`$. Its center is $`n/v`$.

**Theorem 1.** There are fixed $`\omega,c>0`$ such that the following holds as $`H\to\infty`$. Suppose

```math
H^{3-\omega}\le N\le H^C,\quad
V\subseteq[1,NH],\quad |V|\le N,\quad
E(V)\le N^3 H^{-\kappa}
```

with $`V`$ a set of positive integers. Then the expected number of ordered triples of hits with three distinct centers is

```math
(2 |V|/N)^3+o(1).
```

In particular the probability $`p_N(V)`$ of no hits is at least $`c`$ for all sufficiently large $`H`$. A common factor of the speeds may first be removed.

For the speed interpretation above, take $`C=4`$, first fixing $`\kappa`$ smaller than a given positive energy saving to base $`N`$. After decreasing $`\omega`$ into $`(0,1/10)`$, we can take $`H=N^{1/(3-\omega)}`$, giving $`\xi=1/(3-\omega)-1/3`$.

The argument strengthens the [distinct-center theorem with a Fourier norm condition](../wiener-cubics/README.md#1-theorem) near $`N=H^3`$. It gives neither the unrestricted single-grid assertion nor the full Lonely Runner Conjecture.

## 2. Proof guide

It suffices first to obtain the corresponding residual Fourier estimate at $`N=H^{3+o(1)}`$. A diagonal argument then gives the fixed $`\omega>0`$.

1. [The graph lemma](graph.md#1-the-graph-lemma) considers many multipliers sending samples on the circle into a prescribed family of short intervals. The sample hypothesis is a weighted bound on counts near rational fractions.
2. [Lifting two multipliers](lift.md) handles the case where each sample has nearly the full number of choices on the power scale. A common preimage for two rows gives the same problem at a finer resolution, where earlier bounds apply.
3. With fewer choices we use three-edge paths. [The mixed incidence estimate](mixed.md) compares the two different resolutions in one bound. [The rational plane argument](graph.md#4-exact-rational-centers-at-both-ends) either places both endpoints under this bound or allows the first endpoint to be replaced by the interior row.
4. [The transfer](transfer.md) applies this to the residual, then uses the existing calculation for triples at distinct centers.

## 3. Checks

Run Python 3.10 or later with assertions enabled.

~~~sh
python3 -IB check.py
~~~

The [script](check.py) checks 43,848 three-edge paths and 35,424 lattice planes for exact carries and projected denominators. It tests 3,630 common preimages, including 770 where an integer offset is needed, and 2,035 systems of finite cyclic incidence counts. It also checks the exponent comparisons in Lemma 3 on 39,852 pairs of parameter choices. These are finite tests of individual steps, leaving the asymptotic estimates to independent review.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
