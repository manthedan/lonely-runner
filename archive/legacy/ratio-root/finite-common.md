# The sparse alternative has only finitely many common primes

[Statement and proof index](README.md)

Work under [the cluster hypotheses](cluster-levels.md) and the uniform small-window estimate (1) of [small windows](small-windows.md), deduced from these same hypotheses in [the abstract tail estimate](abstract-tail.md). At each prime test [agreement](levels.md#1-agreement-for-a-pair) of all three pairs among three designated roots at different times. Call a prime passing all three tests **common** to the triple.

**Theorem.** Almost surely every such triple has finitely many common primes or has $`(1+o(1))L(P)`$ common primes through $`P`$, where $`L(P)=\sum_{p\le P}1/p`$. This holds simultaneously for countably many gates and windows.

The argument compares common primes in widely separated blocks, weighting individual raw triples to account for extra roots that can become eligible when lifting. We take a small power *after* summing the weights. This keeps all estimates within the available moments.

## 1. Earlier and later blocks

Fix a real window $`[0,T]`$ and finite integral marks. Take large $`L`$. Use two sets of primes

```math
A=\{q:L/4\le\log\log q<L/2\},\qquad
B=\{p:L\le\log\log p<2L\},\qquad h=\sum_{q\in A}1/q\sim L/4.
```

Fix $`\alpha=1/1000`$ and $`\epsilon>0`$ so small that
$`2\epsilon^\alpha<e^{-\alpha}/6`$.

In a configuration $`Y`$ with a distinguished ordered pair of times, consider all ordered triples of roots at different times, the first two at the distinguished times. For each triple let $`k`$ count its common primes in $`A`$, and let $`G`$ be the condition that

```math
\sum_{\substack{q\in A\\v_q(3)\ge\max(v_q(1),v_q(2))}} 1/q
\ \ge h/3.
```

Here $`v_q(i)`$ is the level of its $`i`$-th root, allowing separated classes. Any three roots admit an ordering passing $`G`$.

Assign the weight

```math
w=1_G
\exp(-(k-\epsilon h)_+).
```

Write $`Z(Y)`$ for the sum of weights over those triples. Let $`Z_q`$ use just those in which the third level at $`q`$ is at least both other levels there. These sums increase under addition of roots, with $`0\le Z_q\le Z\le R^3`$ for the raw root count $`R`$ of $`Y`$. Evaluate them as zero when the pair is absent.

At any prime $`\ell`$ write $`Y^{[\ell]}`$ for the [selected subset](cluster-levels.md#1-the-largest-level-in-a-cluster) using the maximal levels at the distinguished times. Use the marks **before** the shear and division when testing this subset. All triples in it have $`\ell`$ common. Indeed the same shear makes all three marks divisible, and for any two strictly above its cut their original marks are already divisible. As before let $`J_\ell`$ denote agreement using arbitrary fixed representatives at the two distinguished times, the same choices across primes. Put

```math
\begin{aligned}
  S &= \sum_{p\in B}\frac1p\mathbb E_{T/p}Z(Y)^\alpha,\\
  D &= \sum_{p\in B}\frac1p\mathbb E_{T/p}
    \sum_{q\in A}J_q Z(Y^{[q]})^\alpha.
\end{aligned}
```

All expectations are normalized over ordered pairs of occupied times as in [the cluster calculation](cluster-levels.md).

## 2. Upper estimate

Pathwise,

```math
\sum_{q\in A}Z(Y^{[q]})
  \le \sum_{\text{triples}}k w
  \le 2\epsilon h Z(Y)+O_\epsilon(h e^{-\epsilon h}R^3).
```

For $`k>2\epsilon h`$ use monotonicity of $`k e^{-k}`$ in this range. By concavity, writing $`M=\sum_{q\in A}J_q`$, we get

```math
\sum_{q\in A} J_q Z(Y^{[q]})^\alpha
  \le M^{1-\alpha}
  \left((2\epsilon h)^\alpha Z(Y)^\alpha
  +O_\epsilon(h^\alpha e^{-\alpha\epsilon h}R^{3\alpha})\right).
```

For some absolute $`c>0`$,

```math
\mathbb E_s M^2\ll h^2,\qquad
\mathbb E_s[M^2 1_{\{M>2h\}}]\ll h^2 e^{-c h}
```

uniformly in $`s`$. Indeed the representative law is dominated by the raw pair law times $`c_0^2/c^2`$. Under the latter $`M`$ is a sum of independent Bernoulli variables, with exponential moments bounded by $`\exp(h(e^b-1))`$ at $`b>0`$. Take small $`b`$ and use $`M^2\ll_b e^{bM/4}`$ on the tail.

On $`M\le 2h`$ the coefficient of $`Z^\alpha`$ in the main term is at most $`2\epsilon^\alpha h`$. Control the rest by Cauchy over the combined expectation and $`p`$ sum, using $`6\alpha<1/10`$ and [small windows (4)](small-windows.md#2-uniform-average-over-later-primes). For some $`c_\epsilon>0`$ this gives

```math
D\le 2\epsilon^\alpha h S
  +O_{\epsilon,T}(L^2 e^{-c_\epsilon L}). \tag{1}
```

## 3. Lower estimate by projection

Set $`F_q(s)=\mathbb E_s Z_q^\alpha`$. We claim

```math
D\ge e^{-\alpha}
\sum_{p\in B,\ q\in A}\frac{F_q(T/(pq))}{pq}
  -O_T(e^{-L}). \tag{2}
```

Fix $`p,q`$, put $`s=T/p`$ and apply the projection identity at $`q`$ to the corresponding inner term. In the smaller window of length $`s/q`$ from [small windows (2)](small-windows.md#1-the-exceptional-level-patterns), throw away the exceptional configurations there. For large $`L`$,
$`1+\log^+(1/s)\ll_T e^{2L}\le q^{1/1000}`$ with room to absorb the constant. For any contributing triple to $`Z_q`$, the two distinguished levels are equal to the minimum, since the third is at least both others and there is at most one time above the minimum. Thus those triples survive the level cut.

Use a nonzero inverse shear digit, retaining a fraction $`1-1/q`$ of the identity. The representatives lifted at both distinguished times now have unit marks. These agree, and every other eligible root at either time has level at least theirs by within-time compatibility. Hence $`J_q=1`$ regardless of the representatives chosen. Formally, before projecting we can insert a test that the two maximal representatives at the distinguished times have unit marks, in place of $`J_q`$ on a successful selection. This is a lower bound and the test is determined by the selected subsystem and the digit.

For each retained raw triple all levels and all other prime tests are unchanged upon lifting. The penalty can cost at most $`e^{-1}`$ by the change of the single bit at $`q`$. By nonnegativity of all weights, the selected sum raised to $`\alpha`$ thus contributes at least $`e^{-\alpha}Z_q^\alpha`$ evaluated in the complete smaller configuration. This proves the main term of (2). The discarded contribution, before the factors $`1/(pq)`$, is at most

```math
O_T\left(q^{-1/200}
  (\mathbb E_{T/(pq)} R^{6\alpha})^{1/2}\right)
  \ll_T q^{-1/200}e^{.07L}
```

by Cauchy and [small windows (6)](small-windows.md#2-uniform-average-over-later-primes), including the zero digit loss. This suffices since $`q\ge\exp(\exp(L/4))`$.

## 4. Translating the later prime sum

Uniformly for $`q\in A`$ we have

```math
\sum_{p\in B}\frac{F_q(T/(pq))}p
  \ge
  \sum_{p\in B}\frac{F_q(T/p)}p -O_T(e^{-.4L}). \tag{3}
```

For fixed $`q`$, $`s^2F_q(s)`$ increases in $`s`$, by nesting windows and summing over all eligible raw roots. Thus

```math
V(u)=F_q(Te^{-u})
```

has $`e^{-2u}V(u)`$ nonincreasing. On $`e^L\le u\le e^{2L}+e^{L/2}`$ its supremum is $`O_T(e^{.07L})`$ by small windows (6), since the moment needed is $`3\alpha`$. Its variation on any subinterval of length at most one satisfies the same bound.

Apply [the reciprocal-prime comparison](dichotomy.md#1-a-sum-over-ordered-pairs-of-primes) for each of $`V(u)`$ and $`V(u+\log q)`$ on $`e^L\le u<e^{2L}`$. The cost of replacing the prime sum by the integral against $`du/u`$ is
$`O_T(e^{.07L}\sum_{j\ge e^L-1}j^{-2})`$. The translation of the integration density with these endpoints costs $`O(e^{-L}\log q)`$ in total variation. Multiplying by the same supremum proves (3).

By the definition of $`G`$,

```math
\sum_{q\in A}\frac{Z_q^\alpha}q
  \ge Z^{\alpha-1}\sum_{q\in A}\frac{Z_q}q
  \ge \frac h3 Z^\alpha,
```

where the middle term is zero when $`Z=0`$.
Combining with (2) and (3) gives

```math
D\ge \tfrac13 e^{-\alpha} h S-O_T(e^{-.3L}).
```

Comparison with (1) forces $`S\ll_{\epsilon,T} L e^{-c'_\epsilon L}`$ for some $`c'_\epsilon>0`$.

## 5. Returning to each actual triple

At the later primes,

```math
\mathbb E_T\sum_{p\in B} Z(Y^{[p]})^\alpha\le S,
```

by projection at $`p`$. Indeed the weights for $`Z`$ use no test at $`p`$ itself, and discarding roots by the level cut in the smaller configuration can only decrease the raw sum. Along $`L=2^j`$ the bound is summable. Thus in an actual window almost surely these nonnegative sums tend to zero at every ordered pair of times.

Except at finitely many primes no two different times have eligible roots with marks both divisible by that prime, by the raw pair law. At any other common prime $`p`$ of a designated triple in the window, let $`m`$ be its minimum level. Every designated root strictly above $`m`$ has a divisible mark because of agreement with one at $`m`$. Any higher eligible root at a time of minimum level also has a divisible mark by compatibility. Therefore at most one of the three times has any eligible root above $`m`$. For **each** choice of two distinguished times, their maximal levels have minimum $`m`$, and the digit for the root at $`m`$ places all three designated marks in $`p\mathbb Z_p`$. All three survive the selection, irrespective of extra roots at their times.

Suppose the triple had common frequency zero and infinitely many common primes. Infinitely many of the disjoint later blocks would have a common prime $`p`$. In each such block choose an ordering with $`G`$. Then $`k=o(h)`$, so eventually this very triple contributes one to $`Z(Y^{[p]})`$, a contradiction. The [cluster dichotomy](cluster-levels.md) leaves frequency one as the only other possibility. Countably many windows and gates suffice for simultaneous use. This proves the theorem.
