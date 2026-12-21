# Fast speeds in sparse covers with progression components

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

Above exponent eight thirds, a power saving on additive energy gives a positive miss probability at one scale with small pair gcds. We allow a further family of speeds in progressions for which the energy saving can tend to zero in exponent. If the miss probability is small, many speeds in this family must be fast, and many of the fast speeds must be in a single rational plane.

## 1. Statement

Take $`N\to\infty`$, $`|V|\le N`$ distinct positive integer speeds, and write $`V=G\sqcup W`$. Assume uniformly

```math
v=N^{\mu+o(1)},\qquad (v,v')\le N^{o(1)}
  \quad(v,v'\in V,\ v\ne v')
```

for a fixed finite $`\mu>8/3`$, with parentheses denoting greatest common divisor. One common divisor may first be removed. Use the additive energy $`E(S)=\#\{a+b=c+d:\ a,b,c,d\in S\}`$. Suppose

```math
E(W)\le N^{3-\kappa},\qquad E(G)=o(N^3)
```

for a fixed $`\kappa>0`$. Assume $`G`$ lies in a union of $`N^{o(1)}`$ generalized arithmetic progressions, each of bounded rank and volume at most $`N^{1+o(1)}`$ uniformly. These may be translated and need not be proper. Each is a set of integers

```math
h+\sum_{i=1}^r b_i[0,L_i],\qquad
\prod_{i=1}^r(1+L_i)\le N^{1+o(1)}
```

with integer coefficients and integer index intervals.

Give each label a target arc $`A_v`$ of length $`m_v`$, with $`\sum_v m_v\le2`$. For $`v\in G`$ require centered arcs with $`m_v=O(1/N)`$. For $`v\in W`$ allow any positions and $`m_v\le N^{-1+o(1)}`$ uniformly. Use uniform time modulo one and write

```math
p_N=\Pr(vt\notin A_v\text{ for every }v),\qquad
F(t)=\sum_v\min(vt,m_v)\quad(t\ge0).
```

**Theorem.** Suppose $`\limsup p_N\le10^{-16}`$. Eventually there is a least $`\tau>0`$ with $`F(\tau)=1/3`$. Call a speed in $`G`$ fast if

```math
v\tau>m_v+10^{-10}/N. \tag{5}
```

There are $`\gg N`$ fast speeds. Moreover $`\gg N`$ of them lie on a single [rational plane](../rational-planes/README.md#1-planar-data).

Explicitly, one can choose parameters

```math
1\le I\le J,\quad IJ=N^{1+o(1)},\qquad
g_*,A,B\in\mathbb Z_{>0},\quad (A,B)=1,\quad
N^\epsilon\le\max(AI,BJ)/N\le N^{O(1)}
```

with $`g_*`$ polynomially bounded and $`\epsilon>0`$ fixed. The stated speeds have representations

```math
v=g_*(A i_v+B j_v),\qquad |i_v|\le I,\quad |j_v|\le J
```

by rational pairs of individual common denominator at most $`N^{o(1)}`$. As usual the implicit lower constants are for the given sequence.

For instance, at the original radius $`1/N`$ suppose there is $`M>0`$ such that all but $`o(N)`$ speeds in $`G`$ are at most $`M`$ and

```math
\frac1N\sum_{v\in V}\min(1,v/M)\ \ge\ \frac16.
```

Then $`\liminf p_N>10^{-16}`$. Indeed $`F(2/(NM))\ge1/3`$, precluding (5) on the required scale on any contrary subsequence. In particular the conclusion holds if $`|V|\ge N/2`$ and the speeds in $`G`$ are at most three times the least speed in $`V`$. The first conclusion on the number of fast speeds, hence also this example, does not require the rational plane result.

## 2. Argument

* [Third moments](moments.md) gives exact mixed cubic estimates using the [additive count](../additive-fibers/README.md). We keep a filtered field for $`W`$ as in the [mesh test](../mesh-prices/README.md).
* [Three progression labels](levels.md) bounds scores on $`G`$ using centered boxes and a separate test for nonzero levels touching fast speeds.
* [Endpoint counts](endpoints.md) uses the fact that the two endpoint arcs at a label in $`G`$ overlap up to a small error unless (5) holds. A second observable counts pairs of hits where a final hit had already arrived when an initial one left.
* [Quadratic tests](prices.md) supplies inequalities for nonnegative integer counts using sampling without replacement to treat arbitrarily large counts. [Comparison](comparison.md) applies them and extracts the fast labels.

The result leaves open unrestricted velocity distributions in the progression components and the general single-grid question.

## 3. Check

Run with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check.py
```

The [check](check.py) reads [the integers](patterns.txt) and verifies the full range of the numerical inequalities. It needs no optimization software. The limiting arguments require separate proof review.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
