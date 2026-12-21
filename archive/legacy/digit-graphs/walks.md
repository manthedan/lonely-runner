# Transport between the endpoints of walks

[Main result](README.md#1-the-result)

## 1. A minimal graph

Suppose (2) fails, so along a subsequence its left side is $`\gtrsim D K\ell`$. Restrict the graph to edges supporting $`\gtrsim D`$ primes at which the corresponding coefficient is $`\gtrsim1`$. This keeps $`\gtrsim K\ell`$ edges since there are $`\lesssim D`$ primes and the terms are at most one. Use common thresholds subpower times the displayed bounds throughout.

For fixed small positive $`\epsilon`$ and fixed large $`C`$ impose limits

```math
[K],[P],[Y],[D]\le C,\qquad
[P]\ge[\ell]\ge\epsilon,\quad [D]\ge\epsilon,\quad
[Y]-[K]\ge\epsilon.
```

We may relax $`\ell\le P`$ to $`\ell\lesssim P`$. Impose the assignment condition with exponent $`c_0(1+[P])`$ using fixed sufficiently small $`c_0>0`$. Among sequences of the indicated graphs choose one minimizing $`[P]`$. This is possible by the usual diagonal choice, taking one instance sufficiently far along each sequence approaching the infimum. All subpower factors in the hypotheses, including the two thresholds for each edge and the assignment bound, then have exponents tending to zero, and the other limits exist after passing to a subsequence. The exponents of $`K,R`$ are nonnegative since there are edges and at most $`\lesssim\ell`$ at each row.

Use the [averaged projection bound](../double-angles/compression.md#1-a-shortest-label-scale). For $`\lesssim J`$ points spaced by $`\gtrsim1/T`$ and integer multipliers $`a\asymp_*L`$ with $`L/T`$ saving a power, let $`n_{a,z}`$ count incidences into points $`z`$ at spacing $`\gtrsim L/T`$ and tolerance $`\lesssim L/T`$. Then

```math
\sum_z\Big(\sum_a n_{a,z}\Big)^2+
  L\sum_{a,z}n_{a,z}^2\lesssim J L^2(1+J L/T). \tag{6}
```

Write $`\lambda=P/\ell`$. In (6) take $`J=K,T=X,L=P`$. The final parenthesis is bounded. Drop bins of degree above a sufficiently large subpower multiple of $`P\lambda`$, then drop incidences at any $`(m,y)`$ of multiplicity above a sufficiently large subpower multiple of $`\lambda`$, by the two squares respectively. This retains $`\gtrsim K\ell`$ edges. Iteratively discard vertices of degree below small subpower multiples of $`\ell`$ at rows and $`P\lambda`$ at bins. The sum of thresholds over all vertices can be made smaller than half the retained count since $`R P\lambda=K\ell`$. Thus

```math
\deg(x)\asymp_*\ell,\qquad\deg(y)\asymp_*P\lambda,\qquad
\max_{m,y}n_{m,y}\lesssim\lambda \tag{7}
```

in the resulting graph, still with $`\asymp_* K`$ rows. At any fixed $`(m,x)`$ there are $`\lesssim1`$ edges by spacing.

## 2. Label divisibility

For every fixed $`b>0`$ we have

```math
\sum_x\max_{d\ge N^b}\#\{e\text{ at }x:d\mid m_e\}
  \le K\ell\,N^{-\eta_b} \tag{8}
```

for some $`\eta_b>0`$. Otherwise, choose a common dyadic size $`B`$ for maximizing divisors, keeping $`\gtrsim K`$ rows each with a divisor $`d_x\asymp B`$ dividing $`\gtrsim\ell`$ of its labels. Then $`P'=P/B\gtrsim\ell`$.

Group these rows by $`d_x x\bmod1`$ at resolution $`1/X'=B/X`$. Each group has size $`\lesssim B^2`$ by spacing applied to each multiplier and branch. Select a dyadic group size accounting for $`\gtrsim K`$ rows. If $`J`$ groups remain then $`K'=K/B^2\lesssim J\lesssim K`$.

Take group centers $`x'`$ for the new rows. At each use one representative $`x`$, keeping its divisible edges with labels divided by $`d_x`$. Write

```math
d_x x=x'+J_x+O(1/X'),\qquad
I'=I-(m/d_x)J_x
```

with integer $`J_x`$. Then (1) still holds at $`m'=m/d_x`$ with branch $`I'`$, since $`P'/X'=1/Y`$. The digit $`j'=d_x j+J_x`$ satisfies $`m' j'+I'=m j+I`$. Transport $`f_{p,x}`$ by this permutation when $`p\nmid d_x`$, setting it to zero otherwise. All required coefficients are retained since $`p\nmid m`$ at their primes. The graph has the same bins, with $`R=K'\ell^2/(P')^2`$.

Use (6) at $`T=X',L=P'`$ and Cauchy–Schwarz. Since $`J/Y`$ saves a power we get $`J^2\ell^2\lesssim R J(P')^2`$. Thus $`J\asymp_*K'`$ and every selected group has size $`\gtrsim B^2`$. The assignment ratio passes to the new graph by [compression (8)](../dense-completion/assignments.md#2-compression). The limits on scales are preserved and $`[P']<[P]`$. This contradicts minimality and proves (8).

The analogue of (8) at bins follows directly from (7). At most $`\lesssim P N^{-b}`$ possible labels are divisible by any given $`d\ge N^b`$. These observations apply to arbitrary choices of one divisor per vertex, and also to subpower lists per vertex in view of the fixed saving.

## 3. Averaged transport

Use the ordinary random walk, choosing uniform incident edges, started at a row chosen proportionally to degree. Conditional on the side, the degree measure is stationary and reverses the walk. Fix any sufficiently large integer $`n`$ and take walks of length $`2n`$ between rows. Transport digits by $`H_e`$ from row to bin and by $`H_e^{-1}`$ in reverse. Their composition over the rationals on a walk $`W`$ is denoted by $`G_W`$.

From the surviving edges we have $`\gtrsim D`$ primes with average coefficient of absolute size $`\gtrsim1`$, taking the absolute value separately at each edge and assigning zero for $`p\mid m`$. For such a prime form an operator $`T`$ from rows to bins with the degree probabilities. It averages the transported functions over incident edges, with an additional unit phase per edge chosen so

```math
|\langle T f,g\rangle|\gtrsim1.
```

Use zero transport at $`p\mid m`$. The adjoint averages in the reverse direction with inverse permutation and conjugate phase. Thus $`\|(T^*T)^n f\|\gtrsim1`$ by convexity for the spectral measure at $`f`$, as $`\|f\|,\|g\|\le1`$.

At a terminal row this power is the conditional average of the transported initial function times the product phase, given the terminal row. Conditioning also on the initial row only increases the squared norm in expectation. Expand the latter square using two conditionally independent walks $`W_1,W_2`$ given their common initial and terminal rows, drawn together according to the walk endpoints. Drop phases by absolute values. We obtain

```math
\mathbb E\big|\langle\pi_p(G_{W_2}^{-1}G_{W_1}) f_{p,x},
f_{p,x}\rangle\big|\gtrsim1 \tag{9}
```

where $`x`$ is the initial row, omitting pairs with any label divisible by $`p`$. In particular the sampling law outside the omission is independent of $`p`$.

## 4. Slopes

Writing $`A,B`$ for the products on odd and even steps of $`W`$, respectively, the rational slope of $`G_W`$ is $`A/B`$. We may require $`(A,B)\lesssim1`$ on both walks in (9) using a common cutoff. Indeed, for fixed $`b>0`$, the event that a new label shares a divisor $`\ge N^b`$ with the preceding product saves a fixed power in probability. The preceding product is polynomial and has subpower many divisors, and the current vertex has the degree distribution. Thus (8) and its bin version apply, conditioning on the preceding steps for the uniform choice of the next label.

Both marginal walks have the original law. Each fixed power cutoff on $`(A,B)`$ therefore removes a power-small amount by a union bound over steps. Taking these cutoffs to subpower size sufficiently slowly preserves (9).

At each fixed initial row $`x`$ let $`\sigma_x`$ be the law of $`G_{W_2}^{-1}G_{W_1}`$ conditional on that row, restricted by these two gcd cutoffs, without renormalization. Its mass on any one rational slope is at most

```math
\lesssim K\lambda^n/P^{2n}. \tag{10}
```

Indeed from $`x`$ there are $`\lesssim\lambda^n`$ allowed paths of one slope. The slope fixes $`A,B`$ up to subpower choices, hence all labels up to subpower choices by the divisor bound. Use (7) at each reverse step. Each path has probability $`\lesssim P^{-2n}`$ given $`x`$. For a given terminal row $`w`$ and second walk the first slope is prescribed. Conditioning the first walk on $`w`$ divides by the probability of $`w`$ from $`x`$. This cancels in the average over $`w`$, leaving the number $`\lesssim K`$ of possible terminals in (10).

Choose $`n`$ sufficiently large that (10) is at most $`D^{-2}`$ using $`\lambda\le P`$. By averaging (9), at $`\gtrsim K`$ starting rows we have (5) with $`\sigma_x`$ for $`\gtrsim D`$ primes. We may include all nonsingular reductions in (5) by nonnegativity. All heights are polynomial for fixed $`n`$. By [Lemma 2](inverse.md#4-varying-the-prime) and (10), for each of these rows there are polynomial-height rationals $`s_x,t_x`$ such that

```math
\Pr(G_{W_1}(s_x)=G_{W_2}(t_x)\mid x)\gtrsim1.
```

All subpower comparisons hold uniformly on the selected rows by applying the lemma to a worst sequence.

For each pair $`(x,w)`$ take a most likely value $`s_{x,w}`$ of $`G_{W_1}(s_x)`$ given the endpoints. By conditional independence, its probability is at least that of agreement with $`G_{W_2}(t_x)`$. We conclude that for arbitrarily large fixed $`n`$, the original walk with random starting row has probability $`\gtrsim1`$ of the event

```math
x\text{ selected},\qquad G_W(s_x)=s_{x,w}. \tag{11}
```

The target may depend on both endpoints. We use this in the [assignment argument](assignment.md).
