# A second route to the polynomial majority for coprime speeds

[THM_COPRIME_MAJORITY](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [uses THM_TORUS_THIN, THM_GAIN55].** For zero-phase nonzero integral rows of pairwise distinct values up to sign on a torus, at most $`N`$ in number, assume their positive multipliers on each primitive line become pairwise coprime after division by their line gcd (the individual line law is unchanged). For $`N`$ sufficiently large, avoidance at radius $`1/N`$ below some absolute $`\eta>0`$ forces more than $`51N/100`$ rows on one line.

Indeed use [Torus Lines, proof of Theorem B](../../archive/legacy/torus-lines/README.md#the-direction-that-almost-covers), with the following direct packing input. In [Packing §4](../../archive/legacy/torus-lines/packing.md#4-all-speed-scales), in a substantial band of $`m\to\infty`$ coprime speeds in $`[B,2B]`$ one has $`m-1\le\pi(2B)=o(B)`$. Distinct grids share only zero, giving $`M=\sum v+O(m)`$ distinct centers. For fixed bounded $`I`$, each ordered pair of different grids contributes $`vw|I|/M+O(1)`$ nonzero differences into $`I/M`$, since all $`vw`$ residues occur exactly once. For large $`m`$ none involve zero and none occur within one grid since $`M/(2B)\to\infty`$. Summing gives (2) with error $`o(1)`$ after division by $`M`$. Packing §§3–4 now apply directly. Thus a sequence with avoidance tending to zero yields a line of avoidance tending to zero by Theorem B. If its size is at most $`51N/100`$, THM_GAIN55 bounds its avoidance below for size at least two, and one row misses on $`1-2/N`$.

**Step 2 [uses THM_SHORT_SPAN_INPUT].** Suppose $`|V|=N\to\infty`$, distinct pairwise coprime positive integers, $`p_N(V)\to0`$, but at most $`51N/100`$ speeds are at most $`N^{C_N}`$ for $`C_N\to\infty`$. Use [Polynomial Height, maximal presentation](../../archive/legacy/polynomial-height/remainder.md#a-maximal-presentation), always adjoining 1 to the permitted pivot lists and retaining it through elimination. A nontrivial relation must involve another pivot. Write $`R`$ for captured rows $`v=a_v\cdot g/M_v`$ reduced, height $`\le N^A`$, dimension $`r`$, with $`g_1=1`$. As there, after discarding $`o(N)`$ singletons, remaining external rows $`W`$ have a graph with $`o(N^2)`$ edges containing all forbidden pairs. The forbidden relations are

```math
\sum_{i=1}^k t_i w_i=b\cdot g,\qquad k=1,2,\quad t_i\ne0
```

through the required polynomial heights. Require also $`w>N^{10}`$, via the singleton test with 1. For $`X`$ the raw $`W`$-count, (W4) there holds, with $`m_N=2|W|/N`$, on enlarging that graph as in the [moment proof](../../archive/legacy/polynomial-height/remainder.md#moments-outside-the-rational-presentation). Masks there are vacuous since every $`W`$ pair has reduced height above $`N^{10}`$. The empty original choice of speed pivots is allowed. The argument using (W1) and the weighted inverse theorem also works when $`|R|=o(N)`$.

**Step 3 [uses 1, 2].** At each stopping node fix $`\gamma=1/(100(r+2))`$. Choose a large integer $`j`$ and $`\theta=\gamma^2/j`$. Include in $`D`$ each prime-power level dividing more than $`\theta N`$ denominators $`M_v`$ and all levels at primes $`\le j`$ appearing among them, using lcm. Then $`D\le N^{A(j+1/\theta)}`$ by charging $`\log p`$ at each level. In reduced form write

```math
D a_v/M_v=(a/d)u,\quad u\text{ primitive},\quad u\cdot g>0,\quad (a,d)=1.
```

The denominator $`d=M_v/(D,M_v)`$ equals 1 for core rows and exceeds $`j`$ on residual rows. No two parallel rational rows can involve a residual row. Indeed $`v/w`$ then has height $`\le N^{2A}`$, so coprimality bounds both speeds by $`N^{2A}`$. Independence of $`g`$ through $`N^{3A+1}`$ forces $`a_v=M_v v e_1`$ and similarly for $`w`$. Thus on any line of core rows with at least two members, the integral multipliers are $`Dv`$ with a common divisor $`D`$. Since $`C_N\ge2A`$, Step 1 gives avoidance at least $`\eta`$ on the uniform torus of core phases $`a u\cdot x`$.

**Step 4 [uses 2, 3].** Use the [two laws](../../archive/legacy/polynomial-height/denominators.md#1-reduction-and-the-two-laws), $`x`$ uniform on $`[0,1)^r`$ and $`y`$ uniform on needed residues in the ideal law. For a residual row and $`h\mid d`$, let $`P_{v,h}(x,z)`$ be conditional ideal hit probability given $`x`$ and $`y\equiv z\bmod h`$. By (10) there,

```math
P_{v,h}=\frac{h}{d}\#\{k\in\mathbb Z:|a u\cdot (x+z)/h-k|\le d/(Nh)\}.
```

For fixed $`h`$, uniform independent $`x,z`$, $`z\bmod h`$, these variables have means $`2/N`$ and are pairwise independent by distinct directions on the common torus. Since $`P_{v,h}\le 2/N+h/d`$, their variances are at most $`2h/(Nd)`$.

**Step 5 [uses 4, OBJ_COPRIME_RESIDUE_PROJECTION].** In each dyadic $`[Z,2Z)`$ containing residual denominators test

```math
T(x)=\sum_{d_v\in I,\ b\mid d_v}(P_{v,h}(x,z)-2/N)
```

for every dyadic subinterval $`I`$ down to unit scale, $`h\le(2Z)^{2\gamma}`$, $`h\mid b\le2Z`$, $`z\bmod h`$. The sum of squared $`L^2(dx)`$ norms over all tests in the band is

```math
\le\sum_{h\le(2Z)^{2\gamma}}h^r
\sum_{Z\le d_v<2Z}\frac{2h}{N Z}\tau(d_v)(1+\log_2 Z)
  \le Z^{-1+2\gamma(r+2)+o(1)}.
```

Thus outside a set of $`x`$ of measure $`o_{j\to\infty}(1)`$ all tests are $`\le Z^{-1/4}`$ in absolute value, by summing over $`Z\ge j/2`$. For any product $`Q`$ of zero, one or two earlier denominators ($`Q\le(2Z)^2`$), the hit projection given $`y\bmod Q`$ uses $`h=(Q,d_v)`$ and $`z=y\bmod h`$. Over any subinterval of this band with $`h\le(2Z)^{a\gamma}`$ for $`a=1,2`$, the sum differs from $`2/N`$ times the number retained by $`O(Z^{-1/4+o(1)})`$, uniformly. Indeed for each $`h\mid Q`$ expand the indicator of $`(Q,d_v)=h`$ by

```math
\sum_{b'\mid Q/h}\mu(b')\,\mathbf1_{hb'\mid d_v},
```

and split the interval dyadically, costing $`O(\tau(Q)^2\log(2Z))`$ tests.

**Step 6 [uses 3–5].** On the residual list join pairs with $`d_i\le d_v\in[Z,2Z)`$ and $`(d_i,d_v)>(2Z)^\gamma`$. This includes ties. There are $`O(\theta N^2/\gamma)`$ edges since $`\sum_i\log(d_i,d_v)\le\theta N\log d_v`$. At each good $`x`$ count ordered tuples with no edges or repeats. Their conditional ideal hit sums of degrees $`1,2,3`$ are respectively $`\lambda_N+o(1),\lambda_N^2+o(1),\le\lambda_N^3+o(1)`$ with the lower bound at degree two in $`L^1`$ on good bases, for $`\lambda_N=2\#\{\text{residual}\}/N`$.

Indeed first sum strictly increasing denominators, multiplying by the factorial afterwards. Conditional on one earlier row's full residues the sum over admissible later rows equals the sum of their constant means up to $`o(1)`$ by Step 5 with $`a=1`$. This also holds with a bounded monotone weight in $`d_v`$ by interval superposition. With two earlier rows use $`a=2`$ and enlarge the allowed set to all larger denominators meeting this weaker cutoff, giving an upper bound. In each main term drop restrictions except strict increase, yielding the bounded monotone suffix weight in the previous denominator. Iterate to the first position where $`Q=1`$. Errors sum against nonnegative prefixes of bounded summed mean by the lower-degree estimates. At degree two the loss for dropping graph restrictions and ties in the main term is $`o(1)`$ after averaging over good $`x`$, since each omitted ordered pair costs at most $`4/N^2`$ on integration over all $`x`$. Here the lower estimate at degree two is used only in this integrated sense. Actual active graph pairs also cost $`o(1)`$ in the full ideal average by independence of distinct row phases.

**Step 7 [uses 2–6].** Let $`F`$ be core avoidance and a good $`x`$, and $`Y`$ the residual hit count there, zero elsewhere. The good-base decision is constant on cubes avoiding the phase boundary hyperplanes, using every residue of each individual denominator in Step 5. Nullify exceptional cubes. Thus [the cylinder comparison](../../archive/legacy/polynomial-height/remainder.md#external-weights-for-the-comparison) transfers the estimates to runner time including $`i\le2`$ separated external hits weighted by $`N^i`$. Indeed every tuple of at most three residual hits uses only the product of their denominators $`\le N^{3A}`$ and the base. The cube laws for each external polynomial measure have arbitrarily accurate relative errors on those cylinders. Summing nonnegative tests therefore costs only that error times the total ideal expectation. Sandwiching the external hits as there costs $`o(1)`$ in reference mass. Thus for $`1\le i+l\le2`$,

```math
E[\mathbf1_F(X)_i(Y)_l]=\Pr(F)m_N^i\lambda_N^l+o(1).
```

Graph pairs have negligible total cost by Step 2 and Step 6, and for $`i+l=3,\ l\ge1`$ the corresponding upper bounds hold for separated tuples. These statements require fixed cutoffs only at each outer stage. Choose $`j`$ and external approximation tolerance for that stage, then $`D`$'s exponent, cube precisions and Fourier bounds as in Step 2's maximal-presentation recursion. Only then take $`N`$ large and advance the stage.

**Step 8 [uses 2, 7, THM_CUBIC_CONDITIONING, THM_DISPLACEMENT].** Take subsequential limits $`p,m,\lambda`$ of $`\Pr(F),m_N,\lambda_N`$. Then $`p\ge\eta`$ by Step 3, $`p\ge m+\lambda-1`$ by the core union bound, and $`\Pr(F,\ X+Y=0)=o(1)`$ by the hypothesis. Apply [the moment limit and cubic argument](../../archive/legacy/polynomial-height/conditioning.md#passage-to-integer-valued-limits), using (W4) globally for $`X`$. Thus $`\mathbf1_F(X+Y)`$ has mean tending to two and lies in $`\{1,4\}`$ with probability tending to one. Returning to uniform time as [there](../../archive/legacy/polynomial-height/conditioning.md#returning-to-the-time-circle), this counts a subset of raw hits. The raw count has mean two, so differs in $`L^1`$ by $`o(1)`$. Distinct speeds share only center zero. Deleting that center on every speed costs at most $`(2/N)\sum_{v\in V}1/v=o(1)`$, contradicting [the displacement lemma](../../archive/legacy/polynomial-height/displacement.md). This proves THM_COPRIME_MAJORITY without the general denominator sieve.
