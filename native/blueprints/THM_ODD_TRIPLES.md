# [THM_ODD_TRIPLES](../claims.jsonl)

AI-assisted proof for independent review.

Step 1 [sharp inequality]. Let $`G`$ be any product over odd primes of $`\mathbb Z/p^{a_p}`$ or $`\mathbb Z_p`$, with normalized Haar measure. Let three integral linear forms in two variables have pairwise determinants units at every retained prime. Suppose measurable $`0\le f_i\le1`$ on $`G`$ satisfy, for almost every primitive pair (never both zero mod any retained prime),

```math
\max_i f_i(L_i)=1\quad\text{or}\quad\sum_i f_i(L_i)\ge2.
```

Writing $`\mu_i=\int f_i`$, $`S=\sum_i\mu_i`$, $`m=\max_i\mu_i`$, we have

```math
S+m\ \ge\ 2. \tag{1}
```

For $`x,y,x+y`$ mod three the masks $`\{1,2\},\{1\},\{2\}`$ attain equality without any complete row. A flat bound $`S\ge4/3`$ without a complete row fails. Take the product $`M`$ of odd primes through 23, the first mask all except zero, the second all units and the third empty. Then $`S=1+36495359/111546435`$.

Step 2 [finite reduction]. Use increasing finite quotients exhausting the coordinates and precision. On each output cell take the lower $`3/4`$ quantile of the actual mask values. Conditional on any primitive finite pair, each form is uniform on its output cell, so the three values are simultaneously at most their quantiles with probability at least $`1/4`$. Failure of primitivity at omitted primes costs at most the tail sum of $`p^{-2}`$, eventually smaller. The finite quantiles satisfy the hypothesis, and converge in mean by martingale convergence applied also to squared values. It suffices to work on finite groups. By unit changes and absorbable unary rescalings use $`x,y,x+y`$.

Step 3 [processing order]. Call the means over unexposed coordinates the row values. Condition on both first digits at each of the smallest retained primes, all prescribed pairs primitive there. Conditional on a row's fixed first digits, that output is uniform on its fiber. Start by integrating all higher digits with all first digits fixed. Then integrate first digits one prime at a time in descending order. At each stage the value depends only on the row's fixed digits. Set

```math
T=1.502,\qquad \epsilon_5=1/10000,\qquad
\epsilon_p=1/(1000p^2)\quad(p\ge7).
```

After integrating first digits starting at the largest and reaching $`p\ge5`$, we prove that either the three means sum to at least $`T`$ or one is at least $`1-\epsilon_p`$. After the initial higher digits the same holds with zero error.

Step 4 [the price of a deficit]. At any stage let a row have mean $`1-t`$ and let the sum of the other means be $`W`$. If that row is strictly below one at output $`u`$, the other values sum to at least one on every primitive completion. Given $`u`$, each other output individually is uniform in its fiber before imposing primitivity on the integrated primes, by the unit determinants. Thus

```math
W\ge\rho(u)=\prod_{\substack{r\mid u\\ r\ {\mathrm{integrated\ first\ digit}}}}(1-1/r)
  \quad\text{there},\qquad t\le\Pr(\rho\le W). \tag{2}
```

With no first digits integrated, $`t>0`$ forces $`W\ge1`$. With all integrated primes at least five, $`\mathbb E\rho^{-2}\le\prod_{n\ge5}(1+4/n^2)\le e<3`$, so $`t\le3W^2`$.

Step 5 [large means]. If $`m>0.68`$ and $`S<T`$ at a stage through $`p\ge5`$, its deficit satisfies $`t<0.32`$, $`W<0.502+t`$. Then (2) gives $`t<\epsilon_p`$. Here are exact bounds, checked by odd_triplet_euler. Include all primes $`\ge5`$ to upper bound the probability. Condition on divisibility through 23, obtaining product $`r`$ and cylinder weight $`w`$ by independent probabilities $`1/q`$. For the rest the inverse ninetieth moment is bounded by

```math
2\prod_{23<q\le400,\ q\ {\mathrm{prime}}}\left(1+\frac{(1-1/q)^{-90}-1}{q}\right)\le21.
```

Indeed factors past 400 are at most $`1+120/q^2`$ by Bernoulli. For consecutive $`a,b`$ in
$`(1,180,480,1000,1500,2000,2500,2800,3000,3200)`$,

```math
\sum w\min(1,21((5020+b)/(10000r))^{90})<a/10000.
```

This excludes $`t\in[0.0001,0.32]`$. For $`7\le p\le100`$ include all primes starting at seven. The analogous moment is at most $`59639090452467`$, which times $`0.503^{90}`$ is less than $`1/(1000\cdot100^2)`$. For $`p>100`$ the inverse moment of order $`h=(p-1)/2`$ is at most $`\prod_{n\ge p}(1+2h/n^2)\le e`$. Now $`3(0.503)^h<1/(1000p^2)`$ at 101 and the comparison improves thereafter.

Step 6 [the overlap gap]. Consider the first digit at $`p\ge5`$, or the initial higher digits (put $`p=\infty`$). Assume $`m\le0.68`$ and $`S<T`$ after this averaging. Increase every incoming value at least $`1-\epsilon`$, $`\epsilon=1/(1000p^2)`$, to one. The incoming disjunction in Step 3, or the original hypothesis, now gives a full value or sum at least $`T`$ except possibly at the origin of the first digit. Let $`a\ge b\ge c`$ be the full probabilities in this order after the increase, with means $`m_1,m_2,m_3`$, total $`s<T+3\epsilon`$. If $`a=0`$, average on a line avoiding zero with all three forms bijective, available since $`p+1>3`$. For higher digits use the ordinary average. Hence take $`a>0`$.

All pairs are independent before discarding the origin. If $`\theta`$ is the probability of three full values, let $`D=bc-\theta`$. The probability of no full value is $`(1-a)(1-b-c)+D`$. The expected sum on this event (without renormalization) is at most

```math
A=(m_1-a)(1-b)+(s-m_1-b-c)(1-a)
```

by requiring for each nonfull summand just one other nonfull value. Requiring both others improves this bound by at least

```math
c(s-a-b-c)-3D-c(a-b)-b(a-c).
```

Indeed for each row additionally subtract its nonfull contribution times the probability of the omitted full event, restoring the probability that this row is nonfull with both others full. The three restorations total $`3D+c(a-b)+b(a-c)`$.

Step 7 [certificate]. Compare these two bounds with $`T`$ times the probability of no full value, less $`T/p^2`$. Set

```math
B=0.319(a-b)+0.5(1-a)(b-c)-0.002(1-a)(b+c),\qquad
U=\min(c,1-a)(T-a-b-c)-c(a-b)-b(a-c).
```

Necessarily

```math
B+\max(TD,U/2)\ \le\ 1.505/p^2. \tag{3}
```

Indeed the first comparison before paying the origin gives the gap
$`(1-m_1)(a-b)+0.5(1-a)(b-c)-0.002(1-a)(b+c)+TD+(T-s)(1-a)`$.
Use $`m_1\le0.681`$. For the second comparison weaken the improving coefficient $`c`$ to $`\min(c,1-a)`$ so replacing $`s`$ by $`T`$ still costs at most $`3\epsilon`$. Average the two comparisons, using $`T>3/2`$.

Step 8 [large alphabets]. By Parseval

```math
D\ge bc(1-a)-0.089.
```

In fact the excess of the triple intersection over $`abc`$ is at most $`\sqrt{a(1-a)b(1-b)c(1-c)/2}`$ by Cauchy on two Fourier transforms and the maximum nonconstant coefficient of the first. Opposite nonzero characters are distinct and have equal coefficient modulus. This applies also to the odd higher-digit group after translations absorbing the fixed first-digit carries.

For $`p>100`$, including infinity, write $`h=a-c`$. If $`h\ge a/8`$ then $`B\ge0.159h-0.004a>0.0158a`$ and $`a\ge1/p`$. Otherwise $`a<0.547`$ by $`s<T+3\epsilon`$. For $`a\ge0.48`$, $`bc(1-a)\ge(7/8)^2a^2(1-a)\ge(7/8)^2(0.48)^2(0.52)`$, contradicting (3). For $`a<0.48`$ one has $`U=c(T-3a+h)-bh\ge(7a/8)(0.062)-a^2/64`$, again contradicting (3).

Step 9 [small alphabets]. For $`5\le p\le97`$ odd_triplet_gap checks every integer triple $`p(a,b,c)`$ with $`0<a\le0.68+\epsilon`$ and $`a+b+c\le T+3\epsilon`$. Use $`p^2D`$ integral and nonnegative with the Parseval lower bound. Among 246041 triples only $`p=5`$, $`a=b=c=2/5`$ needs more. Here $`p^2D\ge1`$ and two or more is already impossible by (3). At one, for each nonfull value of any one row the other two full events each occupy two of five positions and overlap on at most one. Hence requiring both other rows nonfull in Step 6 saves at least $`(s-6/5)/5`$ from $`A`$. Thus $`B+T/25+(T-6/5)/5\le1.505/25`$, false. This proves the induction through all primes at least five.

Step 10 [last digit]. At a row value $`1-\delta\ge1-10^{-4}`$ after Step 9, (2) gives at every incident primitive input that the other two values sum to at least $`10\delta`$. If 3 is absent, this proves (1) in the near-full case, and $`S\ge T`$ suffices otherwise. At 3, write $`F_i`$ for each row total on the three symbols, $`F=\sum F_i`$. Call values at least $`1-\epsilon`$, now $`\epsilon=10^{-4}`$, heavy. A primitive point with no heavy value has sum at least $`T`$. We need $`F+\max F_i\ge6`$. If a row has three heavy values, each symbol is incident with at least two primitive points with distinct partners in each other row. The other totals thus pay at least twenty times the largest heavy deficit, sufficient.

Step 11 [two heavy symbols]. Suppose row one has two heavy values and a third value $`u`$. By two incident primitive points on this last symbol,

```math
F+F_1\ge4-4\epsilon+2u+2\min(1-\epsilon,T-u).
```

Failure requires $`u<3\epsilon`$ and $`F_2+F_3<2+4\epsilon`$. Thus the symbol of $`u`$ is zero, since otherwise there are three incident points. Each of its two primitive points has exactly one heavy partner. These are the only two heavy partner symbols in the other rows. Let $`V`$ be the sum of their remaining nonheavy symbols. Each heavy symbol of row one has a primitive point with neither partner heavy, since there are three choices. Its deficit costs at most $`V/10`$. The two heavy partners' deficits together cost at most $`(2u+V)/10`$ by testing at row-one symbol zero. Thus $`F+F_1\ge6+2u+V-(4V+2u+V)/10\ge6`$.

Step 12 [at most one per row]. With three heavy symbols, three nonparallel lines cover at most seven points. At an uncovered primitive point the three remaining entries pay $`T`$, giving $`F\ge3(1-\epsilon)+T>4.5`$. With two heavy symbols in rows one and two, at least three corners of the residual two-by-two square are primitive. Give weight one to a corner adjacent to both others, half to those two. The third-row symbol at the center differs from both endpoint symbols. If $`V_i`$ are the row totals outside heavy symbols then

```math
2T\le V_1+V_2+V_3+(V_1+V_2)/2,
```

so $`F+\max F_i\ge3(1-\epsilon)+2T`$. With just one heavy symbol in row one let $`u,v`$ be its remaining entries, choosing $`u`$ with three primitive partners. Then $`F_2+F_3\ge\max(3T-3u,2T-2v)`$, so by mixing in proportions two to one, $`F+F_1\ge2(1-\epsilon)+8T/3`$. With none use the unused parallel direction as in Step 6. The checker odd_triplet_origins verifies the incidences and sharp binary cases.

Step 13 [uniform inverse]. If $`R=S+m-2\le10^{-4}`$ then the sum of the three $`L^1`$ distances from one of the following models is at most $`3R`$.
* One row is constant one, both others zero.
* Modulo three, one row is the nonzero-symbol mask. At each of the two primitive points on its zero line choose exactly one of the two partner symbols. Those are the only two other selected symbols. This gives nine distinct models in the normalized coordinates.

Indeed for finite groups allow $`R<2\cdot10^{-4}`$. Without 3, the sum alternative $`S\ge T`$ is impossible and the near-full deficit $`\delta`$ costs at least $`10\delta`$ on the others, so the distance is at most $`11R/8`$. With 3 every Step 12 bound exceeds $`6+3R`$. In the three-heavy case of Step 10, writing $`W`$ for the sum of the other totals, the heavy row total deficit is at most $`3W/20`$, hence $`0.7W\le3R`$. Distance to the first model is at most $`1.15W/3`$. In Step 11, $`F+F_1\le6+3R`$ forces $`u<0.0006`$ and $`F_2+F_3<2.001`$, so the two-heavy incidence argument is unchanged. It gives $`1.8u+0.5V\le3R`$ and the distance to the second model is at most $`(1.2u+1.3V)/3`$. Step 2 passes the estimates by taking a constant model subsequence. Thus the list includes all exact equalities.

Step 14 [ray application]. In THM_ALL_RAYS Steps 8–9 take any strict cell with three primitive rays and fuse all multiples within each ray. Fix the real input and primitive local inputs at 2 and at any odd primes dividing a pair determinant. For almost every such choice, the three remaining mean activation probabilities satisfy (1), by Fubini and Step 1. With two rays adjoin the sum form with zero mask. With only one ray, that ray must activate fully.
