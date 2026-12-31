# Why the same two choices suffice through multiplier six

An extension of [X](blueprint.md) and [Y](even.md), still to be reviewed. The second step below is a useful reduction for other choices as well. The comparison with five is the substantial step. See Z8 for an infinite obstruction to using this as an exact finite algorithm.

## Z1. Statement

Use the full list of Y1 and allow **any** multiplier $`t_i\in\{2,3,4,5,6\}`$ independently at each missing $`q_i=2(n-i)`$. The minimum strict length has the same leading term (10). A sequence of lists is within $`o(m^2/N^2)`$ of the minimum if and only if all but $`o(m)`$ choices agree with exactly the doubling and tripling rule (9). Here $`m\to\infty,\ m=o(N)`$, with no further restriction on N even. All length comparisons below use $`P=N^2 p/(2m^2)`$.

## Z2. Dividing a multiplier

Under the common G assumption of X3, if a prime r divides G and a multiplier t, the contacts of t are included in those of $`t/r`$, provided $`t/r\ge2`$. Indeed $`r\mid j`$ in (X), so divide both j and t by r. At parameters discarded for $`y\le1/T`$, even changing the assignment cannot give success. Thus minimizing may always discard t in favor of $`t/r`$ where both are allowed. In particular 4 and 6 can be sent to 2 and 3. We quantify strict loss below.

For the even list, at target l the only possible contacts from source $`i<l`$ of multiplier t are

```math
F=2t(l-i)/j,\quad j\in\{2,4,\ldots\},\quad j<t,\quad F>2l,\quad(F,q_l)=1.
```

For $`t=3,6`$ only $`F=3(l-i),\ l>3i`$ is possible. For 6 the other possibility is even. For $`t=2,4`$ there is none. For $`t=5`$ there are two possibilities

```math
j=2:\ F=5(l-i),\ l>5i/3,\ l-i\ {\mathrm{odd}},\qquad
j=4:\ F=5(l-i)/2,\ l>5i,\ l-i=2\bmod4.
```

The y-coordinate of X2 is called z here to reserve $`y=i/m`$. Clip to $`0<z<2l/F`$. The contact of t runs from $`(j-1)/t`$ to $`(j+1)/t`$ up to $`O(m/N)`$ at either endpoint, directly by X3. The target itself requires $`z>1/t_l`$.

## Z3. Uniform conventions and local costs

For own terms allow $`F\le 2t_i i\le 12m`$. In the Y3 truncation sum, bound the count of discarded pairs up to this full cutoff by summing $`(1+m/p)(1+12m/p)`$ over primes above the fixed truncation and through $`12m`$. The additional terms beyond $`6m`$ contribute $`O(m)`$ pairs, negligible against $`m^2`$. Keep the original W weights.

All subsequent comparisons of a single choice are multiplied by m in the units of P. Errors are bounded by $`e_i\ge0`$ independent of assignments, with $`\sum e_i=o(m)`$. This permits successive changes and arbitrary adaptive subsets. The factors $`w_l`$ and perturbations of endpoints can be suppressed at this precision, as each choice has $`O(m)`$ own intervals and $`O(m)`$ possible interactions, of scaled individual weight $`O(1/m)`$. Thus any $`o(m)`$ changes cost $`o(1)`$ in P.

The unblocked extra length at index i from using $`v>u`$ instead of u is, by the same computation as (12),

```math
yW_i\left(\log(v/u)+1/v-1/u\right)
```

up to the allowed error. The numbers of possible incoming contacts at i, divided by m, are bounded above by $`yW_i/6`$ for the row $`3(l-i)`$ in Z2 (the same row for 3 and 6), and $`3yW_i/10`$ for the $`j=2`$ row of 5. Here substitute target i for l. The second follows by allowing all sources below $`3i/5`$ with the opposite parity and difference coprime to the odd part of $`n-i`$, ignoring the additional test at 5. The $`j=4`$ row of 5 starts above $`1/2`$. The total incoming loss on any own extra interval below $`1/2`$ is therefore at most its width times $`7yW_i/15`$, up to errors. These are the interval counts of Y3, with the same proof by truncation.

Reducing 4 to 2 and 6 to 3 thus saves $`\gg y W_i`$ up to errors. Indeed the unblocked coefficients $`\log 2-1/4`$ and $`\log 2-1/6`$ dominate the incoming bounds with widths $`1/4`$ and $`1/6`$. The outgoing contacts can only improve by Z2. Any positive proportion of such changes gives a strict limiting improvement by Y4, dropping very small y. It is enough to optimize over $`\{2,3,5\}`$.

## Z4. Fix choices above one third

For $`y\ge1/3`$, replacing 3 by 2 saves at least $`(a-7/90)yW_i`$ up to errors since there is no outgoing contact. Replacing 5 by 2 has own saving at least
$`(\log(5/2)-3/10-7/50)yW_i`$. Only the $`j=2`$ outgoing row is possible, costing at most $`(2/5)(1-5y/3)_+ W_i/2\le(4/15)y W_i`$. Indeed targets have opposite parity to i, and their difference from i must avoid every odd prime of $`n-i`$. Count as in Y3. Both savings remain strictly positive after these charges. Set every such position to 2. This loses at most $`o(1)`$ in P and gains a positive amount if a positive fraction were changed.

## Z5. Project all fives to threes simultaneously

Compare the remaining list with its binary projection. The **original minus projected** length is bounded below as follows.

1. On each target i that had 5, count the extra own range $`1/5<z<1/3`$ actually available after other contacts. Only the $`j=2`$ row of another 5 can block it. By Z3 the cost contribution of the extra range is at least

```math
y W_i\left(\log(5/3)-2/15-1/25\right)>yW_i/3,
```

up to errors.
2. On the shared own ranges $`z>1/2`$ at a double or $`z>1/3`$ elsewhere, charge each former five its full outgoing loss, allowing overcounting, and **credit** it with the outgoing loss of the new three. The credits are disjoint from one another and all unchanged threes, by X3. Therefore these two steps together are a lower bound on the difference, even when the old mixed contacts overlapped.

The rest of the proof bounds the net outgoing loss for one former five with $`0<y<1/3`$, dividing the main terms by $`W_i`$ for readability. Error terms are always additive before this division.

## Z6. Count the two outgoing rows and the lost credit

Write $`x=l/m`$. The row $`j=4`$ has normalized cost at most

```math
H_4(y)=\frac14\int_{5y}^1\left(\frac{4x}{5(x-y)}-\frac35\right)dx
```

when $`5y<1`$, zero otherwise, by the one residue modulo four in Z2. For $`j=2`$, on $`5y/3<x\le3y`$, the overlap with the shared range is at most $`4/15`$. With density at most $`1/2`$ its cost is $`\le8y/45`$.

On $`x>3y`$, first count only the $`j=2`$ part above $`1/2`$. It can occur only for $`x<5y`$ with width at most $`1/10`$. Its cost is $`\le y/10`$. The new three gives a credit of $`\gamma_{c_i}G(y)\ge G(y)/3`$ on the same $`x>3y`$ region above $`1/2`$ by (13).

On $`x>3y`$ and $`1/3<z<1/2`$ any $`j=2`$ cost at a target with $`3\nmid n-l`$ is cancelled at leading order by its new three credit. Indeed $`5(l-i)`$ coprime to $`q_l`$ implies $`3(l-i)`$ coprime there, and the three covers that segment on its own, different F interval up to an endpoint loss of at most $`2(l+i)/(3q_i)=O(m/N)`$. Indeed its exact lower endpoint is $`(2N-q_l)/(3q_i)`$, and its cap $`2l/(3(l-i))`$ exceeds $`2/3`$. Z3 absorbs the error. The two lengths use the same factor $`w_l`$. Otherwise $`3\mid n-l`$, and the density of possible targets is at most $`W_i/6`$ before division by $`W_i`$. It is zero if $`3\mid n-i`$, and otherwise uses one parity, one third of the residues and the odd prime exclusions through $`6m`$ from Y3. By Z4 only $`x<1/3`$ matters here. The remaining width is at most $`1/15+2y/(5(x-y))`$ by the upper cap $`2x/(5(x-y))`$. Integrating with the factor $`1/6`$ from $`3y`$ to $`1/3`$ when this is nonempty gives an upper bound

```math
1/270+(y/15)\log(1/(2y)).
```

All these weighted counts apply Y3 with fixed parity or modulo four, fixed residue at 3 where specified, and uniformly bounded monotone weights on the respective ranges. Missing large-prime exclusions have mean error $`o(1)`$ by the same pair counts. No smoothness of the chosen set of fives or threes was used.

## Z7. Sign and conclusion

The net benefit of keeping a five, including its own cost, is at most the following expression times $`W_i`$, up to the stated errors

```math
H_4(y)-G(y)/3-y/18+1/270+(y/15)\log(1/(2y)).
```

For $`y\ge1/5`$, use $`H_4=0,\ G\ge0`$. Here the last two terms of the display can be **dropped in full**, because $`3y>1/3`$ makes the last integral of Z6 empty. This gives at most $`-1/90`$.

For $`0<y<1/5`$ integration gives

```math
H_4-G/3=-1/180-y/12-(y/5)\log2
  -(y/45)\log((1-y)/(2y)).
```

Hence the total is at most $`-1/540-y/4+(y/15)\log(1/(2y))`$, bounded strictly below zero since the last two terms have maximum $`e^{-19/4}/30<1/540`$. This proves the claimed reduction, including the strict penalty on a positive fraction of fives. Apply Y5–6. Conversely $`o(m)`$ exceptional choices have negligible total effect by Z3. This proves Z1.

## Z8. Exact failure for arbitrarily many gaps

Take $`m\ge2,\ N=2+\prod_{p\le6m}p`$, large enough for $`N>38m`$. No unit F occurs in $`[2,10)`$ for $`q_1=N-2`$. Thus changing its multiplier to 5 adds no own length. Doubling it cannot block other targets. Tripling it would require $`F=3(l-1)`$ at $`l>3`$, impossible since $`l-1>1`$ shares a prime with both $`q_1`$ and $`q_l`$. But changing to 5 gives $`F=5`$ at $`l=2,\ q_2=N-4`$, coprime to 5. A positive part of $`1/2<z<3/5`$ is blocked for either binary choice at target 2. No other row can block this particular interval because any other source must be earlier. Consequently **every** binary assignment can be improved with 5 on this sequence, including every exact binary optimum. At $`N=212,m=2`$ the [exact control](menu.txt) gives an improvement $`107/23150400`$.

This demonstrates why a leading-scale classification has to allow exceptions even on this regular family. Multipliers 7 and higher in general remain outside this argument.
