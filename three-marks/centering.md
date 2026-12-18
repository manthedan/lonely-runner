# Centering and limits

[Main results and proof index](README.md)

Work with [the theorem](README.md#1-conditional-independence), initially at a fixed triple of integral column indices in a compact chart, with a continuous test supported inside that chart. We write $`y=(x,z,k)`$ for an extended position, with $`x=Bj`$ the horizontal position and $`z=N(vt+n)`$ the scaled error. The two columns $`b_1,b_2`$ are called the anchors. The third column $`c`$ is primitive.

## 1. The residual on the third line

We use two inputs from [the pair theorem](../pair-incidence/README.md#2-conditional-independence).

1. The conditional mean of a bounded horizontal mark at a fixed column given $`Z`$ is its [single horizontal density](../pair-incidence/polarization.md#3-conditional-independence-and-one-column-laws). In computing this density use a bounded horizontal window with null boundary and sampling mass $`1/N`$ at each index. Record $`Bj`$, the original horizontal index $`j`$ at every finite level, and, when included, the [line coefficient](../pair-incidence/polarization.md#1-sampling-several-independent-horizontal-indices) at every level. The last is the full polynomial restricted to that line. In the original horizontal variables it is

```math
\tau\longmapsto
\exp\left(\sum_i P_{i,N}(\tau j)Y_i\right)
```

modulo the one-variable periods. Denote the recorded data together by $`X_N(j)`$. The density is the Radon–Nikodym derivative of the weighted horizontal empirical limit with respect to the unweighted one on these data. All are observable in the limit at the column in question.
2. For independent columns the conditional mean of a product of two separate marks is the product of these single means, also in the presence of the other observed factors and offsets. Here and throughout, columns in separate factors count as independent.

Let $`f_N`$ be an indicator of any finite bit pattern on the third line, restricted to a large closed ball of horizontal positions containing those needed on the chart. Pass to a subsequence with both empirical limits. Let $`g`$ be its single horizontal density. We may write

```math
f_N(j)=g_N(j)+r_N(j)
```

on this ball, with $`0\le g_N\le1`$, extending both terms by zero outside, so that $`g_N`$ has limiting value $`g(X)`$ at the chosen column and

```math
\frac1N\sum_j r_N(j)\,\delta_{X_N(j)}
\ \longrightarrow\ 0 \tag{2}
```

weakly on this ball. Indeed approximate $`g`$ in $`L^2`$ of the limiting unweighted measure by continuous functions $`g_h`$ of finitely many levels, valued in $`[0,1]`$. Use $`g_N(j)=g_{h(N)}(X_N(j))`$ on the ball with $`h(N)\to\infty`$ sufficiently slowly. For instance ensure convergence of the distances to each fixed $`g_i`$ in empirical $`L^2`$ and of the weighted integrals on a countable dense family of tests. This gives (2). The mean squared error against each fixed approximant at a chart column is bounded by a fixed constant times the empirical squared error, by the ordinary first moment. In fact for each nonzero speed the expected number of numerators with $`|z|\le R`$ is $`2R/N`$. The only possible zero speed in a bounded window is the zero index on layer zero, with no nonzero column in the bounded error window. Thus $`g_N`$ at the column converges in the indicated joint law to $`g(X)`$, by approximation.

For every fixed positive integer $`p`$, the mark

```math
r_N^{[p]}(j')=1_{j'\in p\mathbb Z^d}\,r_N(j'/p)
\tag{3}
```

also has zero limiting single density. The displayed formula is interpreted as zero off that sublattice. Indeed the empirical signed measure for (3) is the image in (2) under multiplication of the horizontal position and index by $`p`$ and substitution $`\tau\mapsto p\tau`$ in the line coefficient. This last operation is continuous on the coefficient quotients since each degree gains an integral power of $`p`$.
 Consequently two such marks, even with different fixed multipliers or layers, have limiting product integral zero at independent columns beside any bounded test of the observed data that is continuous in charts almost everywhere. We allow a fixed larger compact set for each such calculation. This uses the two inputs above in every further joint limit.

## 2. The cancellation to prove

Let $`W_N`$ be any bounded deterministic function of the two original horizontal indices, say $`|W_N|\le1`$. Normalize the test function $`\Phi`$ of observed data to have $`|\Phi|\le1`$. It suffices to prove

```math
\lim_N\mathbb E_t
\Phi(Z_N(t)) W_N(j_1,j_2) r_N(j_c)=0. \tag{4}
```

We require this for every residual satisfying (2). Use a continuous test at a fixed principal level $`m`$, including any coefficients at that level, with compact support in the chosen chart. We may use uniform time modulo $`m`$ for (4), since adding $`m`$ changes the vertical integers by multiples of $`m`$ with the same lattice, positions, coefficient observations at this level and original horizontal indices. Higher fixed levels may use the corresponding larger period. All limiting estimates can be made after subsequences, starting with any subsequence on which (4) has a limit.

We give the argument in [Rational shifts](shifts.md) and [Simultaneous lifts](lifts.md). In both arguments we use (3) at integral columns of a source lattice before changing time. For each fixed finite number of shifts or primes the pullback of a compact target observation is contained in a compact ordinary source set. Indeed the linear lattices either have common sublattices of bounded index or are related by such a correspondence and a fixed invertible map. A lower bound on the target shortest length gives one on the source, and all offset and finite fibers are compact. In each such calculation only finitely many local charts and bounded lists of column indices are needed. We may take chart boundaries null and use continuous approximation for the ordinary and coefficient tests. This justifies testing the pair inputs at columns selected from these lists using the observations.

## 3. Deduction of the theorem

Assuming (4), the limiting conditional mean of $`W_N f_N`$ given $`Z`$ is $`g(X)`$ times that of $`W_N`$. Indeed use the approximation in §1 to replace $`g_N`$ by this observable limit. Continuous chart tests at all finite levels determine conditional expectations. For the plane assertion take as anchors an integral basis of the saturated plane, so every integral column there is an integral combination of the anchors. Any finite joint pattern of the plane bits is a bounded function of the two horizontal indices, with vertical congruence decisions supplied by $`Z`$. The same applies with separate anchors in distinct factors. Bounded approximation and countable generation give (1). All line and plane choices in the atlas use a countable set of integral vectors, so this also permits measurable choices. Compact-valued marks may likewise be handled by countably many quantizations.

We explain the simultaneous observation assertion in [the theorem](README.md#1-conditional-independence). Take the countable collection of the [plane construction](../plane-colors/limits.md#1-building-one-system-of-observations). Each fixed finite collection of systems can be read from one joint coefficient reduction by interpolation in the full frame, as explained there. To use (1) given the full collection we may explicitly include these joint reductions, successively taking a reduction for each new term and the preceding reductions together. Each finite-stage observation is then contained in the next in the limiting law. The plane construction still gives mutual independence on each plane, since every fixed stage is among the allowed tests of residual cancellation and the approximants on the lines remain measurable. Conditional expectation convergence on increasing sigma fields gives (1) for the whole countable observation, proving the final assertion.
