# A power lower bound for the heights of short relations

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

We exclude a positive contribution from subpower relations among hits at three distinct centers, when each fixed pair admits bounded total score on its completions. The speeds can be polynomial in the size parameter with any fixed exponent. This removes the subpower case of the [shorter obstruction to a single grid](../critical-triples/README.md#1-statement) without requiring any progression structure.

## 1. An integer estimate

For $`N\to\infty`$ take three sets of at most $`N`$ positive integer labels each, all bounded by $`N^C`$ for fixed $`C`$. On a participating triple $`v=(x_1,x_2,x_3)`$ use a primitive integral equation

```math
\sum_i a_i x_i=0,\qquad a_1>0,\qquad a_2 a_3\ne0,\qquad
h=\max_i |a_i|.
```

For $`i,j,k`$ a permutation of the positions write

```math
u_i=\frac{(x_j,x_k)}{(x_1,x_2,x_3)},\qquad
D_{jk}=\frac{\max(x_j,x_k)}{(x_j,x_k)}
```

where parentheses denote positive gcd. The equation implies $`u_i\mid a_i`$.

Use weights $`0\le w\le1/h`$. At fixed $`x_j,x_k`$, any positive integer $`d`$ and any rational $`\lambda`$ require

```math
\sum_{d\mid a_i/u_i} w\le 1/d,\qquad
\sum_{d\mid a_i,\ a_j/a_k=\lambda}w\le1/d. \tag{1}
```

Impose these bounds for all three pairs. Common constant factors are harmless by rescaling.

**Theorem 1.** Suppose that on all positive-weight triples, for some fixed $`\delta>0`$,

```math
(\log N)^{1/2000}\le\log h=o(\log N),\qquad
D_{jk}\ge N^{1+\delta}. \tag{2}
```

The height bounds are uniform. Then $`\sum w=o(N^2)`$.

The primitive equation in this range is unique with the sign convention for all large $`N`$. Otherwise the cross product of two independent coefficient rows would be parallel to $`v`$, with subpower integer components. This contradicts any one of the three pair height bounds.

## 2. Hits and the single-grid question

Use three sets as above, and hits $`|x_i t-n_i|\le K_0/N`$, with $`n_i`$ integral on a common real lift of uniform time $`t`$ modulo one, and $`K_0`$ fixed. Give each participating triple a nonnegative measurable periodic score, supported on simultaneous hits with all three rational centers $`n_i/x_i`$ distinct modulo one. At every time and every fixed pair of labels require total score over all completions at most $`K_0`$, in every orientation.

**Theorem 2.** Assume the pair height condition in (2) and a primitive equation as above of height $`N^{o(1)}`$ on each participating triple. If the least such height in use tends to infinity then the total expected score is $`o(1)`$. The same holds without the latter condition if one label set has additive energy $`o(N^3)`$, counting ordered equal sums of two labels.

*Derivation.* On the support, $`\sum_i a_i n_i=0`$ since its absolute value is at most $`3K_0 h/N`$. The weights given by $`N^2`$ times the expected scores satisfy (1) and the individual bound up to common constant factors, by [the congruences at a pair](../rank-menus/hits.md#1-the-two-bounds-on-completions). We may rename $`N'=\lfloor N/(1+K_0)\rfloor`$ as $`N`$, splitting each list into boundedly many pieces, to have hit radius at most $`1/N`$. All hypotheses used here persist after enlarging the polynomial bound and common constants. Split the heights at $`(\log N)^{1/2000}`$ on the log scale in this normalization. Theorem 1 handles the upper part. For the lower part at growing minimum use [the earlier theorem on small relations](../rescaled-triples/README.md#1-statement), after rescaling the scores. In the energy alternative every fixed equation has $`o(N^2)`$ solutions by Cauchy on representations of the third label and on the two scaled difference counts from the first two, placing the low-energy list first. This costs $`o(1)`$ for any bounded height by the individual estimate. Let the cutoff grow sufficiently slowly before applying the growing-minimum result.

For $`|V_N|\le N`$ distinct positive integer speeds put

```math
p_N(V_N)=\Pr_t(\|v t\|>1/N\text{ for all }v\in V_N),
  \qquad [L]=\{1,\ldots,\lfloor L\rfloor\}.
```

**Corollary.** Suppose $`p_N(V_N)\to0`$ but for some prescribed sequence $`L_N\to\infty`$,

```math
\limsup_{N\to\infty}\min_{g\in\mathbb Z_{>0}}
p_N(V_N\cap g[NL_N])>0.
```

There is a subsequence on which the [weighted records in the two ranges theorem](../critical-triples/README.md#1-statement) exist with all the conclusions of its §§1–2 and the following additional restriction. For some fixed $`\eta>0`$ every retained normal has $`h\ge N^\eta`$. Thus on that subsequence there is total weight $`\gg N^2`$ on one of the following two ranges, uniformly with the fixed pair height gap there, writing $`\lambda(v)`$ for the minimum sup norm of a nonzero integral relation and $`D=\max_i x_i/(x_1,x_2,x_3)`$.

```math
\begin{array}{ll}
  N^\eta\le h=\lambda(v)\le N^{1-\delta},&
    Nh/2\le D\le N^{2.702-\delta},\\
  h,\lambda(v)=N^{1+o(1)},&D=N^{2+o(1)}.
\end{array}
```

In both ranges we can require that for some fixed $`\eta'>0`$, no retained normal $`a`$ has a nonzero integer vector of sup norm $`\le N^{\eta'}`$ orthogonal to $`a`$, allowing zero entries. The constants may depend on the sequence.

Indeed take the records of that theorem and use [the common division and two caps](../rank-menus/hits.md#2-failure-of-one-almost-covering-grid). The orthogonality exclusion with bound $`h^\zeta`$ for an absolute $`\zeta>0`$ follows there at cost $`o(N^2)`$. In the shorter range the remaining weight cannot be concentrated at subpower heights by Theorem 1.

More precisely on the shorter subsequence

```math
\lim_{\epsilon\downarrow0}\limsup_N
N^{-2}\sum_{h\le N^\epsilon}w=0.
```

A failure would give a violating sequence for Theorem 1 by selecting successive cutoffs going to zero, with the original lower bound for $`\log h`$. Thus some fixed $`\eta>0`$ keeps a positive fraction. The quadratic alternative already has the height bound. Take $`\eta'=\eta\zeta`$ after reducing $`\eta`$ if needed. These conclusions concern an almost cover and leave both the unrestricted grid assertion and the exact Lonely Runner problem open.

## 3. Proof of Theorem 1

Assume failure and work on a subsequence of total weight $`\gg N^2`$. The inputs from [simultaneous strong Fourier values](../strong-bands/README.md) are summarized in [the setup](setup.md). We use $`N^{o(1)}`$ uniformly, allowing the losses to change from line to line.

1. The [multiplier argument](multipliers.md) makes a lower bound for one exponent uniform over arbitrarily small fixed powers of $`N`$. A product of many ratios transports additive energy to one common power scale.
2. The [argument for integer dilations](dilations.md) uses popular coefficient triples and a first missing integer in a set of ratios. The resulting small sumset bound holds for every integer scalar up to the working scale.
3. The [projection test](arcs.md) examines a sequence of progressively weaker concentration tests. [The box calculation](boxes.md) and [the determinant](determinant.md) exclude large sets of angles failing any one of them.
4. [Entropy](entropy.md) combines the tests for different projections to contradict the integer dilation bound. Their entropy gains have a divergent harmonic sum.

## 4. Finite checks

[Three checks](checks.md) test the parameter bounds, projection identities and entropy inequalities.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
