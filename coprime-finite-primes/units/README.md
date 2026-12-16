# A quantitative unit gap for coprime-sum-free sets

We prove that every maximizer
of sufficiently large order prime to 30 contains many units,
without knowing the value of the maximum. The proof includes a
small finite linear programming certificate checked by [check.py](check.py).

## 1. The bound

Let $`n>1`$ be coprime to 30, $`G=\mathbf Z/n`$ and $`P`$ the largest
prime divisor of $`n`$. Write $`\mu`$ for normalized counting measure.
Call an additive triple $`x,y,x+y`$ primitive if $`(x,y,n)=1`$.
Let $`M(n)`$ be the maximum size of a set with no primitive triples,
and put

```math
T=\max(1/3,M(n)/n),\qquad
j=\max(0,\lceil\log_2(P/10000)\rceil),\qquad
g_P=\frac{19}{10000}\left(\frac{13}{13+j}\right)^{10}.
```

**Theorem.** Every set $`A\subset G`$ with no primitive triples satisfies

```math
\mu(A\setminus G^\times)\le T-g_P.
```

In particular, every maximizer contains at least $`ng_P-1/3`$ units.
Indeed the ordinary middle third gives $`M(n)\ge(n-1)/3`$.

We prove the same bound on the mean of any function $`f:G\to[0,1]`$
that vanishes on the units and is feasible, meaning on each primitive
triple where the three values are positive they sum to at most one,
counting multiplicity. Indicators of sets without primitive triples
are feasible. The two outside inputs are the [rank lemma](../../coprime-thirds/rank.md)
and the identity [Section 3 of the one-third sampling note](../multipliers.md)
that the maximum feasible mean is exactly $`T`$. In fact we need only
the upper bound by $`T`$ on the feasible mean on any quotient of $`G`$.
This follows by pulling the function back since primitive triples
map to primitive triples.

## 2. Ternary rounding with nested supports

For any finite set with a specified family of ordered triples, a
feasible function $`f`$ is the pointwise mean, for $`0\le t<1`$, of
feasible functions $`f_t`$ with values $`0,1/3,1`$, such that

```math
t\ge3f(i)\ \Longrightarrow\ f_t(i)=0. \tag{1}
```

Specifically among the vertices $`i`$ with $`t<3f(i)`$, call a vertex
isolated at $`t`$ if it lies in no triple entirely among these vertices.
Before isolation and while present let $`f_t(i)=1/3`$. Suppose a
vertex first becomes isolated at $`\tau<\min(1,3f(i))`$ and set
$`f_t(i)=1`$ for $`\tau\le t<f(i)+2\tau/3`$, then zero. Elsewhere
give value zero. The upper endpoint of the interval of ones is at
most $`3f(i)`$. It is also at most one. This is immediate at
$`\tau=0`$, while for $`\tau>0`$ just before isolation a triple
through $`i`$ has two other positions with original values at least
$`\tau/3`$, giving $`f(i)+2\tau/3\le1`$. Any vertex with
$`f(i)>1/3`$ is isolated before time one, since a triple through it
surviving up to time one would violate feasibility. Thus the
integrals give back $`f`$ at every vertex. No triple of positive
values can meet a one, proving feasibility.

## 3. The primes up to 61

Suppose for now the prime factors of the order are all at most 61.
If the order is divisible by 11 we will prove the bound
$`4/11-78/1000`$. In that case $`T\ge4/11`$ by lifting a maximum
sum-free set modulo 11. Otherwise we prove $`1/3-78/1000`$.

We may adjoin all missing prime factors from $`7`$ through $`61`$,
still omitting 11 in the second case. Pullback preserves both
feasibility and vanishing on units. The label of $`x`$ is its
**mask**, the set of primes dividing $`x`$ among these prime
factors. Write $`\alpha_S`$ for the mean value on mask $`S`$, so
$`\alpha_\varnothing=0`$. Write $`U=\prod_q(1-1/q)`$ with the product
over the prime factors present after enlargement. The mean to be
bounded is

```math
\sum_{S\ne\varnothing}
U\left(\prod_{q\in S}\frac1{q-1}\right)\alpha_S.
```

We claim that for any five disjoint nonempty masks $`S_0,\dots,S_4`$
whose union contains seven,

```math
2\alpha_{S_0}+\sum_{i=1}^4\alpha_{S_i}
  \le 10/3. \tag{2}
```

### 3.1. A design on nine vertices

Take two copies $`A,B`$ of $`\mathbf F_4`$ and an extra vertex $`w`$.
Color the pairs within either copy with color zero, 12 edges in
all. For each $`i\in\mathbf F_4`$ use a separate one of the four
remaining colors on the matching of $`A_x`$ with $`B_{x+i}`$.
Enlarge one matched pair to a triple with $`w`$ by adding both
incident edges of the same color. Use the pair with $`x=\omega i`$
for a fixed $`\omega\in\mathbf F_4\setminus\{0,1\}`$. Both $`\omega i`$
and $`(1+\omega)i`$ run through all four labels, so each edge with
$`w`$ is colored once. Each of the four remaining colors covers six
edges. Every color is a disjoint union of complete graphs of sizes
at most four.

Give the nine vertices random labels in the enlarged cyclic group.
At each prime $`q\in S_i`$ the connected components of color $`i`$,
including isolated vertices, get distinct first digits sampled
uniformly without replacement modulo $`q`$. Only five or fewer
components are needed in any one color. At an unused prime assign
nine distinct first digits, possible since seven is used. Take all
higher digits uniform and independent, with all prime choices
independent. For every ordered pair of distinct vertices the
difference has exactly the mask of its edge color, and is uniform
among residues with that mask. In a triangle the three differences
satisfy an additive relation. This relation is primitive unless all
three edges have the same color, since different colors have
disjoint masks.

### 3.2. Counting edges

On the nine vertices, a graph in which every triangle is
monochromatic for this fixed coloring has at most 20 edges.
If the graph is triangle-free use Mantel’s theorem. Every
triangle lies in a single color component, so at most one
outside vertex can have two or more neighbors on it.

First suppose the graph contains a four-clique. Every edge of
that clique has the same color, and no outside vertex has two
neighbors in it. Removing the clique loses at most $`6+5=11`$
edges. On the remaining five vertices one has at most seven
edges. Indeed a triangle-free graph has at most six, another
four-clique leaves just one further vertex and at most one
incident edge, and in the absence of a four-clique a triangle
costs at most $`3+2+1=6`$ edges to remove, with at most one left.

If there is no four-clique, the exceptional outside vertex
has at most two neighbors on a triangle. Removing a triangle
then loses at most $`3+2+5=10`$ edges. On the remaining six
vertices a triangle-free graph has at most nine edges, and
removing another triangle loses at most $`3+2+2=7`$, leaving at
most three. This proves the bound.

Fix any ordering of the nine vertices. Give an edge the value of
$`f`$ on the later label minus the earlier label. These values are
feasible for all nonmonochromatic triangles. Their sum is at most
20. To see this apply §2. At each time retain all edges assigned
one and those with value $`1/3`$ crossing an independent random
bipartition. The latter edges alone have no triangle, and any
triangle meeting a one is monochromatic by feasibility. Thus the
expected number retained is at most 20 and at least the sum of
the ternary values. Integrating gives the claim. Averaging over
the vertex labels gives (2), since the expected sum is
$`12\alpha_{S_0}+6\sum_{i=1}^4\alpha_{S_i}`$.

### 3.3. The certificate

Use masks of sizes one, two and three, listed first by size then
lexicographically by their increasing primes, with indexing from
zero. Each line of [mask14.dat](mask14.dat) or [mask15.dat](mask15.dat)
is a positive integer $`b`$ followed by five indices. Use (2) on
these five masks, in order, with multiplier $`b/10^{11}`$. Subtract
the weighted coefficients from the objective. Bound each remaining
coefficient by its positive part, using only $`0\le\alpha_S\le1`$.
The masks of size at least four can be charged at full weight.
[The checker](check.py) verifies all incidences and both claimed
bounds with rational arithmetic. The tables were found by linear
programming over a sample of admissible inequalities and rounding
the multipliers. No numerical solver is used in verification.

## 4. Propagating the gap

Consider an intermediate cyclic quotient split as $`D\times R`$,
with $`R`$ made of the full prime powers from one block of large
primes and $`D`$ made of the preceding primes. Suppose in $`D`$
the mean of every feasible function vanishing on units is at most
$`T-g`$. The parameter $`T`$ throughout is the one for the final group.
The trivial quotient is harmless, with only the unit label and
maximum feasible mean $`1/3`$.

Let $`H\ge7`$ be a lower bound for the primes in the block. For a
feasible function in the product vanishing on units, denote its
$`R`$ fiber means by $`a_i`$ and put

```math
h_i=\left(\frac{Ha_i-1}{H-1}\right)_+,\qquad
L_H(x)=\min\left(Hx-1,\frac{Hx-1}{H-1}\right).
```

Then $`h`$ is feasible on $`D`$. Indeed for the original function the
three $`L_H`$ values on a primitive triple sum to at most one.
If one value of the original function is zero this uses
$`L_H(0)=-1`$. Otherwise use $`L_H(x)\le x`$. Average away one prime
power at a time using the rank lemma with parameter $`H`$. In a
relation of the remaining labels expose the digits of that power
from lowest to highest. At a primitive first-digit pair all
higher-digit choices satisfying addition with the fixed carries
are allowed. Thus the rank lemma first averages the top digits,
then the successive lower digits, where each carry is just a
translation of the output row. The last application at the first
digits omits the single pair $`(0,0)`$. Hence on each primitive
triple in $`D`$ the three $`L_H(a_i)`$ sum to at most one. On any
triple with all $`h_i`$ positive these are exactly those $`h_i`$.

Let $`\rho`$ be an upper bound for the fraction of nonunits of $`R`$,
with $`\rho\ge1/H`$. On unit labels in $`D`$ we have $`a_i\le\rho`$,
hence $`h_i\le r=(H\rho-1)/(H-1)`$. Assume $`3r<1`$. By (1),
in rounding $`h`$ the resulting ternary functions vanish on units
at every $`t\ge3r`$. Thus

```math
\mathbb E h\le T-(1-3r)g,\qquad
T-\mathbb E a\ \ge\
(1-3\rho+2/H)g-\frac{2}{3H}. \tag{3}
```

Here we used $`a_i\le 1/H+(1-1/H)h_i`$ and $`T\ge1/3`$.
An empty block obeys the same conclusion because the new lower
gap is no larger than the old one.

Use (3) up to 10000 with endpoints

```math
61,\ 113,\ 251,\ 547,\ 1201,\ 2647,\ 5351,\ 10000.
```

Include primes strictly above each left endpoint and at most the
next endpoint. Use the smallest possible prime as $`H`$, and take
$`\rho=1-\prod_q(1-1/q)`$ over all primes in the block. The checker
verifies the factors in (3) are positive and the gap starting at
$`78/1000`$ stays above $`19/10000`$, including when stopping at any
of the earlier endpoints.

For the remaining blocks take $`H=10000\cdot2^j`$ and primes
strictly above $`H`$ through $`2H`$, starting at $`j=0`$. Put $`t=13+j`$.
All these primes divide $`\binom{2H}{H}\le 4^H`$, so their reciprocal
sum is at most $`2/\log_2 H\le 2/t`$. Thus use $`\rho=2/t`$.
We show that an incoming gap

```math
g_j=\frac{19}{10000}(13/t)^{10}
```

yields at least $`g_{j+1}`$. Indeed

```math
\left(\frac{t}{t+1}\right)^{10}\le1-\frac{6.7}{t},
  \qquad
  \frac{0.7}{t}g_j\ge\frac{2}{3H}.
```

For the first, multiply $`1-6.7/t`$ by the first four terms of
$`(1+1/t)^{10}`$. The result exceeds one since
$`3.3-22/t-181.5/t^2-804/t^3>0`$ at $`t\ge13`$. For the second use
$`2^j(13/(13+j))^{11}\ge3/4`$ by direct checking for $`j=0,1,2,3`$,
followed by an increasing sequence since $`2(16/17)^{11}>1`$.
This proves the claim by (3) and finishes the theorem.

Run the checker from this directory with Python 3.

    python3 -IB check.py
