# Conditional pairwise independence at the carrier points

[Results](README.md) · [The factor](factor.md)

## 1. Carrier hypothesis

Use the action, $`Z`$ and maximal factor $`\mathcal B`$ from [the relative square lemma](factor.md#1-hypotheses). Let $`C`$ be any simple point process on $`G`$ measurable in that factor, transforming as positions under the action, of finite intensity. Suppose the second factorial measure is bounded by a constant times product Haar measure. Give these points marks $`m_y`$, measurable in the full sample and equivariant, taking values in a standard Borel space with the values carried along unchanged. We impose no independence assumption on them.

**Marks theorem.** Given $`\mathcal B`$, the marks at any two distinct points of $`C`$ are independent. This independence holds almost surely simultaneously for all pairs, in a conditional law given the carrier and the rest of that factor. In addition, giving any one of the marks preserves the first intensity of $`Z`$ in (1), by [the single mark theorem](../prime-locality/relative.md#1-conditional-intensity-theorem).


## 2. A centered marked measure on the relative square

In the relative square draw two conditionally independent samples given the same factor, hence using the same carrier. Fix a Borel mark set $`A`$. Write

```math
h_y=1_{\{m_y\in A\}}-\Pr(m_y\in A\mid\mathcal B).
```

Denote its copies by $`h_y^1,h_y^2`$ and put

```math
M=\sum_{y\in C} h_y^1h_y^2\,\delta_y.
```

Conditional probabilities at the sites can be formed using any factor-measurable enumeration. As conditional expectations with the site distinguished, they commute almost surely with each fixed group element. Thus $`M`$ is an equivariant signed measure. Its expectation given the common factor is zero.

For compactly supported bounded real tests $`f,g`$, there are constants $`a,r\ge0`$ with

```math
\mathbb E[M(f)M(g)]
  =a\int fg+r\int f\int g. \tag{4}
```

Indeed the diagonal is a constant multiple of Haar measure by translation invariance. Off the diagonal the joint measure is nonnegative because its conditional coefficient at an ordered pair $`y\ne y'`$ is

```math
\mathbb E[h_y h_{y'}\mid\mathcal B]^2.
```

Also the measure there is bounded by the second factorial measure of $`C`$. Hence it has a bounded density depending only on the displacement. Simultaneous dilations preserve this density, so by [the invariant function lemma](../prime-entropy/white.md#1-invariant-functions) it is constant on each real half-space. Symmetry makes the constants equal, proving (4).

Take normalized indicators $`f_j`$ of compact sets with volumes tending to infinity, normalized to integral one. Then $`M(f_j)`$ converges in mean square to a random variable $`R`$, since the squared norm of each difference is $`a\|f_i-f_j\|_2^2`$. The limit is invariant under every group element by comparison to the transformed sets of the same volumes. Thus it is in the common factor by [the relative square lemma](factor.md#1-hypotheses). But each conditional expectation given that factor is zero, so $`R=0`$. Therefore $`r=0`$.


## 3. Two different mark tests

Use measures $`M_A,M_D`$ defined above for any two mark sets $`A,D`$. Their off-diagonal product in expectation again has nonnegative bounded density, constant on each of the two half-spaces. Indeed its conditional coefficient for $`y\ne y'`$ is

```math
\operatorname{Cov}
(1_{\{m_y\in A\}},1_{\{m_{y'}\in D\}}\mid\mathcal B)^2.
```

The mixed expectation on the same normalized indicators $`f_j`$ tends to zero by §2 and Cauchy–Schwarz. The diagonal contribution tends to zero and the two half-spaces each carry half the integral of $`f_j\otimes f_j`$. Hence both off-diagonal constants are zero. Exhausting compact sets shows that all the displayed conditional covariances vanish simultaneously for all distinct pairs. A countable determining algebra in each mark variable proves the claim.
