# One almost cover from many grids of arbitrary steps

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

A list of at most $`N`$ integer speeds almost covers if the probability that some speed returns within $`1/N`$ of the start tends to one. We prove that if the speeds come from a small power of $`N`$ grids of slightly superlinear length, **one grid still almost covers**. The steps can be arbitrarily large and have arbitrary common factors.

We also give a criterion using the original speeds alone. It suffices to look at the times covered by speeds with many neighbors of small reduced ratio height. This leads to equivalent tests using the contributions of individual speeds to the third moment and the number of short integer relations through a specified speed.

## 1. Statement

Let $`V`$ consist of at most $`N`$ distinct positive integers. For any $`U\subseteq V`$ write

```math
\begin{aligned}
  X_U(t)&=\#\{v\in U:\|vt\|\le1/N\},\qquad
    p_N(U)=\Pr_t(X_U(t)=0),\\
  H(v,w)&=\max(v,w)/\gcd(v,w),\qquad
    g[L]=\{gj:1\le j\le L,\ j\in\mathbb Z\}.
\end{aligned}
```

Time is uniform on the circle, $`\|\cdot\|`$ denotes distance to the nearest integer and all steps are positive integers. The parameter $`N`$ stays fixed when taking sublists.

**Theorem 1.** There is an absolute $`\xi>0`$ such that either of the following initial conditions suffices.

* All but $`\xi N`$ speeds lie in a union of at most $`N^\xi`$ grids of length $`N^{1+\xi}`$.
* All but $`\xi N`$ speeds have at least $`N^{1-\xi}`$ neighbors in $`V`$ with $`H(v,w)\le N^{1+\xi}`$, counting distinct other speeds.

If $`p_N(V)\to0`$, then for **every** prescribed $`H_N\to\infty`$,

```math
\boxed{\displaystyle \min_{g\ge1}p_N\big(V\cap g[N H_N]\big)\longrightarrow0.}
  \tag{1}
```

There is a single choice of the grid working simultaneously for all almost-covering sublists of $`V`$. Equivalently for the main conclusion, at every fixed target miss probability one can take length $`C N`$ for a constant depending on the target, provided the initial miss probability is sufficiently small and $`N`$ sufficiently large.

The [previous step argument](../grid-blocks/README.md) imposed a restriction on triples of steps or on the number of triangles of speed pairs of nearly quadratic height. We remove both restrictions using [mixing at the linear step scale](../endpoint-lifts/README.md). The constants are ineffective. We do not prove that an unrestricted almost cover must satisfy either initial condition, and (1) does not by itself settle the Lonely Runner Conjecture.

## 2. A criterion in measure

For any $`V`$ define

```math
D_\xi(V)=\{v\in V:\#\{w\in V\setminus\{v\}:H(v,w)\le N^{1+\xi}\}
  \ge N^{1-\xi}\}.
```

**Theorem 2.** There are absolute constants $`\xi,c,C_0>0`$, the same $`\xi`$ as in Theorem 1, such that for all sufficiently large $`N`$ the following holds. Let $`F`$ be any one of

1. $`D_\xi(V)`$,
2. the intersection of $`V`$ with a union of at most $`N^\xi`$ grids of length $`N^{1+\xi}`$,
3. the intersection of $`V`$ with a union of at most $`N^\xi`$ sets $`\{v:H(v,a)\le N^{1+\xi}\}`$ for arbitrary positive integer anchors $`a`$.

Then

```math
p_N(F)<c\quad\Longrightarrow\quad
|F\cap g[C_0 N]|>.51N\quad\text{for some }g.
\tag{2}
```

Consequently on an almost cover it suffices that such an $`F`$ has miss probability below the **fixed** threshold $`c`$ eventually. There is no bound required on the number of labels outside $`F`$. In particular, on every sequence of almost covers, (1) for all $`H_N\to\infty`$ is equivalent to

```math
\limsup_N p_N(D_\xi(V))<c,
```

and in this case $`p_N(D_\xi(V))\to0`$. The same equivalence holds with [the individual moment and short relation tests](tests.md).

## 3. Proof of the grid assertion in (2)

First suppose $`A`$ is an almost cover on $`N^{o(1)}`$ grids of length $`N^{1+o(1)}`$, with no restriction on the steps. We prove (1) for $`A`$.

By the [polynomial height reduction](../fixed-height/README.md) pass to a sublist still almost covering in $`G_0[N^C]`$ with $`C`$ absolute. Divide by $`G_0`$. Every initial step $`a`$ becomes $`a/\gcd(a,G_0)`$, since the old indices must be multiples of $`G_0/\gcd(a,G_0)`$. The new indices are no larger than the old ones. Omit empty grids and combine equal steps. Thus all surviving steps are polynomially bounded and the number and length bounds persist.

We use the [reduction to two cubic estimates](../grid-blocks/cover.md#1-what-is-needed-at-arbitrary-heights). The two settings are the [sparse and mixed scores](../grid-blocks/scores.md#1-lists-and-measures). In the first, all three roles use subsets of the assigned list. In the second, fixed dilations of the sparse speeds can be absorbed into their indices. The remaining role, an enlarged raw box of a fixed progression layer, lies on a single grid of length $`N^{1+o(1)}`$ by [the presentation argument](../grid-blocks/cover.md#2-fixed-presentations-in-the-many-grid-problem). That argument needs no assumption on triples of steps to place the raw box on a grid. Its final comparison with an original step is unnecessary here.

In both cases [the endpoint application](../endpoint-lifts/README.md#3-application-to-the-large-pair-test) supplies the required large-pair test. To summarize the ranges, fix a power margin on all three speed pair heights above $`N`$. The step pairs then have reduced heights above a fixed power of $`N`$. After common division of the three steps, products with a relatively large pair gcd or an isolated largest step are handled by [projection and separation in speed](../grid-blocks/steps.md#3-separable-products). For the rest the two largest steps are comparable up to subpowers, and all pair gcds are subpower. If the largest step is away from exponent one the [two earlier mixing estimates](../grid-blocks/steps.md#2-the-two-mixing-ranges) apply. The remaining case has largest step $`N^{1+o(1)}`$. Its [product estimate](../endpoint-lifts/README.md#1-product-upper-bound) is summed over the whole family of disjoint products. This avoids multiplying an unspecified vanishing error by the number of grids.

The reduction now gives (1) on the divided sublist. Multiplying the resulting step by $`G_0`$ gives (1) on $`A`$, since integer dilation preserves uniform time.

## 4. Neighbors and uniform thresholds

The same limit conclusion holds if the labels of $`A`$ have $`H(v,a)\le N^{1+o(1)}`$ with at least one anchor in a list of $`N^{o(1)}`$ positive integers. Indeed make the same polynomial reduction. An anchor having a surviving neighbor $`G_0 y`$ can be written $`a/G_0=u/d`$ in lowest terms. We have

```math
\frac{\max(u,d y)}{\gcd(u,y)}
  = H(a,G_0y)\le N^{1+o(1)}.
```

In particular $`u\le N^{C+1+o(1)}`$. All these $`y`$ for one anchor belong to grids of step $`\gcd(u,y)`$ and length $`N^{1+o(1)}`$. There are only $`N^{o(1)}`$ divisors of each $`u`$. This gives exactly the grid hypothesis just treated.

For $`\xi=\xi_N\to0`$, the degree list $`D_\xi(V)`$ satisfies this anchor hypothesis. For nonempty $`V`$ sample $`\lceil 3N^\xi\log N\rceil`$ anchors independently and uniformly from $`V`$. Missing the neighborhood of any one label in the degree list has probability at most $`N^{-3}`$. Some sample therefore works for all of them.

If no common constants in (2) with $`2\xi<c/2`$ work, take growing sizes with $`c=1/j`$, $`\xi=1/(5j)`$, $`C_0=j`$, and pass to a single type of $`F`$. This gives almost covers $`F`$ handled by the preceding limit conclusions. Use $`H_N=j`$ on this sequence. An almost cover on at most $`.51N`$ labels contradicts the [common-start measure bound](../uniform-turnover/transfer.md#1-a-common-comparison), proving (2).

## 5. The same grid for every sublist

Assume the conclusion of (2) with some $`F\subseteq V`$ and take a witnessing $`g`$. Put $`J=g[C_0N]`$.
Let $`k_N`$ be maximal with $`k_N!\le\sqrt{H_N}`$ for all sufficiently large $`N`$ and set
$`b_N=g/\gcd(g,k_N!)`$. For every $`U\subseteq V`$ write $`s=p_N(U\cap b_N[N H_N])`$. Then

```math
p_N(U)\ge \min\{.02s,\ s\exp(-.98/s)\}-o(1),
\tag{3}
```

uniformly, with the right side interpreted by continuity at zero.

Indeed use [divisor transfer with a height cutoff](../tight-divisor/strength.md#1-keeping-the-heavy-mass) on $`U`$ with $`W=U\cap J`$, divisor $`g`$, bound $`C_0 N g`$, admissible loss $`k_N!`$ and enlargement $`\sqrt{H_N}/C_0`$. Since $`|U\setminus W|\le |V\setminus J|<.49N`$, the outside mass is at most $`.98`$. The restricted labels are multiples of $`b_N`$ at most $`\sqrt{H_N}N g\le H_N N b_N`$. Their miss probability is at least $`s`$. Monotonicity gives (3), with uniformity by applying the argument along any sequence of sublists.

This proves the sufficiency claim of Theorem 2. For Theorem 1 observe that either initial condition gives $`p_N(F)\le p_N(V)+2\xi<c`$ eventually. The equivalent constant-length formulation follows by contradiction along a sequence with length multipliers tending to infinity and initial misses tending to zero.

Conversely, suppose (1) holds for every $`H_N\to\infty`$. Take $`H_N=\log N`$. The almost-covering grid sublist has more than $`.51N`$ labels eventually by the same common-start bound. Every pair there has reduced height at most $`N\log N`$. Thus every one of those labels lies in $`D_\xi(V)`$, proving the last assertion concerning that set.

## 6. Finite checks

Run [check.py](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

It tests the change of grid and anchor under common division, the height cutoff inclusion, and the local moment and short relation counts. The asymptotic implications use the proofs above and in [the tests on individual labels](tests.md).

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
