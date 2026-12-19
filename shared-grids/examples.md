# The exponent and the common-grid alternative

[Main results and proof index](README.md)

## 1. A winner law requiring exponent $`b`$

Fix $`b>1`$. Take $`N`$ different primes in $`[N^b,2N^b]`$, available by the prime number theorem, as the common list for all positions. Use the original time experiment in (3) with $`R=2`$. The expected number $`X`$ of winners is $`4-o(1)`$ because distinct speeds have only the zero center in common modulo one, costing at most $`4N^{-b}`$ in mean. Its second moment is bounded by the [distinct-center pair estimate](../divisibility-panels/rank.md#1-sampling-divisors). Thus $`\Pr(X\ge3)`$ is bounded below by Cauchy–Schwarz applied to $`X1_{\{X\ge3\}}`$.

On this event take an ordered triple of the winners uniformly, with the time conditioned on the event. Then (3) holds for fixed sufficiently large $`K`$, and the same pair estimate gives the pair bound. The labels are distinct since the interval condition at one time allows at most one numerator per speed. Conditions (1) and (2) hold with $`M_N=1`$ since the speeds are comparable and no nontrivial divisor divides two of them.

For any fixed $`\delta>0`$ a grid of length $`N^{b-\delta}`$ contains at most one such prime, so it cannot capture positive probability. This example concerns the law of actual hits. It makes no claim about almost coverage or excess over the product of single means.

## 2. A law with compact tests requiring separate grids

If the time condition (3) is replaced just by the conclusions of [Divisor tests](tests.md), the alternative (5) cannot in general be omitted. We give such an example for every $`b>1`$.

Let $`q_j=j+1`$ for $`j\ge1`$. Choose fixed positive weights $`w_j`$ strictly decreasing with

```math
U=\sum_{j\ge1}(q_j-1)w_j<b-1,\qquad
W=\sum_{j\ge1}w_j.
```

For instance use a sufficiently small multiple of $`4^{-j}`$. Put $`\beta=b-U>1`$. Work with the first $`J=J_N\to\infty`$ levels, increasing sufficiently slowly that $`\prod_{j\le J}q_j=N^{o(1)}`$ and $`\sum_{j\le J}q_j=o(\log N)`$. At each level take a $`q_j`$ by $`q_j`$ array of different primes in $`[N^{w_j},2N^{w_j}]`$, all distinct across levels. We can choose these primes by increasing $`J`$ slowly using the prime number theorem. Also take a disjoint list of $`n=\lfloor N/\prod_{j\le J}q_j\rfloor`$ primes in $`[N^\beta,2N^\beta]`$.

Index rows and columns at level $`j`$ by $`\mathbb Z/q_j\mathbb Z`$. Independently at every level choose uniform independent $`a_j,b_j`$ in this group. Give the three roles all primes respectively on the lines

```math
x=a_j,\qquad y=b_j,\qquad x+y=a_j+b_j.
```

For each role multiply all its primes by one independent uniform prime from the list of $`n`$. The resulting positive integers are the labels.

Each role has $`(1-o(1))N`$ distinct possibilities and every pair is independent and uniform. Each label is $`N^{b+W+o(1)}`$, since $`\beta+\sum q_j w_j=b+W`$. The three lines at a level meet pairwise in the same single point. Thus every pair gcd is at least $`N^{W+o(1)}`$, giving (1). Also any divisor of two labels divides all three unless there is a collision in the list of $`n`$ primes, an event of probability at most $`3/n`$. This proves (2) with $`M_N=1`$, including the speed test by the uniform size estimate.

To see compactness, every prime at level $`j`$ gives a test $`T_q`$ of probability $`1/q_j^2`$. Primes in the independent list have probability $`1/n^3`$, and all other powers give zero. Hence only boundedly many powers have $`T_q`$ at distance greater than a fixed positive tolerance from zero. Even the individual divisibility predicates for arbitrary positive integers are totally bounded, since a test involving a late level has probability at most $`1/q_j`$ there in each marginal, and finitely many early levels give boundedly many divisors.

If a deterministic $`g`$ divides all three labels with probability at least $`c>0`$, for large $`N`$ it uses no prime in the independent list. It can use at most one prime per level and only levels with $`1/q_j^2\ge c`$. Thus $`g\le N^{W-\delta_c}`$ for some fixed $`\delta_c>0`$, since the omitted tail has positive weight. This rules out (4). In a single role one can prescribe its lines on a fixed initial segment with $`\sum q_jw_j>W`$ over that segment. The product of those line primes then gives a strict gain as in (5), and prescribed concurrent choices work for the three roles simultaneously.

This construction gives an obstruction for the abstract compactness argument. It does not establish failure of (4) for actual winner laws.
