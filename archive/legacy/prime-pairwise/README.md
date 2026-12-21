# Conditional independence of candidate marks in pairs

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

We construct an observation under which the indicators of occupation at the candidate locations for recurring points are pairwise independent. Giving this observation and then querying any one of the candidates preserves the first intensity of all remaining, nonrecurring points. We also restrict possible failures of higher order independence by arithmetic and square summability tests.

## 1. Application to covering

Take a [stationary all-prime process](../prime-locality/recurrent.md#1-ordinary-process) with product factorial pairs, time coordinate in $`\mathbb R`$, finite coordinates in $`\widehat{\mathbb Z}`$ and optional extra marks. The projection at a prime $`p`$ keeps one residue $`j`$ and sends

```math
(s,\lambda)\mapsto(s/p,(\lambda-j)/p)
```

without changing the law. A recurring real gap is a nonzero atom of the displacement measure per unit time in the real ergodic component. Write $`Y`$ for the points having such a gap to some other point and $`Z`$ for the rest. Given the real Kronecker factor, including the component, the candidate positions for $`Y`$ are the atoms of its conditional intensity on positions.

**Theorem.** On a stationary extension there is a larger or equal factor $`\mathcal B`$ with all the following properties.

* The conditional intensity of $`Z`$ is still product Haar in its positions times its component intensity measure in the extra marks.
* Given $`\mathcal B`$, the observations at the candidate positions of $`Y`$ are pairwise independent. The observation at a site gives its occupation and, if occupied, its mark.
* Given $`\mathcal B`$ and any one of those observations, the first intensity of $`Z`$ stays unchanged.

See [the recurring points theorem](recurrent.md). In a hard cover by centered intervals of bounded positive lengths determined by the extra marks, let $`p_i`$ be the probability of a hit by candidate $`i`$ given $`\mathcal B`$ at a fixed time. Write $`z`$ for the component mean number of hits by $`Z`$. Then

```math
\sum_{j\ne i}p_j\ge 1-z
  \qquad\text{for every }i\text{ with }p_i<1.
```

This is the [one failure inequality](coverage.md). The earlier [conditional pair law](../prime-locality/README.md#1-the-covering-application) uses the original Kronecker factor and leaves the conditional dependence among candidate observations open. Here the factor may include additional information.

The result allows dependence involving several sites. In particular it does not show that the whole configuration of recurring points fails to predict the nonrecurring ones. The general covering problem remains open.


## 2. Proof and additional restrictions

Work in the full space $`\mathbb R\times\mathbb A_f`$ with translations and simultaneous positive rational dilations.

1. [Enlarging a factor](factor.md) takes a maximal factor preserving the required first intensity. In two conditionally independent copies over this factor, all joint invariant events are measurable in the common factor. A nontrivial invariant kernel would yield a bounded finite-dimensional vector observation transforming by orthogonal changes of coordinates. All its conditional correlations with the residual intensity vanish by [a Gram identity](../prime-locality/multiplier.md#2-the-multiplier-and-real-scaling-of-its-averages) and broad count convergence, contradicting maximality.
2. [Carrier marks](marks.md) gives conditional pairwise independence for equivariant marks on any simple carrier known to this factor, under a product upper bound for its factorial pairs. Multiply the two centered marks in the two copies at each site. The off-diagonal second moments are squares of conditional covariances, with constant spatial density. A nonzero constant would give a new invariant variable by averaging.
3. [Dependent triples](triples.md) shows that at any three sites whose marks fail to be jointly independent given the factor, all three differences have equal valuations at all but finitely many primes. This uses a weighted incidence measure with three controlled pair marginals.
4. [Joint queries](queries.md) gives a separate criterion using a closed operator on tuple observations. For example, on the full candidate carrier above any fixed positive threshold on atom masses, a change in residual intensity after two queries requires divergence of [a sum of squared conditional fourth moments](queries.md#4-two-queries-and-fourth-moments). In particular conditional independence of every four candidate observations would suffice for two queries.


## 3. Finite diagnostics

Run [check.py](check.py) with assertions enabled.

~~~sh
python3 -IB check.py
~~~

The diagnostics check 86,868 relative square identities, 2,547 orthogonal pairs with 139,185 Bessel terms, 2,547 fourth moment rows, 5,094 graph projection identities, 21,450 valuation comparisons, 5,946 pole tests and 490,313 covering laws. Of the latter, 1,193 pass the finite hypotheses with 279 nontrivial equality tests. The binary character examples illustrate how pairwise independent marks can have many repeated pair products. The tests verify finite identities only.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
