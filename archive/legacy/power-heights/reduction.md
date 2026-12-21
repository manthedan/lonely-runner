# Preparing the lists

[Main results and proof index](README.md)

## 1. Dividing out a common factor

Use the [hypotheses of Theorem 1](README.md#1-statement) and a large family. The sum over all positive $`g`$ of the number of labels divisible by $`g`$ in the first role is at most $`N^{1+o(1)}`$ by the divisor bound. The same holds in the second role. At a fixed $`G=g`$, the weight is bounded by the product of these two counts times a subpower, by (2). If the total weight is large, for some $`g`$ the weight at $`G=g`$ is large. Indeed for any $`\epsilon>0`$ the $`g`$ with one count below $`N^{1-\epsilon}`$ cost at most $`N^{2-\epsilon+o(1)}`$, and there are at most $`N^{\epsilon+o(1)}`$ choices remaining. One can take $`\epsilon`$ going to zero sufficiently slowly.

Fix $`G`$ there, divide all labels by it and continue to use $`x_i`$ for the results. The exponent of the largest label is now $`\mu`$. All gcds across a record are subpower. We may require in addition

```math
\gcd(a_i,a_j)\lesssim1\qquad(i\ne j). \tag{4}
```

In fact any common divisor divides the third label by primitivity. For each fixed label pair including that third label, the weight with such a divisor greater than $`N^\epsilon`$ is bounded by $`N^{-\epsilon+o(1)}`$ by (2) and the divisor bound. Again let $`\epsilon`$ decrease sufficiently slowly. Split all label and absolute coefficient ranges into dyadic intervals, fix the ordering of the label sizes and keep a large part. Use

```math
Y_i/2<x_i\le Y_i,\qquad M_i/2<|a_i|\le M_i,
  \qquad Y=\max_i Y_i,\qquad M=\max_i M_i.
```

## 2. Crossing between positions

We can enforce

```math
(x_i,x_j)\lesssim1\qquad
\text{for every two labels in different retained lists}. \tag{5}
```

For each prime through the largest label take a nonnegative integer $`e_p`$ with

```math
\Pr(e_p\ge j)=p^{-2j}\qquad(j\ge0).
```

Independently assign the prime uniformly to one of the three positions, using independent choices for different primes. A label is kept if each prime at which its valuation exceeds $`e_p`$ is assigned to its position. Write $`B=\prod_p p^{e_p}`$, which bounds every cross gcd of kept labels.

For one record let $`b_p`$ be the second largest valuation at $`p`$. Then $`\prod p^{b_p}`$ is subpower by the three gcd bounds. The event $`e_p\ge b_p`$ at all primes has probability $`\prod p^{-2b_p}\gtrsim1`$. Given this event, the excesses $`e_p-b_p`$ have the original joint law. The expectation of $`\sum_p e_p\log p`$ in that original law is bounded uniformly by $`\sum_p\log(p)/(p^2-1)`$. Thus with conditional probability at least half we have $`B\lesssim1`$, using a common bound for all records. Given such exponents, at most one position of this record needs a specified assignment at each prime. There are only $`o(\log N)`$ primes dividing the product of the labels, by polynomial height. The record is therefore retained with probability $`\gtrsim1`$ together with $`B\lesssim1`$. Take a realization keeping a large family and having this bound.

Starting at this weight $`W`$, delete labels with current incident weight below $`W/(6N)`$ until stable. The cost is at most $`W/2`$. In any role, every subset of $`N^{1-o(1)}`$ surviving labels now meets a large family. Call the surviving lists $`V_i`$. In particular they all have size $`N^{1-o(1)}`$ by (2).

Write $`E(V)`$ for the number of ordered quadruples in $`V^4`$ with $`v_1+v_2=v_3+v_4`$. We first note that no $`V_i`$ can contain $`\gtrsim N`$ labels on a translated arithmetic progression of length $`\lesssim N`$, even on a subsequence. We prove this in §3. Thus each $`Y_i`$ has exponent strictly greater than one after passing to a subsequence, since otherwise the interval $`[1,Y_i]`$ suffices.

We claim that no list allows a fixed power saving in additive energy. In [rational centers](centers.md) we exclude

```math
E(V_i)\le N^{3-\xi}\quad\text{for some role }i
\text{ and fixed }\xi>0. \tag{6}
```

Use $`h_i=Y_i/N`$ and $`h=Y/N`$ in that argument. There is [an analytic bound](fourier.md) on one residual integral and [an exclusion of assignments](projection.md) which applies in particular to the remaining roles.

To see how exclusion of (6) proves the theorem, first take $`i=1`$. We have $`E(V_i)\gtrsim N^3`$, so there are $`\gtrsim N^2`$ pairs with a sum having $`\gtrsim N`$ representations by dyadic selection. The number of these sums is $`\lesssim N`$. The [elementary graph argument for small difference sets](../short-span/dilate.md#7-a-large-dilate) now gives a subset as in (3). Its incident weight is large by the pruning. Restrict to these records and prune the three lists again by the same rule with the new weight. All retained lists still have size $`\gtrsim N`$, satisfy (4)–(5) and have no such progression. Thus we may repeat for the second position and then for the third. The final participating subsets have size $`\gtrsim N`$ by (2) and keep the upper difference bounds. Restore the common divisor $`G`$ to obtain (3) as stated.

## 3. The modulus

In the divided labels choose $`Z`$ for any position, restricting it if desired to any subset of $`\gtrsim N`$ labels in the pruned family, $`X`$ for another role with $`[x]=\mu`$, and $`Y'`$ for the remaining one. Write the equation as $`a x+b y+c z=0`$. There is one $`x`$ with $`\gtrsim N`$ choices of $`y`$, each giving records with $`\gtrsim N^\alpha`$ distinct $`|c|`$. Indeed some $`x`$ has weight $`\gtrsim N`$. Each pair has weight $`\lesssim1`$, so $`\gtrsim N`$ choices of $`y`$ have weight $`\gtrsim1`$. Each $`|c|`$ at such a pair costs at most $`N^{-\alpha+o(1)}`$ by (2). Use (4)–(5) on these records, as these were imposed before (3).

Fix $`d=(x,c)=d_b d_y`$ with $`d_b\mid b`$ and $`d_y\mid y`$, keeping $`\gtrsim N`$ choices of $`y`$ with $`\gtrsim N^\alpha`$ values each. This is possible since $`d\mid b y`$ and $`d\le(c,b)(x,y)\lesssim1`$. Divide to get

```math
a x'+b'y'+c'z=0,\qquad
x'=x/d,\quad b'=b/d_b,\quad y'=y/d_y,\quad c'=c/d.
```

As $`(x',c')=1`$, $`u=(x',y')\lesssim1`$ divides $`z`$. The choices of $`d,d_b,d_y,u`$ can all be made common over the retained $`y`$, by pigeonholing first within each $`y`$ then across them. Divide $`x',y',z`$ by $`u`$. If $`Z`$ satisfies (3) the set of eligible $`z/u`$ has small additive growth in the sense that it has difference set of size $`\lesssim N`$ and a sum of any fixed number of signed copies also has size $`\lesssim N`$, by (3) and the difference estimates in the cited graph argument. We allow the eligible set to be smaller than $`N^{1-o(1)}`$ here.

Take $`R=x'/u`$ and $`L=-(y'/u)^{-1}\pmod R`$. Reducing $`b'/c'`$ cancels a subpower factor by (4), coprime to $`R`$. After changing signs to make denominators positive we have obtained

```math
B/C\equiv L(z/u)\pmod R,\quad
(B,C)=1,\quad (C,R)=1,\quad
[B]=[C]=\alpha,\quad [R]=\mu \tag{7}
```

with $`\gtrsim N^\alpha`$ distinct $`C`$ per $`y`$ at this same modulus $`R`$, with $`L`$ depending on $`y`$. All reductions have retained this many denominators since a given $`C`$ can come from at most subpower many $`|c|`$.

Suppose now $`Z`$ was chosen on a translated progression of length $`\lesssim N`$. Restricting to multiples of $`u`$ and dividing by $`u`$ leaves a translated integer progression of at most this length containing all eligible $`z/u`$. Fix any one of the retained $`y`$.
The rows consisting of a digit in that progression and a constant one have all square minors bounded by $`N^{1+o(1)}`$. Apply [the congruence determinant with one dense coordinate](../slope-sieve/sieve.md#1-the-congruence) to (7) with modulus $`R`$, variable $`C`$ and minor exponent one, precisely as in [the positive-exponent argument](../critical-triples/progression.md#3-positive-exponent-heights-at-a-pair). It gives $`\mu\le1+\alpha`$. This contradicts (1), proving the progression exclusion used above.
