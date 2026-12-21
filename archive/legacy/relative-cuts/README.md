# Reducing excess triple counts to small relative gcds

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

Three large integers may have moderate pairwise ratios in lowest terms without lying in any short common grid. We give a reduction for triple counts of interval returns, including an upper comparison on products cut out by a random divisor. It will be enough to bound the score on products with a short list of possible pair gcds. Those gcds themselves can be arbitrarily large.

## 1. Statement

For $`N\to\infty`$ take three sets $`V_i`$ of at most $`N`$ distinct positive integers each. Use uniform time $`t\bmod 1`$, taking the same real lift throughout. At a label $`v`$ in a given position take a hit when

```math
|vt-n|\le r_v/N,\quad n\in\mathbb Z,\qquad 0\le r_v\le R,
```

for fixed $`R>0`$. The label data may depend on the position. Use measurable periodic scores in $`[0,1]`$ on ordered triples, supported on hits with three different centers $`n/v`$. Require the total through each pair of labels in fixed positions to be at most a fixed positive integer $`K`$ at every time. Assume the total score is uniformly integrable. This holds in particular for bounded totals or when two positions count only winners in one election, by the pair bound and [uniform square integrability](../cluster-pairs/README.md#1-the-theorems).

On ordered label triples let $`\mu`$ be expected scores and $`\pi`$ the product of the three measures of masses $`2r_v/N`$. Use

```math
H(v,w)=\frac{\max(v,w)}{(v,w)},\qquad
G=(x_1,x_2,x_3),\quad u_i=\frac{(x_j,x_k)}G,\qquad
D_0=\frac{\max_i x_i}{G}
```

with $`\{i,j,k\}=\{1,2,3\}`$, and $`H_{\min},H_{\max}`$ the extreme pair heights. All parentheses on integers in these formulas denote gcd. A rectangle is a product of three sublists.

**Theorem 1.** Fix $`a>0`$. Suppose the scores are supported on $`H_{\min}\le N^a`$ and for some fixed $`\eta>0`$

```math
\mu(V_1\times V_2\times V_3)\ge\pi(V_1\times V_2\times V_3)+\eta. \tag{1}
```

On a subsequence there is a union $`\mathcal U`$ of $`N^{o(1)}`$ pairwise disjoint rectangles, a restriction $`\mu'`$ to some label triples there and a fixed $`\eta'>0`$ such that

```math
\mu'(\mathcal U)\ge\pi(\mathcal U)+\eta'. \tag{2}
```

In particular the product charge covers the **whole** union. The following properties hold.

1. All labels used in the rectangles admit one common reference $`v_0\in\mathbb Z_{>0}`$, with
   $`v/v_0=A_v/B_v`$ reduced and $`1\le A_v,B_v\le N^C`$ for a fixed $`C`$.
2. On the support of $`\mu'`$ the largest two labels have ratio $`N^{o(1)}`$, and
   $`u_i=N^{o(1)}`$ for all $`i`$. Hence
   $`D_0/H_{\min}=N^{o(1)}`$ and $`H_{\max}\le D_0\le N^{a+o(1)}`$.
3. On that support the $`B_v`$ have only $`N^{o(1)}`$ possible values and the same holds for the exact pair gcds and the exact triple gcd.

All subpower bounds are uniform. We may also require that at the primes where fewer than $`N/(\log N)^3`$ labels of the three lists in the reference rectangle differ in valuation from $`v_0`$, the part of each $`B_v`$ on these primes is at most $`\exp((\log\log N)^2)`$, and no two labels of a single retained triple change valuation at the same such prime.

Nothing in the hypotheses bounds the heights of the original speeds or requires additive sparsity.

## 2. Proof and checks

1. [Choosing one reference](reference.md) handles very large heights pointwise and records two comparison tests.
2. [Primes with frequent changes](levels.md) uses random levels to find a divisibility rectangle if one relative gcd is large on those primes. The inclusion test needs concentration only over the selected modulus.
3. [The other primes](branches.md) uses conditional independence of a whole collection of branches and a divisor estimate. Truncating separately at each projected center preserves the product upper bound.
4. [Removing the rectangles](remainder.md) gives (2) and bounds the numbers of denominators and gcds.

Run [the finite checks](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

These checks address the integer identities, the random selection probabilities and the center truncation. The limiting estimates use the proofs.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
