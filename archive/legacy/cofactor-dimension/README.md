# Full dimension for exponents of primitive displacement factors

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

At an ordinary time, three hits at different centers have three nonzero integer displacements. Divide each displacement by the gcd of the three. In the range where both factors have at least a fixed positive exponent, we show that any bounded one of the two exponents has full pointwise dimension one in the limit, even conditionally on the labels at that pair. The finite statement controls the probability in many short intervals whose locations may depend arbitrarily on the two labels.

The [divisor estimate for short exponent intervals](../triple-heights/divisors.md) gives a zero limit on any bounded number of shrinking intervals using a single displacement. Here the additional ingredient is agreement with the **other** displacements at almost all the small primes dividing it. We extend [the common-factor argument](../common-factors/README.md) up to primes on the moving scale of the two factors.

## 1. A finite bound

Use a set of at most $`A N`$ distinct positive integer speeds with $`A`$ fixed, and uniform time $`t`$ modulo one with a common real lift. Fix $`T>0`$. At a hit $`(v_i,n_i)`$ one has

```math
|v_it-n_i|\le T/N,\qquad n_i\in\mathbb Z.
```

We consider only triples with distinct centers $`n_i/v_i`$. Write

```math
D_{ij}=\frac{v_i n_j-v_j n_i}{\gcd(v_i,v_j)},\qquad
d=\gcd(|D_{12}|,|D_{13}|,|D_{23}|),\qquad
c=|D_{12}|/d,\qquad
H(x,y)=\frac{\max(x,y)}{\gcd(x,y)}.
```

Take $`C>\delta>0`$ fixed and an auxiliary scale $`R\to\infty`$ as $`N\to\infty`$, with no relation required between their rates. Choose one factor $`f\in\{c,d\}`$ and denote the other by $`g`$. Restrict attention to

```math
R^\delta\le f\le R^C,\qquad
g\ge R^\delta. \tag{1}
```

There is no upper bound on $`g`$, on the speeds or on their reduced heights. Put $`U=\log\log R`$, using natural logarithms unless indicated otherwise.

**Theorem 1.** For each sufficiently large real $`h\le U-3\log U`$ there is a set of times $`E_h`$ of probability $`O(h^{-1/8})`$. For each ordered label pair $`v_1,v_2`$ and any interval $`I`$ of length $`e^{-h}`$, the probability of a hit at this pair extending to **some** triple in (1) with $`\log_R f\in I`$, outside $`E_h`$, is

```math
\ll N^{-2}\exp(-h+O(h^{9/10})). \tag{2}
```

The exceptional set is common to the two choices of $`f`$ and to all choices of pairs and intervals. Constants in this article may depend on $`A,C,T,\delta`$.

The proof gives (2) for all intervals without any choice of the third label in advance. The same exceptional set may be used for all three choices of the distinguished pair. The probability here always concerns the original time.

## 2. Scores and conditional limits

Give the triples in (1) any measurable nonnegative scores subject to the following two conditions.

1. At each time the total through each $`(v_1,v_2)`$ is at most a fixed constant.
2. The total over all triples at each time is uniformly integrable as $`N\to\infty`$.

For example, the second condition holds for any fixed cap on the total through each ordered pair of **centers**, by [the distinct-center estimate](../distinct-tails/README.md). This includes any election of a single representative per center followed by bounded total scores through each pair. There is no independence requirement on scores.

**Corollary 2.** If $`h\to\infty`$ and $`h\le U`$, the total expected score for which $`\log_R f`$ belongs to a union of at most $`\exp((1-\epsilon)h)`$ intervals of length $`e^{-h}`$ tends to zero for every fixed $`\epsilon>0`$. One may prescribe the intervals separately at each pair. If the total expected score stays bounded away from zero, normalize it to a probability law. The conditional Shannon entropy of the tested exponent at precision $`e^{-h}`$ given the label pair is $`(1+o(1))h`$, in natural logarithms.

**Corollary 3.** Under this same normalization assign to each pair any deterministic mark in a fixed compact metric space. In any joint weak limit of the mark and the tested exponent, the conditional law $`\sigma`$ of the exponent given the mark satisfies, for almost every mark,

```math
\lim_{r\downarrow0}
  \frac{\log\sigma([u-r,u+r])}{\log r}=1
  \quad\text{for }\sigma\text{-almost every }u. \tag{3}
```

In particular a measurable family of sets of Hausdorff dimension less than one, indexed by the pair mark, receives zero probability. The result makes no assertion of absolute continuity with respect to Lebesgue measure.

## 3. Proofs and application

* [Moving prime ranges](primes.md) shows that except on a common small set of times, at most $`O(h^{3/4})`$ prime factors of $`c`$ belong to the interval $`(R^{e^{-h}},R^C]`$.
* [Counting and limits](counting.md) isolates a large prime in each factor and uses this earlier bound to count the relevant choices in the remaining integer. It proves the theorem and both corollaries.
* [Primitive relations](relations.md) transfers the conclusions to the shortest relation height on the central hits used in [the triple-height argument](../triple-heights/central.md), with the score hypotheses above.

## 4. Finite checks

See the [replay instructions and test ranges](checks.md).

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
