# Excluding divisibility frequency one third

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

The [divisibility-panel theorem](../divisibility-panels/README.md) restricts the possible frequencies of an almost cover to reciprocals of prime powers at least three. We exclude the frequency $`1/3`$, with no height or representability assumption on the labels.

## 1. Theorem

Take $`V=V_N`$ of at most $`N`$ distinct positive integer speeds. At each $`N`$ choose a probability law on finitely many positive integers $`D`$ such that

```math
\max_{D\ \text{in the support}}
\sum_{p\mid D,\ p\ \text{prime}}1/p=o(1).
```

Write $`d(S)=\Pr(D\mid v\ \text{for all }v\in S)`$. Suppose

```math
\sum_{v\in V}|d(\{v\})-1/3|=o(N),\qquad
\sum_{v,w\in V}|d(\{v,w\})-1/9|=o(N^2).
```

Then for uniform $`t`$ modulo one,

```math
\liminf_{N\to\infty}\Pr(\|vt\|>1/N\ \text{for all }v\in V)>0.
```

In particular a sequence of almost covers admits no such law. The hypothesis is on single speeds and pairs only. This is a separate argument for the ternary case. The [projective completion theorem](../panel-completion/README.md) applies to all interior frequencies. The general single-grid question remains open.

To prove the theorem, otherwise take an almost-covering subsequence. Use [the pruning argument](../divisibility-panels/README.md#3-deducing-the-theorem) to get an almost-covering sublist, with the same $`N`$ and the same frequency, satisfying

```math
\#\{(v,w)\in V^2:\max(v,w)/\gcd(v,w)\le JN\}
  =o_J(N^2)
```

for every fixed $`J>0`$. As usual we use $`V`$ for the retained list.

At each rational center elect the least incident speed, and count the elected hits with $`|vt-n|\le R/N`$ for fixed radii $`R>0`$. Pass to joint limiting laws, recording the subset probabilities on the hits. An ordered triple of different hits with limiting probability $`1/9`$ is called a triangle. By [the rank law](../divisibility-panels/rank.md#2-the-rank-and-its-moments) these are exactly the triples on lines of a simple matroid. By [the capped moment and the triangle theorem](../panel-lines/README.md), the expected number of ordered triangles in the limiting window at radius one is at least $`8/17`$. We prove that it is zero, a contradiction.

## 2. Proof guide

1. [Ternary charts](charts.md) proves that around each point of the panel matroid, all its triangles lie in a line-closed restriction representable over $`\mathbb F_3`$. The key is that all permutations of three digits are affine. This does not assume that the whole matroid has a representation.
2. [Repeated sampling](iteration.md) uses the [strict Fourier sampling bound](../panel-fourier/fourier.md) on these restrictions. The normalized contribution of every previously selected chart decreases after repeated sampling. If many triangles remain, triangle removal gives a new chart capturing a positive proportion. Its set of ordered pairs must add a fixed amount to the area covered by previous charts. This cannot continue indefinitely.
3. [The arithmetic samples](samples.md) give the contradiction using numerators divisible by products of primes. This uses the [quadratic triangle law](../panel-lines/scaling.md) and the [correction for the election bias](../panel-fourier/samples.md).

## 3. Finite checks

[The finite checks](check.py) test the extension identities, ternary coordinates and the counting step for covered pairs. Run them with Python 3.10 or later and assertions enabled. The analytic inputs and the limiting argument are separate.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
