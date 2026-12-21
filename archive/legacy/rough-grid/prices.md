# Finite cover costs at height four

[Main results and proof index](README.md)

Let $`h=1/16`$. Use [the limiting hypotheses](README.md#2-limiting-form). Write $`H_Q=\varphi(Q)/Q`$. We prove

```math
99999\int_h^1(1-F)\le86126\int_1^4 F. \tag{1}
```

## 1. The table

Read the 78 rows of [the table](prices.txt) as $`k,p,q,n,w_1,\ldots,w_n`$ in order of increasing $`b=p/q`$. Take $`a`$ to be the previous $`b`$, starting at $`h`$. The intervals $`(a,b)`$ partition $`(h,1)`$ up to endpoints, and on each of them $`k=\lfloor1/s\rfloor`$, $`n=\lfloor4/s\rfloor`$. The $`w_m`$ are nonnegative integer prices.

The finite assertions are as follows.

* For every subset $`B`$ of $`\{1,\ldots,n\}`$ such that at every $`t\in[0,1]`$ some $`m\in B`$ has $`\|mt\|<b`$,

```math
\sum_{m\in B} w_m\ge\sum_{m\le k} w_m. \tag{2}
```

* The function

```math
W(y)=\sum_{\mathrm{rows}}\sum_{m=1}^n
  \frac{w_m}{m}1_{\{ma<y<mb\}}
```

is at least $`99999`$ almost everywhere on $`(h,1)`$ and at most $`86126`$ almost everywhere on $`(1,4)`$.

## 2. Using the prices

For $`j/N\in(a,b)`$ take $`B=\{m:mj\in A\}`$. The [sampling theorem](transfer.md#1-the-test) at $`C=4`$, $`u=0`$ implies (2) for all but $`o(NH_Q)`$ of these $`j`$ with $`\gcd(j,Q)=1`$. Indeed sum its uniform error over the $`\varphi(Q)`$ unit classes. A good $`j`$ needs distance at most $`j/N`$, which is strictly smaller than $`b`$. For the last interval first stop short of 1, then take the cutoff to 1 using the residue class count. The bounded number of labels and the fixed prices allow the exceptional indices to be discarded.

Summing (2), dividing by $`NH_Q`$ and taking upper limits gives

```math
(b-a)\sum_{m\le k} w_m
  \le\sum_{m\le n}\frac{w_m}{m}\int_{ma}^{mb}F.
```

Here each multiplier uses exactly one of the bounds in the limiting hypotheses. The left side equals the right expression with $`F`$ replaced by $`1_{(0,1)}`$, because $`ms<1`$ exactly for $`m\le k`$ throughout the interval. Sum over the rows to get

```math
\int_h^1 W(y)(1-F(y))\,dy\le\int_1^4 W(y)F(y)\,dy.
```

The bounds on $`W`$ give (1).

## 3. Replay of the finite assertions

The [Python replay](check_prices.py) verifies the endpoints, dimensions and signs. It adds $`w_m/m`$ at $`ma`$ and subtracts the same at $`mb`$, with rational arithmetic. This checks all 1,736 successive intervals of constancy in the subdivision.

The [C++ search](cover.cpp) uses [the finite test from height three](../scalar-three/prices.md#2-finite-cover-search). Require (2) even for subsets that pass only the tests at $`t=(i+b)/j`$, $`1\le j\le n`$, $`0\le i<j`$. At each test form the bit mask of labels with $`\|mt\|<b`$ by integer arithmetic. A test whose mask contains another required mask can be deleted.

Search for a set meeting every remaining mask with budget $`\sum_{m\le k}w_m-1`$. At a node, branch on the first available member chosen on one required mask, removing the now satisfied tests and excluding the chosen label and all earlier choices from that branch. An empty mask among the available labels precludes a solution. A nonnegative budget with no tests left is a success.

The additional pruning rule uses a fractional packing. Give each available label capacity equal to its price. Process any prefix of the remaining tests. On a test place weight at most the least residual capacity among its available labels and subtract it from all those capacities. The sum of the weights is a lower bound on the cost of meeting these tests, since each weight can be charged to any selected label meeting its test. When every residual capacity on a test is larger than the budget still unaccounted for, prune immediately. This accounts also for the cap by one plus the unaccounted budget in the implementation. Stopping the packing early when a singleton is reached needs no further estimate.

The search finds no success. There are at most 63 labels per row, with nonnegative prices at most $`10^6`$ and $`p,q\le100`$. The residue comparisons use products bounded by $`63^2\cdot100^2`$. Budgets and capacities are signed 64-bit integers. The replay takes the integer table as input and does not need an optimization package. The prices were found by the [linear optimization method at height three](../scalar-three/prices.md#3-integration).
