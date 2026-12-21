# [THM_UNIT_MEAN](../claims.jsonl)

AI-assisted proof for independent review.

Step 1 [unrestricted high places]. Let $`2<C\le9/4`$, $`V_n\subset[1,Cn]`$, $`|V_n|\le n+o(n)`$, $`p_n(V_n)\to0`$, with Case 1 weak profile $`f`$. Write

```math
B=\mathbb Z_2\times\mathbb Z_3,\quad G=\prod_{p\ge5}\mathbb Z_p,\qquad
F(q,r)=\int_G f(q,r,u)\,du.
```

For almost every $`7/4<q<2`$ and unit $`r\in B`$,

```math
F(q,r)\ge5/12. \tag{1}
```

No primes are discarded from the average. Thus every subinterval in this band and every fixed unit progression modulo $`2^a3^b`$ ($`a,b\ge1`$) has asymptotic lower relative occupancy at least $`5/12`$.

Let $`\beta`$ be the essential infimum on this domain. Then $`\beta>0`$ by THM_UNIT_PRESSURE (1). Indeed $`a`$ there is at least $`1/4`$, so a fixed totient threshold close to one suffices on the whole band. As in its Step 1 pass to the limit using finite-prime truncation. On unit $`r`$ the high marks passing a slightly stricter threshold have a fixed positive probability by insisting on finitely many units and bounding the remaining expected reciprocal loss.

Step 2 [notation and price]. Write $`d=2-q`$, $`m=F(q,r)`$, and for $`0<v<q/2`$ and $`s\in B`$ put

```math
Z(v,s)=F(v,s)+F(q-v,r-s)+F(q+v,r+s),
```

extending $`F`$ by zero. Integrating in $`dv\,ds`$ gives exactly the total mass of $`f`$, at most one, since $`3q/2>C`$. For the conditional pivot $`f(q,r,\cdot)`$ and at most $`j=3,5`$ partners over $`G`$ as in THM_PIVOT_PRICE, their means sum to at least $`1-\epsilon_j(m)`$ with

```math
\epsilon_3(m)=(m/.546)^{40},\qquad
\epsilon_5(m)=(m/.486)^{40}. \tag{2}
```

Use $`\alpha=1/40`$, bounding the probability of certainty by $`m`$. The product in (1) there is minimized for $`k_p=j`$ and every factor from 53 on is one. The oracle unit_mean_prices checks the lower bounds by rounding fortieth roots down to millionths.

Step 3 [single slots]. For almost every $`(q,r,v,s)`$ as above,

```math
Z(v,s)\ge1-\epsilon_3(m). \tag{3}
```

Indeed use the unshifted frame of THM_ALL_RAYS with $`q`$ and $`v`$. The only possible rows up to sign are $`q,v,q-v,q+v`$, since $`1<q<2`$, $`2q-v>C`$ and $`2q>C`$. Its two low inputs are primitive because $`r`$ is a unit. Thus on almost all primitive high pairs one row is full or the sum is at least two. Apply Step 2, reflecting unary arguments where needed. The statement and the stronger four-row disjunction hold simultaneously after the nonsingular changes below.

Step 4 [odd slots]. For $`0<h<d`$, $`s`$ odd at two put $`x=(q-h)/2`$, $`t=(r-s)/2`$. Then

```math
Z(h,s)+Z(2h,2s)+Z(x,t)\ \ge\ 4-\epsilon_5(m). \tag{4}
```

Use first integer pairs $`(q,h)`$, writing positions now at scale $`n`$, $`q,h`$ odd and coprime. Let $`U,V`$ indicate presence of $`h,2h`$, $`X,Y`$ of $`x=(q-h)/2,x+h`$, and $`A,B',J,K`$ of $`q-h,q+h,q-2h,q+2h`$ respectively. Assume $`q`$ is absent. Apart from $`o(n^2)`$ pairs,

```math
U+V,\ X+A,\ Y+B',\ U+A+B',\ V+J+K,\ X+Y\ \ge1.
```

The first three are the pure tests of THM_UNIT_PRESSURE Steps 2–5. The last three are unshifted signed folds at $`h,2h,x`$, with $`q+x>9n/4`$. Also when $`U=0`$ that theorem gives $`A+J,B'+K\ge1`$. Consequently at least one of

```math
UV,\quad XA,\quad YB',\quad J,\quad K \tag{5}
```

is one. Indeed their sum equals $`U+V+X+Y+A+B'+J+K-3`$. At $`U=0`$ this sum is at least one by $`V=1`$, $`X+Y\ge1`$ and the two additional tests. At $`U=1`$ use $`V+J+K\ge1`$ and the two pure pairs.

Step 5 [transfer of (5)]. Take the integer coordinates $`(x,h)`$. The pivot and (5) are six unary bits on primitive forms

```math
2x+h,\quad h,\quad x,\quad x+h,\quad 2x-h,\quad 2x+3h.
```

Pass to a subsequence with weak profiles also for the product bits. The three product profiles are the sums of the two individual profiles minus one on these domains, by the pure tests which hold with $`o(n)`$ individual exceptions. In particular each is nonnegative. Apply THM_ALL_RAYS Steps 1–7 to the complementary bits. On primitive pairs with odd $`h`$, the joint miss has zero limiting mass by Step 4 since $`(2x+h,h)=(x,h)`$ in gcd notation. Oddness is a fixed cylinder and the inequalities on the positions are open. Thus on almost every such input some bit activates with certainty or the activation means sum to at least two.

At two the map $`(t,s)\mapsto(r,s)=(2t+s,s)`$ on odd $`s`$ takes normalized Haar to independent odd coordinates. Elsewhere the change is invertible. Fix low inputs as in Step 4, then over $`G`$ the pivot is $`q`$ and partners have inputs $`h,(q-h)/2,(q+h)/2,q\pm2h`$, all having a unit coefficient on $`h`$. Step 2 applies. Their means sum to the left side of (4) minus three by $`q+x>C`$, proving (4).

Step 6 [unused slots]. Assume $`0<\beta<5/12`$ and choose $`m`$ sufficiently close to $`\beta`$ with $`m\le1.1\beta`$ and $`m+1+\beta/5<1.5`$. Set

```math
L=\max(d,1/4-d),\qquad 0<h<L/2.
```

Use $`s`$ with strictly positive even 2-adic valuation and divisible by three. On both $`(v,w)=(h,s),(2h,2s)`$ the same one of $`q+v,q-v`$ belongs to $`(7/4,2)`$, by going toward the farther endpoint. Its low mark is a unit, so that term in $`Z`$ is at least $`\beta`$. One of the two values $`F(v,w)`$ is at least $`1/2`$ by the pure test. On that slot we claim

```math
Z(v,w)\ge1+\beta/5. \tag{6}
```

Step 7 [heavy gap]. Otherwise the sum of the four means in Step 3 is $`S=m+Z<1.5`$. By THM_FOUR_RAYS the largest mean $`M`$ exceeds $`2/3`$ and $`M\ge2-S`$. By THM_TERNARY_CARRY Step 2 at primes at least five, $`1-M<10^{-4}`$. Here $`M`$ is a partner, and the other partners have combined mean at least $`\beta`$ by Step 6. Thus $`1-M>4\beta/5`$. This requires $`\beta<.01`$, in which case the deficit inequality of THM_FOUR_RAYS Step 3 gives

```math
1-M\le3(S-M)^2\le3(2.6\beta)^2<4\beta/5,
```

a contradiction.

Step 8 [accounting]. The three images in (4) are disjoint. The first is odd below $`d`$, the second has valuation one below $`2d`$, and the third lies above $`1-d>2d`$. Each change preserves $`dv\,ds`$: multiplication by two doubles real length and halves Haar measure on $`B`$, and division by two reverses this. Hence (4) gains $`d/2`$ over baseline one per slot, up to loss $`d\epsilon_5(m)/2`$. The two images in Step 6 are disjoint from these and each other by valuation and position. Their common domain has measure $`(L/2)(1/6)(1/3)=L/36`$. Thus (6) gains $`L\beta/180`$, charging every other slot outside (4) at (3), with total loss at most $`\epsilon_3(m)`$. All estimates hold for almost every near-minimizing pivot by Fubini. Consequently

```math
1\ge q/2+d/2+L\beta/180-d\epsilon_5(m)/2-\epsilon_3(m).
```

Since $`L\ge d`$ and $`L\ge1/8`$, letting $`m\downarrow\beta`$ gives

```math
\beta/180\le\epsilon_5(\beta)/2+8\epsilon_3(\beta).
```

The right side divided by the left is increasing, and even at $`5/12`$ it is below $`.528`$. This proves (1). The unit_mean_slots oracle checks 76 admissible binary words and 927 finite partitions.
