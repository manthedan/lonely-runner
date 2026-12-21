# A grid inside a long translated progression

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

Write $`[L]=\{1,\ldots,\lfloor L\rfloor\}`$. For a set $`V`$ of at most $`N`$ distinct positive integers put

```math
p_N(V)=\Pr_t(\|vt\|>1/N\text{ for all }v\in V)
```

at uniform time modulo one. An almost cover has $`p_N(V)\to0`$. A grid is $`b[L]`$ with integer step $`b>0`$. We study sets inside a translated progression $`A+g[L]`$, allowing arbitrary integer offset $`A`$ and positive integer step $`g`$. Neither has an upper bound. The length $`L`$ may exceed $`N`$ by a fixed positive power.

## 1. Covering theorems

Write $`d=\gcd(A,g)`$ and suppose

```math
B\subset A+g[N^{1+\xi}],\qquad
M=\max(B)/d,\quad a=g/d, \tag{1}
```

with $`M=0`$ for the empty set. There are absolute constants $`\xi,\eta,c>0`$, $`C\ge1`$ as follows.

**Theorem 1.** If $`V`$ almost covers and (1) holds for $`B\subset V`$ with at most $`\eta N`$ labels of $`V`$ outside $`B`$, then for every prescribed $`H_N\to\infty`$,

```math
\min_{b\ge1}p_N(V\cap b[NH_N])\to0. \tag{2}
```

In fact the hypothesis $`p_N(V)<c`$ suffices for all sufficiently large $`N`$ to give

```math
|B\cap b[CN]|>.51 N\quad\text{for some }b,\qquad
a\le C,\qquad M\le C N^{1+\xi}. \tag{3}
```

In particular, a translate whose step after division by $`d`$ tends to infinity has miss probability bounded below uniformly over its selections of at most $`N`$ labels.

**Theorem 2.** Suppose instead $`V=U\sqcup B`$, with (1) and $`U`$ tight in translated progressions. This means for every $`\epsilon>0`$ there is a fixed $`D`$ such that eventually all but $`\epsilon N`$ labels of $`U`$ are in at most $`D`$ translated progressions of length $`DN`$, with any offsets and steps. Then almost coverage implies (2). If

```math
\max\{a,M/N^{1+\xi}\}\longrightarrow\infty,
```

then $`U`$ alone suffices in (2).

Theorem 1 also follows from earlier results. Apply the [translated progression theorem](../planar-moments/README.md#1-a-deletion-theorem) with exponent $`1/50`$ to $`B/d`$. For sufficiently small $`\xi`$ and sufficiently small miss this gives $`M\le 2N^{1+1/50}`$. The [single grid theorem for bounded reduced maximum](../mixed-subcover/README.md#1-the-theorem) and the [common-start bound](../uniform-turnover/transfer.md) then give a grid containing more than $`.51N`$ members of $`B`$, so [the last step of our proof](cover.md#4-grids-in-the-original-progression) applies. Here we prove the extension to arbitrary tight supplements in Theorem 2 using the quantitative estimate below.

The [covering proof](cover.md) uses a one-sided version of the [shortened interval criterion](../raw-common/README.md). We include [the sign and conditioning checks](criterion.md). The results concern almost coverage. They leave open unrestricted almost covers and the Lonely Runner Conjecture.

## 2. A comparison on three lists

Normalize $`\gcd(A,g)=1`$. Take three lists $`V_i`$ of distinct positive integer labels in $`A+g[N^{1+\xi}]`$. They may overlap. Put $`M=\max\bigcup_i V_i`$ and assume

```math
M\ge N^{1+1/50}. \tag{4}
```

Use centered tests $`|N(vt-n)|\le r_{i,v}`$ with $`0\le r_{i,v}\le K`$. Give each ordered triple a measurable periodic score in $`[0,1]`$ supported on simultaneous hits at three distinct rational centers $`n/v`$ in the common real lift. At any time and fixed labels in any two positions require that the sum over the third label be at most $`K_1`$. The comparison mean is

```math
\Pi=\prod_{i=1}^3\frac2N\sum_{v\in V_i}r_{i,v}.
```

Write $`S`$ for the total score.

**Theorem 3.** The same absolute $`\xi>0`$ can be chosen so that for all sufficiently large $`N`$, if $`|V_i|\le N^{1+\xi}`$, $`K,K_1\le N^\xi`$, the part $`S_{\mathrm{off}}`$ restricted to triples with the three points $`(v_i,n_i)`$ noncollinear satisfies

```math
\mathbb E S_{\mathrm{off}}\le\Pi+N^{-\xi}. \tag{5}
```

There is no energy hypothesis in (5). In particular if $`|V_i|=O(N)`$, $`K,K_1`$ are fixed and at least one list is sparse, then

```math
\mathbb E S\le\Pi+o(1). \tag{6}
```

Here sparse means additive energy $`o(N^3)`$, counting ordered equal pair sums. Indeed [the affine triple theorem](../affine-triples/README.md#2-three-simultaneous-returns) at vector $`(1,1,1)`$ removes the collinear occurrences, scaling the scores by a fixed factor to give pair cap one.

## 3. Proof and checks

1. [Geometry](geometry.md) writes the noncollinear contribution in terms of a periodic density sampled at an inverse residue. Its uniform average costs at most the product mean after smoothing.
2. [High speeds](high.md) treats $`M\ge N^{1.97}`$ by a matrix norm bound for phases involving inverses.
3. [Intermediate speeds](intermediate.md) converts the other range to sums against multiplicative characters. A weight on one of the three positions stays fixed as the modulus varies.
4. [Character estimates](characters.md) finish (5) by combining two fourth moments. One counts collisions among products of small fractions. The other uses the spacing of reduced fractions after squaring the sum on the fixed list.
5. [A one-sided criterion](criterion.md) and [the coverage argument](cover.md) prove Theorems 1 and 2.

Use Python 3.10 or later with assertions enabled for the [finite checks](checks.md).

~~~sh
python3 -IB check.py
~~~

The asymptotic proofs require separate review.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
