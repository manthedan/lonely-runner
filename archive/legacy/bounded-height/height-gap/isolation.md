# Quantitative isolation of the interval and its double

[Main results and proof index](README.md)

In this chapter $`C=7/3`$ and we use the hypotheses of Theorem 2. Recall the [limiting inputs](README.md#3-limiting-inputs). At every limiting profile $`F`$ define

```math
\begin{aligned}
  X&=\int_{0<v<7/9}(1-F(v))\,dv,\\
  Y&=\int_{\substack{1<v<C\\v\ \mathrm{odd}\ \mathrm{or}\ v\notin(14/9,2)}}F(v)\,dv,\\
  A&=\int_{\substack{0<v<2\\v\ \mathrm{even}}}(1-F(v))\,dv,\qquad
    B=\int_{\substack{0<v<C\\v\ \mathrm{odd}}}F(v)\,dv.
\end{aligned}
```

Use Lebesgue times normalized Haar measure. Real ranges and congruence conditions always refer to the appropriate components of the label.

**Isolation lemma.** Either $`F`$ is the unit interval profile, or $`X\ge Y>3/40`$. Independently either $`F`$ is the even interval through two, or $`A\ge B>1/10`$.

The two normalized symmetric differences have limiting lower bounds $`X+Y`$ and $`A+B`$ respectively, by integration over the indicated sets with null boundaries. Thus along each convergent subsequence the normalized symmetric difference from $`\{1,\ldots,N-1\}`$ tends either to zero or to more than $`3/20`$. For the double the alternatives are zero or more than $`1/5`$. In particular for the exact problem with $`N-1`$ speeds, the [replacement theorem](../replacement.md) shows that all sufficiently large counterexamples at this height would have distances greater than those fixed fractions. No assumption on the digit dependence of $`F`$ is made.

## 1. The two budgets

The pure test at $`7/9<h<1`$ gives $`F(h)+F(2h)\ge1`$. Indeed no multiple above the second is within height, and an absent pair would leave strict clearance at a positive proportion of reduced fractions of denominator $`h`$ on each compact subrange. Equivalently this is the high pure test of the row argument. Thus holes there cost at least their entire measure in the even positions of $`(14/9,2)`$, since the real factor two cancels the compact index two. The total mass is at most one. This proves $`Y\le X`$. The inequality $`B\le A`$ follows immediately from the same total.

At a missing speed $`h`$ with $`F(h)<1`$, write $`x`$ for its positive real position. Denote the normalized fraction of odd-prime units relative to its divisors by

```math
r(h)=\prod_{\substack{p\mid h\\p\ {\mathrm{odd\ prime}}}}(1-1/p).
```

This is positive almost everywhere, since the mean sum of the reciprocals in the product is at most $`\sum_p p^{-2}`$. We will obtain lower bounds on $`Y`$ or $`B`$ as multiples of $`r(h)`$.

## 2. A missing speed as an inverse residue

Take an independent denominator label $`q`$ of real size $`z`$ with

```math
\max(x,(C+x)/2)<z<2
```

and $`\gcd(h,q)=1`$ on the profinite component. In either application we have $`z>1`$. The inverse fraction test requires one of $`h,q,q-h,q+h`$, counting candidates above the height as absent. Indeed only residue classes $`0,\pm h`$ are possible, and $`2z-x>C`$. In the limiting law this gives

```math
F(q)+F(q-h)+F(q+h)\ \ge\ 1. \tag{1}
```

To justify (1), the exception count on each compact real subrange is $`o(N^2)`$ by the usual disjoint intervals about reduced fractions, using a bounded number of representatives for an inverse residue. For the limiting marks condition on absence at $`h`$. The other three marks separately have their usual marginal densities by two-form independence. No independence of all four is needed. Disintegration gives (1) for almost every missing $`h`$ and almost all the indicated primitive $`q`$.

For $`0<x<7/9`$ set $`L_0=\max(1+x,(C+x)/2)`$. Use (1) in the following intervals and parity classes.

```math
\begin{array}{c|c|c}
  h&q&\text{real range of }q\\\hline
  \mathrm{even}&\mathrm{odd}&(L_0,2)\\
  \mathrm{odd}&\mathrm{even}&(L_0,14/9)\\
  \mathrm{odd}&\mathrm{odd}&(\max(L_0,2-x),\min(2,14/9+x)).
\end{array}
```

Every position on the left of (1) lies in the region counted by $`Y`$ or above height. In the last row the two even outputs lie below $`14/9`$ and above two respectively. All the displayed parity choices guarantee primitivity at two. For each fixed real value the remaining primitive restriction has probability $`r(h)`$.

For the second budget use $`h`$ even with $`0<x<7/6`$. Take $`q`$ odd in $`((C+x)/2,2)`$. All three positions in (1) are odd, hence are charged to $`B`$ when within height.

To count these costs, for a real interval of length $`L`$ use the quantity

```math
W(L,t,d)=
  \max\left(\frac Ld,\ \max_{0\le j\le20}
  \left[jt+\min(t,L-djt)\right]\right)
```

where terms with $`L<djt`$ are omitted, and use zero at nonpositive $`L`$. Take $`(t,d)=(x,3)`$ when $`h`$ is even and $`(2x,2)`$ when $`h`$ is odd. The cost is at least $`W(L,t,d)r(h)/2`$ in the appropriate budget. Indeed using the entire interval gives overlap at most $`d`$, because at odd $`h`$ the center is in a different parity from the two other outputs. Alternatively take $`j`$ intervals of length $`t`$ starting at offsets $`0,dt,\ldots,(j-1)dt`$, then the first $`\min(t,L-djt)`$ of the remaining interval. No two real positions used differ by a positive multiple of $`t`$ below $`dt`$. Thus no overlap is possible on any of the output labels. Integrate (1) with the factor $`1/2`$ for the parity of $`q`$. Each affine map $`q\mapsto q,q-h,q+h`$ preserves product measure. At odd $`h`$ use the longer of the two available intervals.

One more case is needed for $`B`$. Suppose $`7/6<x<2`$, $`h`$ even and missing. Take $`h`$ itself as the denominator with odd primitive inverse residue $`u`$ of real position in $`(0,x/2)`$. There are no available multiples, and all the possible remaining speeds are

```math
u,\ h-u,\ h+u,\ 2h-u.
```

Each is odd. As before conditioning on absence at $`h`$ proves that their four densities sum to at least one. Their real intervals are disjoint. Consequently $`B\ge xr(h)/4`$.

## 3. Occupancy consequences

The preceding bounds have the form $`Y\ge k(x,i)r(h)`$ or $`B\ge k(x,i)r(h)`$ for parity $`i`$ of $`h`$ in the relevant real interval. Write $`f_1(m)`$ and $`f_2(m)`$ for the total product measure of positions in the respective domains satisfying $`k(x,i)r(h)\le m`$. The indicator of the missing set majorizes $`1-F`$. Thus

```math
Y\le X\le f_1(Y),\qquad
B\le A\le f_2(B).
```

The [exact calculation](check_isolation.py) gives $`f_1(m)<m`$ for $`0<m\le3/40`$ and $`f_2(m)<m`$ for $`0<m\le1/10`$.

We give details of that finite comparison. Use real cells $`(i/b,(i+1)/b)`$ with $`b=1800`$, taking a uniform lower bound on each $`k`$ in units $`1/(4b)`$. In the interval length formulas minimize each upper endpoint and maximize each lower endpoint. In $`W`$ use the lower endpoint of $`t`$ for positive terms and the upper endpoint for the subtraction $`djt`$. Only use the term if the resulting subtraction fits. All these replacements decrease the bounds. For the case $`7/6<x<2`$ use the left endpoint in $`x/4`$.

For an integer $`e`$ and any set of odd primes the inverse moment of the corresponding partial product is

```math
\prod_p\left(1+\frac{(p/(p-1))^e-1}{p}\right).
```

Use upward rounding on the grid of denominator $`10^{15}`$ after multiplying each factor. For $`p>10000`$ and $`e\le48`$ the individual factor is at most $`1+2e/(p(p-1))`$ by the binomial series bound $`(1+u)^e\le1/(1-eu)`$ for $`0\le eu<1`$. The remaining product is at most $`1/(1-2e/10000)`$. The checker verifies $`k\ge1/13`$ on every cell. Thus the second inverse moment alone proves both strict bounds through $`1/1000`$ by Markov's inequality.

For other $`m`$, enumerate the masks of odd primes through 23 with their exact probabilities. Conditional on any one, let $`r_0`$ denote its contribution to $`r(h)`$. For any $`0\le z\le1`$ the conditional probability of $`r(h)\le z`$ is at most $`\min(1,M(z/r_0)^{48})`$, where $`M`$ is the upper bound on the 48th inverse moment for the remaining primes. Use these bounds, averaged with the exact mask weights and rounded upwards as in the code. Divide $`m`$ into intervals $`((j-1)/1000,j/1000]`$. With $`k\ge a/(4b)`$ in a real cell, take $`z=\min(1,\lceil4bj/a\rceil/1000)`$. The calculation compares the resulting probability integral to the lower endpoint of the $`m`$ interval, including the factor $`1/(2b)`$ for each parity cell.

If $`Y=0`$, the argument gives $`X=0`$. Almost every label at real size $`7/9<x<1`$ also has density one. Otherwise take $`q`$ odd with $`1+x<z<2`$ in (1), giving three positions all in the region of $`Y`$ or beyond height. This contradicts $`r(h)>0`$. Hence the unit interval profile follows from the total mass bound. If $`B=0`$, the proof already gives $`A=0`$, forcing the even interval. This proves the isolation lemma and Theorem 2.
