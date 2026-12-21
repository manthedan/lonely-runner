# A fixed exponent beyond the cubic threshold

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

## 1. Result

We remove the dependence of the height margin in [the third moment theorem](../threshold-cubics/README.md#1-statement) on the size of the additive energy saving. Write

```math
\sigma=10^{-12}.
```

**Theorem 1.** Fix $`0<\kappa<1/10`$ and $`C>3`$. As $`H\to\infty`$, suppose

```math
H^{3-\sigma}\le N\le H^C,\qquad V\subseteq [1,NH],\qquad
|V|\le N,\qquad
E(V)=\#\{(x,y,z,w)\in V^4:x+y=z+w\}\le N^3 H^{-\kappa}
```

for a set $`V`$ of positive integers. For $`t`$ uniform modulo one use a real lift. A hit in a list is $`(v,n)`$ with $`n\in\mathbb Z`$ and $`|vt-n|\le1/N`$. Its center is $`n/v`$.

The expected number of ordered triples of hits at three distinct centers is

```math
(2 |V|/N)^3+o(1).
```

Consequently the probability of no hits is bounded below by a positive constant, for all sufficiently large $`H`$. The constant and the rate may depend on $`\kappa,C`$.

In particular the theorem applies up to speed $`N^{1+1/(3-\sigma)}`$ for every fixed power saving in additive energy to base $`N`$. The method uses no assumptions on gcds between pairs. It leaves the unrestricted almost-covering grid assertion and the exact Lonely Runner problem open.

We also prove a [large-cluster estimate](transfer.md#1-large-clusters-after-deleting-one-center) in this height range under only an exclusion of dense subsets of rank-two progressions. This removes the remaining-length condition in [Joint Large Values Theorem 1](../joint-large-values/README.md#1-theorem).

## 2. Graph formulation

Write $`\lesssim`$ for an upper bound up to $`H^{o(1)}`$, $`\asymp_*`$ for the two-sided version. All scales are polynomially bounded in $`H`$. Use parameters

```math
H^{.85}\le P\le H,\qquad P^2\le K\le H^3,\qquad
X/K\ge H^{2-\sigma},\qquad Y=X/P. \tag{1}
```

Take $`\asymp_* K`$ points $`x`$ on the circle spaced by $`\gtrsim 1/X`$. We call them rows. For positive integers $`q`$ let $`n_q(U)`$ count the rows within distance $`U/X`$ of a reduced fraction of denominator $`q`$. Require the [usual occupancy bound](../threshold-cubics/graph.md#1-the-graph-lemma) for some fixed $`c>0`$,

```math
\sum_{Q\le q<2Q} n_q(U)^2\ll K Q U H^{-c}
  \qquad (Q,U\ge1,\ QU\le K H^c). \tag{2}
```

Let $`\mathcal Y`$ consist of $`\lesssim K\ell^2/P^2`$ bins of width $`\asymp1/Y`$ from an equal partition of the circle, for $`1\le\ell\lesssim P`$. Use $`y`$ for both the bin and its center. Suppose each row $`x`$ has $`\gtrsim\ell`$ choices of distinct positive integer labels $`p\asymp_*P`$ with $`p x`$ in a bin $`y\in\mathcal Y`$. The letter $`p`$ imposes no primality condition.

**Lemma 2.** Under (1)–(2) one has $`\ell\lesssim1`$.

## 3. Guide

1. [A shortest counterexample](prefix.md) cannot use labels with a divisor between a small positive power and $`P^{.005}`$. The proof puts the divisor last in a path through two multiplier layers. Either that last step can be repeated, or the first layer is already a shorter counterexample.
2. [Rational classes](classes.md) describes the edges entering a bin and sharing a second label. A class assigns an approximate rational center to the bin and imposes a congruence on the integer branches leading into it.
3. [A common preimage for twelve rows](lifts.md) has enough resolution to force a rational class containing many edges with the second label. The proof works even when we start from any large restriction of the pairs being tested.
4. [Conditional entropy and paths in one denominator](closure.md) finish the proof of Lemma 2. The class limits the choices of a second label at a typical first edge. On conditioning independently on several further labels, entropy forces the full degree $`\ell\asymp_*P`$. Then the two directions along a path have comparable numbers of choices, and the assigned classes contradict (2).
5. [The transfer](transfer.md) applies Lemma 2 at all amplitudes to prove Theorem 1.

## 4. Checks

Use Python 3.10 or later with assertions enabled.

~~~sh
python3 -IB check.py
~~~

The [script](check.py) checks 9,801 branches and 156,816 candidate intersections, 3,270 systems of lifts and 9,810 projections, 10,840 common-denominator incidences, the entropy inequalities on 648 finite distributions, and 14,148 paths at fixed denominators. These checks concern finite identities and counting steps. The limiting estimates require separate verification.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
