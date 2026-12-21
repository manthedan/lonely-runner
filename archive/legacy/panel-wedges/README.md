# Four-point dependence forces nearly cubic fourth moments at broad radii

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

Work with at most $`N`$ distinct positive integer speeds $`V_N`$, without a bound on their sizes. Assume a [divisibility frequency](../divisibility-panels/README.md#1-the-theorem) $`0<a<1`$. Thus we have a law on finitely many positive integers $`D`$, with

```math
d(S)=\Pr(D\mid v\text{ for all }v\in S),\qquad
  \sup_D\sum_{p\mid D,\ p\text{ prime}}1/p=o(1)
```

on its support, and

```math
\sum_{v\in V_N}|d(\{v\})-a|=o(N),\qquad
\sum_{v,w\in V_N}|d(\{v,w\})-a^2|=o(N^2).
```

## 1. The result

Use uniform time $`t`$ modulo one, count the hits $`|N(vt-n)|\le R`$ at each fixed radius $`R>0`$, and elect the least speed at each center $`n/v`$. Record the subset probabilities on the elected hits. Use any joint subsequential limit on the positive integer radii, writing $`X_R`$ for the limiting count. The limiting rank theorem gives $`d(S)=a^{r(S)}`$ for a simple matroid, with no triangles by [the triangle theorem](../panel-completion/README.md#1-the-theorem). Let $`\tau_R`$ be the expected number of ordered circuits of size four. Equivalently

```math
\tau_R=\mathbb E(X_R)_4-(\mathbb E X_R)^4
  =\mathbb E(X_R-\mathbb E X_R)^4-3(\mathbb E X_R)^2-\mathbb E X_R.
```

Here $`(x)_4=x(x-1)(x-2)(x-3)`$. Indeed the factorial moments up to order three are the Poisson moments and every dependent four-set is a circuit. These are statements about moments of limiting counts.

**Theorem.** If $`\tau_s>0`$ at any fixed positive integer $`s`$, then

```math
\limsup_{R\to\infty,\ R\in\mathbb Z}\frac{\log(1+\tau_R)}{\log R}=3.
```

In particular, a bound $`\mathbb E(X_R-\mathbb E X_R)^4\ll R^{3-\delta}`$ for any fixed $`\delta>0`$ forces all four-point subsets to be independent at every fixed radius. The upper bound $`\tau_R\ll_a R^3`$ is immediate. Any three distinct points are independent, there are at most $`[3]_{1/a}=1+1/a+1/a^2`$ points in their closure and their expected ordered count is $`(\mathbb E X_R)^3\le(2R)^3`$.

For any additional fixed real radius a dependent quadruple would persist at its ceiling by the simultaneous rank tests below, so the integer-radius restriction causes no loss. For non-prime-power $`1/a`$ this already follows from [the unconditional fourth moment theorem](../panel-four/README.md). We make no assumption of almost coverage and impose no hypotheses on groups of labels sharing centers. Whether all four-point subsets are independent at reciprocal prime powers remains open here.

## 2. Proof guide

The proof sends the same four-point circuit to many broad radii by dilating near hits. The input is the limiting count law, but the transport acts on finite lists. A key issue is that changing the numerators can change the label elected at a center. We transport raw labels on the left of a bipartite graph and centers on the right.

1. [Preliminaries](preliminaries.md) gives a projection bound on independent extensions with prescribed congruences.
2. [Selecting the multipliers](multipliers.md) uses the multiplicity of small prime factors and retains stability of the source election on short bands.
3. [Transport](transport.md) establishes the graph and its weight bounds. Partial inversion reconstructs the labels of a transported edge.
4. [Wedges](wedges.md) uses the Gram matrix of line residuals. Two incident edges need be counted together only when their four outer centers themselves form a circuit. The shared multiplier part then forces a smaller-radius circuit. The other prime factors restrict an independent point via the projection bound.
5. [The weighted comparison](finish.md) sums over radii. The strict gain is from $`\log 3>1`$.

## 3. Finite checks

Run [the exact checks](check_wedges.py) with standard Python and assertions enabled.

~~~sh
python3 -IB check_wedges.py
~~~

The tests include zero threshold levels in the congruence system, partial inversion of two-prime multipliers, eligible smaller labels, weighted Gram estimates in finite affine examples and the strict exponent comparison. They illustrate the finite steps only.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
