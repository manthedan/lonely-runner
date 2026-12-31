# No height limit on the multipliers

Candidate theorem for independent review. This strengthens [H](heights.md). Only **H1–9 for each fixed cap** are needed here. U2–5 prove a separate high-speed estimate requiring no multiple or coprimality hypothesis on the inserted speed. All estimates are uniform for $`m\to\infty,\ m=o(N)`$, with no relation between the rates.

**U1. Statement.** In the even race of H1 take **arbitrary** integers $`t_i\ge2`$. Require the inserted $`V_i=t_i q_i,\ q_i=N-2i,\ 1\le i\le m`$ to be pairwise distinct so the race really has $`N-1`$ speeds. They exceed the retained speeds for large N. The conclusions are as follows.

1. Inequality (H) holds unchanged. With H1's projection b, $`P=N^2p/(2m^2)`$ satisfies

```math
P(t)-P(b)\ge\frac1{300m}\sum_{i:t_i\ne b_i}(i/m)W_i-o(1).
```

Thus the infimum over these assignments has Y6's leading term, also for any restricted menus allowing 2 and 3. A minimum at finite N is not required.
2. The iff in H1 holds with **one change**. In (R) stop the sum at $`F<\min(N,2it_i)`$. In particular one exceptional position can still destroy asymptotic optimality as in H12. The statement concerns strict length, and $`1/N`$ is a closed witness precisely when no $`2it_i`$ is a multiple of N.

**U2. A single general speed.** Use X2 on the unchanged speeds, before imposing any replacement. In row l, F runs over the units of $`[2l,N)`$ modulo $`q_l`$, $`0<z<2l/F`$, weight $`w_l/m^2=N/(q_l m^2)`$ in P. For an arbitrary positive integer V let $`u=V/N`$. A hit is exactly

```math
|Vz-Nj|\le q_l,\qquad jF+v q_l=V,\qquad j,v\in\mathbb Z,\qquad 0\le j\le u+1.
```

Indeed the center numerator h satisfies $`hF=-1\bmod q_l`$, so $`j=-Vh\bmod q_l`$. For each fixed $`(l,F,j)`$ the w-weighted length is at most $`2/u`$. For $`j>0`$, write $`d_l=(V,q_l)`$. Necessarily $`(j,q_l)=d_l`$. There are at most $`(u+1)/d_l`$ positive j, and F belongs to a single class modulo $`q_l/d_l`$, hence at most $`d_l`$ choices in the complete interval. The total w-weighted length per source and target for **positive j** is therefore $`O(1)`$ whenever $`u\ge1`$. The $`j=0`$ case is separate.

**U3. High-speed lemma.** Fix $`B\ge2`$. If $`u\to\infty`$, then V hits length $`o_B(1)`$ in units **mP** on the part $`z>1/B`$ of all rows together. Equivalently the w-weighted z lengths, summed over l and F, total $`o_B(m)`$.
Now $`F<2Bm,\ u/(2B)<j\le2u`$ eventually. From U2 the per-target weighted length is

```math
O_B(1/d_l+m/N),
```

since each F progression has at most $`1+2Bm d_l/q_l`$ entries. Another bound is $`O_B(m/u+m/N)`$, by fixing F and counting one residue class of j modulo $`q_l`$. This settles subsequences with $`u/m\to\infty`$. It suffices, by further subsequences, to treat $`u\le C m`$ with C fixed. Write

```math
S=\sum_{p\mid V,\ p\le 2u} 1/p
```

over primes. Along further subsequences S either diverges to infinity or is bounded.

**U4. Many small prime factors.** If S diverges, so does its restriction h to odd primes $`p\le m^{1/3}`$. Indeed $`\sum_{p\le X}(\log p)/p\le2\log X`$ for integer X, from $`\lfloor X/p\rfloor\ge X/(2p)`$ and the prime powers in $`X!`$. Thus the discarded primes up to $`2Cm`$ have bounded reciprocal sum.
Let $`X_l`$ count the restricted primes dividing $`q_l`$. Each test is a single residue class, each pair of tests a single class modulo the product. Expanding the square gives

```math
m^{-1}\sum_l (X_l-h)^2\le h+O(m^{-1/3}),
```

as there are at most $`m^{1/3}`$ primes and each counting error is $`O(1/m)`$. Outside $`o(m)`$ rows this gives $`d_l\ge 2^{h/2}`$. The first bound in U3 now suffices.

**U5. Bounded reciprocal sum.** Suppose $`S\le C'`$. By U2,

```math
|v-u|=|2ul-jF|/q_l\ll_B um/N.
```

Put $`g=(2v,j)`$. Crucially $`g\mid V`$, because $`q_l=2(n-l)`$. Also $`g\le2u`$. For each g there are at most $`2u/g`$ choices for j and $`O_B(1+um/(Ng))`$ choices for v, a multiple of $`g/(g,2)`$. For each pair with this exact gcd, l is in one residue class modulo $`j/g`$. Thus at most $`1+mg/j\ll_{B,C} mg/u`$ choices remain, and F is forced. Using $`2/u`$ per candidate and dividing by m gives a total charge in mP bounded up to constants by

```math
\frac{\#\{g\le2u:g\mid V\}}u+\frac mN\sum_{g\le2u,\ g\mid V}1/g.
```

The sum is at most $`\prod_{p\le2u,p\mid V}(1-1/p)^{-1}\le e^{2C'}`$. To bound the count, fix D. Every such g avoids every prime $`p\le D`$ not dividing V. For $`2u>D`$, periodic counting thus bounds the count by

```math
2u e^{2C'}\prod_{p\le D}(1-1/p)+O_D(1).
```

The product tends to zero because its reciprocal dominates $`\sum_{k\le D}1/k`$. Send u then D to infinity. This proves U3 in the remaining case. The two subsequence splits cover every sequence, including all possible changes of V with N.

**U6. Uniform truncation.** Fix an integer $`B\ge315`$. Truncate all $`t_i`$ to $`t_i'=\min(t_i,B)`$. These speeds are distinct eventually by X1. Each strict success of this race has $`z>1/B`$ in its own cell, since its own bounded replacement clears. In passing back to t, only removed original speeds with $`t_i>B`$ could cover that success.
For fixed B the limsup of the largest single such cost in mP is at most $`4\sup_{a>B}C_a`$, with $`C_a`$ from H7. Indeed along any sequence of sources either a subsequence has $`t_i\to\infty`$, where U3 applies including the source's own row, or a further subsequence has constant integer $`t_i=a>B`$. In this latter case eventually X3 applies on $`z>1/B`$ with bound a. The own row clears there. Each possible h in H3 allows at most $`m(h,a)/h`$ targets since $`h/(h,a)\mid l-i`$ and $`l>i`$. The w-weighted width is at most $`2N/(a q_i)\le4/a`$. This gives exactly the stated upper bound.
Summing over at most m sources and returning to P, $`\limsup [P(t')-P(t)]\le4\sup_{a>B}C_a\to0`$ as B increases. H7 shows this decay by divisor pairing. The projection and its disagreement set are unchanged by truncation. Apply H1–9 first at fixed B, then let B increase, proving U1.1. The unrestricted infimum is bounded above by the binary minimum since the binary assignments remain feasible. No uniform upper bound on the raw cost of a huge individual multiplier has been used.

**U7. Correct converse.** Positive-proportion disagreements from H's projection cost a fixed amount by Y4 and U1.1. Y5 then forces near minimizers to have $`|E|=o(m)`$ for $`E=\{i:t_i\ne s_i^*\}`$ and Y's threshold list $`s^*`$.
Suppose now $`|E|=o(m)`$. In comparing both lists remove every contact with $`j>0`$ having source or target in E. By U2 this changes P by $`O(|E|/m)`$. For $`j=0`$, the exact requirement for clearing all these contacts at l is $`z>1/r_l`$ with

```math
r_l=\min_{i:q_l\mid V_i} V_i/q_l.
```

In particular $`r_l\le t_l`$. Every off-diagonal candidate v for this minimum is a multiple of $`q_i/(q_i,q_l)\ge(N-2m)/(2m)`$, as $`(q_i,q_l)\mid 2(i-l)`$. This exceeds 3 eventually. Hence there is no change from $`r_l=t_l`$ outside E. On E, replacing $`r_l`$ by $`t_l`$ in the lower cutoff changes total z length per target by at most $`N\cdot 2m/(N-2m)=O(m)`$, even counting all F. In P this costs $`O(|E|/m)`$. The binary own terms on E also cost $`O(|E|/m)`$.
Thus

```math
P(t)-P(s^*)=\frac1{m^2}\sum_{l\in E}w_l\!
\sum_{\substack{2l\le F<\min(N,2lt_l)\\ \gcd(F,q_l)=1}}(2l/F-1/t_l)+O(|E|/m).
```

This is an additive estimate with weights retained. Since $`1\le w_l\le1+o(1)`$ uniformly and every summand is nonnegative, vanishing of the unweighted sum after division by $`m^2`$ is necessary and sufficient. This proves U1.2. U3 refers only to $`z>1/B`$ for fixed B and does not imply that all very high speeds have negligible own cost.
