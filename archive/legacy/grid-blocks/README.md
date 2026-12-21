# One almost-covering grid without pairwise separation of the steps

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

We give two sufficient conditions for a Lonely Runner almost cover to contain an almost cover on one short grid. The first allows an increasing number of starting grids, with no lower bound on the ratio heights of pairs of steps. The second uses just a neighborhood count and a triangle count on the speeds.

Let $`V`$ consist of at most $`N`$ distinct positive integers. Write

```math
\begin{aligned}
  p_N(V)&=\Pr_t(\|vt\|>1/N\ \text{for all }v\in V),\\
  H(v,w)&=\max(v,w)/\gcd(v,w),\\
  g[L]&=\{gj: j\in\mathbb Z,\ 1\le j\le L\}.
\end{aligned}
```

Here $`t`$ is uniform modulo one, the norm is distance to the nearest integer, and steps are positive integers. An almost cover has $`p_N(V)\to0`$. All sublists keep the parameter $`N`$. There is no bound on the original speeds.

## 1. Results

Fix $`0<\eta<1`$. For some $`\xi>0`$ depending only on $`\eta`$, either of the following two theorems gives the conclusion

```math
\boxed{\displaystyle
  p_N(V)\to0\quad\Longrightarrow\quad
  \min_{g\ge1}p_N(V\cap g[N H_N])\to0
  \quad\text{for every prescribed }H_N\to\infty.}
```

**Theorem 1 (grids).** Assume all but $`\xi N`$ labels are in the union of at most $`N^\xi`$ grids $`a_i[N^{1+\xi}]`$. For every three distinct steps divide by their common gcd and sort the resulting integers as $`x\ge y\ge z`$. Require at least one of

```math
\begin{gathered}
x\le N^{1-\eta},\qquad x\ge N^{1+\eta},\qquad x\ge N^\eta y,
  \qquad\text{or}\\
\max\{\gcd(x,y),\gcd(x,z),\gcd(y,z)\}\ge N^\eta.
\end{gathered}
```

For example the conclusion holds when every step is at most $`N^{1-\eta}`$ after removing one common factor. In the limit case with $`\xi=o(1)`$, the step configuration left untreated on subsequences has

```math
x=N^{1+o(1)},\quad y=N^{1+o(1)},\qquad
\gcd(x,y),\gcd(x,z),\gcd(y,z)\le N^{o(1)}.
```

**Theorem 2 (speed pairs).** Assume both of the following on $`V`$.

1. All but at most $`\xi N`$ speeds have at least $`N^{1-\xi}`$ other speeds $`w`$ with $`H(v,w)\le N^{1+\xi}`$.
2. At most $`\xi N^3`$ unordered triples have all three pair heights in $`[N^{2-\eta},N^{2+\eta}]`$.

Thus a failure for almost covers rich in neighbors of nearly linear height would require a positive density of triangles at nearly quadratic pair height. Having only a small number of such triangles suffices even when the corresponding pairs are plentiful.

Both results hold with a single choice of grid working simultaneously for all almost-covering sublists of $`V`$. The implicit constants are ineffective. The starting assumptions do not follow here from almost coverage. The general single-grid problem and the Lonely Runner Conjecture remain open.

## 2. A reduction for arbitrary speeds

The main point of the proof applies even without either starting hypothesis. After taking the [polynomial-height sublist](../fixed-height/README.md) and separating progressions from the sparse list, it suffices to control cubic scores on triples for which **every** pair has reduced height above $`N^{1+\delta}`$, for each fixed $`\delta>0`$. The comparison is with the product of three single means on the enclosing rectangle. See [the exact tests](scores.md#1-lists-and-measures) and [the reduction](cover.md#1-what-is-needed-at-arbitrary-heights). The two tests concern three sparse winners, and two sparse winners with an arbitrary selection in a structural box. We do not prove these tests for unrestricted lists.

1. [A law with one small pair](law.md) finds a positive probability of all three labels in the same grid of length $`N^{1+o(1)}`$. It uses tests on divisibility and relative sizes.
2. [Localization](local.md) selects disjoint blocks where these grids can matter, and uses the law to bound what is left after removing their cubes.
3. [Cubic estimates](scores.md) prove the divisibility and relative-size tests and bound the contribution within each block by [the single-grid estimates](../relative-grid/README.md). This yields the two moments needed by the covering argument.
4. [Verifying the large-pair test](steps.md) treats the starting grids, using [mixing below the linear step scale](../triangle-lifts/README.md) and [the plane count above it](../high-steps/planes.md). Sparse roles keep the original election across all groups.
5. [Passing to the cover](cover.md) checks the structural presentations and the simultaneous conclusion. [The speed-pair criterion](intrinsic.md) obtains the starting grids from neighborhoods and uses triangle removal for the exceptional products.

The new arguments allow steps of bounded mutual ratio in an unbounded family. The earlier [separated-step theorem](../step-separation/README.md) also gives conclusions on individual assigned groups under separation. Without separation a single set of labels could be split between many overlapping grids.

## 3. Finite checks

Run [the finite checks](check.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check.py
```

They test the merging of overlapping grids, softening of divisibility conditions, election losses, the height comparison for speed pairs, rational anchors and triangle deletion. The limit arguments and analytic inputs are separate from these checks.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
