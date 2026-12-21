# Simultaneous hits at distinct centers

[Main results and proof index](README.md)

## 1. The two bounds on completions

Use the labels and records of Theorem 1. For each record let a nonnegative measurable periodic score $`S(t)`$ be supported on hits at three pairwise distinct centers, with

```math
|x_i t-n_i|\le K/N,\qquad \sum_i a_i n_i=0,
```

for fixed $`K\ge1`$. Use a common real lift of the time. Suppose that at each time, through any fixed pair of labels in different roles, the score summed over all completions including the choices of relation is at most $`K`$. Then the weights $`N^2\int_0^1 S(t)\,dt`$ satisfy (1) and the individual bound up to fixed factors.

Indeed [primitive congruences at a pair](../xi/test.md#1-uniform-upper-bound) bound by $`8K^2/d`$ the scaled probability of a fixed primitive congruence in the two hit numerators modulo $`d`$, restricted to distinct centers. We may use an interval of $`d`$ complete time periods for necessary congruences, since the equations on the speeds ensure those on the hit numerators for every lift.

At fixed $`x_j,x_k`$, put $`g=\gcd(x_j,x_k)`$. For $`d\mid C_i`$ we have

```math
(x_j/g)n_k-(x_k/g)n_j\equiv0\pmod d.
```

Indeed if $`G`$ is the triple gcd, then $`(v/G)\times n`$ is an integral multiple of $`a`$, where $`v=(x_1,x_2,x_3)`$. Its $`i`$-th entry equals the left side up to sign times $`g/G=u_i`$. The congruence is primitive independently of the record.

For $`a_j/a_k=b/c`$ in lowest terms and $`d\mid a_i`$ we have $`bn_j+cn_k\equiv0\bmod d`$ by primitivity of $`a`$ and the numerator equation. This too is a fixed primitive congruence. The score cap proves both assertions as in [the fixed-slope bound](../xi/test.md#2-a-fixed-slope-and-the-vector-bound). The proof allows multiple relations on one triple because the necessary congruences use only the two fixed labels and, in the second estimate, their fixed coefficient ratio. Taking $`d=h`$ at an index with $`|a_i|=h`$ gives the individual bound.

## 2. Failure of one almost-covering grid

For at most $`N`$ distinct positive integer speeds $`V`$ use

```math
p_N(V)=\Pr_{t\bmod1}(\|vt\|>1/N\text{ for all }v\in V).
```

A failure of the proposed grid conclusion means $`p_N(V)\to0`$ but for some $`L_N\to\infty`$,

```math
\min_{g\ge1}p_N(V\cap g[NL_N])\not\longrightarrow0,
  \quad [b]=\{1,\ldots,\lfloor b\rfloor\}
```

with integer $`g`$.

On the resulting subsequence of [the two ranges theorem](../critical-triples/README.md#1-statement), take the weighted records there after the common division to polynomial labels. They satisfy the hypotheses of both our theorems, after constant normalization if necessary. Indeed the two ranges both have the required lower and polynomial upper bounds for $`h`$. The score representation and §1 give both caps. A common division by $`g_0`$ preserves the equations on the labels, the pair heights and all $`u_i`$. For the score argument one can also average over the lifts of the new time $`g_0 t\bmod 1`$, as the extensions of the numerator equations differ only by multiples of the divided speed row. Distinct hit centers cannot merge under this division, since their actual differences on a common lift have absolute values at most $`2K/(g_0N)<1/g_0`$.

In particular the [integer span conclusion](span.md) applies on a subset retaining $`\gg N^2`$ weight. For any prescribed lists as in Theorem 1 we may also discard $`o(N^2)`$ weight to exclude every realization of (2). This includes the following individual strengthening for some absolute $`\zeta>0`$.

**Corollary.** One may additionally require in either range that no retained normal $`a`$ has a nonzero integer vector $`b`$ satisfying

```math
a\cdot b=0,\qquad \|b\|_\infty\le h^\zeta.
```

Zero entries of $`b`$ are allowed.

Use $`\zeta=\xi/2`$ and the list $`0,1,-1,2,-2,\ldots`$ at each label in the additive group of the rationals. The required entries lie in the permitted initial segments for large $`h`$. If the ratios $`b_i/x_i`$ were all equal, the pair heights would be at most $`h^\zeta`$, contradicting their lower bound $`>N^{1+\delta}`$ since $`h\le N^{1+o(1)}`$ or smaller. Every other assignment satisfying the equation has all its determinants nonzero and hence of infinite order. Theorem 1 gives the discard. As usual the corollary is a restriction on records carrying positive total weight. It does not eliminate either range of records.
