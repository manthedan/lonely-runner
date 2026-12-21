# A sharp grid exponent from one pair of simultaneous hits

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

For integers $`x,y,g\ge1`$ and real $`L>0`$ write

```math
H(x,y)=\frac{\max(x,y)}{\gcd(x,y)},\qquad
g[L]=\{gn: n\in\mathbb Z,\ 1\le n\le L\}.
```

We ask what one pair of height at most $`N^{b+o(1)}`$ tells us about the three speeds in a cubic moment. For the laws below, **each position lies with positive probability on a fixed grid of length $`N^{b+o(1)}`$**. In fact the three conclusions hold on the same event. The cost $`2b-1+\epsilon`$ in the [general entropy estimate](../positive-grid/entropy.md) can thus be avoided for these laws. The result at $`b=1`$ already follows from the [short-grid argument](../grid-blocks/law.md).

## 1. The hypotheses

Let $`N\to\infty`$. Fix $`C,K,b\ge1`$. A probability law on $`(X_1,X_2,X_3)`$ uses lists $`V_i\subset[1,N^C]`$ of at most $`KN`$ distinct positive integers. Suppose every pair atom is at most $`K/N^2`$. We assume

```math
H(X_1,X_2)\le N^{b+o(1)}
  \quad\text{with probability tending to one}. \tag{1}
```

The distinguished pair can be any fixed pair. For positive integers $`M_N`$ with $`(\log\log N)\log M_N=o(\log N)`$ put $`G^-=G/\gcd(G,M_N)`$. Require for all permutations $`i,j,k`$ of the positions

```math
\begin{aligned}
  \sup_{1\le G\le N^{2C}}
  \Pr(G^-\nmid X_i,\ G\mid X_j,\ G\mid X_k)&=o(1),\\
  \sup_{B>0}\Pr(X_i>N^\delta B,\ X_j,X_k\le B)&=o_\delta(1)
    \qquad(\delta>0\text{ fixed}).
\end{aligned} \tag{2}
```

The first supremum uses integers. Additionally assume one of the following.

* **Winners.** Use a list $`V`$ of at most $`KN`$ distinct positive integer speeds containing the three lists. At uniform time $`t`$ modulo one consider the hits $`|vt-n|\le R/N`$, $`n\in\mathbb Z`$, for a fixed $`R>0`$. Elect the least speed at every center $`n/v`$ using all of $`V`$. For every set $`A`$ of triples of labels require

```math
\Pr((X_1,X_2,X_3)\in A)\le
  K\Pr_t(\text{some ordered triple of winners at distinct centers has labels in }A).
\tag{3}
```

* **Box.** Some $`V_i`$ is contained in the values of $`v_0+\sum_{\ell=1}^r c_\ell j_\ell`$ with integer coefficients on a box $`|j_\ell|\le L_\ell`$ of integer indices, in fixed positive dimension, with $`\min L_\ell\to\infty`$ and $`\prod L_\ell=O(N)`$. We need no time assumption in this case.

These assumptions allow conditioning on events of probability bounded below, with a change of the constants. Thus if (1) holds with probability bounded below for **some pair** we may first condition and select the pair.

## 2. The theorem

**Theorem 1.** After passage to a subsequence one of the following holds.

1. There are positive integers $`g=g_N`$ with

```math
\Pr(X_1,X_2,X_3\in g[N^{b+o(1)}])\gg1. \tag{4}
```

2. For a fixed $`\delta>0`$ there are positive integers $`g_i=g_{i,N}`$ with

```math
\Pr(X_i\in g_i[N^{b-\delta}]\text{ for all }i)\gg1. \tag{5}
```

In the box case (4) always holds on a subsequence. The theorem applies starting on every subsequence. Thus for every fixed $`\epsilon>0`$ the three positions admit simultaneous grids of length $`N^{b+\epsilon}`$ with probability bounded below on the whole sequence. Indeed, otherwise the supremum of this probability would tend to zero on a subsequence, contradicting the theorem there. At length $`N^{b+o(1)}`$ the assertion is subsequential. Every indicated grid contains $`\gg N`$ labels of its role by the pair bound.

The [application to scores](scores.md) gives a reduction for the cubic estimates in the single-grid problem. It suffices to test products of grids at the claimed exponent. This does not prove that a general almost cover has such a low pair carrying excess mass or that its labels on a grid of this length almost cover.

## 3. Proof and checks

1. [Divisor tests](tests.md) uses the exclusion of [dependent triangles](../panel-completion/README.md) to get a bounded number of approximations to joint divisibility tests at any fixed precision. The box alternative is elementary.
2. [Common factors](factors.md) gives a dichotomy after resampling two positions while keeping one. A nonconstant common factor can yield a strict gain in that position. In the other case the conditional densities of two marked labels force an atom.
3. [Extracting grids](grids.md) passes from approximate logarithmic factors to exact divisibility by a fixed integer, proving the theorem.
4. [Examples](examples.md) gives sharpness of the exponent for winner laws and an obstruction to insisting on (4) in an abstract version using only compactness of the divisor tests.

Run the exact checks with Python 3.10 or later and assertions enabled. They cover finite incidence tables, resampling, prime-power losses and the examples. The proofs do not rely on these finite ranges.

```sh
python3 -IB check_factors.py
python3 -IB check_examples.py
```

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
