# Short relations and concentration on grids

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

Suppose a list of integer speeds is distributed over many grids. We relate additive energy of the list to the heights of the step ratios. For almost covers this gives a bound on the number of pairs of height at most $`N^{2+\epsilon}`$ and a positive proportion on one grid of length $`N^{3+\epsilon}`$ in a range of exponents. With fewer starting grids and a separation condition we can obtain a single grid that still almost covers.

## 1. Statements

Use $`a[L]=\{aj:1\le j\le L,\ j\in\mathbb Z\}`$ for a positive integer step $`a`$. Let $`V`$ be a set of at most $`N`$ distinct positive integers. A grid assignment places each assigned element on one grid containing it. At exponent $`0\le\rho<1`$ assume the bounds

```math
\#\{\text{grids}\}\le N^{\rho+o(1)},\qquad
\max\{\text{lengths}\}\le N^{1-\rho+o(1)}.
\tag{1}
```

These bounds are uniform over the family. There is no bound on the steps.

**Theorem 1 (energy).** For fixed $`0<\rho<1`$, if the elements assigned in (1) have additive energy $`N^{3-o(1)}`$, at least $`N^{1-o(1)}`$ of them lie on a single grid $`g[N^{1+o(1)}]`$. Additive energy counts ordered solutions to $`v_1+v_2=v_3+v_4`$.

Write $`p_N(V)=\Pr(\|vt\|>1/N\text{ for all }v\in V)`$ at uniform time modulo one, where the norm is distance to the nearest integer. An almost cover satisfies $`p_N(V)\to0`$.

**Theorem 2 (almost covers).** There is an absolute $`\xi>0`$ with the following property. Let $`0\le\rho\le2/3+\xi`$ be fixed. Suppose that $`V`$ almost covers and all but $`o(N)`$ elements have an assignment as in (1). For every fixed $`\epsilon>0`$ we have both

```math
\begin{aligned}
  \#\{(v,w)\in V^2:\max(v,w)/\gcd(v,w)\le N^{2+\epsilon}\}
  &\gg N^2,\\
  \max_{g\ge1}|V\cap g[N^{3+\epsilon}]|&\gg N.
\end{aligned}
```

No energy hypothesis is imposed. The implicit constants are positive in the limit, and the proof is ineffective. For comparison the [general pair bound](../return-pairs/README.md) and [general grid bound](../positive-grid/README.md) give exponents strictly below $`2.702`$ and $`3.702`$ without the assignment hypothesis.

**Theorem 3 (an almost-covering grid).** Fix $`\delta>0`$. For a sufficiently small $`\xi>0`$ depending on $`\delta`$, take at most $`N^\xi`$ grids of length at most $`N^{1+\xi}`$, with pairwise step ratios of reduced height at least $`N^\delta`$. For any three different indices let $`x\ge y\ge z`$ be their steps divided by their common gcd. Assume at least one of

```math
x\le N^{2/3+\xi},\quad x\ge N^{1+\delta},\quad
x\ge N^\delta y,\quad
\max(\gcd(x,y),\gcd(x,z),\gcd(y,z))\ge N^\delta.
```

If an almost cover lies in the union of these grids up to $`\xi N`$ exceptions, then for every $`H_N\to\infty`$,

```math
\min_{g\ge1}p_N(V\cap g[N H_N])\to0.
```

See [the full statement](extension.md#1-statement) for the simultaneous choice, the bounded-count case and a conclusion on individual groups. The parameter in Theorem 3 can be chosen independently of the one in Theorem 2.

## 2. Proof guide

* [Many rich steps](dilates.md) puts many dense sections of a set of small doubling on one rational grid after small individual dilations. This proves Theorem 1. The same argument gives a [power saving for short relations](relations.md) at and just beyond the exponent $`2/3`$.
* [Three-grid Fourier coefficients](planes.md) bound scores with a large common reduced height, assuming also pair separation. A [positive approximation in mean square](positive.md) for an election allows the large-triple calculation even in the presence of smaller pairs. It uses the [Ramanujan large sieve](../ramanujan-shells/README.md).
* [The covering argument](covering.md) combines the large-triple calculation and a divisibility test with an excess in a capped third moment. This proves Theorem 2.
* [The single-grid argument](extension.md) uses the Fourier bound and [the estimate through two thirds](../commuting-lifts/README.md) to enlarge the range of the [separated-step theorem](../step-separation/README.md).

## 3. A shorter grid with a subpower loss

Under the hypotheses of Theorem 2 there is also one grid of length $`N^{2+o(1)}`$ containing at least $`N^{1-o(1)}`$ elements. Indeed [restrict to a polynomially bounded sublist after division](../fixed-height/README.md) as in [the proof](covering.md#1-sublists-and-pair-pruning), retaining almost coverage and the assignment bounds. By the pair assertion with $`\epsilon`$ going to zero sufficiently slowly, one element $`v`$ has $`N^{1-o(1)}`$ neighbors of reduced pair height at most $`N^{2+o(1)}`$. There are only $`N^{o(1)}`$ possibilities for $`\gcd(v,w)`$. One such value gives the grid, which we then scale back.

These results do not show that any assignment of the form (1) exists for a general almost cover. Whether the conclusion of Theorem 3 holds without a starting configuration hypothesis remains open here.

## 4. Finite checks

Run [the checks](check.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check.py
```

The script tests the integral plane count, changes of step under divisor restrictions, the positive divisor expansion, the covariance identity and simultaneous divisibility losses. The analytic bounds are separate arguments.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
