# Estimating variations over primes from eleven up

We prove (4) of [the main argument](README.md) by combining (11) of [the row counts](rows.md) with finite tables. Work at a fixed bit $`i`$ with a fixed choice of $`\beta_i`$. We may and do take the prime divisors of $`m`$ to be all primes from seven through a cutoff at least 263. Exponents are arbitrary positive integers.

## 1. Prices and levels

Suppress $`i`$ in $`P_T,Q_T`$. The input $`P_T`$ is a conditional average of the single price in (11), with its bit, seven coordinate and all finite digits averaged given the speed mask. Each tail prime $`p\mid m`$, $`p\ge11`$, has probability $`1/p`$ of inclusion in a uniform mask. In the input condition the speed mask to avoid $`T`$. Define

```math
\delta_p(T)=P_T-P_{T\cup\{p\}}\quad(p\notin T).
```

Take $`y=\phi(d)`$ with $`\phi`$ as in the main proof. Write $`f_T(y)`$ for the mean upper occupancy on this denominator class at depth $`d`$. Extend it by one below $`\phi(0)`$ and by zero above $`\phi(c)`$. By (2) in the main proof $`f_T(y)=1`$ almost everywhere below $`P_T`$, and

```math
Q_T-P_T=\int_{P_T}^\infty f_T(y)\,dy.
```

At an active prime $`p\notin T`$ we will use rates $`\lambda_p(u)\ge0`$ for $`0<u\le1`$. There are also rates $`\eta_p(u)`$ for an earlier prime $`\ell\notin T`$, $`11\le\ell<p`$, which we use only for $`\ell\le61`$. At almost every $`y`$ we have the implications

```math
\begin{aligned}
  f_T(y)<u\quad&\Longrightarrow\quad
    y\ge P_T+(p-1)\lambda_p(u)\delta_p(T),\\
  f_T(y)<u\quad&\Longrightarrow\quad
    y\ge P_T+(p-1)\eta_p(u)G^\ell_p(T),\\
  G^\ell_p(T)&=\delta_p(T)-(1-1/\ell)\delta_p(T\cup\{\ell\}).
\end{aligned} \tag{12}
```

In the second implication the rate applies only to speed labels divisible by $`\ell`$. We call such a label tagged. Conditioning on $`\ell`$ shows that the part of $`\delta_p(T)`$ from tagged speeds is exactly $`G^\ell_p(T)`$.

Choose the largest base $`P\le p`$ from

```math
11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,97,131,263.
```

Each row $`P,h,k,t`$ in [ordinary.txt](ordinary.txt) gives rate $`t/(n+t)`$ on $`0<u\le(k-h)/(n-h)`$, with $`n=Ph`$. For [tag-rates.txt](tag-rates.txt) the format is $`P,h,s`$ followed by integers $`t_j`$ starting at $`j=1`$. The $`j`$th test gives rate $`t_j/10000`$ on the same interval with $`k=h+js`$. Take the maximum of the applicable rates and zero in each family separately. At eleven the tagged rate is zero.

Indeed when $`f_T(y)<u`$, fixing the denominator labels away from $`p`$ gives some slices with occupied fraction below $`u`$ among the units at $`p`$. One may choose slices in every required full-measure set. In such a slice take $`E`$ to consist of the unit $`p`$-coordinates where the denominator density is below one. With $`\mu`$ the uniform law at this prime,

```math
\mu(E^c)<1/p+(1-1/p)u\le 1/P+(1-1/P)u\le k/n.
```

The rate $`\lambda`$ means using $`(1-\lambda)\mu+\lambda\mu_0`$ in place of $`\mu`$ at the active prime for speed labels, where $`\mu_0`$ is uniform on the multiples of $`p`$. Its price increment is $`(p-1)\lambda\delta_p(T)`$ by conditioning. The tagged test makes this replacement only on the tagged positions, so it gives the second increment in (12). The same tests apply above the cap by the endpoint version of (11). There are only finitely many thresholds, and a zero rate uses just the basic law.

## 2. Local integer tests

For the ordinary rates use the integer state, bounds and rounding of [the large-prime paper, Section 3](../large-primes/), with these specifications.

* At $`P\ge67`$ use $`D_*=0`$ and the basic double and difference bounds.
* For $`P<67`$ we have $`P=p`$. Use the two improved bounds of [the factor-seven paper, Section 2](../with-seven/) as well as the coefficient test $`D_*`$. Use $`q=p^3`$ for $`p=11,13`$ and $`q=p^2`$ for the others. The proof of the coefficient test in the large-prime paper applies to either power. Pull back to an order divisible by $`q`$ when necessary. A projection on a pullback gives exactly the pulled back set of hits for each output coordinate individually. For differences lift a first input and then add the prescribed difference, and for doubles the prescribed double determines the first input.

Here are details to fix the rounding convention. For active-coordinate holes $`A,B`$ put $`a=\lfloor n\mu(A)+R\rfloor,\ b=\lfloor n\mu(B)+1-R\rfloor`$ with common uniform $`0<R<1`$. Use separate independent uniform thresholds to turn the two $`\mu_0`$ masses into flags $`f,g`$. Write $`u,d`$ for lower bounds in grid units on doubled and difference projections in the sense of the child corner

```math
(n-u,n-d,1-z,1-v),\quad
z=f\mathbf1_{b>k},\qquad v=\mathbf1_{a+b>n+k}.
```

The difference charge is $`d+tv`$ at ordinary weights with denominator $`n+t`$. Use $`u=a`$ for $`b>k`$, $`d=n`$ for $`v=1`$. Otherwise

```math
\begin{aligned}
  u&=(a-\min(k,k+h+1-b))_+ ,\\
  d&=\max(0,a-k-1,b-k-1,a+b-k-2h-1,D_*).
\end{aligned}
```

The two improvements at $`p=P<67`$ replace the loss in $`u`$ by

```math
\min\big(k,\max(k+\lceil h/p\rceil-b_0,\ h(\lfloor(k-1)/h\rfloor-\lfloor b_0/h\rfloor))\big),
  \qquad b_0=(b-1)_+,
```

and increase $`d`$ to at least $`h(\lfloor(a-1)/h\rfloor+\lfloor(b-1)/h\rfloor)-k`$ when $`a,b>0`$ and $`v=0`$. The coefficient bound takes $`K=\lceil kq/n\rceil`$. Whenever

```math
i+j=d_0+K,\quad 0\le d_0<q,\quad
[X^i]\,(1-X)^{d_0}(1+X)^K\ne0\pmod p,\qquad
in/q\le a-1,\quad jn/q\le b-1,
```

use $`\lfloor d_0n/q\rfloor`$, or $`\lfloor(d_0+1)n/q\rfloor`$ if one exponent can be increased by one within its size bound. Take the maximum over all such tests and zero.

[The ordinary checker](ordinary.cpp) constructs a table with price of a single input $`a+tf`$ and total $`n+t`$. For each state it verifies that the potential is symmetric, nonnegative, at least the loss (sum of the input prices less the total), at most each individual input price and at most the difference charge. It also checks that the potential is at most the minimum child potential less child loss on the entire lower box at the indicated corner and at its swap. The minima are computed by successive minima in each coordinate. Averaging the tables as in the large-prime paper gives the required potentials.

## 3. A weight depending on an earlier prime

Fix $`\ell`$ as in Section 1. At the earlier prime put $`r=h'/q'\bmod\ell`$, where $`h'`$ is the first speed input and $`q'`$ the fixed denominator. The two inputs and their difference are tagged for $`r=0,1,1/2`$ respectively. Child order before a possible swap corresponds to $`2r`$ and swapping corresponds to $`r\mapsto1-r`$. Use the following modes, retaining the indicated transitions before a possible swap.

| Mode | Allowed $`r`$ | Child |
|---|---|---|
| $`A`$ | $`0`$ | $`A`$ |
| $`B`$ | $`1`$ | $`C_2`$ |
| $`F`$ | $`r\ne0,1`$ | $`B`$ if $`2r=1`$, otherwise $`F`$ |
| $`C_2`$ | $`2,-1`$ | $`C_1`$ |
| $`C_1`$ | $`4,-3,-2,3`$ | $`F`$ |

The labels on each countdown row avoid $`0,1,1/2`$ at $`\ell\ge11`$, and the listed transitions follow by doubling. Use the maximum of the applicable potentials. Every applicable mode has a valid child mode. The allowed labels are unchanged under swapping together with $`A\leftrightarrow B`$. Thus the maximum preserves every needed inequality.

[The tagged checker](tag.cpp) uses the same ordinary counts and corner estimates as Section 2, except that the coefficient test uses $`q=p^3`$ at 13 and 17, $`p^2`$ at 19 through 61, and no test above 61. At $`P\ge67`$ the case $`b\le k`$ uses the possibly weaker $`u=(a+b-k-h-1)_+`$. Take $`S=10000`$ and write $`t`$ for the listed integer. In grid units scaled by $`S`$, use price $`Sa`$ on an untagged first position and $`(S-t)a+tnf`$ if tagged, and similarly on the second position. The total is $`Sn`$. The five stored modes are $`A`$ with flag $`0`$ or $`1`$, then $`F,C_1,C_2`$. Mode $`B`$ uses mode $`A`$ with inputs swapped. The checker verifies the lower and individual bounds and computes minima of child slack over lower boxes as before. Specifically:

* The last three tables are symmetric. Every mode has the difference ceiling $`Sd`$, and $`F`$ also has ceiling $`(S-t)d+tnv`$ to allow a tagged difference.
* For $`A`$ the tag persists under doubling. The child flag is at most $`1-f`$ if $`b>k`$, and at most one otherwise. For $`B,C_2,C_1`$ there is no child flag. For $`F`$ a newly tagged second position has flag at most $`1-v`$.
* The two coordinates of the child box are capped by $`n-u,n-d`$ before swapping. All arrows in the mode table are verified. Only the appropriate flag is used in a tagged lower box.

To see the passage to actual potentials in either checker, couple the two ordinary rounding variables by complementing the offset for the coordinate avoiding doubles, then use the opposite offset for the other coordinate, swapping them with the roles. For a persisting tag use a complementary flag threshold, because disjointness after doubling bounds the sum of the two $`\mu_0`$ masses by one when $`b>k`$. A fresh tag can use an independent threshold since its only special constraint is when all differences are forced. Each state still has the prescribed marginal law of rounding. If an input set is empty its individual bound forces potential zero, so the projection estimates are only needed for nonempty sets. In those cases the bounds of Section 2 apply, including the difference charge. Averaging and dividing by the total gives the upper row transfers. The argument is unaffected by the independent assignments at five in [the row counts](rows.md).

## 4. Allocation

For each tail prime $`p`$ fix the larger prime divisors $`T_0`$ of the denominator, all greater than $`p`$. We use masks $`T_0\cup U`$, where $`U`$ ranges over the empty set, singletons and pairs of earlier primes from 11 through 61 strictly below $`p`$. The children of a node append one larger eligible prime to $`U`$, subject to this size bound.

Assign nonnegative shares $`a_{p,U}(u),c_{p,U}(u)`$ of the level $`u`$ to ordinary and tagged tests at this mask. Across all tests using the same denominator mask the shares at a given level total at most one. Define

```math
A_{p,U}=\int_0^1 a_{p,U}\lambda_p,\qquad
C_{p,U}=\int_0^1 c_{p,U}\eta_p,\qquad
V_{p,U}=A_{p,U}+
  \min\left(C_{p,U},\sum_{\ell:\ U\cup\{\ell\}\ \mathrm{child}}
  \frac{\ell}{(\ell-1)^2}V_{p,U\cup\{\ell\}}\right).
```

The part of $`Q-P`$ assigned to the subtree of $`U`$, weighted relative to the probability of its denominator prefix, pays at least

```math
(p-1)V_{p,U}\big(\delta_p(T_0\cup U)\big)_+. \tag{13}
```

For ordinary shares, fix $`u`$ and integrate over $`y>P_T`$ where (12) forces $`f_T(y)\ge u`$. The length is at least $`(p-1)\lambda_p(u)(\delta_p(T))_+`$. Use the analogous rule for each tagged share. These charges fit since at any $`y>P_T`$ they use only levels in $`(0,f_T(y)]`$ with total share density at most one.

For the induction step split the tagged rate proportionally among the children up to the indicated minimum. A child appending $`\ell`$ has probability ratio $`1/(\ell-1)`$ relative to its parent. Hence its payment in (13) suffices for the assigned rate times $`(p-1)(1-1/\ell)`$ times its positive price difference. The inequality

```math
(G^\ell_p(T))_+ +(1-1/\ell)(\delta_p(T\cup\{\ell\}))_+
  \ge(\delta_p(T))_+
```

now proves (13). At the root, multiply by the probability $`\prod_{11\le q\le p}(1-1/q)`$ of the required absences, with $`q`$ prime, and average over $`T_0`$. The occurrence of $`p`$ in the sum on the right of (4) has probability $`1/p`$. Thus it suffices that

```math
\frac{13}{20} V_{p,\varnothing}\ge
  W_p=\frac1{(p-1)^2}\prod_{11\le q<p}\frac q{q-1}.
```

[The allocation](tree-allocation.txt) gives positive shares in units of $`10^{-10}`$ on the 720 equal subintervals of $`(0,1]`$. Each row specifies $`a`$ or $`c`$, the zero-based index of the prime group ordered by its base, the bitmask of $`U`$ in these indices, the zero-based level cell and the number of units. For groups containing several primes divide shares in proportion to $`W_p`$ within the group, including primes beyond the finite cutoff, and discard unused shares. The recursion is homogeneous. All earlier primes eligible for tagging are singleton groups.

[The checker](check.py) verifies capacity using the first two divisors between 11 and 61, or all such divisors if fewer. A node charged at this mask must be an initial segment of this list, with $`p`$ below its next member if one exists. These necessary conditions give an upper bound on usage. The checker uses the rates at the right endpoints of the cells, computes the recursion and verifies the required bounds with group demands rounded upward. For the latter, products and summands through ten million are rounded upward on a grid of $`10^{-22}`$. For the remaining odd numbers $`2j+1`$ starting at $`j=5\,000\,000`$, let $`R_j`$ be the product carried into that step, including all intervening odd numbers as if prime. The tail estimate follows by summing

```math
\frac{R_j}{4j^2}\le
  \frac{R_j}{2(j-1)}-\frac{R_{j+1}}{2j},
  \qquad R_{j+1}=R_j\left(1+\frac1{2j}\right).
```
