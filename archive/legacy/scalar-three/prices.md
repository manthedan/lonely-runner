# Prices on finite lists of multipliers

[Main results and proof index](README.md)

Use [the common-list consequence](README.md#2-two-consequences-of-almost-coverage) for $`h<s<1`$, $`h=1/17`$. The reference density $`1_{(0,1)}`$ gives the deterministic list of the first $`\lfloor1/s\rfloor`$ multipliers, off a null set. We charge for the whole list with prices depending on $`s`$. The prices are chosen so that covering costs at least as much as the reference, while each unit of mass moved from $`(h,1)`$ to $`(1,3)`$ earns a smaller credit than it costs.

## 1. Certificate

Read each row of [the integer table](prices.txt) as

```math
k,\ p,\ q,\ n,\ w_1,\ldots,w_n.
```

Use rows in increasing order of $`b=p/q`$. Put $`a`$ equal to the preceding $`b`$, starting at $`a=h`$. The successive open intervals $`(a,b)`$ partition $`(h,1)`$ up to endpoints. On each interval $`k=\lfloor1/s\rfloor`$ and $`n=\lfloor3/s\rfloor`$. All prices $`w_m`$ are nonnegative.

The following comparisons hold for these data.

1. If a subset $`A\subseteq\{1,\ldots,n\}`$ has for every $`t`$ a member $`m`$ with $`\|mt\|<b`$, then

```math
\sum_{m\in A} w_m\ge\sum_{m=1}^k w_m. \tag{1}
```

2. Set

```math
W(y)=\sum_{\mathrm{rows}}\ \sum_{m=1}^n
  \frac{w_m}{m}1_{\{ma<y<mb\}}.
```

For almost every $`y`$ we have

```math
W(y)\ge99998\quad(h<y<1),\qquad
W(y)\le86155\quad(1<y<3). \tag{2}
```

Indeed the [Python replay](check_prices.py) checks the intervals and sums the changes in $`W`$ at the finitely many endpoints $`ma,mb`$ using rational arithmetic. It also runs the following verification of (1) for each row.

## 2. Finite cover search

It suffices to impose the covering condition at the finite set of times

```math
t=\frac{i+b}{j},\qquad
1\le j\le n,\quad 0\le i<j.
```

Here sufficiency means only that we prove (1) even with this restricted hypothesis. With $`P=iq+p`$ and $`Q=jq`$ the allowed multipliers at the test form the set

```math
E_t=\{m: q\min(r_m,Q-r_m)< pQ,\quad r_m=mP\bmod Q\}.
```

The strict test is valid because $`s<b`$ even when the sampled list covers with equality at radius $`s`$.

The [search](cover.cpp) tests whether one can meet every $`E_t`$ with total cost at most $`\sum_{m\le k} w_m-1`$. A test containing another required set may be discarded. Store the remaining tests, a set of still available multipliers and the remaining budget. A negative budget fails. An empty family of remaining tests succeeds with nonnegative budget. Otherwise take a test with the fewest available multipliers. Branch on its first chosen multiplier in increasing order. Pay its price, remove the tests it meets, and exclude it and all earlier choices on this test from further selection. Every feasible completion has such a first multiplier and appears in the corresponding branch. This proves the recursion by induction on the available set.

There are no successful searches. All sets fit in 64 bits, with at most 60 labels. The table checks $`1\le p\le q\le100`$ and prices at most $`10^6`$. The integer products used in the residue tests are at most $`60^2\cdot100^2`$, and the budget fits in a signed 64-bit integer.

## 3. Integration

For almost every $`s\in(a,b)`$ apply (1) to the random set from the common-list consequence and take expectations. This gives

```math
\sum_{m=1}^n w_m
(F(ms)-1_{\{ms<1\}})\ge0.
```

Integrate over each interval and sum. The substitution $`y=ms`$ gives

```math
99998\int_h^1(1-F)
  \le\int_h^1 W(1-F)
  \le\int_1^3 WF
  \le86155\int_1^3 F
```

by (2). In the integrals the products are pointwise. The proof of [stability](README.md#3-the-comparison) also needs the separate estimate below $`h`$.

The search for the table used linear optimization with one variable per multiplier per interval, enforcing (1) on short covering lists and lower bounds on the sums of the cheapest prices for longer lists. Rounding down prices on the reference list and up on the other labels preserves (1). Only the supplied integers and the two finite comparisons enter the proof.
