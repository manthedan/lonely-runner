# [THM_FOUR_RAYS](../claims.jsonl)

AI-assisted proof for independent review.

Step 1 [sharp four-ray inequality]. In THM_ODD_TRIPLES Step 1 take **four** forms with pair determinants units, retaining any product of primes at least five and their prime powers. Thus on primitive pairs at least one unary value is one or their sum is at least two. With $`S`$ the sum of the four Haar means and $`m`$ the largest,

```math
S+m\ge2,\qquad m\le2/3\ \Longrightarrow\ S\ge8/5. \tag{1}
```

For $`R=S+m-2\le10^{-12}`$ the sum of $`L^1`$ distances to a model below is at most $`8R`$.

* One row is one and all others zero.
* A balanced cover modulo five. Normalize the forms there to $`x,y,x+y,x+\ell y`$ by unit changes and unary rescalings. Select two symbols on each row covering every input except zero. There are exactly sixteen choices for each $`\ell=2,3,4`$. For example at $`\ell=2`$ use $`\{1,2\},\{1,2\},\{2,3\},\{3,4\}`$.

All models attain equality. For actual almost-covers in THM_ALL_RAYS Steps 8–9, on a strict frame with four primitive directions fix the real input, the 2- and 3-adic inputs and all determinant primes in primitive pairs. For almost every such choice (1) and the inverse apply to the four fused ray activations over the remaining places by Fubini.

Step 2 [order]. By THM_ODD_TRIPLES Step 2, using $`7/8`$ quantiles, it suffices to prove the finite case with $`R<2\cdot10^{-12}`$ for the inverse. There are only finitely many possible limiting models. Average over primes in descending order, integrating digits of each from highest to lowest. At fixed primitive lower digits the four child means are functions of one fresh linear digit each. Fixed carries can be absorbed into these unary functions. Before discarding the origin each pair of digits is independent. The origin of the fresh input may be discarded only when integrating a first digit.

Put $`E_p=\min(10^{-5},1/(1000p^2))`$. At every stage with current prime $`p\ge7`$ we prove the alternative

```math
S\ge T=1.6001\qquad\text{or}\qquad m\ge1-E_p. \tag{2}
```

For all higher digits of five the same alternative holds with $`T=1.6`$ and $`E_5`$. The first digit at five is handled last. Each stage thus receives child means with sum at least its threshold $`T`$ or some value at least $`1-E_p`$, starting from the original hypothesis.

Step 3 [large means]. The deficit inequality (2) of THM_ODD_TRIPLES applies unchanged to each intermediate mean, using the original four functions. Indeed given one actual output, every other output is individually uniform on its fiber and wherever the given value is below one, the others must pay at least one on primitive completions. Thus for deficit $`t=1-\mu_i`$ and sum $`W`$ of others,

```math
t\le\Pr(\rho\le W)\le 3W^2,\qquad
\rho=\prod_{q\mid u,\ \text{first digit integrated}}(1-1/q).
```

If $`p\ge7`$, $`m>0.75`$ and $`S<T`$, then $`t=1-m<0.25`$ and $`W<0.6001+t`$. This forces $`t<E_p`$ by Step 4.

Step 4 [exact tail estimates]. Include all primes from seven for an upper bound. Condition on the first five divisibility bits (7 through 19) of product value $`r`$ and probability $`w`$, with independent probabilities $`1/q`$. The inverse eightieth moment of the remaining product is at most

```math
2\prod_{19<q\le400,\ q\ {\mathrm{prime}}}(1+((1-1/q)^{-80}-1)/q)\le31
```

as in THM_ODD_TRIPLES Step 5. Write $`U(x)=\sum w\min(1,31(x/r)^{80})`$. For successive $`a,b`$ in $`(1,900,4900,9900,14900,19900,25000)`$,
$`U((60010+b)/10^5)<a/10^5`$, proving $`t<10^{-5}`$. For $`11\le p\le100`$ use all primes from eleven. The corresponding inverse moment is at most $`11086206`$, which times $`0.61^{80}`$ is less than $`10^{-7}`$. For $`p>100`$ use $`3(0.61)^{(p-1)/2}<1/(1000p^2)`$ as in that same step. For later use the tail at $`0.67`$ including five is at most $`(U(67/80)+4U(67/100))/5<1/20`$. The four_ray_quantiles oracle checks these inequalities.

Step 5 [one digit]. Assume $`m\le0.75`$ for $`p\ge7`$, or $`m\le2/3`$ for $`p=5`$. Suppose $`S\le T+\eta`$ with $`\eta=0`$ above five and $`\eta=10^{-6}`$ at five. Increase every incoming value at least $`1-E_p`$ to one. Call these symbols heavy. Let $`b_i`$ count them on row $`i`$, $`B=\sum b_i`$, $`a=\max b_i`$, $`s`$ the new sum of means. Thus

```math
ps\le Tp+0.005/p,\qquad b_i\le p(m+E_p)<p.
```

With $`B=0`$, average on an affine line avoiding the origin on which all four forms are bijective (at least two directions unused). This gives $`S\ge T`$.

When $`B>0`$, restrict to the event that a row with $`a`$ heavy symbols is nonheavy. Write $`X`$ for this row value after increase, $`m'`$ for its mean. On that event the loss below $`T`$ of the sum is at most $`(T-1)(1-X)`$ per other heavy symbol encountered, plus $`T`$ at the origin. Averaging gives

```math
(1-m')\big(a-(T-1)(B-a)\big)
  \le (p-a)(s-T)+T/p\le1.605/p. \tag{3}
```

In fact the integral of the sum minus $`T`$ on the event is $`(1-a/p)(s-T)-a(1-m')/p`$ by pair independence.

Step 6 [deleting lines]. Four proper sets of symbols covering the punctured plane over $`\mathbb F_p`$ have total size at least $`2p-2`$. Otherwise the product of all their line equations has degree at most $`2p-3`$ and vanishes off zero. Its sum over the plane is zero in the field by monomial summation. Consequently zero is covered too, contradicting LEM_PRIME_PENCILS (1).

Sort each row's nonheavy values in decreasing order $`x_{i,r}`$ starting at zero. Whenever $`0\le r_i<p-b_i`$ and $`\sum r_i\le D=2p-3-B`$,

```math
\sum_i x_{i,r_i}\ge T. \tag{4}
```

Indeed delete the heavy symbols and the first $`r_i`$ nonheavy symbols on each row. A remaining primitive point exists by the preceding paragraph, and it receives no more than the displayed sum.

Step 7 [balanced deletions]. For $`B\ge5`$, (3) implies $`a\le B/2`$, since otherwise the parenthesis exceeds $`0.1995B`$ and $`1-m'\ge0.249`$ above five, at least $`0.333`$ at five. Except for $`p=5,B=8`$ one has $`D\ge0`$ by Step 5. Put $`h=\lfloor D/2\rfloor+1`$. Choose two pairs of rows. Within a pair use a uniform index from $`0`$ to $`h-1`$ and its reversal. If $`D`$ is odd, increase the length for one of the two pairs chosen at random to $`h+1`$. All lengths fit since $`a\le B/2`$. These indices sum to $`D`$. Each individual probability is bounded by $`1/H`$ with

```math
H=h\quad(D\ {\mathrm{even}}),\qquad H=h+h/(2h+1)\quad(D\ {\mathrm{odd}}).
```

Averaging (4) gives $`ps\ge B+TH>Tp+0.1`$. Indeed $`H=p-(B+1)/2`$ for odd $`B`$, and for even $`B\ge6`$ subtract $`1/(4h+2)\le1/6`$. This contradicts Step 5.

Step 8 [small counts]. Now $`1\le B\le4`$. Inequality (3) excludes $`B=1`$, requires $`a=1`$ for $`B\le3`$, and for $`B=4`$ requires $`a\le2`$, with $`a=1`$ at $`p\ge11`$. If $`B=2`$ choose a line through the intersection of the two heavy lines in an unused direction missing the origin if the intersection is nonzero. Then $`ps\ge2+(p-1)T`$, impossible.

For $`p\ge11`$ and $`B=3,4`$, let $`K=\binom B2`$. At least $`p^2-pB+K/2-1`$ primitive points are uncovered by heavy symbols, since a point on $`j\le4`$ heavy lines saves $`j-1\ge\binom j2/2`$ for $`j\ge1`$. Each nonheavy symbol contributes on a line with at most $`p-B+1`$ uncovered points plus the pair intersections of other heavy lines on it. Each intersection is so charged at most twice, with value at most one. Therefore

```math
T(p^2-pB+K/2-1)\le (p-B+1)(Tp-B+0.005/p)+2K,
```

false already at eleven with the gap increasing (replace the error term on the right by $`0.005`$).

Step 9 [finite overlaps]. For $`p=5,7`$ with counts $`(1,1,1,0),(1,1,1,1),(2,1,1,0),(2,2,0,0)`$ order the rows as listed and normalize to $`x,y,x+y,x+\ell y`$. Let $`N`$ be the punctured points not on a heavy line. Sum the threshold over $`N`$ and cap the charge at $`d`$ per unary symbol, paying the excess by its bound one. Thus

```math
d(ps-B)\ge 1.6 |N|-\sum_L (|N\cap L|-d)_+
```

where $`L`$ ranges over the $`4p`$ lines. For some $`1\le d\le p`$ the right side exceeds $`d(1.6p-B)`$ by at least $`1/5`$, contradicting Step 5. The four_ray_covers oracle checks all 24,370 normalized masks. The four_ray_deletions oracle tests (3) and the paired indices through 31.

Step 10 [five]. Steps 3–9 prove (2) above five. At five use $`T=1.6`$. For a higher digit with $`m>2/3`$, if $`S<T`$ and $`m<1-E_5`$ choose a symbol with value at most $`m`$ in this largest row. Every point there requires the other sum at least $`\min(1-E_5,T-m)>S-m`$, impossible by averaging over the full line. For $`m\le2/3`$ the only unresolved case of Steps 5–9 is $`B=8`$. Every tested point must have a heavy symbol by Step 5, since otherwise the remaining nonheavy total on all rows would be at least $`1.6`$. Each heavy symbol has an incident primitive point without a second one by Step 6. Write $`V`$ for the total of all nonheavy values before the increase. At each such point a heavy value of deficit $`\delta`$ has other sum at least $`10\delta`$, by Step 3 since $`\delta\le10^{-5}`$. Thus

```math
5(S-1.6)\ge V-8V/10=V/5. \tag{5}
```

This proves the higher digit alternative, and $`S\ge1.6`$ at the first digit when $`m\le2/3`$.

Step 11 [global inequality]. Without five, (2) implies $`S\ge1.6001`$ unless a row is at least $`1-10^{-5}`$. In all products, $`m\le2/3`$ gives (1) since $`m\ge S/4`$. Otherwise write $`t=1-m`$, $`W=S-m`$. If $`W-2t<2\cdot10^{-12}`$ then $`W<0.67`$. Steps 3–4 give $`t<1/20`$ and $`t\le3W^2`$, so $`W\ge2t`$. Moreover $`t\le2R`$ since otherwise $`W<2.5t`$, giving $`1\le18.75t`$. Hence $`t\le75R^2`$ and distance to one full mask is at most $`W+t\le4R`$.

Step 12 [near equality at five]. Take $`m\le2/3`$, $`R<2\cdot10^{-12}`$. Then $`1.6\le S\le1.6+0.8R`$ and $`m\le0.4+R`$. Five must occur. At its first digit $`B=8`$ or $`0`$. At eight, each count is exactly two. By (5), $`V\le20R`$ and the distance to the balanced masks is at most $`1.8V/5\le8R`$. The four_ray_covers oracle checks all 30,000 balanced quadruples in the three normalized frames. Exactly sixteen cover the punctured plane per frame, none the whole plane.

Step 13 [excluding zero heavy symbols]. If $`B=0`$, the sum on each primitive point at that first digit is at least $`1.6`$ and at most $`1.6+4R`$, by averaging on a line in an unused direction through the point and avoiding zero. At the origin its deviation from $`1.6`$ is at most $`96R`$ by the total. Averaging the sum on each row line shows all child row values are below $`0.401`$, since the other rows there have their ordinary means. Start from any primitive child.

Reveal the remaining higher digits at five from lowest to highest by independent uniform pairs. The four current means are martingales, with pairwise orthogonal increments at each step by conditional pair independence. Stop when the largest mean exceeds $`0.45`$ or the sum reaches $`1.6+10^{-6}`$. Prior to stopping the outgoing digit test must have $`B=0`$: Steps 5–10 apply, and $`B=8`$ would require all four counts two, impossible on an unpunctured digit by Step 12. Therefore at each step the sum excess over $`1.6`$ stays nonnegative. At the terminal depth (all five-digits fixed), the alternative (2), or the original disjunction if no other factors remain, forces stopping.

Write $`Z`$ for the stopped excess. Then $`0\le Z\le2.4`$ and $`\mathbb EZ\le4R`$. The expected sum of squared changes of the four means from start to stop equals the variance of their sum by orthogonality, at most $`2.4\cdot4R`$. The probability of stopping is thus at most

```math
4R/10^{-6}+2.4\cdot4R/(0.049)^2<1,
```

a contradiction, completing the inverse.
