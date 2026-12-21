# Failure of the conditional pair law in an almost cover

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

For a hypothetical almost cover with few pairs of low height, count the winning sparse hits and the winning structural hits separately. We prove that the sparse pair count must correlate with a structural line, even after the conditional hit probabilities of all the lines are given. The argument uses a displacement on a randomly thinned list and a finite collection of polynomial inequalities. It rules out almost covers under additional arithmetic hypotheses which give the conditional pair law.

## 1. The setting

Let $`V`$ consist of at most $`N`$ distinct positive integers bounded by $`N^C`$ for a fixed $`C`$. Suppose for some $`\eta_N\to0`$ and some $`\mu>b=2.702762943\ldots`$ from [the four-omission estimate](../four-omissions/README.md#1-weighted-triples) that

```math
\begin{aligned}
  \Pr_\theta(\|v\theta\|>1/N\text{ for every }v\in V)&\to0,\\
  \#\{(v,w)\in V^2:\max(v,w)/\gcd(v,w)<N^{\mu-\eta_N}\}&=o(N^2).
\end{aligned}
```

Time $`\theta`$ is uniform modulo one. Use the [moment applications](../four-branches/README.md#2-applications) at this threshold throughout. Keep a minimal prefix as in [the rank cutoff argument](../rank-cutoff/README.md#2-reduction-and-progression-classes), with the original $`N`$. On further subsequences use the decomposition there into a sparse list $`W`$ of additive energy $`o(N^3)`$ and a growing union of progression parts grouped into classes. All hypotheses below concern this prefix and decomposition.

Elect the least speed at each rational center, within $`W`$ and within each structural class separately. In a joint limiting law write $`X`$ for the sparse winning count, $`T`$ for the sum of the structural winning counts and $`m,t`$ for their means. By [the line probability theorem](../line-probabilities/README.md#2-the-law) we can realize this law with

```math
Z=(p_i)_{i\ge1},\quad 1\ge p_1\ge p_2\ge\cdots\ge0,\qquad
T=\sum_i B_i,\qquad\Pr(B_i=1\mid Z)=p_i.
```

Use the identities there, including the conditional product law on any three different indicators.

## 2. Result

**Theorem.** In this setting the following two identities cannot both hold,

```math
\begin{aligned}
  \mathbb E[(X)_2 T\mid Z]&=m^2\sum_i p_i,\\
  \mathbb E[(X)_2 B_1\mid Z]&=m^2p_1.
\end{aligned} \tag{1}
```

Here $`(x)_j`$ denotes a falling factorial. In particular there is some $`i`$ for which $`\mathbb E[(X)_2\mid Z,B_i]`$ is not almost surely constant. Indeed if all were constant they would equal $`m^2`$ and give (1) by summation.

**Application.** An almost cover as above is impossible if the extra hypotheses of [the marked fiber theorem](../marked-fiber/README.md#1-statement) hold at every finite stage of [the construction of the line probabilities](../line-probabilities/limit.md#1-mergers-and-candidate-lines). In detail, the shared-center condition including its approximation version is required for $`W`$, and the reciprocal sum on prime divisors of the horizontal speed row and the layer constant must be finite on every primitive line layer tested in the mergers. This includes the primitive layers of rational lines through candidate multiples.

To see the application, in each finite merger use the [observation enlargement](../line-probabilities/finite.md#1-columns-and-occupied-lines). At a fixed candidate line use an arbitrary horizontal mark at its primitive column to record the selection bits of all its rational multiples. The other tests of occupancy use just the observed positions and levels. Thus [the pair formula including polynomial observations](../marked-fiber/extended.md#4-applying-the-argument) gives the sparse second factorial moment $`m^2`$ even with this indicator observed. The countable observation extension works by increasing finite systems as in the finite merger argument. Sort the lines by probability using the observations. In the [weak limit of the sorted laws](../line-probabilities/limit.md#2-sorting-the-probabilities) the new identity at each fixed slot passes against continuous tests of finitely many probabilities and the slot's bit, by the same integrable bound $`1+X^2`$ in law. Thus it holds given $`Z,B_i`$ for every $`i`$, contradicting the theorem. No condition on the sparse election after a thinning will be needed for this application.

The conclusion is conditional on the stated arithmetic assumptions for this application. The line probability theorem alone gives a weighted identity after averaging, which does not assert (1).

## 3. Proof

Write $`d=m-1`$, $`\Delta=2-m-t`$ and $`w=\lim 2|W|/N`$ after extraction. We have

```math
\begin{gathered}
1<m\le w\le2-t<13/9,\qquad X+T\ge1\quad\text{almost surely},\\
\Pr(X+T=2)\ge1/32,\\
\mathbb E(X)_3-m^3\le
  \Delta\left(3+3d^2+3m\Delta+\Delta^2\right).
\end{gathered} \tag{2}
```

Use [strictness for $`W`$](../dilation-mean/README.md#1-the-theorem) and the [lower bound $`5/9`$](../coupled-mass/README.md) on winning mass in the structural union, whose winners also win in their own classes. The endpoint probability is [the first displacement inequality](../rank-layers/cap.md#1-two-prices-on-the-endpoint-count) at $`s=1/8`$ for the total count. The cubic follows from [the sparse cubic bound](../rank-cutoff/counts.md#3-a-capped-cubic) $`\mathbb E(X)_3\le w^3-6d(w-m)`$ on using $`w-m\le\Delta`$.

Suppose both identities (1) hold.

1. [Two integer polynomials](conditional.md) give $`0<d<1/4`$ using just the first identity.
2. [The displacement bound](misses.md) supplies an overlap estimate after thinning the sparse list. [The weighted counts](weights.md) split each probability into two pieces, one of which vanishes up to $`3/4`$.
3. [The inequalities](proof.md) compare conditional sparse third moments to a quadratic expression in these two weighted counts. A finite certificate makes the resulting lower bound on $`\mathbb E(X)_3-m^3`$ exceed the upper bound in (2) by more than $`3/2000`$. This proves the theorem.

## 4. Exact checks

The finite part of the proof requires [the integer rows](rows.txt), [the price vectors](prices.txt) and the [checks described here](checks.md). Use Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_prices.py
python3 -IB check_local.py
```

The [first script](check_prices.py) verifies 116 integer inequalities and 59 price vectors. The [second](check_local.py) uses 1,930 boxes for the conditional comparison. All computations use exact integers or fractions.
