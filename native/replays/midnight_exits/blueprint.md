# Seven rational tests for low orders and an obstruction to filled intervals

1 January 2027 UTC. [Input guide](sources.md) · [Exact controls](verify.py) · [Results](results.txt). The [general density question](inputs.json) remains open. Step 14 reduces it to counting failures of just two kinds of intervals.

**1 [setup].** Let $`n\ge6`$ include the observer, $`V\subset[1,3n]\cap\mathbb Z`$. A hit has $`\|vt\|<1/n`$, a contact has equality. A point is strict if it has neither. Let $`K`$ count reduced strict fractions modulo one through denominator $`6n`$. A top order has $`n/2<d\le n`$, single of type $`k`$ when its only selected multiple is $`kd`$. All counts use one fixed list.

## Odd inverse trials preclude filling a long interval of speeds

**2 [claim].** Fix $`0<t\le1`$, write $`L=V\cap(0,tn]`$ and
$`H=V\cap\big(((2-t)n,(2+t)n)\cup((4-2t)n,3n]\big).`$
Assume as $`n\to\infty`$ that all but $`o(n)`$ integers $`0<r<tn/3`$ have one of $`r,2r,3r`$ present. Assume just $`o(n^2)`$ strict trials $`a/q`$ with $`ar\equiv1\bmod q`$, **odd** $`0<r<tn`$ and $`2n-\min(r,tn-r)<q<2n`$. Then
$`|L|+|H|\ge (421/840)tn-o(n).`$
In particular, if $`|V|\le n+o(n)`$ and $`K=o(n^2)`$, for **each fixed** $`2/3\le s<1`$ at least $`(1-s)n/420-o(n)`$ integers in $`[sn,2sn]`$ are absent. Filling that interval up to $`o(n)`$ omissions forces $`\Omega_s(n^2)`$ strict witnesses already in the odd trials or band $`(3n,4n)`$. This applies with arbitrary extra labels through $`3n`$ within the budget and no gcd condition. This applies to every subinterval $`[sn,2sn]`$ with $`2/3\le s<1`$, even after rearranging all labels outside it.

**3 [high labels].** Write $`z=|H|/n`$, $`h(r)=r/\varphi(r)`$. In a trial of Step 2, $`q>(2-t)n+r\ge n+r`$. The possible speeds preventing strictness are exactly
$`r,\quad q-r,q,q+r,\quad 2q-r,2q,2q+r`$
clipped to the height, by reduction modulo $`q`$. All but $`r`$ lie in the ranges of $`H`$. For fixed odd $`r`$, the upper labels for distinct $`q`$'s are disjoint. The two upper groups are separated by $`2n+r`$, and a collision inside the second requires $`2(q-q')\in\{\pm r,\pm2r\}`$, impossible by parity and interval length. The first uses length alone. No disjointness is used between different $`r`$'s.

**4 [forcing low labels].** Inclusion-exclusion counts coprime $`q`$'s in any interval of length $`D`$ by $`D/h(r)+O(\sqrt n)`$ for $`r\le 3n`$, by the divisor bound. For each fixed $`\delta>0`$, all but $`o(n)`$ missing odd $`r`$ in Step 2 therefore satisfy
$`\min(r/n,t-r/n)\le(z+\delta)h(r).`$
For precision, let $`h_P`$ retain only primes through $`P\ge3`$. The full mean product $`C=\prod_p(1+1/(p(p-1)))<49/25`$ follows by multiplying through 100 and bounding the remaining factor by $`\exp(1/100)\le100/99`$, checked [exactly](results.txt). Expand $`h(r)`$ over squarefree divisors with coefficients $`1/\varphi(d)`$. This gives $`\sum_{r\le M}h(r)\le CM`$ and $`\sum_{r\le M}(h-h_P)(r)\le CM/P`$ by marking a prime above $`P`$. Thus $`h\le h_P+\delta`$ except on $`O(n/(P\delta))`$ orders.

**5 [two simultaneous lower bounds].** On each class modulo the product of primes through $`P`$, the omitted range in Step 4 has length at most $`2(z+\delta)(h_P+\delta)n`$, or half this on $`(tn/2,tn)`$. Average over odd classes, or classes prime to 6 in the latter interval. Their conditional means of $`h_P`$ are at most $`2C/3`$ and $`4C/7`$ by CRT. With fixed $`P`$ the rounding error is $`O_P(1)`$. Send $`n\to\infty`$, then $`P\to\infty`$, then $`\delta\downarrow0`$, to obtain
$`|L_{\mathrm{odd}}|/n\ge t/2-(98/75)z-o(1),\qquad |\{v\in L:v>tn/2,(v,6)=1\}|/n\ge t/6-(28/75)z-o(1).`$
These apply to the same $`z`$ even when one upper speed serves linearly many indices.

**6 [disjoint low triples].** For the first estimate add rows $`r<tn/3`$ with $`\nu_2(r)`$ odd and $`\nu_3(r)`$ even. All three candidates are even and at most $`tn`$. For all but $`o(n)`$ of these rows, at least one is selected and thus belongs to $`L`$. For the second add rows with both valuations even. Their possible labels avoid the counted set since $`r<tn/2`$ and $`2r,3r`$ are not prime to 6. Within each collection the three multiplier choices give distinct parity pairs of valuations, hence a label determines its row. The row densities are $`1/4,1/2`$ respectively by summing geometric series, with the tails bounded by counts of multiples of prime powers. Count $`H`$ once and take the larger bound
$`(|L|+|H|)/n\ge\max\{7t/12-(23/75)z,\ t/3+(47/75)z\}-o(1)\ge421t/840-o(1),`$
the lines crossing at $`z=15t/56`$. Only the strict crossing above $`t/2`$ matters.

**7 [implication].** If linearly many lower rows fail, retain a linear subset a fixed fraction of $`n`$ below $`n/3`$. At coprime $`3n+3r<q<4n`$, inversion of $`r`$ is strict because no other lifts fit. The pairs determine distinct fractions since $`r<q`$, and their count is quadratic by Step 4 and Cauchy–Schwarz. Thus $`K=o(n^2)`$ implies both hypotheses. Take $`t=2(1-s)\le s`$. The two charged regions avoid $`[sn,2sn]`$ apart from at most one endpoint, giving Step 2. A failure of the uniform positive bound yields a contradictory subsequence. With $`s`$ varying in any compact subinterval of $`[2/3,1)`$, the same implication follows by taking a convergent subsequence, as moving endpoints by $`o(n)`$ costs $`o(n)`$ labels.

## Exact test on the rest of the circle

**8 [coordinates].** For coprime integers $`1\le r\le n/2`$, $`n<q<6n`$, choose $`0\le i<r`$ with $`iq\equiv-1\bmod r`$, and put
$`T=q+\theta r,\qquad t(T)=(i+1/T)/r,\qquad 0\le\theta\le1.`$
Call this interval covered if it has no strict point, so contacts count as coverage. Write $`A=q-r,B=q+2r,X=2q,Y=2q+r,Z=2q+2r,W=2q-r`$. A displayed payment requires **every** listed label to belong to $`V`$. Out-of-range labels cannot pay.

**9 [complete list].** For $`q<2n`$ the interval is covered iff it has one of these payments.
| payment | extra condition |
|---|---|
| any one of $`r,q,q+r,Y`$ | none |
| $`A`$ | $`q+r\ge2n`$ |
| $`X,Z`$ | none |
| $`A,Z`$ | $`3q+r\ge4n`$ |
| $`X,B`$ | $`3q+2r\ge4n`$ |
| $`A,B`$ | $`2q+r\ge3n`$ |
| $`W,B`$ | $`3q+r\ge5n`$ |

For $`2n\le q<6n`$, put $`j=\lfloor q/n\rfloor`$. It needs any one of $`r,\ldots,jr`$ in steps of $`r`$, or $`q+ur`$ for $`1-j\le u\le j`$, or $`q-jr`$ if $`q+r\ge(j+1)n`$, or the pair $`q-jr,q+(j+1)r`$ if $`2q+r\ge(2j+1)n`$.
Every failed interval has a strict fraction through $`6n`$ at one of
$`\theta=0,1,1/2,1/3,2/3,1/4,3/4.`$
The list is irredundant **within an individual interval** even on genuine races, by Step 17.

**10 [proof of sufficiency].** A hit or contact by $`w`$ requires and suffices that $`w=kq+ur`$, $`|w-kT|\le rT/n`$, for integers $`k,u`$, by multiplying out the phase. Necessarily $`0\le k\le3`$ by height and $`T>n`$. At reduced $`\theta=a/b`$, set $`D=bq+ar`$. The condition is $`n|bu-ak|\le D`$, and the time has exact denominator $`D`$ because its numerator $`c=(iD+b)/r`$ satisfies $`rc-iD=b,\ qc-((iq+1)/r)D=-a`$.
The singletons in Step 9 follow by the two endpoints and linearity. For a displayed pair the first label $`v`$ of coefficient $`k`$ covers the left end until $`T=v/(k-r/n)`$, and the second $`w`$ of coefficient $`l`$ covers the right end back to $`T=w/(l+r/n)`$, clipped to the interval. Comparing these two gives exactly the listed conditions, with $`X,Z`$ always overlapping since $`2q+r>2n`$.

**11 [necessity below twice the count].** Suppose every listed sample through $`6n`$ is covered, but none of the singletons pays. At $`\theta=0`$ we need $`A,X,W`$ or $`3q-r`$. If only the last were present, $`4q+r<6n`$ by $`3q-r\le3n`$ and $`r\le n/2`$, and $`1/4`$ would be strict. More generally whenever $`4q+r<6n`$, the quarter test forces $`A`$ or $`X`$, since the residual labels outside the four basic singletons have $`|4u-k|\ge6`$ otherwise.
If $`q+r<2n`$, at $`\theta=1`$ we need $`B,Z`$ or $`2q+3r`$. The last implies $`4q+3r<6n`$, so $`3/4`$ forces $`B`$ or $`Z`$ by $`|4u-3k|`$. If $`q+r\ge2n`$, then $`A`$ is absent, $`X,Y,Z`$ exceed the height (equality at $`X`$ would force $`r=n/2,q=3n/2`$, not coprime), and $`W`$ is necessary. Hence $`2q+r\le3n+2r\le4n`$, with equality requiring $`r=n/2,q=7n/4`$, incompatible with coprimality for $`n\ge6`$. Then $`1/2`$ forces $`B`$.

**12 [pair comparisons].** With $`X,Z`$ both present we are done. With only $`X`$ of these, $`B`$ is present, and $`3q+2r<4n`$ would leave $`2/3`$ strict. With only $`Z`$, $`4q+r<6n`$ forces $`A`$, and $`3q+r<4n`$ leaves $`1/3`$ strict. With neither, $`B`$ is present. If $`A`$ is present, $`2q+r<3n`$ leaves $`1/2`$ strict. Otherwise $`W`$ is present and $`3q+r<5n`$ leaves $`1/3`$ strict. These exclusions follow directly from $`n|bu-ak|\le D`$ in Step 10, including the absence of any $`k=3`$ label with $`u\ge0`$.

**13 [remaining intervals].** At $`q\ge2n`$ only $`k=0,1`$ can occur since $`(2-r/n)T>3n`$, equality excluded at $`r=n/2,q=2n`$ by coprimality. Without the common labels in Step 9, $`\theta=0`$ forces $`q-jr`$. If $`q+r<(j+1)n`$, then $`\theta=1`$ forces $`q+(j+1)r`$. This is impossible at $`j\ge3`$, and at $`j=2`$ the half test forces $`2q+r\ge5n`$. This proves Step 9 in full.

**14 [global count].** Let $`U`$ count **reduced** top centers $`a/d`$ for which the circle interval $`|t-a/d|\le1/(nd)`$ contains any strict point, and $`E`$ count pairs in Step 8 failing Step 9. Then
$`(U+E)/13\le K\le145U+23E.`$
Every strict component, for nonempty $`V`$, contains a strict fraction through $`6n`$ by the mediant calculation in Step 15a below. A center counted by $`U`$ is either strict itself or its interval contains an endpoint of a strict component. Each endpoint is in at most five top intervals since their centers are separated by $`1/n^2`$ and radii at most $`2/n^2`$. Hence $`U\le11K`$, also for empty $`V`$. Each top interval has at most 145 reduced fractions through $`6n`$ by spacing $`1/(36n^2)`$.

Every strict time outside these top intervals lies within $`1/(nr)`$ of a reduced center $`i/r`$, $`r\le n/2`$, by spacing $`0,t,\ldots,nt`$ on the circle. Such lower intervals are disjoint since distinct centers are separated by at least $`1/(rr')`$ and $`r+r'\le n`$, equality requiring equal denominators with strictly larger separation. A strict lower center requires that $`r`$ divide no label. In that case all $`\varphi(r)`$ coprime $`q`$'s in $`[5n,5n+r)`$ fail Step 9 since $`q+r<6n`$ and $`q-4r>3n`$, the only equality case being noncoprime. Thus strict lower centers cost at most $`E`$.

For off-center points reflect to the right and write the time as in Step 8 with $`T\ge n`$. For the unique $`n-r<h\le n`$ with $`ih\equiv-1\bmod r`$, the fraction $`(ih+1)/(rh)`$ has reduced denominator $`h`$. Avoiding its top interval forces $`T>h/(1-r/n)>h+r`$. Take the largest $`q\equiv h\bmod r`$ strictly below $`T`$. Then $`q>n`$. At any rational time counted by $`K`$, the rational $`\theta`$ has denominator at most five since $`D=bT\le6n`$, so $`q<6n`$ as well. There are at most eleven fractions of order at most five in $`[0,1]`$ per failed pair, before reflection. Conversely the sampled positive times in Step 9 determine $`i/r,T`$ uniquely, hence at most two intervals, allowing both endpoints. Thus $`E\le2K`$, proving the bounds.

**14a [top test].** Compute each half counted in $`U`$ by a union of at most 19 closed intervals in $`0\le z\le1`$, with $`t=(a+z/n)/d`$ and $`ah\equiv-1\bmod d`$. Reflect $`a`$ for the other half. Start with $`[0,1/k]`$ for the least selected multiple $`kd`$, omitting this interval if there is none. For each $`b=1,2,3`$ add
$`[(bn-d)/w,(bn+d)/w]\cap[0,1],\qquad w\in V,\quad w\equiv bh\bmod d.`$
Indeed coverage is exactly $`|wz-bn|\le d`$ with that congruence. Each class has at most six labels. Higher or negative coefficients can at most contribute isolated endpoints since $`w\le3n,d\le n`$. They cannot turn a proper finite closed union into the full interval. Thus count the center if either union is incomplete. For a single order the initial interval is fixed by its sole multiplier. No deletion or reassignment of speeds occurs in either count.

**15 [nonreduced exits].** Let $`d=gr`$ be single of type $`k`$, $`g>1`$. At a positive exit from $`gi/d`$, $`(i,r)=1`$, set $`m=kg`$. A smaller multiple $`jr\in V`$ hits. Otherwise at $`T=mn`$ the owner has equality, and a hit requires a speed $`w\equiv-i^{-1}\bmod r`$ in $`(m(n-r),m(n+r))`$. Indeed the next coefficient needs $`w>m(2n-r)\ge3n`$ and coefficient zero cannot hit. Hence only $`(k,g)=(1,2),(1,3),(2,2)`$ can have such a hit, by $`k(g-1)<3`$. When $`r=1`$ the same congruence means the unique class. At these three pairs choose $`mn-r\le q<mn`$ in that class. Then $`n<q<6n`$ and the exit lies in Step 8, including the right endpoint if necessary. A contact alone is not a strict point. Without any other contact, a closed safe exit has a strict interval on its right in physical time. All least indices at low orders are at most four outside $`o(n)`$ exceptions under $`K=o(n^2)`$, by Step 7's argument (retaining a linear subset bounded away from $`n/2`$) with $`\max(4n,3n+4r)<q<5n`$, and at most three below $`n/3`$.

**15a [contacts].** There are at most $`3K+21|V|`$ closed safe right endpoints $`(a+1/n)/v`$, counted by $`v\in V,0\le a<v`$. Their reduced denominators are divisible by $`n`$, so coincident speeds differ by multiples of $`n`$ and multiplicity is at most three. Up to the next bad-arc start $`(b-1/n)/w`$, with real lifts and ties allowed, a positive gap contains the strict mediant $`(a+b)/(v+w)`$ by $`n(bv-aw)>v+w`$. Gaps for distinct endpoints are disjoint since a left neighborhood is bad. At a tie $`v+w=n\Delta`$ with $`1\le\Delta=bv-aw\le6`$. Given $`v,\Delta`$, the speed $`w`$ is fixed and there are at most $`(v,w)\le\Delta`$ choices of $`a`$, proving the bound. Each closed safe single-order exit in Step 15 determines such an endpoint. A fixed owner has at most five top divisors, so even counting repeated parametrizations these successes are negligible under $`K=o(n^2)`$.

**16 [forced paired payments].** On $`3n/2<q<2n`$, if all four $`r,q-r,q,q+r`$ are absent, Step 9 reduces to
$`u=q+2r\in V,\qquad v=2q-r\in V,\qquad 3q+r\ge5n.`$
When the pair pays, $`q\le(3n+r)/2`$. The tests at $`0,1/2`$ have unique blockers $`v,u`$, respectively, by Step 10 since $`2q+r<4n`$. In particular even at $`q+r>2n`$ the second label is compulsory. Each paid pair of labels determines the order and inverse by $`5r=2u-v,\ 5q=u+2v`$. Here $`2n<u<v\le3n`$, since $`3q+r\ge5n`$ and $`q\le(3n+r)/2`$ imply $`r\ge n/5`$ and $`q+2r\ge2n`$. Equality would require $`q=8n/5,r=n/5`$, impossible for coprime inputs with $`n\ge6`$. Also $`(u,v)\mid5`$. Thus the number of these four-omission rows is at most $`2K`$ plus the number of such ordered pairs in the high labels with $`v\equiv2u\bmod5`$. No bound linear in the number of high labels can replace the pair count for **covered** rows, by Steps 18–23.

**17 [local sharpness].** At $`n=40`$ use
~~~
1 2 10 12 14 18 19 21 22 26 28 36 43 45 46 48 52 60 69 71 76 77 78 80 81 82 85 86 91 93 94 95 98 101 103 106 107 115 118
~~~
For the seven samples of Step 9 in order, use $`(r,q)=(3,70),(3,59),(7,55),(4,61),(15,41),(4,55),(3,53)`$, respectively. Direct enumeration of reduced $`a/b`$ with $`b\le5`$ and $`bq+ar\le6n`$ finds the specified sample as the sole strict point of these denominators in its interval, always outside the reduced top. Minimum half omissions are eleven. This is sharpness for the per-interval list, allowing duplication across adjacent intervals.

**17a [sharp transition].** Take $`n=40,q=61,r=16,17,18`$. Remove $`r`$ and 18 from $`[1,39]`$, using 17 for the other removal when $`r=18`$, then insert $`q+2r,2q-r`$. These are primitive 2-admissible lists. At $`\theta=1/3`$, $`D=3q+r`$ is 199, 200, 201, respectively. Both inserted labels have phase distance $`5/D`$, and all others clear strictly. The three outcomes are strict success, isolated equality within the interval, and two hits. In the middle case the two intervals meet at exactly that point.

## Simultaneous reuse on a primitive race

**18 [construction].** In Steps 18–22, interval endpoints written as integers are in **thousandths of $`n`$**. Use open intervals, sufficiently large $`n`$ divisible by 1000, and $`O_a`$ the odd labels in $`(a,a+1)`$. Start with all integers through $`n`$ except the odd ones below $`n/2`$ other than 1. Adjoin the odds in $`(1000,1350)`$ except $`(1255,1262)`$.
* For $`a=330,360,480`$ replace $`2O_a`$ with $`4O_a`$. For $`(k,a)=(3,537),(4,558),(5,534)`$ replace $`O_a`$ with $`kO_a`$.
* Add the odds in $`(2574,2587),(2694,2707)`$, and every label in $`(2514,2519),(2954,2963)`$. Pad to $`n-1`$ from $`(2805,2870)`$ in increasing order.

**19 [global requirements].** The replacements preserve size. The image intervals are disjoint, and the one below 1350 uses only even labels. Before padding the size is $`(750+343/2+13+5+9)n/1000+O(1)`$, leaving room. The list contains 1. Half progressions of steps 1 and 2 omit respectively nearly all low odds and all the removed doubles. For step $`g\ge3`$, up to $`n`$ there are at most $`n/3`$ selected multiples and above it at most $`(350+8+3+4+5+26+5+9+65)n/(1000g)+O(1)`$, by containing lengths. This gives at least $`n/10000`$ omissions for every step eventually.
Every top order has a multiple. The replacements of odd top orders are single of the prescribed types, by checking the other multipliers through five. Every low order has one of its first three multiples except $`O_{480}`$, which have their fourth. Indeed missing odds have their doubles except the three indicated sets, and for $`O_{330},O_{360}`$ their triples are retained. All low evens are selected.

**20 [all even trials].** For any missing even $`d<n`$ and coprime $`(3n+d)/2<q<2n`$, $`q-d`$ is odd in $`(1000,1350)`$. If it lies in the gap $`(1255,1262)`$, necessarily $`d\in2O_{330}\cup2O_{360}`$ and $`q+d=(q-d)+2d`$ lies in one of the two added odd bands. Thus every such missing-even inverse trial has a hit, even without congruence cuts.

**21 [one common speed].** Take $`p\in(2700,2701)`$ prime to 30. Each line uses odd $`r`$ coprime to $`p`$. The range number means $`r\in O_a`$. Write $`a_q/q`$ for inversion of the indicated index at denominator $`q`$. In each exit use the indicated residue $`h`$ with $`ih\equiv-1\bmod r`$. In all seven roles the **same** $`p`$ is the sole hit, with only the owner also at equality on an exit.
| range | extra condition | role |
|---|---|---|
|466|$`r\equiv p\bmod4`$|Step 16 with $`q=(p+r)/2, v=p`$, test at 0|
|488|none|Step 16 with $`q=p-2r, u=p`$, test at half, and exit $`(k,g)=(1,2),h=p`$|
|330|$`15\mid r,\ r-p\equiv2\bmod4`$|invert $`r`$ at $`p`$, and exit $`(1,3),h=p`$|
|480|none|invert $`r`$ at $`p+2r`$, and exit $`(2,2),h=p`$|
|360|$`3\mid r`$|invert $`2r`$ at $`p-2r`$, with $`6\mid2r`$|
|360|$`r\equiv p\bmod3`$|same trial with $`3\nmid2r`$|
|910|$`2r\equiv p\bmod3`$|reduced single type 1 exit at $`r`$, $`h=(p-2r)/3`$|

**22 [checks of the table].** In the first two lines $`q-r`$ is even in $`(1116,1118)`$ or $`(1233,1238)`$, $`q`$ lies in $`(1583,1584)`$ or $`(1722,1725)`$, and $`q+r`$ in $`(2049,2052)`$ or $`(2211,2213)`$. These and $`r`$ are absent. The partner of $`p`$ lies in $`(2514,2519)`$ or $`(2954,2963)`$, respectively, and $`3q+r>5n`$. The exits at ranges 488,330,480 have single top orders $`2r,3r,2r`$ and least indices 2,3,4. The other possible contact labels from Step 15 are respectively
$`\{p-r,p-2r,p-3r\},\qquad \{p-r,p-2r\},\qquad \{p-r\}.`$
All are absent. At denominator $`p`$ in range 330 the only other high candidates are $`p-r,p-2r`$, absent, and all three upper candidates are prime to 15 and indivisible by 4. At $`p+2r`$ in range 480 only $`p-r`$ remains as a high alternative. In the two even trials $`p-4r`$ is in the odd gap and $`p-2r`$ is absent. Both congruence cuts hold in their respective cases. Finally at 910, neither $`2r`$ nor $`3r`$ occurs. At the exit the possible nonowner labels satisfy $`w\equiv bh\bmod r, |w-bn|\le r`$ for $`b=1,2,3`$. They are $`h,h+r`$, then $`2h+r,2h+2r`$, then $`3h+2r=p`$. The odd $`h`$ and even $`h+r`$ are absent, and the middle two lie in empty bands. These comparisons include equality.

**23 [multiplicities and limit].** By Step 4, linearly many choices of $`p`$ in the specified class have $`p/\varphi(p)`$ bounded by a fixed constant. All lie in the common pool of odd labels exceeding $`5n/2`$ and prime to 30. For each, every row of Step 21 has linearly many indices by inclusion-exclusion in its fixed class modulo 60, prime to $`p`$ as a modulus. The exit orders vary injectively within each line. For the 466 rows the test at zero also belongs to Step 2 at $`t=1`$. Thus quadratic reuse actually occurs, including both roles in Step 16. Yet for odd $`r`$ between 100 and 110 thousandths and coprime $`q`$ between 1890 and 1910 thousandths, $`r,q-r,q,q+r`$ are absent with $`2q-r>3n`$, giving quadratically many strict trials by the same count. The example meets the indicated global multiplicity and even trials and the specified local payments. It does not evade the whole test of Step 14. Whether an admissible sequence can have both counts there subquadratic remains unresolved.
