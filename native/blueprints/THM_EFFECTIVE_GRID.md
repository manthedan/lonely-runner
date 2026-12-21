# A finite grid alternative with unrestricted pair gcds

[THM_EFFECTIVE_GRID](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [OBJ_NEIGHBOR_DIGITS].** For any positive integer $`G`$, set

```math
U=10G,\quad J=2^{U^{5000}},\quad \gamma=1/J,\quad n_*=2^{10^{100(J+1)}}.
```

Let $`n\ge n_*`$ and let $`V`$ be **any** $`n`$ distinct positive integers. At least one holds:

```math
\Pr_t(\min_{v\in V}\|vt\|>1/n+e^{-n/100})\ge e^{-200n},\qquad
\exists g\ge1:\ |V\cap g[1,\lfloor e^{n/G}\rfloor]|\ge0.51n.
```

Here $`g`$ is integral, and $`t`$ is uniform modulo one. This finite inverse has a weaker height conclusion than [Polynomial Height](../../archive/legacy/polynomial-height/README.md). We use its cubic method, the growing presentations of [Effective Coprime](THM_EFFECTIVE_COPRIME.md), and two local comparisons below. The proof allows arbitrary pair gcds.

**Step 2 [THM_COPRIME_COMPLETION, THM_PRESENTATION_BUDGET].** Suppose both alternatives fail. On any torus model of a sublist by integral rows with the speed column in the real column span, a rational line of at least $`0.51n`$ rows, each of sup norm $`\le e^{n/G}`$, is impossible. Indeed the row multipliers on a primitive vector are integral and proportional to the speeds. Dividing the speeds by their gcd gives those multipliers up to sign divided by their gcd. This gives the second alternative.

We can therefore exclude any presentation from [Presentation Budget](THM_PRESENTATION_BUDGET.md) Step 15 with tolerance $`U^{-300}`$. For clarity these are the changes to its proof, where coprimality was used to handle lines.
* In [Completion](THM_COPRIME_COMPLETION.md) Steps 1–14, needed only at $`d=2`$, use $`c=(10^6 dG)^{-d-3}`$. The new $`n`$ satisfies $`n\ge e^{10^6}/c^2`$. Skip its Step 6 entirely. We have $`d^2 b<10^{-10} n/G`$ throughout Step 7, so every line of the forbidden size in Steps 7,10 is excluded above. Steps 2–5 and 8–14 use no other gcd assumption.
* In Steps 15–18 use plane tolerance $`U^{-80}<c^2`$. The Step 16 bound $`e^{7U^{-300}n}`$ permits the same line exclusion. With no such plane the volume bound is $`>U^{-240}`$, sufficient for the comparison and missing-label cost. Otherwise the two columns have minor bound $`2e^{14U^{-300}n}`$, meeting the modified Step 1.

**Step 3 [1, THM_EFFECTIVE_COPRIME Steps 2–4].** Write $`l=\log n,\ \delta_j=10^{j-J-3},\ \Delta=\delta_0`$. In particular $`l^{100(J+10)}\le n^{\Delta/100}`$ and $`J^{100}<l`$. In its maximal presentations at $`0\le j\le J`$ change the budgets to

```math
Dd_v v=a_v\cdot g,\qquad r\le10(j+1)Jl,\quad
\log d_v\le n^{\delta_j},\qquad
\max(D,\|a_v\|_1)\le e^B,\qquad B=n^{1-\Delta}l^{3j}.
```

Here $`g`$ now denotes the integral pivot vector of length $`r`$. Keep the pivot $`1`$ and the required small rows. Take a stage $`j<J`$ with gain at most $`\gamma n`$, represented list $`R`$, and put $`\delta=\delta_j`$. Its Step 3 weighted bound $`16\gamma n^2`$ still applies on $`V\setminus R`$. The extra $`2Jl+1`$ pivots and height $`(2n)^{2Jl+1}`$ multiplied by $`D`$ on the numerator fit the next stage.

Use its Step 4 unchanged, obtaining $`T=e^{100iB},1\le i\le r+1`$, space $`E`$, saturated basis matrix $`C`$ and $`g=Cg'`$. The span of equations on $`g`$ is stable from $`T`$ through $`Te^{100B}`$. Here $`r\le l^2`$ and $`\log(r\,r!T^r)<n^{1-\Delta/2}`$.

**Step 4 [2–3, OBJ_PROJECTED_DIGITS].** As in Effective Coprime Step 5, take $`P`$ the lcm of prime powers in the reduced denominators of $`a_v C/d_v`$ at primes $`\le n^{.2}`$ or occurring in at least $`n^{3\delta}`$ rows. Thus $`\log P\le n^{.2+\delta}+n^{1-2\delta}<B`$. Write

```math
P a_v C/d_v=b_v/q_v\quad\text{reduced},\qquad
DPv=b_v\cdot g'/q_v.
```

Call the integral rows $`I`$ and the others $`Y`$. By Step 2, $`|I|<(1-U^{-300})n`$ since their column cost is at most $`4l^2 n^{1-\Delta/2}`$. Thus in the ideal model at uniform base $`\theta\in\mathbb T^{\operatorname{rank}C}`$, the $`I`$-rows on $`\theta`$ avoid all hits with probability $`\ge U^{-900}`$ by Effective Coprime Step 6 (line exclusion by Step 2, volume with $`\rho=1-U^{-300}`$). Hits throughout mean closed radius $`1/n`$.

**Step 5 [4, OBJ_NEIGHBOR_DIGITS].** In this model also draw an independent residue vector $`y`$ uniform coordinatewise modulo the lcm of the $`q_v`$. For $`v\in Y`$ test $`b_v\cdot(\theta+y)/q_v`$. Join rows sharing a prime in $`q_v`$. Each $`q_v>n^{.2}`$ and the degree is below $`n^{5\delta}`$ by counting rows using each first unabsorbed prime power. Given $`\theta`$, the probability $`\mu_v`$ of a hit is the grid average over $`q_v`$ lifts, at most $`2/n+1/q_v`$ by joint primitivity. The total $`\Lambda=\sum_{Y}\mu_v`$ has mean $`2|Y|/n\le2`$.

Let $`F`$ mean $`I`$ avoids, $`\Lambda\le100J`$ and $`Y`$ avoids. Then

```math
p=\Pr_{\mathrm{ideal}}(F)\ge1-2|R|/n-\gamma,\qquad
p\ge\tfrac12 U^{-900}\exp(-16U^{900})>\gamma^{.01}.
```

The first bound is Markov and a union bound. For the second, impose $`I`$ avoids and $`\Lambda\le4U^{900}`$, of probability at least $`\frac12 U^{-900}`$. Conditional on such $`\theta`$, CRT gives the dependency graph above. The local lemma with $`x_v=2\mu_v`$ gives avoidance at least $`\prod(1-x_v)\ge e^{-4\Lambda}`$ by the induction in Completion Step 3, since each neighbor sum of $`x_v`$ is below $`1/4`$.

**Step 6 [5].** Retain a $`Y`$ hit only if no earlier neighbor hits, in a fixed order. This preserves the union. For the retained count $`Z`$,

```math
\mathbb E_{\mathrm{ideal}}[(Z)_h\mid\theta]\le\Lambda^h,
```

because a successful tuple has no edge and the unfiltered tests on it are independent. Here $`(z)_h`$ denotes a falling factorial. Put $`K=2000J`$. Bonferroni through orders $`K-1,K`$ tests avoidance with ideal bracket width at most $`(100J)^K/K!<\gamma^{10}`$ on the allowed bases. A product of up to $`K`$ retained tests uses only the raw tests on their closed neighborhoods. The lcm $`L`$ of all denominators there satisfies $`\log L\le K(1+n^{5\delta})n^\delta\le n^{7\delta}`$.

**Step 7 [3–4].** As in Effective Coprime Step 8 discard singletons and join pairs outside $`R`$ whenever

```math
DP\sum_{i=1}^s h_i w_i=h\cdot g,\quad s=1,2,\qquad
0<|h_i|\le e^{n^{8\delta}},\qquad\|h\|_\infty\le Te^{100B}
```

for integral coefficients. At most $`\gamma n`$ speeds are discarded, and pair degree is at most $`\gamma n`$, since $`n^{8\delta}<n^{\delta_{j+1}}`$ and $`100(r+3)B<l^3B/2`$. Let $`W`$ be the remaining outside speeds. In particular every pair with reduced height $`H(v,w)=\max(v,w)/\gcd(v,w)\le e^{l^{10}}`$ is joined.

For $`w\in W`$ retain a raw hit $`|wt-j|\le1/n`$ if no slower row of $`W`$ sharing this center has pair height $`\le n`$ with $`w`$. This mask on $`j`$ preserves the union. Write $`X`$ for the masked count and $`m`$ for its true mean.

**Step 8 [7].** We simplify the [external mask construction](../../archive/legacy/polynomial-height/remainder.md#approximating-one-masked-hit) at our larger budgets. The mask tests divisors $`d\mid w,\ d\le n`$ for nondivisibility of $`j`$, because a slower $`v`$ shares $`j/w`$ iff $`H(v,w)\mid j`$. For primes in these tests record $`j`$ modulo their highest tested powers. Call $`p`$ active when $`p\mid j`$. Let $`f(B')`$ evaluate the mask using the true records on $`B'`$ and declaring other primes inactive. Sum

```math
\sum_{B'\subseteq A}(-1)^{|A|-|B'|} f(B')
```

over prime subsets $`A`$ of size at most $`s=\lceil l^2\rceil`$, obtaining $`M`$. Each summand after the inner sum vanishes unless all of $`A`$ are active. With at most $`s`$ active primes this is exact by inversion. Otherwise the absolute error is bounded by

```math
E_*=(1+3^{s+1})\binom{\#\text{ active}}{s+1}
```

by counting all subsets of size at most $`s`$ inside the active $`(s+1)`$-subsets. On uniform $`j\bmod w`$ this has mean $`\le(1+3^{s+1})(1+l)^{s+1}/(s+1)!<e^{-l^2}`$ by CRT.

Multiply $`M+E_*`$ and $`E_*`$ by the raw hit, giving $`P_w,Q_w`$ with $`0\le P_w-I_w\le2Q_w`$ for the masked indicator $`I_w`$. They are linear combinations of raw hits with restrictions on $`j\bmod d`$ for $`d\mid w,\ d\le e^{l^4}`$ and total absolute coefficient sum below $`e^{l^4}`$. Indeed there are at most $`(2n)^{s+2}`$ choices before the error weight. Each restricted test is a union of at most $`d`$ arcs on $`wt/d`$.

**Step 9 [3–8].** On actual time take $`t`$ in an interval of length $`DP\operatorname{lcm}(q_v:v\in R)`$. Use $`\theta=g't/(DP)\bmod1`$ and actual hits in $`F`$. For up to two distinct nonadjacent $`W`$ tests restricted as in Step 8 and any tuple in Step 6, compare the expectation of their product times $`I`$ avoidance and $`\Lambda\le100J`$ with the ideal model using independent Haar external phases $`w_i t/d_i`$ in addition. The error is $`\le e^{-l^5}`$.

As in Effective Coprime Steps 9–10, compare $`(gt/(DPL), (w_i t/d_i)_i)`$ with $`(C\phi,z)`$ for independent Haar variables. Internal frequencies through $`Te^{50B}`$ and external through $`e^{l^7}`$ agree. Indeed clear denominators by $`DPL\prod d_i`$ in any annihilation to apply Step 7, using $`\log L\le n^{7\delta}`$, or Step 3 for purely internal frequencies. Couple via Fejér shifts of these orders rounded down. Except with probability $`\le e^{-2l^5}`$, the external arguments agree within $`e^{-l^6}`$ and the internal ones within $`\eta=e^{-10B}/T`$. As there, the close internal difference is in $`E`$ since $`rT\eta<1`$. Saturation gives a lift difference $`\xi`$ of $`g't/(DPL)`$ and $`\phi`$ with $`\|C\xi\|_\infty\le\eta`$.

The ideal base is $`L\phi\bmod1`$. Conditional on it, the digits needed by the tuple are supplied by the uniform lifts modulo $`L`$. Because $`b_v/q_v=P a_v C/d_v`$, the corresponding raw phases change by at most $`LP e^B\eta`$. The same holds for every argument in the grids defining $`\Lambda`$, up to permuting the grid, even if $`q_v\nmid L`$. Each grid comparison has boundary cost $`\le4q_v LP e^B\eta`$ by the uniform phase $`b_v\cdot L\phi`$, and there are at most $`ne^{n^\delta}`$ grid terms. The raw phases have uniform marginals and external restrictions have at most $`2e^{l^4}`$ endpoints apiece. These errors fit the stated bound.

**Step 10 [6–9].** Thus each expectation with masked $`W`$ indicators instead has error $`\le e^{-l^2/2}`$. Indeed expand the product of $`P_w`$ and pay for replacing by $`I_w`$ by summing the same products with one factor replaced by $`2Q_w`$. Apply Step 9 termwise. Even after coefficient sums the comparison errors are below $`e^{-l^5/2}`$, and the ideal excess bound follows from $`\int Q_w\le 2e^{-l^2}/n`$ and independent external phases. Each individual restricted test in that linear comparison has exactly its ordinary mean.

Bonferroni now gives for each separated external tuple of size $`a\le2`$

```math
\mathbb E_{\mathrm{actual}}\left[\mathbf1_F\prod I_w\right]
  =p\prod\mathbb E I_w\ \pm \left(\gamma^{10}(2/n)^a+e^{-l^2/3}\right).
```

Indeed the ideal bracket width in Step 6 is multiplied by the product of the means, and at most $`(K+1)n^K`$ tuple errors were summed. The comparison without $`F`$ to the product of means alone has error $`\le e^{-l^2/2}`$ for up to three $`W`$ tests with no nonzero integral relation through height $`e^{l^9}`$, by the very same external comparison without internal variables.

**Step 11 [7,10].** As in Effective Coprime Step 11, for each unordered distinct external triple without a graph edge offer weight $`1/H`$ if the shortest relation height $`H`$ is at most $`n`$. Cut offers only for pair capacities one. Add each saturated pair to the graph. Indeed all relations through height $`e^{l^9}`$ on a triple without an edge are nonzero in every position and proportional. Otherwise some pair has reduced height $`\le 2e^{2l^9}`$. By Step 3 at most $`48\gamma n^2`$ edges are added and the sum of $`1/H`$ on remaining triples with $`H\le n`$ is at most $`16\gamma n^2`$. Triples with $`n<H\le e^{l^9}`$ are at most $`\gamma n^3`$ by adjoining two pivots in Step 3, since $`l^9<n^{10\delta}`$.

For each triple in either range the raw order-$`n`$ majorant of Effective Coprime Step 11 gives upper bound $`(8/n)^3(1+2n/H)`$. For larger heights use Step 10. Hence the expected number of ordered separated external triples is $`\le m^3+10^6\gamma`$.

**Step 12 [7,10–11].** Any distinct external pair has joint masked probability at most $`6/n^2`$. Indeed at different centers the raw cost is at most $`4/n^2`$ by summing the decreasing overlap kernel on each half of the difference grid as in [Polynomial Height](../../archive/legacy/polynomial-height/remainder.md#moments-outside-the-rational-presentation). At a common center the mask excludes the pair when $`H(v,w)\le n`$, and the cost otherwise is $`\le2/(nH(v,w))`$. Thus all ordered graph pairs together cost $`\le1000\gamma`$. Adding graph pairs back and accounting also for the omitted products and diagonal products, Step 10 yields

```math
\mathbb E(X)_a=m^a\pm10^5\gamma,\qquad
\mathbb E[\mathbf1_F(X)_a]=p m^a\pm10^5\gamma\quad (a=0,1,2).
```

**Step 13 [1,5,7,11–12].** We have $`p\ge m-1-\gamma`$ and $`\Pr(F,X=0)\le3\gamma`$. Indeed a slowest hit in $`W`$ survives, discarded rows cost $`\le2\gamma`$, and total avoidance at $`1/n`$ is below $`\gamma`$ by Step 1. Apply the arithmetic of Effective Coprime Steps 13–15 with no residual count, $`u=m`$, and $`10`$ in its small tolerances replaced by $`\gamma^{-1/100000}`$. To spell out the margins, zero $`X`$ on graph conflicts or above $`\gamma^{-1/3}`$. First and second moments change by $`\le\gamma^{.3}`$ since the graph cost times $`\gamma^{-2/3}`$ and triple cost times $`3\gamma^{1/3}`$ suffice as there. The modified third factorial moment is $`\le m^3+10^6\gamma`$.

Hence the moment errors of its Step 14 are at most $`\gamma^{.2}`$ and $`p>\gamma^{.01}`$. Writing $`X'`$ for the modified count, Cauchy gives $`m-1\ge p/100`$ as there. Testing $`(X'-1)((m-1)X'-m^2)^2`$ on $`F`$ and $`X'(X'-2)(X'-3)`$ on its complement gives

```math
p(2-m)m^2 \le (m-1)(1-p)(m^3-2m^2+2m)+2\gamma^{.15}.
```

Thus $`pm(m-1)(2-m)^2\le\gamma^{.14}`$. It follows that $`2-m,1-p\le\gamma^{.03}`$. Testing $`(X'-1)(X'-4)^2`$ on $`F`$ as there yields $`\Pr(X\notin\{1,4\})\le\gamma^{.01}`$ on restoring the discarded events, including $`F^c`$.

**Step 14 [11–13, THM_DISPLACEMENT].** Finally keep only one masked interval per center on $`W`$, by retaining a slowest one. The expected loss is bounded by the sum of common-center pair costs in Step 12. Graph pairs cost at most $`1000\gamma`$ and all others at most $`2n/e^{l^{10}}`$ in total. Probability of any change is bounded by the same sum. This contradicts [the displacement lemma](../../archive/legacy/polynomial-height/displacement.md), since the mean deficit from two plus the exceptional probability is below $`10^{-12}`$. This proves Step 1.

**Step 15 [1–14].** In fact, under failure of the first alternative, one may insist on $`p_n(V\cap g[1,\lfloor e^{n/G}\rfloor])<1/G`$, where $`p_n`$ denotes avoidance at radius $`1/n`$. To see this, forbid only grids meeting both requirements. By Step 2, any line of at least $`0.51n`$ rows within the height bound then has avoidance at least $`1/G`$. Check each use of line exclusion:
* In Completion Step 7, rank one would put all but at most $`c^2 n`$ speeds on one such line. Its avoidance is at most $`p_n(V)+2c^2<1/G`$.
* In Completion Step 10, for $`s\ge(1-c^2)n`$ the line still has positive avoidance at radius $`1/s`$, since the increase costs $`\le 2n(1/s-1/n)<1/G`$. Thus the same strict bound from Root Equality applies.
* In Presentation Budget Step 17 and here in Step 4, the merged width per line is at most $`1-\min(10^{-14},1/G)`$, enough for both volume bounds.
The other estimates remain unchanged.

**Step 16 [checks].** `verify_effective_grid` checks 18 overlapping digit laws on 21,924 states and 66 Bonferroni brackets, 3,084 mask truncations with 2,364 exact at or above the active count, and 300 difference-grid laws.
