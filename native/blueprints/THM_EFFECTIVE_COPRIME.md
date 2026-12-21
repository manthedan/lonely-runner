# An explicit cutoff and finite reduction for pairwise coprime speeds

[THM_EFFECTIVE_COPRIME](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [OBJ_GROWING_PIVOTS].** Put

```math
\gamma=10^{-100000},\quad J=1/\gamma,\quad A_j=(10^6J)^{j+1},
  \quad n_0=2^{A_{J+1}^{12}}.
```

For every $`n\ge n_0`$ and every set $`V`$ of $`n`$ distinct pairwise coprime positive integers, uniform $`t`$ modulo one satisfies

```math
\Pr(\min_{v\in V}\|vt\|>1/n+e^{-n/100})\ge e^{-200n}.
```

We use the conditioning strategy of [Polynomial Height](../../archive/legacy/polynomial-height/README.md) and [Coprime Majority](THM_COPRIME_MAJORITY.md). Here we allow logarithmically many pivots and use simultaneous finite projection, removing any dependence on the thresholds of those theorems. Write $`l=\log n`$. The estimates below use $`A_{J+1}<l^{1/10}`$, $`l^{20(J+10)}\le n^{.001}`$, $`n^{-.001}<\gamma^{100}`$, immediate by taking logarithms.

**Step 2 [1].** For $`0\le j\le J`$ maximize the size of a sublist $`R`$ containing all speeds $`\le n^{100}`$, with

```math
D d_v v=a_v\cdot g,\quad g,a_v\in\mathbb Z^r,\quad
r\le A_j l,\quad 1\le D\le e^B,\quad
1\le d_v\le e^{A_j l^2},\quad \|a_v\|_1\le e^B,\qquad B=n^{.8}l^{3j}.
```

All denominators are integers. In this maximization require pivot $`1`$ and use $`a_v=(Dv,0,\ldots,0),d_v=1`$ for the required small rows. These alone work with $`D=1`$. Take a maximizing representation at a stage $`j<J`$ with gain at the next stage at most $`\gamma n`$, possible by summation. Then $`r\le l^2`$, $`B\le n^{.81}`$ and the next log budget is $`l^3 B`$.

**Step 3 [2].** On $`V\setminus R`$ any nonnegatively weighted family of unordered triples of distinct speeds having nonzero-coefficient integral relations of height (max absolute coefficient) $`\le n`$ and pair loads at most one has total weight $`<16\gamma n^2`$. Otherwise peel vertices of weighted degree below $`8\gamma n`$ until a nonempty core remains. Capture one core vertex as a new pivot. Given a captured set $`S`$ of size $`\le2\gamma n`$, each member sees weight at least $`6\gamma n`$ with both partners outside $`S`$, by pair loads. Thus some fresh $`y`$ gives at least $`6\gamma|S|`$ fresh $`z`$ with a triple $`x,y,z`$ for some $`x\in S`$, again by pair loads. Add $`y`$ as pivot and capture all those $`z`$. In at most $`2Jl`$ rounds we exceed $`2\gamma n`$. Each new expression in extra pivots uses one previous row and one pivot, so the individual denominator and numerator norm grow by at most $`2n`$ per round starting at one. Multiplying the final numerator by $`D`$ places these rows in the next budget with the old rows, contradicting Step 2.

**Step 4 [2, OBJ_PROJECTED_DIGITS].** Choose $`T=e^{100iB}`$, $`1\le i\le r+1`$, such that the real span of all integral $`h`$ annihilating $`g`$ with $`\|h\|_\infty\le T`$ stays unchanged through $`Te^{100B}`$. This follows by dimension. Let $`E`$ be its orthogonal complement. Write $`C`$ for a column basis of $`E\cap\mathbb Z^r`$, of rank $`k`$, and $`g=Cg'`$ with $`g'\in\mathbb Z^k`$. We may take $`\|C\|_\infty`$ (largest entry) $`\le r\,r! T^r\le e^{n^{.85}}`$. Indeed if the defining independent rows have pivot determinant of modulus $`Q`$, the lattice on free coordinates contains $`Q\mathbb Z^k`$. Take a triangular Hermite basis there with entries bounded by $`Q`$, then solve by Cramer. Use $`I`$ if there are no rows.

**Step 5 [4].** Let $`M_v`$ be the reduced denominator of $`a_v C/d_v`$. Take $`P`$ the lcm of all prime powers dividing these denominators at primes $`\le n^{.1}`$, and all prime powers dividing at least $`n^{.4}`$ denominators. Then $`\log P\le(n^{.1}+n^{.6})l^3<B`$ by summing logarithms with multiplicity. Reduce

```math
P a_v C/d_v=b_v/q_v,\qquad DPv=b_v\cdot g'/q_v.
```

Call the $`q_v=1`$ sublist $`I`$, the remainder $`Y`$ (also its hit count at radius $`1/n`$). Every $`v\in Y`$ exceeds $`n^{100}`$ and $`q_v>n^{.1}`$. Connect two such rows if their $`q`$'s share a prime. Each has degree $`\le2 l^3 n^{.4}<n^{.5}`$ by considering the first unabsorbed power at that prime.

**Step 6 [5, THM_PRESENTATION_BUDGET, THM_COPRIME_COMPLETION].** If $`|I|\ge(1-10^{-300})n`$, apply [Presentation Budget](THM_PRESENTATION_BUDGET.md) to its rows $`b_v`$ directly. Their log cost is at most $`3l^2 n^{.85}`$. Also finish by Completion Step 6 if $`0.51n`$ speeds are $`\le e^{.11n}`$. Assume neither. At uniform $`\theta\in\mathbb T^k`$ the integral rows $`b_v,\ v\in I`$, have probability $`\ge10^{-900}`$ of avoiding all closed arcs of radius $`1/n`$ about zero [THM_VOLUME_ANCHOR, THM_GAIN55]. Indeed every rational line has $`<0.51n`$ such rows as in Completion Step 7 by coprimality and their norm bound. Merge arcs on each primitive direction. Each line has total width $`\le1-10^{-14}`$ by Gain55 or directly for a singleton. Every subspace of dimension at least two has total width at most $`2(1-10^{-300})`$. The [volume lemma](../../archive/legacy/torus-lines/volume.md) with $`\rho=1-10^{-300}`$ gives the claim.

**Step 7 [5–6].** In this model, for $`v\in Y`$ put

```math
\mu_v(\theta)=q_v^{-1}\sum_{a\bmod q_v}
\mathbf1_{\|(b_v\cdot\theta+a)/q_v\|\le 1/n},
  \qquad \Lambda=\sum_{v\in Y}\mu_v,\qquad \lambda=2|Y|/n.
```

Each mean is $`2/n`$ and the range has length at most $`1/q_v`$ by grid counting. For any two rows in $`Y`$, $`\int\mu_v\mu_w`$ differs from $`4/n^2`$ by $`\le4/n^{101}`$. Nonparallel rows are independent. On one line integrate the scalar primitive phase over a common multiple of the two denominators, legitimate by periodicity. For each fixed pair of offsets the two slopes are proportional to $`v,w`$, giving the same joint law as shifted $`vt,wt`$. The same estimate holds for actual time, by conditioning on the phase of the larger speed. The other phase runs over a translated grid of that order since the speeds are coprime.

Thus $`\operatorname{Var}\Lambda\le3n^{-.1}`$ by bounding each variance by its range times mean. Let $`F`$ denote integral avoidance from Step 6 and $`|\Lambda-\lambda|\le n^{-.02}`$. Then

```math
p=\Pr_\theta(F)\ge10^{-1000},\qquad p\ge1-2|I|/n-\gamma
```

by Chebyshev. Use this same event on actual time with $`\theta=g't/(DP)`$, taking $`t`$ on an interval of integer length divisible by $`DP`$ and all $`DPq_v`$. Every speed marginal and every simultaneous raw test retain their ordinary laws.

**Step 8 [2,4–5].** Discard from $`V\setminus R`$ any speed $`w`$ with

```math
DP j_1 w=h\cdot g,\qquad 0<|j_1|\le n^{20}e^{3A_jl^2},
  \quad\|h\|_\infty\le Te^{100B},
```

using integer coefficients. Call the remaining list $`X`$, also its hit count. Join $`w,w'\in X`$ if the analogous equation holds with $`j_1 w+j_2 w'`$ and both nonzero coefficients obeying the same bound. There are at most $`\gamma n`$ discarded rows and degree at most $`\gamma n`$. Indeed in either test use $`DP`$ as new common denominator, multiplying old coefficients by $`P`$. Adjoin the fixed $`w'`$ as pivot in the pair test. All the new individual denominators $`|j_1|`$ and row norms then fit Step 2 at the next stage, since $`100(r+3)B<l^3B/2`$.

**Step 9 [4–8].** Call a tuple separated if it has distinct entries with no graph edge. For $`0\le a\le2`$, $`0\le b\le3-a`$, a separated $`a`$-tuple in $`X`$ and separated $`b`$-tuple $`S`$ in $`Y`$, actual probability of $`F`$ and all tuple hits equals

```math
(2/n)^a\int_F\prod_{v\in S}\mu_v(\theta)\,d\theta
  \quad\text{within }n^{-8}.
```

To prove this put $`L=\prod_{v\in S}q_v`$. Match the law of

```math
(gt/(DPL), (wt)_{w\text{ in the }a\text{-tuple}})\bmod1
```

to $`(C\phi,z)`$ for independent Haar variables $`\phi\in\mathbb T^k`$, $`z\in\mathbb T^a`$. Fourier coefficients agree for sup frequencies $`\le Te^{50B}`$ on the first factor and $`\le n^{20}`$ on the second. Indeed any annihilation with nonzero external frequency is forbidden by Step 8 upon multiplying by $`DPL`$, and the internal ones agree by Step 4. Here $`DPL`$ divides the sampling length by separation.

**Step 10 [9].** Couple by adding independent Fejér shifts on both sides of corresponding orders $`\lfloor Te^{50B}\rfloor,n^{20}`$ and matching the resulting identical laws. With failure probability $`\le n^{-10}`$ their original internal coordinates are within $`\eta=e^{-10B}/T`$ in sup distance and external coordinates within $`n^{-9}`$, by integrating the kernel bound $`1/(4m\|s\|^2)`$ for order $`m`$. The shortest lifted difference of the internal coordinates belongs to $`E`$ since each defining equation is integral on this difference and $`rT\eta<1`$. Thus for some real lift difference $`\Delta`$ between $`g't/(DPL)`$ and $`\phi`$ we have $`\|C\Delta\|_\infty\le\eta`$, since $`C`$ spans the entire integral lattice in $`E`$.

In evaluating $`F`$ at $`L\phi`$ and the residual phases at $`L b_v\cdot\phi/q_v`$, every argument inside a distance test changes by at most $`LP e^B\eta`$, including all grid terms of Step 7. Indeed $`b_v/q_v=P a_v C/d_v`$, so no norm of an inverse to $`C`$ is needed. Boundary cost is below $`n^{-10}`$ even over $`n e^{l^3}`$ tests. For grid terms count the boundaries on the uniform phase $`b_v\cdot(L\phi)`$, with enlargement at most $`q_v LP e^B\eta`$. External boundaries cost at most $`8n^{-9}`$. Finally conditional on $`\theta=L\phi`$, the additional digits are uniform modulo $`L`$ in each coordinate. The residual hits are independent there by CRT and joint primitivity, with probabilities $`\mu_v`$. This proves Step 9.

**Step 11 [3,8].** Put $`m=2|X|/n`$. For external pairs the actual hit law satisfies Step 7's pair bound. For each external triple take its shortest primitive relation, sup height $`H`$. If $`H\le n^6`$ it has no zero coordinate and is unique up to sign, since two such relations would produce a pair relation of height at most $`2n^{12}`$, impossible by coprimality and speeds $`>n^{100}`$. Offer each unordered triple with $`H\le n`$ weight $`1/H`$, reducing only as needed to keep all pair loads at most one. Join each pair attaining one. This adds fewer than $`48\gamma n^2`$ edges by Step 3, and on separated triples the sum of $`1/H`$ for $`H\le n`$ is at most $`16\gamma n^2`$ (unordered). Triples with $`n<H\le n^6`$ number at most $`\gamma n^3`$ since fixing two speeds as new pivots captures all third speeds at the next stage of Step 2.

Consequently the expected number of ordered separated external triples of hits is $`\le m^3+10^6\gamma`$. For $`H>n^6`$, compare to independent phases by Fejér shifts of order $`n^6`$ as in Step 10, or majorize each test as follows. Convolve its enlargement by $`n^{-2}`$ with the kernel of order $`n^6`$ and divide by its mass within $`n^{-2}`$ of zero, at least $`1-n^{-4}`$. The resulting nonnegative polynomial has mean $`\le2/n+4/n^2`$ bounding all Fourier coefficients. Only the constant survives. For $`H\le n^6`$ instead enlarge by $`1/n`$ with order $`n`$ and divide by the mass within $`1/n`$, at least $`1/2`$. Each coefficient is at most $`8/n`$ and at most $`1+2n/H`$ multiples of the relation contribute. Summing with the preceding bounds gives the claim.

**Step 12 [7–11].** On actual time, write $`(x)_a=x(x-1)\cdots(x-a+1)`$, $`(x)_0=1`$. For $`a+b\le2`$,

```math
\mathbb E[\mathbf1_F(X)_a(Y)_b]=p m^a\lambda^b\ \pm 10^5\gamma.
```

For $`a+b=3,b\ge1`$ the upper bound holds for separated tuples. Indeed sum Step 9 over separated tuples. On $`F`$, $`\Lambda^b`$ differs from $`\lambda^b`$ by at most $`20n^{-.02}`$. Repeated and graph terms may be dropped for upper bounds. At degree two the loss in the ideal sum for $`Y`$ pairs is at most $`5 n^{-.5}`$ on edges by Step 7 and $`4 n^{-.1}`$ on repeats by the range bound. The $`X`$ product errors from omitted pairs are at most $`410\gamma`$ using Step 11. Actual graph pairs cost at most $`1000\gamma`$ in expectation by Step 7. Globally $`\mathbb EX=m`$ and $`\mathbb E(X)_2=m^2\pm\gamma`$.

**Step 13 [11–12].** Suppose the conclusion fails. Total avoidance at $`1/n`$ is below $`\gamma`$ by the union bound on the increase in radius. On $`F`$ count $`S=X+Y`$, on its complement count $`X`$. Replace the count by zero if any graph edge is active among counted hits, or the count exceeds $`K=\gamma^{-1/3}`$. Continue to write $`S`$ for the modified count on $`F`$ and $`X`$ for that on $`F^c`$. First and second moments change by at most $`10^{-30000}`$, including falling moments. Indeed for raw count $`N`$, number of active edges $`D_*`$ and ordered separated triple count $`T_*`$,

```math
N^2\mathbf1_{N>K}\le20D_*+3T_*/K
```

because at most $`6(N-2)D_*`$ ordered triples contain an edge. Below the cutoff errors cost at most $`K^2D_*`$. Apply Steps 11–12 giving $`\mathbb ET_*<20`$.

**Step 14 [13].** Put $`u=m+\lambda\le2`$, $`e=10^{-20000}`$. In the following moment statements the error in either equality or upper bound is at most $`e`$:

```math
\begin{aligned}
  \mathbb E[\mathbf1_F(S)_i]&=p u^i,\quad
  \mathbb E[\mathbf1_{F^c}(X)_i]=(1-p)m^i &&(i=0,1,2),\\
  t_*+y_*&\le m^3+p(u^3-m^3),&
  t_*&=\mathbb E[\mathbf1_F(S)_3],\quad y_*=\mathbb E[\mathbf1_{F^c}(X)_3].
\end{aligned}
```

Use Steps 11–13 and nonnegativity, counting the separated external triples globally. Moreover $`\Pr(F,S=0)\le e`$ since no integral row hits there, the discarded list costs at most $`2\gamma`$ and truncation costs at most $`10^{-30000}`$. Also $`p\ge u-1-e`$ by Step 7.

**Step 15 [14].** We quantify [the cubic argument](../../archive/legacy/polynomial-height/conditioning.md#the-cubic-argument). First $`u\ge.99`$ by the first moment. By Cauchy,

```math
(p u^2-e)^2\le(p(u-1)+3e)(t_*+2p u^2+2e),
```

using $`(S)_2^2=(S-1)_+ S^2(S-1)_+`$, so $`u-1\ge p/100`$. Put $`f(z)=z^3-2z^2+2z`$, increasing for $`z\ge0`$. The tests $`(S-1)((u-1)S-u^2)^2`$ on $`F`$ (negative only at zero) and $`X(X-2)(X-3)\ge0`$ on $`F^c`$ give

```math
p(2-u)u^2-10^{-15000}
  \le(u-1)(t_*-pu^3)
  \le (u-1)(1-p) f(m)+10^3e.
```

Here the left side uses division by $`u-1`$ after expansion. Since $`(u-1)(1-p)\le p(2-u)+e`$ and $`u^2-f(u)=u(u-1)(2-u)`$, this implies

```math
p\,u(u-1)(2-u)^2\le 10^{-14000}.
```

Thus $`2-u,1-p\le10^{-3000}`$. Using $`t_*\le8+e`$, the integral of $`(S-1)(S-4)^2`$ over $`F`$ is below $`10^{-2000}`$. The negative mass costs at most $`16e`$. Hence $`S\in\{1,4\}`$ on $`F`$ except for probability below $`10^{-1900}`$.

**Step 16 [15, THM_DISPLACEMENT].** The raw count therefore lies in $`\{1,4\}`$ except for probability $`<10^{-1800}`$, restoring the truncated events and the discarded speeds and allowing all of $`F^c`$. Distinct speeds share only center zero by coprimality. Delete that center everywhere. Both mean and probability change by at most $`(2/n)(1+\log n)`$ by the union bound. The initial mean was two. This contradicts [the displacement lemma](../../archive/legacy/polynomial-height/displacement.md#why-one-and-four-hits-cannot-account-for-almost-every-time), which forces the sum of the mean deficit and exceptional probability to exceed $`10^{-12}`$. This proves Step 1.

**Step 17 [16, THM_COPRIME_PROFILE].** Consequently the full pairwise coprime conjecture has an explicit finite reduction. For $`2\le n<n_0`$ apply [Coprime Profile](THM_COPRIME_PROFILE.md) Steps 2–8 at $`G=1,\lambda=1/(n+1)`$ to decide whether any strict counterexample exists. The one-speed case is immediate. One may equally decide all exceptions to strict clearance $`>1/n`$ for $`n\ge2`$, classifying them by finitely many homogeneous tests and residues. The reduction is far beyond feasible enumeration and does not assert that all these tests pass.

**Step 18 [exact checks].** `verify_effective_coprime` tests 30 growing-pivot steps, 225 close lifts, 100 reduced CRT digit laws, 148 cubic comparisons and 85,225 truncation inequalities. These checks do not enumerate the sizes below $`n_0`$.
