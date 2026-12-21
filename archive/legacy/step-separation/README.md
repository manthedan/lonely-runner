# An almost cover on one grid from many separated steps

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

Let $`V`$ consist of at most $`N`$ distinct positive integer speeds. Write $`p_N(V)`$ for the probability that $`\|vt\|>1/N`$ for every $`v\in V`$ at uniform time modulo one, using distance to the nearest integer. An almost cover has $`p_N(V)\to0`$. We keep $`N`$ unchanged on sublists. For a positive integer $`a`$ write $`a[L]=\{aj:1\le j\le L,\ j\in\mathbb Z\}`$.

## 1. The result

**Two grids.** There is an absolute $`\xi>0`$ such that if an almost cover lies, up to $`\xi N`$ exceptions, in

```math
a[N^{1+\xi}]\ \cup\ b[N^{1+\xi}],
```

then for **every** prescribed $`H_N\to\infty`$,

```math
\min_{g\ge1}p_N(V\cap g[N H_N])\longrightarrow0.
```

The steps $`a,b`$ are arbitrary positive integers depending on $`N`$. There is **no upper bound** on either step or on their ratio.

**Theorem for many grids.** Fix $`\delta>0`$. There is $`\xi=\xi(\delta)>0`$ for which the same conclusion holds for up to $`N^\xi`$ grids of length $`N^{1+\xi}`$, up to $`\xi N`$ exceptions, subject to the following two hypotheses on their steps $`a_i`$. First require

```math
\frac{\max(a_i,a_j)}{\gcd(a_i,a_j)}\ge N^\delta\qquad(i\ne j).
\tag{1}
```

For any three different indices, divide their steps by the common gcd of the three, and arrange the resulting integers as $`x\ge y\ge z`$. Require at least one of

```math
\begin{aligned}
  x&\ge N^\delta y,\\
  \max\{\gcd(x,y),\gcd(x,z),\gcd(y,z)\}&\ge N^\delta,\\
  x&\le N^{1/2+\xi}.
\end{aligned}
\tag{2}
```

If there are only $`o(N)`$ exceptions, give the remaining labels any disjoint assignment to these grids, writing $`V_i`$ for the group assigned to step $`a_i`$. Then one assigned group alone almost covers. More precisely,

```math
\min_i p_N(V_i)\longrightarrow0,\qquad
\min_{i,g\ge1}p_N(V_i\cap g[NH_N])\longrightarrow0,
\tag{3}
```

where the second minimum is over an assigned group and a positive integer step.

For example, the theorem applies to up to $`N^\xi`$ pairwise coprime steps in $`[N^\delta,N^{1/2+\xi}]`$. It also applies to a divisibility chain with successive ratios at least $`N^\delta`$, regardless of its total height. A common factor on all steps is immaterial. Pairwise separation matters for the assertion about the **assigned** groups, since one could split the labels of a single grid arbitrarily between identical steps.

**Bounded number of grids.** For at most $`K`$ grids with $`K`$ fixed, one may drop (1) and keep (2), taking $`\xi=\xi(K,\delta)>0`$. This gives the single-grid conclusion for $`V`$. In particular, at $`K=2`$ take $`\delta=1`$ since there is no triple to test. This implies the first assertion.

In all these conclusions for $`V`$, the new grid can be chosen canonically and simultaneously for every almost-covering sublist of $`V`$. The constants are ineffective. The argument leaves open the general problem for an arbitrary family of steps and the Lonely Runner Conjecture.

The proof combines [mixing on three narrow grids](../grid-fibers/README.md) including [the square-root case](../grid-lifts/README.md), [local estimates on one grid](../relative-grid/README.md) and the [covering argument for mixed lists](../mixed-subcover/README.md).

## 2. Reduction and conclusion

First prove the **limit case**, replacing $`\xi`$ everywhere by any positive quantity tending to zero. Thus we have at most $`N^{o(1)}`$ groups, length $`N^{1+o(1)}`$, only $`o(N)`$ exceptions and upper bound $`N^{1/2+o(1)}`$ in the third alternative of (2). The subpower bounds are uniform. Assume (1) for now.

Remove the exceptional labels at cost $`o(1)`$ by the union bound. By the [fixed-height theorem](../fixed-height/README.md) a sublist still almost covers after restriction to some $`G[N^C]`$ for an absolute $`C`$. Discard groups containing fewer than $`N/L_N`$ surviving labels, where $`L_N=N^{o(1)}`$ tends to infinity sufficiently fast compared to the number of groups. This costs $`o(1)`$. For each remaining group put

```math
d_i=G/\gcd(G,a_i),\qquad b_i=a_i/\gcd(G,a_i).
```

Every surviving index in that group is divisible by $`d_i`$, so $`d_i\le N^{o(1)}`$. Divide all labels by $`G`$, which preserves avoidance probabilities under uniform time dilation. They are now on grids with steps $`b_i\le N^C`$ and the same length bound. Conditions (1)–(2) persist with $`\delta`$ halved. Indeed $`G b_i=d_i a_i`$, and for any set of two or three indices multiplying each step by $`d_i`$ multiplies their gcd by a divisor of the product of those $`d_i`$. All the ratios, including a pair gcd divided by the triple gcd, change by at most subpower factors in either direction. The same holds for ordered sizes after sorting.

We work in this polynomially bounded normalization and again call the steps $`a_i`$. The proof on these lists has four parts.

1. [Decomposition](groups.md) makes the sparse and structured lists of the mixed covering argument, keeping each fixed structured presentation inside one step.
2. [Products on different steps](products.md) estimates triples except for the case of three identical indices.
3. [Putting the cubic estimates together](moments.md) verifies the two missing moment estimates of the [conditional argument at polynomial heights](../free-colors/README.md).
4. [The covering argument](conclusion.md) now produces a single grid carrying an almost cover at length $`NH_N`$ for every $`H_N\to\infty`$.

Multiplying this last step by $`G`$ carries the grid back to the original list. We can decrease $`H_N`$ first so that $`H_N=N^{o(1)}`$. A grid $`g[NH_N]`$ containing $`N^{1-o(1)}`$ labels from group $`i`$ has both $`g/\gcd(g,a_i)`$ and $`a_i/\gcd(g,a_i)`$ of subpower size, by counting its intersection with the assigned grid. This cannot hold for two groups by (1), since reduced ratio heights are submultiplicative. More explicitly, at most one intersection has size above $`N^{1-\delta/4}`$ for large $`N`$. All others together have $`o(N)`$ labels. This proves (3).

For the bounded-count limit case without (1), on any subsequence pass to fixed group count and take limits of the logarithms of the pair ratio heights divided by $`\log N`$, allowing infinity. Group together steps for which that limit is zero, an equivalence relation by submultiplicativity. Within each class divide the steps by their common gcd. Every resulting step is $`N^{o(1)}`$, since at a given step the quotient is the lcm of its finitely many numerators in reduced ratios with the other steps. Merge the class onto its gcd grid. The merged steps obey (1) for a sufficiently small fixed exponent, and preserve (2) with a possible decrease of the exponent by the same gcd comparison as above. The separated limit case on this subsequence proves the desired assertion.

## 3. Positive exponents and canonical grids

Fix either the separated hypothesis with $`\delta`$ fixed or the bounded-count version with $`K,\delta`$ fixed. There are positive constants $`\xi,c_0,C_0`$ and a threshold $`N_0`$ such that, for all lists satisfying the relevant hypothesis with that $`\xi`$, every sublist $`U\subseteq V`$ satisfies

```math
N\ge N_0,\quad p_N(U)<2c_0
  \quad\Longrightarrow\quad
\exists a\ge1:\quad |U\cap a[C_0 N]|>.51N.
```

Indeed the hypotheses, including the absolute allowance $`\xi N`$ of exceptions, pass to sublists. Otherwise take failures for $`\xi=1/j`$, $`2c_0=1/j`$, $`C_0=j`$ and $`N`$ increasing to infinity. The limit case with $`H_N=j`$ supplies a grid whose intersection with the sublist almost covers. This contradicts the [common-start measure bound](../uniform-turnover/transfer.md) for at most $`.51N`$ speeds.

Now use [the canonical grid argument](../mixed-subcover/README.md#3-a-single-exponent-and-canonical-grids) from its (3) onward. The display above is exactly its input, and the rest of that argument imposes no height assumption. For clarity put

```math
Q=\operatorname{lcm}\{q:|V\cap q\mathbb Z|>.51N\},\qquad
D=\lceil 50C_0\rceil!,\qquad b=Q/\gcd(Q,D)
```

with empty lcm one. The grid $`b[DC_0 N]`$ contains every witness $`a[C_0 N]`$. Indeed $`a\mid Q`$, and intersection in $`V`$ forces $`q/\gcd(a,q)\le50C_0`$ for each $`q`$, so $`Q\mid aD`$. Thus $`b\mid a`$ and $`a/b\le D`$. Use the greatest integer $`k_N`$ with $`k_N!\le\sqrt{H_N}`$ for large $`N`$, and set $`g=b/\gcd(b,k_N!)`$. The [quantitative transfer](../tight-divisor/strength.md#1-keeping-the-heavy-mass) used there gives

```math
p_N(U)\ge\min\{2c_0,\ .02s,\ s e^{-.98/s}\}-o(1),
  \qquad s=p_N(U\cap g[NH_N]),
```

with value zero at $`s=0`$. In fact if $`p_N(U)<2c_0`$ then fewer than $`.49N`$ labels lie outside the witness grid in $`U`$. This proves the simultaneous conclusion.

Under (1) decrease $`\xi`$ if necessary to at most $`\delta/20`$, and first decrease $`H_N`$ to grow at most subpolynomially. At most one assigned grid can have intersection with $`g[NH_N]`$ larger than $`N^{1-\delta/4}`$. Indeed such an intersection bounds the reduced ratio height between $`g`$ and that step by $`N^{\delta/4+\xi+o(1)}`$, contradicting (1) for any two by submultiplicativity. All other assigned groups together contribute $`o(N)`$ labels there. With only $`o(N)`$ exceptions the union bound proves (3).

## 4. Finite checks

Run the [finite tests](check.py) with assertions enabled.

```sh
python3 -IB check.py
```

The tests cover changes of common scale, the separation of triples, and the aggregation of the two types of cubic bounds. The analytic inputs are proved separately.
