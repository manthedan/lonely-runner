# Wider intervals around rational multiples

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

We give a power improvement over the [covering obstruction for narrow intervals](../narrow-cover/README.md). The interval width as a fraction of the speed may exceed $`1/N`$ by a fixed power of $`N`$. The main new estimate averages phases involving modular inverses over intervals of integer labels. The argument uses a fourth moment of a finite matrix and accommodates arbitrary selections in each interval.

## 1. Covering results

Write $`[L]=\{1,\ldots,\lfloor L\rfloor\}`$. Let $`V`$ consist of at most $`N`$ distinct positive integers, and for uniform time modulo one put

```math
p_N(V)=\Pr_t(\|vt\|>1/N\text{ for every }v\in V).
```

Here $`\|\cdot\|`$ denotes distance to the nearest integer. An almost cover has $`p_N(V)\to0`$. For $`C\ge1`$ an integer and $`M,R>0`$ define

```math
\mathcal B_C(M,R)=\{v\in\mathbb Z_{>0}:
|v/M-a/b|\le R/N\text{ for some }a,b\in[C]\}.
```

Call the individual intervals bands. All heights are unrestricted.

**Theorem 1.** For each fixed $`C`$ there are $`c,\xi>0`$ such that for all sufficiently large $`N`$ and every $`M>0`$,

```math
V\subset\mathcal B_C(M,N^\xi)
  \quad\Longrightarrow\quad p_N(V)\ge c.
```

In particular this holds for $`[M,M+M/N^{1-\xi}]`$ alone. The constants are existential. In fact $`\xi`$ can be taken independent of $`C`$.

**Theorem 2.** Suppose $`V=U\sqcup B`$ is an almost cover. Let $`M=M_N>0`$, $`R=R_N\ge1`$, $`R=N^{o(1)}`$. Suppose for every $`\epsilon>0`$ there is a fixed $`C`$ such that for all large $`N`$,

* all but $`\epsilon N`$ labels of $`B`$ lie in $`\mathcal B_C(M,R)`$,
* all but $`\epsilon N`$ labels of $`U`$ lie in at most $`C`$ translated progressions $`h+g[CN]`$ with arbitrary integer offsets $`h`$ and positive integer steps $`g`$.

Then for every prescribed $`H_N\to\infty`$,

```math
\min_{g\ge1}p_N(U\cap g[N H_N])\to0. \tag{1}
```

This extends [the two conclusions for fixed relative width constants](../narrow-cover/README.md#1-results). We give the reduction to moments in [the covering argument](cover.md).

## 2. A raw third moment estimate

Take three lists $`V_i\subset\mathcal B_C(M,R)`$ each of $`O(N)`$ distinct positive integer labels. They can overlap. Use fixed $`C`$ and $`R=N^{o(1)}`$, $`R\ge1`$. Require that at least one list has additive energy $`o(N^3)`$, counting ordered quadruples with equal pair sums.

At $`v\in V_i`$ use a centered hit test

```math
|N(vt-n)|\le r_{i,v},\qquad 0\le r_{i,v}\le K
```

with fixed $`K`$. At each triple of labels use a measurable periodic score in $`[0,1]`$, supported on simultaneous hits at three different centers $`n/v`$ in a common real lift. At each time fixing any two positions and labels, the sum of scores through this pair is at most a fixed $`K_1`$. One need not elect winners at identical centers. Let $`S`$ be the total score.

**Theorem 3.** With no restriction on the heights,

```math
\mathbb E S\le
  \prod_{i=1}^3\left(\frac2N\sum_{v\in V_i}r_{i,v}\right)+o(1).
\tag{2}
```

**Theorem 4.** There is an absolute $`\xi>0`$ for which both Theorems 2 and 3 hold for $`1\le R\le N^\xi`$. The same $`\xi`$ works in Theorem 1 for all fixed $`C`$. This strengthening uses [the one-multiplier theorem](../one-multiplier/README.md#1-statement). The proofs with subpower $`R`$ are independent of that input.

## 3. Proof and checks

1. [Relations and divisibility](relations.md) removes a family of exact relations and gives an estimate for triples above the quadratic scale. The exceptional case has a large divisor shared by just two positions.
2. [The inverse matrix](matrix.md) proves an elementary norm bound and a consequence for varying label weights.
3. [The quadratic range](quadratic.md) makes an integral change of coordinates and uses that bound to estimate the nonconstant phases. The comparison is on exactly the triples in the range, with a power saving after smoothing.
4. [Combining the estimates](assembly.md) handles arbitrary heights. It uses the large shared divisor to find sublists on which to apply a projection estimate. Further sublists admit a small number of choices of denominators, so the power saving in the quadratic range suffices.
5. [The covering argument](cover.md) transfers the mixed moments and the grid conclusion.

6. [A fixed exponent](power.md) proves Theorem 4 by replacing the large-height divisor window estimate with a weighted relation bound.

Run the finite checks with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

The proof does not rely on the examples.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
