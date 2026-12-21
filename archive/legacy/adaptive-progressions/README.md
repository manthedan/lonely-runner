# Progressions chosen after a random dilation

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

We study a necessary condition for a sparse list of speeds to almost cover the time circle. At primes of order $`N^2`$ it must pass simultaneous divisibility tests after a random dilation. We show that even an arithmetic progression of $`O(N)`$ terms chosen **after** the dilation can supply only a vanishing fraction of the tests. This includes attempts to retain a few witnesses from a dilated interval and fill in the other labels arbitrarily.

## 1. The finite field theorem

Write $`[L]=\{1,\ldots,\lfloor L\rfloor\}`$ and take

```math
N^2/5\le p\le N^2/4,\qquad p\text{ prime},\qquad K=\lfloor p/N\rfloor.
```

Use $`A\subset\mathbb F_p^\times`$ with $`|A|\le N`$. Count ordered quadruples with equal pair sums and equal pair products in the field by $`E_+(A)`$ and $`E_\times(A)`$ respectively. Assume

```math
E_+(A)=o(N^3),\qquad E_\times(A)\le N^{2+o(1)}.
```

Put $`B=A\cup(-A)`$. Let $`y`$ be uniform nonzero, $`0<\sigma<1`$ fixed, $`T=\lfloor N^\sigma\rfloor`$ and $`e`$ an independent uniform integer in $`(T/2,T]`$. For fixed $`C>0`$ consider field progressions $`P=a+b[CN]`$, with $`a,b`$ arbitrary field elements.

**Theorem 1.** If $`\sigma>1/2`$ then

```math
\mathbb E_y\sup_P \Pr_e\{y B\cap P\cap e[K]\ne\varnothing\}
  =o(1). \tag{A}
```

When $`a=0`$ this holds for every $`\sigma>0`$.

The same conclusion holds with a bounded union of arbitrarily chosen progressions under the same rules. In particular, any method of meeting a positive fraction of the tests by such a union requires an unbounded number of its members. This matters because a single interval suffices without additive sparsity. For $`A=[N]`$ the pigeonhole principle on $`0,y/e,\ldots,Ny/e`$ gives $`y B\cap e[K]\ne\varnothing`$ for every $`e,y`$. All witnesses belong to the progression $`y(-N-1+[2N+1])`$. One can equally use two progressions starting at their steps.

**Theorem 2.** Fix $`B'\subset\mathbb F_p`$ with $`|B'+B'|=O(N)`$. Let $`z`$ be a random nonzero field element, allowed arbitrary dependence on $`y`$, such that $`\sup_u\Pr(z=u)=O(1/p)`$. For every $`\sigma>0`$,

```math
\mathbb E_{y,z}\Pr_e\{y B\cap zB'\cap e[K]\ne\varnothing\}
  =o(1).
```

Here $`e`$ is independent of the other choices. This includes a fixed generalized arithmetic progression of bounded rank and volume $`O(N)`$, with its dilation chosen jointly with $`y`$ subject to the indicated marginal bound.

## 2. Almost covers

For a set $`V`$ of at most $`N`$ distinct positive integer speeds put

```math
p_N(V)=\Pr_{t\in\mathbb R/\mathbb Z}
\{\|vt\|>1/N\text{ for every }v\in V\},
```

using uniform time and distance to the nearest integer. An almost cover has $`p_N(V)\to0`$.

**Theorem 3.** Suppose $`V\subset[N^{3-\epsilon}]`$ is an almost cover for fixed $`\epsilon>0`$ and $`E_+(V)=o(N^3)`$ in the integers. For all but a vanishing proportion of the primes in §1 take $`A`$ to be its reduction modulo $`p`$. Then $`A`$ is a set of nonzero residues with $`|A|=|V|-o(N)`$ and satisfies both energy conditions, and

```math
\Pr_{y,e}\{y B\cap e[K]\ne\varnothing\}=1-o(1). \tag{B}
```

Thus for almost every such prime and random dilation these tests succeed with probability tending to one over $`e`$, while even the best progression in (A) supplies a vanishing proportion, both assertions interpreted in probability. The statement (B) allows **any** prescribed law on $`e\in[T]`$ independent of $`y`$.

Indeed the probability in (B) is exactly $`|\pm[K]/A|/(p-1)`$. We leave open whether the two energy conditions alone force this quotient to miss a positive proportion. The results give a restriction on any near-covering quotient and do not establish the existence of such an example.

## 3. Proof and checks

* [From almost covers to finite fields](quadrature.md) proves Theorem 3 by smoothing at the speed scale and averaging the Fourier sampling error over primes.
* [Broad tests](broad.md) describes an exact partition of the quotient and proves a variance bound on progression slices. [Local sparsity](local.md) shows that the additive energy on a broad slice is small in probability, even for slice sizes $`N^\delta`$ with arbitrarily small fixed $`\delta>0`$.
* [Two sampling laws for products](divisors.md) gives a comparison on arbitrary sets of integers. It detects rare witnesses by sampling a smaller first factor on a logarithmic scale.
* [Visible witnesses](witnesses.md) combines the preceding bounds and proves Theorem 2. [Progressions](adaptive.md) treats the supremum over progressions, proving Theorem 1.
* [A counterexample for deterministic slices](model.md) shows why the law of the smaller factor matters. It concerns a relaxation to random sets of integers.

Run the finite checks with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
