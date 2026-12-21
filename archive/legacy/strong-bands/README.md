# Simultaneous strong Fourier values in the subpower range

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

We restrict what can happen in the [shorter range for failure of a single grid](../critical-triples/README.md#1-statement) when the height of the relation is subpower. There must be sets with small additive doubling whose normalized Fourier sums are simultaneously large along three substantial sets of multiples of the same angle. At every sufficiently small fixed power scale, all three multiplier counts must be intermediate in exponent. We also bound how often any one of the sets can concentrate on a short arc under projection by a variable character.

## 1. Weighted triples

Use the [weighted family and caps](../rank-menus/README.md#1-the-weighted-family) for some fixed polynomial bound $`N^C`$ on all labels. Thus there are three lists of at most $`N`$ positive integer labels each, and the records have labels $`x_i`$ and primitive signed integer coefficients satisfying

```math
\sum_i a_i x_i=0,\qquad a_1>0,\qquad a_2a_3\ne0,
  \qquad h=\max_i|a_i|.
```

Write $`u_i=(x_j,x_k)/(x_1,x_2,x_3)`$ where parentheses denote positive gcd and $`i,j,k`$ run through permutations. Use nonnegative weights $`w\le 1/h`$. At each fixed pair $`x_j,x_k`$ and each integer $`d\ge1`$ and rational $`\lambda`$ assume

```math
\sum_{d\mid a_i/u_i}w\le1/d,\qquad
\sum_{d\mid a_i,\ a_j/a_k=\lambda}w\le1/d. \tag{1}
```

In addition suppose

```math
\begin{gathered}
\sum w\gg N^2,\qquad
(\log N)^{1/2000}\le \log h=o(\log N),\\
\max(x_j,x_k)/(x_j,x_k)\ge N^{1+\delta}\end{gathered}\tag{2}
```

throughout, for fixed $`\delta>0`$. There is only one relation on a participating triple since two independent ones would have cross product of subpower size parallel to a triple with a pair as in (2).

These hypotheses hold on the indicated branch of critical-triples by [the caps from actual hits](../rank-menus/hits.md). We do not use a covering property in the proof. We use $`N^{o(1)}`$ for uniform subpower losses, passing to subsequences as needed.

## 2. Conclusion

On a set $`A`$ put

```math
F_A(t)=|A|^{-1}\sum_{v\in A}e^{2\pi i vt}.
```

Use probability Haar measure on $`\mathbb R/\mathbb Z`$. Write $`[L]=\{1,\ldots,\lfloor L\rfloor\}`$.

**Theorem.** Fix $`0<\beta<\min(\delta/3,1/4)`$. On a subsequence there are three subsets $`A_1,A_2,A_3`$ of the participating labels with

```math
|A_i|=N^{1-o(1)},\qquad |A_i-A_i|=N^{1+o(1)}. \tag{3}
```

The lists can repeat. Write $`X=N^\beta`$. On possibly further subsequences there are $`L=X N^{o(1)}`$, $`\varepsilon_N\downarrow0`$ and three fixed exponents $`0<s_i<1`$ as follows. At angle $`t`$ put

```math
S_i(t)=\{m\in[L]: |F_{A_i}(mt)|\ge N^{-\varepsilon_N}\}.
```

On a set of angles of measure at least

```math
\frac{X^{1-\sum_i s_i}}{N}N^{-o(1)} \tag{4}
```

all three sets have sizes $`X^{s_i+o(1)}`$.

**Arc bound.** For each of these sets $`A`$ and every $`l=N^{o(1)}`$, the measure of angles $`t`$ such that some arc of length $`1/X`$ contains $`tv\bmod 1`$ for at least $`N/l`$ different $`v\in A`$ is at most

```math
N^{-1-\delta}X^{-4/5}. \tag{5}
```

In particular no progression of length $`N^{1+o(1)}`$ captures $`N^{1-o(1)}`$ of these labels on a further subsequence. The bound (5) applies with any other fixed power scale $`X`$ in the same range, keeping $`A`$ unchanged.

**Growth at every power.** For every fixed $`\eta>0`$, every $`U\subset A`$ with $`|U|=N^{1-o(1)}`$ satisfies

```math
|\underbrace{U+\dots+U}_{\lfloor N^\eta\rfloor}|
  \ge N^{1+\delta}. \tag{5a}
```

In particular every generalized arithmetic progression of fixed rank and volume at most $`N^{1+\delta/2}`$ meets $`A`$ in at most $`N^{1-c}`$ labels for some fixed $`c>0`$ depending on the sequence and rank. See [the sumset argument](arcs.md#3-sumsets-at-every-positive-power).

## 3. Proof map

* [Amplification](amplification.md) takes subpower relations to polynomial heights. We require many distinct values of the third coefficient at fixed starting pairs. The construction survives even after keeping only a small part of the weight, on the scale of the original coefficients.
* [Sets](sets.md) selects lists with small doubling. Concentration of a large subset on a short arc propagates to all three roles on many records through the fixed-ratio bound.
* [Arcs](arcs.md) tests such a concentration with a second, shorter amplification. Integer rounding on each of three arcs can be corrected with a common rational offset. The distinct coefficients force a nontrivial restriction on the angle.
* [Multipliers](multipliers.md) uses positive majorants supported on bounded sums of the sets. Many convolutions remove the weak Fourier values. We use (5) and [paired peaks](../paired-peaks/README.md) to bound the two extreme multiplier counts.
* [Finite checks](checks.md) give the replay procedure.

The theorem leaves the intermediate exponents unresolved. It does not establish the single-grid conclusion or the exact Lonely Runner conjecture.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
