# Wave 56A · Five speeds, unrestricted

Step 1 [definitions]. Normalize five distinct positive real speeds to $`1<a<b<c<e`$.
Write $`s=6t`$ with $`t`$ in slowest laps, and $`T=6\tau`$ for the first $`s`$ where all five distances to the integers are at least $`1/6`$, possibly infinite.
A speed $`v`$ forbids the open intervals $`((6k-1)/v,(6k+1)/v)`$ for integers $`k`$.
Thus $`T>5`$ iff the four faster trains of intervals cover $`[1,5]`$.
Call $`p=1/v`$ the train parameter, allowing translations where specified.

## THM_W56A_TAIL

Step 2 [uses 1]. For two trains of parameters $`p>q>0`$ any component of their union has length below $`4p`$.
Only one $`p`$-interval can occur since the gap $`4p`$ cannot be bridged by one $`q`$-interval.
At most one $`q`$-interval extends each end. Extension on both sides requires $`2p>4q`$,
giving length at most $`2p+4q<4p`$. One-sided extension costs at most $`2q`$.
For three trains $`p>q>r>0`$ each component likewise contains at most one $`p`$-interval,
since the other two have components shorter than $`4q`$. Its length is below $`2p+8q<10p`$.
Hence covering a closed window of length four with $`1>p>q>r`$ requires $`p>2/5`$, $`q>1/4`$
and every train must meet the window.

Step 3 [uses 1,2]. Suppose $`T>5`$ and $`a\ge17/5`$. In coordinate $`as`$, put $`m=\lceil(a-1)/6\rceil`$.
All full $`a`$-good gaps $`6i+[1,5]`$ for $`m\le i\le 3m-1`$ lie in $`[a,5a]`$.
Indeed $`5(a-1)/6\ge2`$ for $`m=1`$, and for $`m\ge2`$ it exceeds $`5(m-1)\ge3m-1`$.
Test $`i=nm+j`$ for $`(n,j)=(1,0),(1,1),(2,0),(3,-1)`$, allowing repeats.
Subtract $`6nm`$ in each test. The window is $`W_j=6j+[1,5]`$ and the three parameters are
$`(p,q,r)=(a/b,a/c,a/e)`$. A train of parameter $`p`$ has offset $`nx`$, with $`x=-6m\bmod 6p`$.
Likewise use $`ny,nz`$ for the others. Relax $`x,y,z`$ independently in $`[0,6p),[0,6q),[0,6r)`$,
retaining the same three offsets before multiplication by $`n`$ in all tests.

Step 4 [uses 2,3]. The verifier's multiples tree excludes even this relaxation.
Measure window coordinates, parameters and offsets in units of $`1/M`$, $`M=2^{20}`$.
Initial closed boxes for $`(p,x,q,y)`$ are $`[\lfloor2M/5\rfloor,M],[0,6M],[M/4,M],[0,6M]`$ in these units.
Drop boxes contradicting $`q<p,x<6p,y<6q`$. For each window enlarge every interval to the open interval
from the box minimum of $`nx+(6k-1)p`$ to the maximum of $`nx+(6k+1)p`$, similarly for $`q`$.
Indices $`-16\le k\le8`$ suffice since a hit at $`w`$ needs $`|6k-(w-nx)/p|<1`$
and the quotient lies in $`[-92,44]`$. Reject if either enlarged train misses a window.
The holes routine merges open intervals, keeping all closed uncovered segments, even singletons.

Step 5 [uses 4]. Each remaining segment $`[A,B]`$ must fit strictly in one last interval.
Set $`L=\max(0,\max\lfloor(B-A)/2\rfloor)`$ and $`H`$ the smaller upper bound for $`p,q`$.
Require $`L<r<H`$. When $`L>M/8`$, enumerate the last indices $`-10\le k\le15`$ per segment.
Indeed $`-5M\le w\le11M`$, $`0\le nz/r<18`$, so $`-58<(w-nz)/r<88`$.
One may take $`0<z<6r`$ by a small positive perturbation at zero preserving finitely many strict fits.
Each fit requires

```math
(B-(6k+1)r)/n < z < (A-(6k-1)r)/n.
```

Compare each new lower bound with each earlier upper and conversely, including the initial bounds on $`z`$.
For $`w<dr`$ raise $`L`$ to at least $`\lfloor w/d\rfloor`$ if $`d>0`$ or lower $`H`$ to at most
$`\lceil w/d\rceil`$ if $`d<0`$. For $`d=0`$ reject if $`w\ge0`$. Reject a branch when $`L\ge H`$.
All rounding is outward. Only failure of every assignment excludes a box by this test.

Step 6 [uses 4,5]. Otherwise bisect the largest weighted width (weights $`8,1,8,1`$ in box order)
at the floored midpoint with both children closed. Ties go first. The tree exhausts 41609 nodes,
including the root, without an unresolved box. Thus $`T>5`$ implies $`a<17/5`$.

Step 7 [uses 1,2,6]. Still assuming $`T>5`$, if $`11/5\le a<17/5`$, the full gap $`[7/a,11/a]`$ inside $`[1,5]`$
forces $`b<5a/2<9`$ and $`c<4a<16`$ by Step 2 after scaling by $`a`$.
For $`a<11/5`$ only the first positive $`a`$-interval can meet $`[1,5]`$.
The longest remainder has length $`J=\max(5/a-1,5-7/a)\ge3/2`$, so $`b<10/J\le20/3`$.
If this remainder contains a full $`b`$-gap it leaves length $`4/b>1/4`$ good for both.
Otherwise at most one open $`b`$-interval meets it, leaving a closed segment of length at least
$`(J-2/b)/2\ge\max(3/a-1,5-9/a)/2\ge1/4`$. Both maxima are minimized at $`a=2`$.
By Step 2, $`4/c>1/4`$ in either case.

Step 8 [uses 4,6,7]. The bounded tree encloses $`(1/a,1/b,1/c)`$ in boxes with lower ends
$`\lfloor5M/17\rfloor,\lfloor M/9\rfloor,M/16`$ and upper ends $`M`$, in the same units.
Discard impossible orderings. Enlarge as in Step 4 on $`W_0`$ with offsets zero and $`0\le k\le14`$
(the quotient lies in $`[1,80]`$). A closed hole of length at least $`M/8`$ excludes $`e\ge16`$,
including equality because the last intervals are open. Otherwise split as in Step 6 maximizing
width divided by lower end. All 7357 nodes close. Thus $`e\ge16`$ implies $`T\le5`$.

## THM_W56A_FIVE · Exact late profile

Step 9 [uses 1,8]. For $`e<16`$ index speeds by $`v=(1,a,b,c,e)`$ from zero.
Starting at $`u/v_i=1`$, jump to $`w/v_j`$ whenever $`(w-2)/v_j<u/v_i<w/v_j`$, $`w=6k+1`$, $`k\ge1`$, $`j\ne i`$.
Each reachable endpoint is at most $`T`$ by open coverage up to it. Whenever bad, it admits such a jump.
Store strict upper bounds $`A_{ij}`$ for $`v_i/v_j`$ with diagonal identities, initially one above the diagonal and 16 below.
Try every $`w`$ with $`w-2<uA_{ji}`$ and $`wA_{ij}>u`$, imposing edges $`(i,j,u/(w-2)),(j,i,w/u)`$.

Step 10 [uses 9]. The matrix stores minimum path products. For edge $`(i,j,Q)`$ reject if $`QA_{ji}\le1`$
by the cycle inequality, else update $`A_{lm}`$ to $`\min(A_{lm},A_{li}QA_{jm})`$ since no shortest path needs a repeated edge.
A diagonal test simply requires $`Q>1`$. The closed bounds are exact. Given any nonempty subset satisfying the strict off-diagonal bounds,
extend to coordinate $`j`$ by choosing strictly between $`\max_k v_k/A_{kj}`$ and $`\min_k A_{jk}v_k`$ over fixed indices.
The triangle inequalities and strict cycle products separate these endpoints even for a single anchor.

Step 11 [uses 9,10]. At each node separately impose $`(i,0,u/5)`$ to record endpoints above five.
Continue recursion with the original bounds. For the tightened matrix $`B`$, feasible ratios are exactly
$`(l,h)=(1/B_{04},B_{40})`$. At fixed $`e`$ therein the supremum of $`u/v_i`$ is
$`\min(c_*,d_*/e)`$ with $`c_*=uB_{0i},d_*=uB_{4i}`$.
Indeed extend the two anchors choosing $`i`$ first and approaching its lower endpoint.
The supremum is attained exactly for $`i=0,4`$. Rational choices suffice for rational $`e`$, then clear denominators.
The entire tree terminates at 3333 nodes, hence no infinite jump path exists and $`T`$ itself is reachable.
There are 1110 late nodes with 103 distinct rows $`(l,h,c_*,d_*,i,u)`$.

Step 12 [uses 11]. Set $`H=1235/187`$, $`I=(85/13,361/55)`$, $`D=475/11`$, $`C=2527/319`$, $`E=89167/2057`$.
Every row has $`(l,h)\subseteq(5,H)`$ and satisfies at least one of
$`c_*\le7`$, $`d_*\le D`$, $`(c_*\le C,d_*\le E)`$, or $`((l,h)\subseteq I,d_*\le49)`$.
For $`i=0`$ only $`u=7`$ occurs. For $`i=4`$ either $`u\le43<D`$ or $`u=49`$ on a subinterval of $`I`$.
The verifier also finds these five rows, writing $`L,R`$ for the endpoints of $`I`$.

| $`l`$ | $`h`$ | $`c_*`$ | $`d_*`$ | $`i`$ | $`u`$ |
|---|---|---|---|---|---|
| 5 | $`H`$ | 7 | $`7H`$ | 0 | 7 |
| 5 | 5239/935 | 95/11 | $`D`$ | 2 | 25 |
| 493/91 | 7657/1309 | $`C`$ | $`E`$ | 1 | 19 |
| 493/91 | 89167/14399 | 133/17 | $`E`$ | 1 | 19 |
| $`L`$ | $`R`$ | 637/85 | 49 | 4 | 49 |

Step 13 [uses 8,11,12]. At prescribed real ratio $`e>1`$, a tuple with $`T>5`$ exists exactly for $`5<e<H`$.
There the fixed-ratio supremum of $`T`$ equals

```math
\max\{7,D/e,\min(C,E/e),49\mathbf1_I(e)/e\}.
```

Indeed row two supplies $`D/e`$ up to $`D/C`$, row three supplies $`C`$ from $`D/C`$ to $`E/C`$ and then
$`E/e`$ through $`E/(133/17)`$, and row four continues $`E/e`$ up to $`E/7`$. The verifier checks all breakpoint orders.
Row one supplies seven throughout, and row five gives $`49/e`$ exactly on the open interval $`I`$.
Thus attainment within $`(5,H)`$ holds iff $`e\ge E/7`$ by the endpoint indices in Step 12.
For example $`(79,228,300,396,518)`$ gives $`\tau=553/444`$ in the exceptional interval.
As $`e\downarrow5`$, $`D/e\to95/11`$, strictly above $`C`$, seven and $`49/L`$.
Consequently $`S_5=95/66`$ for reals and integers, unattained in both cases.
