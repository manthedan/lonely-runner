# A finite-field obstruction for divisibility frequencies

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

The [divisibility-panel theorem](../divisibility-panels/README.md) leaves open frequencies equal to reciprocals of prime powers. We exclude finite-field representations of the triangle data, even at a single such frequency and even with an asymptotically negligible fraction of the quadratic number of possible errors. There is no height assumption. The key is to compare counts on one set of points with counts on its many sublists selected by prime divisibility of **numerators**.

## 1. Statements

Take $`V=V_N`$ of at most $`N`$ distinct positive integer speeds, and write

```math
p_N(V)=\Pr_t(\|vt\|>1/N\ \text{for all }v\in V)
```

for uniform time modulo one. An almost cover has $`p_N(V)\to0`$.

Use the single and pair [divisibility frequency hypotheses](../divisibility-panels/README.md#1-the-theorem). Thus there is a probability law on finitely many positive integers $`D`$ with

```math
\max_{D\ \text{in the support}}\sum_{p\mid D,\ p\ \text{prime}}1/p=o(1).
```

For a set of labels $`S`$ put $`d(S)=\Pr(D\mid v\ \text{for all }v\in S)`$. For a fixed $`a\in(0,1)`$ assume

```math
\sum_{v\in V}|d(\{v\})-a|=o(N),\qquad
\sum_{v,w\in V}|d(\{v,w\})-a^2|=o(N^2).
```

**Theorem 1.** Fix a finite field $`\mathbb F_q`$. Suppose each list admits an assignment of projective points over $`\mathbb F_q`$ to the speeds, in arbitrary dimension depending on $`N`$. Allow $`o(N^2)`$ exceptional pairs of speeds. Require distinct assigned points on all other pairs. On every ordered triple of distinct speeds avoiding the exceptional pairs suppose

```math
d(\{v_1,v_2,v_3\})>(a^2+a^3)/2
  \quad\Longleftrightarrow\quad
\text{the three assigned points are collinear}.
```

Then $`\liminf p_N(V)>0`$.

For example consider $`a=1/q`$ and a law on speed divisors that realizes the intersections of random hyperplanes on distinct projective points. A uniform linear functional, allowing zero, vanishes on a set of rank $`k`$ with probability $`q^{-k}`$. Uniformly vanishing errors in the triple probabilities are allowed because the threshold lies strictly between $`a^2`$ and $`a^3`$.

We prove a stronger necessary condition. Assume also

```math
\#\{(v,w)\in V^2:\max(v,w)/\gcd(v,w)\le JN\}=o_J(N^2)
  \qquad(J>0\text{ fixed}).
```

At radius $`R>0`$ count hits $`|vt-n|\le R/N`$, electing the least speed incident to each rational center. Take [joint limiting laws](../panel-lines/scaling.md) for a sequence of fixed radii tending to infinity together with radius one, keeping the subset probabilities on the hits. A triangle is an ordered triple of different elected hits satisfying the same strict test on $`d`$. The limiting triangle test is almost surely continuous by the [rank law](../divisibility-panels/rank.md#2-the-rank-and-its-moments).

Write $`D_q(R)`$ for the fewest ordered triples on which the limiting triangle indicator disagrees with collinearity under an assignment of distinct projective points over $`\mathbb F_q`$ to the hits. Take the minimum inside each realization. Dimension at most the number of hits suffices by taking the span.

**Theorem 2.** Suppose the limiting expected number of ordered triangles at radius one is positive. Along the chosen radii,

```math
\liminf_{R\to\infty}\mathbb E D_q(R)/R^2>0.
```

In particular the limiting matroids cannot all be representable over a fixed finite field. This assertion concerns the actual matroids in the limiting hit windows.

To deduce Theorem 1, otherwise take an almost-covering subsequence. Use [the pruning argument](../divisibility-panels/README.md#3-deducing-the-theorem) to get the additional large-pair hypothesis on an almost-covering sublist with the original parameter. All divisor and representation hypotheses pass to this sublist. At radius one the limiting expected triangle count is at least $`8/17`$ by [the triangle theorem and capped third moment](../panel-lines/README.md). In any fixed window the probability that two hits use an exceptional pair is $`o(1)`$ by the [distinct-center bound](../divisibility-panels/rank.md#1-sampling-divisors) of $`4R^2/N^2`$ per pair. Away from this event the fixed window admits the claimed representation by restriction. This property passes to each limit because at fixed cardinality the collection of representable triangle patterns is finite and the limiting threshold test is almost surely continuous. This contradicts Theorem 2.

Neither the frequency hypotheses nor a finite-field representation is known here for arbitrary almost covers. This result does not settle the single-grid question or the Lonely Runner Conjecture.

## 2. Proof guide

* [Indices](primes.md) gives a strict convolution bound for means about $`1/p`$ when $`p`$ is far from each power of the field characteristic.
* [Subspaces](subspaces.md) gives the elementary additive reductions for arbitrary ambient dimensions.
* [Sampling additive triples](fourier.md) proves the deterministic Fourier theorem. Pairwise independence of the prime sublists on the points suffices, even if the additive representation depends on all those sublists.
* [Numerator samples](samples.md) realizes the sampling law on broad windows. The sublists of hits with $`p\mid n`$ have the required triangle counts by dividing time by $`p`$. We enlarge these sublists slightly to correct the election bias. The argument uses [the exact quadratic law](../panel-lines/scaling.md).

## 3. Finite checks

[The finite tests](check.py) check the combinatorial identities, sampling correction and the near-equality criterion. Run them with Python 3.10 or later and assertions enabled.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
