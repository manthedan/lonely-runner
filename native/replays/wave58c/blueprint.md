# Wave 58C · First arrival for six speeds and the arithmetic progression barrier

1. **Definitions.** Normalize distinct positive speeds by their minimum. Put $`D=k+1,d=1/D,s=Dt`$ for time $`t`$ in slowest laps.
Write $`T=D\tau`$ for the first $`s`$ with every $`v s\bmod D\in[1,k]`$, allowing infinity. A train of parameter $`p=1/v`$
forbids $`p(Dj-1,Dj+1)`$, $`j\in\mathbb Z`$. Thus $`T>k`$ iff the faster trains cover $`[1,k]`$. Rational ratios scale to integers.

## THM_W58C_SIX · Signed tests for the unbounded tail

2. **Components [1].** Set $`k=6`$, speeds $`1<a<b<c<f<e`$. Allow independent translations of trains.
For parameters $`p>q`$ each component has length below $`4p`$. Only one $`p`$-interval can occur since its gap $`5p`$ exceeds $`2q`$.
At most one $`q`$-interval extends each side. Extension on both sides requires $`5q<2p`$, giving length at most $`2p+4q<4p`$.
For $`p>q>r`$ there is again at most one $`p`$-interval, hence length below $`2p+8q<10p`$.
Thus covering length five with three parameters below one requires $`p>1/2,q>3/8`$ and every train must hit.

3. **Replay convention [1].** Boxes are closed in units $`1/M`$, $`M=2^{24}`$, with lower limits floored and upper limits ceiled.
Split a selected interval at its floored midpoint into both closed children. An unsplittable branch raises an error.
For $`p\in[p_0,P]`$ and phase $`x\in[x_0,X]`$, enlarge $`p(7j+nx-1,7j+nx+1)`$ to the open interval
between the least left and greatest right endpoints, rounded outward. On $`[1,6]`$ a hit requires
$`7j>1/P-\max(nx)-1`$ and $`7j<6/p_0-\min(nx)+1`$ (unscaled notation).
For zero phase on $`7h+[1,6]`$, indices from $`\lfloor(7h+1)/(7P)\rfloor`$ through $`\lfloor(7h+6)/(7p_0)\rfloor+1`$ suffice.
Merge in left-end order, retaining every closed hole including singletons. Reject impossible parameter orders.

4. **Last train [3].** Each hole $`[A,B]`$ must fit strictly inside one last interval. In integer mesh units its parameter $`w`$
satisfies $`L<w<H`$, with $`L=\max(0,\max\lfloor(B-A)/2\rfloor)`$ and $`H`$ an upper bound from a preceding parameter.
Reject if $`L\ge H`$. For positive unshifted holes, 'possible' intersects these bounds with
$`B/(7j+1)<w<A/(7j-1)`$ for every candidate $`j\ge1`$ satisfying $`7j>B/H-1,7j<A/L+1`$.
Always round bounds outward. Use this test only with positive $`L`$.

5. **Translated fit [4].** Reflect holes for negative multipliers, using $`[-B,-A]`$ and $`|n|`$.
With $`n>0`$, common offset $`-4w<z<4w`$ (a centered representative suffices), each hole requires
$`(B-(7j+1)w)/n<z<(A-(7j-1)w)/n`$.
Enumerate $`7j`$ between $`\min(A/w)-4n-1`$ and $`\max(B/w)+4n+1`$ over $`[L,H]`$, allowing outward rounding.
Compare each lower bound to every upper, including initial offset bounds. For $`u<mw`$ floor the new lower bound if $`m>0`$,
ceil the upper if $`m<0`$, and reject $`m=0,u\ge0`$. The within-hole comparison is already in $`L`$.
Both fit procedures reject only if every assignment fails. Skipping a fit merely leaves the box for subdivision.

6. **Signed triple [2–5].** For a reference train with parameter one let $`G_j=7j+[1,6]`$.
For any positive integer $`m`$, three faster zero-phase trains cannot cover one choice of $`G_{nm}`$ or $`G_{nm-1}`$ for each $`n=1,2,3`$.
Subtract $`7nm`$ and reflect the second choice. Each train now has phase multiplier $`+n`$ or $`-n`$ on $`[1,6]`$ with
$`x=-7m/p\bmod 7`$. Relax each phase to $`[-7/2,7/2]`$. Negating all phases permits first sign positive.
'flex' takes $`p,q`$ from Step 2 up to one, rejects either train missing any test and uses Step 5 when $`L>M/8`$.
For signs $`+++,+-+,++-,+--`$ all branches close in 4271, 5253, 5765, 5537 nodes respectively.

7. **Four trains [2,6].** Suppose $`T>6`$. In coordinate $`as`$, every $`G_j\subset[a,6a]`$ must be covered by four trains
of parameters $`1>p=a/b>q=a/c>r=a/f>w=a/e`$. Suppose $`G_m,G_{2m},G_{3m}`$ are required.
For $`p\le5/12`$, a $`b`$-center at $`7m+y`$ with $`1-p\le y\le2+p/3`$ is impossible.
Indeed $`ny\in[1-p,6+p]`$ for $`n=1,2,3`$, and this interval equals the union of $`[1-p,6-6p]`$ and $`[1+6p,6+p]`$.
Thus one adjacent full $`b`$-gap fits each test at the multiplied center, contradicting Step 6 after rescaling by $`1/p`$.
The range of $`y`$ has length $`1+4p/3`$, so $`p>3/17`$ by spacing $`7p`$. With reflected windows also available,
'reject' applies this same exclusion to either sign of $`y=p(7j+x)`$ whenever the entire box qualifies.

8. **Four-train bounds [2,7].** Inside one length-five test a closed stretch of length $`5p`$ free of the first train forces
$`q>p/2,r>3p/8`$ by Step 2. Otherwise at most one first interval hits, leaving a stretch $`J\ge5/2-p`$ and $`12p>5`$.
Then $`10q>J`$. No full $`q`$-gap fits in $`J`$ since the last pair cannot bridge it. Hence $`8r>J-2q\ge5/2-3p`$.
Also $`r>1/16`$. For $`q\le1/2`$ use $`8r>J-2q\ge1/2`$. For $`q>1/2`$ a full $`q`$-gap in the original test
leaves at least $`(5q-2p)/2>1/4`$ after the first train, and otherwise two intervals leave a stretch at least $`1/3`$.
In every case $`q>3/34,r>1/16`$.

9. **Large second speed [3–8].** For $`a\ge9/2`$ put $`h=\lceil(a-1)/7\rceil`$. Full windows run from $`h`$ to $`\lfloor6(a-1)/7\rfloor`$.
For $`h=1,2`$ use respectively indices $`1..3,2..6`$. The zero-phase 'search' over Step 7–8 bounds up to one,
using Step 4 when $`L>H/6`$ (integer comparison with floored threshold), closes in 126619 and 573257 nodes.
For $`h\ge3`$ put $`m=h+1`$. Indices $`m-1`$ through $`6m-12`$ are available. Thus both signs at all multiples through
three are available, through four for $`m\ge6`$ and through five for $`m\ge12`$.

10. **Joint search [5–9].** As in Step 6 use independent centered phases for $`p,q,r`$ with the first nonnegative by common reflection.
For each $`4\le m\le11`$ retain each common reflection sign for which all three could satisfy $`x=7j-7m/p`$ after undoing reflection.
For phase range $`[u,v]`$ this requires an integer $`j`$ with $`7m/P+u\le7j\le7m/p_0+v`$. 'mask' rounds the first quotient down
to the mesh before testing. When all three parameter widths are below $`1/256`$, 'finite' can additionally exclude each retained
$`m`$ by the zero-phase test of Step 9 over its full index range. Use the shortest signed list still required among surviving $`m`$,
always including the possibility $`m\ge12`$. Use Step 5 when $`L>H/5`$. Splitting the initial $`p`$ interval into 16 closed slabs,
'joint' closes in 4436182 nodes total. Thus $`a<9/2`$. The counts include roots. Split priorities in the replay affect only cost.

11. **Large third speed [6,10].** For $`b\ge400`$ choose $`y=7m/b`$ so $`[ny,ny+6/b]`$ lies in $`[1,6]`$ and is good for $`a`$
for $`n=1,2,3`$. For $`a\le7/4`$ use $`1\le y\le21/20`$. For $`7/4\le a\le5/2`$, $`5/2\le a\le7/2`$, $`7/2\le a\le9/2`$
use respectively $`ay\in[u,u+1/10]`$ with $`u=8/3,4,5`$. Each range exceeds spacing $`7/b`$ and the right margins cost at most
$`6a/b\le27/400`$ in $`a`$-coordinates. This contradicts Step 6 with reference $`b`$.
For $`56\le b\le401`$, 'ok' verifies all 120750 boxes of widths $`1/100,1`$ in $`a,b`$ on these domains.
It finds $`m`$ and one adjacent $`b`$-gap per multiple lying entirely in $`[1,6]`$ and an $`a`$-good gap throughout the box,
by comparing the extreme endpoints. Thus $`b<56`$.

12. **Small speeds [2–6,11].** Now use reciprocals of $`a,b,c,f`$ in the original coordinate.
For $`b\le11`$, 'ck' checks a remaining length at least $`10/128`$ after $`a,b`$ in 99 nodes, forcing $`c<128`$.
With this bound 'check' closes 1973 nodes by that same component test or a length at least $`4/256`$ after $`a,b,c`$, forcing $`f<256`$.
For $`b\ge11`$ a full $`b`$-gap fits in the longest $`a`$-good stretch, of length at least $`10/9`$ by the full gap or single interval alternative.
Indeed length $`12/b`$ suffices. For $`a\ge13/6`$ the stretch is at least $`5/a`$ from $`G_1`$. Whenever such a $`b`$-gap fits,
Step 2 forces $`1/c>1/(2b),1/f>3/(8b)`$. The 'cut' test also excludes signed triples by Step 6.
On $`j\le b\le j+1`$, $`1\le j\le56`$, assume $`e\ge24`$, use these initial bounds and Step 2 on remaining stretches.
In Step 4 cap $`H`$ by $`\lceil M/24\rceil>M/24`$ and apply the fit for $`L>H/8`$. All 705652 nodes close. Thus $`T>6`$ forces $`e<24`$.

13. **Chains [1,12].** Index speeds from zero. From $`u/v_i=1`$ initially, jump whenever $`(w-2)/v_j<u/v_i<w/v_j`$ to $`w/v_j`$,
$`w=7n+1,n\ge1,j\ne i`$. Every reached endpoint is at most $`T`$ by open coverage up to it, and any bad endpoint permits a jump.
Store strict upper bounds $`A_{ij}`$ on $`v_i/v_j`$ with diagonal identities, initially one above diagonal and 24 below.
Enumerate $`w-2<uA_{ji},wA_{ij}>u`$, adding edges $`(i,j,u/(w-2)),(j,i,w/u)`$.
For edge $`(i,j,Q)`$ reject $`QA_{ji}\le1`$, else take the minimum of each $`A_{lm}`$ and $`A_{li}QA_{jm}`$.
These are minimum path products since no shortest path needs a repeated edge. Unchanged rows may be skipped by triangle inequalities.

14. **Projection [13].** Strict closed-path bounds are sufficient. Extend any consistent nonempty subset by choosing $`v_j`$
strictly between $`\max_l v_l/A_{lj}`$ and $`\min_l v_l A_{jl}`$ over fixed indices, separated by triangle and strict cycle inequalities.
Rational anchors allow rational choices. For an endpoint above six impose $`v_i<u/6`$, feasible exactly when $`uA_{0i}>6`$
(including the direct test for $`i=0`$). Thus its ratio interval is open with ends
$`\max(1/A_{05},6/(uA_{i5}))`$ and $`\min(A_{50},uA_{5i}/6)`$ by the update rule.
'chains' exhausts 140876 nodes, so no infinite path exists and $`T`$ is reached. The 9935 late intervals merge exactly to
$`(6,43/6)\cup(468/55,3509/390)\cup(123/11,473/39)`$. The maximum $`uA_{0i}`$ is $`55/6`$, only for $`i\ne0`$, giving strict $`\tau<55/42`$.

15. **Sharpness [13–14].** Take $`n(3509,8580,11310,14520,19140,21054)+(0,1,1,1,1,1)`$, integers $`n\ge1`$.
The replay's 18 endpoints in 'samples' satisfy both jump inequalities strictly at one and weakly in their leading coefficients
by cross multiplication. Hence $`T\ge50(3509n)/(19140n+1)\to55/6`$. Thus $`S_6=55/42`$ unattained over both domains.

## BARRIER_W58C_AP · Sharp asymptotic ceiling with a free slow runner

16. **Setup [1].** For $`k\ge10`$ let the faster speeds be $`(\alpha+j)/\lambda`$, $`0\le j\le k-2`$, $`0<\lambda<\alpha`$ real.
Use $`x=t/\lambda`$. We prove $`\tau\le\min(1-d,1/2+5/k)`$. If the maximum speed is at most $`k`$, take $`t=d`$.
Otherwise $`\alpha>k(\lambda-1)+2`$. At $`x=m/q`$ the fast phases lie in a translate of the $`1/q`$ grid.
If $`d(1+(k-2)/\alpha)\le1/q-d`$, we may move $`x`$ by at most $`d/\alpha`$ to clear them all.
Indeed if the grid has signed residual $`r`$ with $`|r|<d`$, move in its sign (either at zero) by $`(d-|r|)/\alpha`$.
All resulting grid offsets in that direction are between $`d`$ and $`1/q-d`$. This costs at most $`d`$ in $`t`$.

17. **Small $`\lambda`$ [16].** For $`\lambda\le1/2,\alpha\ge(k-2)/(k-1)`$ take $`q=1,m=\lceil2d/\lambda\rceil`$.
Then $`2d\le m\lambda\le1/2`$ and Step 16 applies. For smaller $`\alpha`$ take $`x=1`$ if $`\lambda\ge d`$.
If $`\lambda<d`$, integers $`m`$ with $`d\le m\lambda\le5d`$ cannot all have $`\|m\alpha\|<d`$.
Otherwise consecutive representatives in $`(-d,d)`$ differ by a constant of magnitude at least $`\lambda`$
since $`\min(\alpha,1-\alpha)\ge\lambda`$. Their span exceeds $`2d`$, impossible. Take a surviving integer $`x=m`$.

18. **Large $`\lambda`$ [16].** For $`\lambda\ge3`$ choose $`t\in[d,d+1/v]`$ with $`vt\equiv d`$ for $`v=\alpha/\lambda>2k/3`$.
The spread $`(k-2)t/\lambda\le(k-2)(d+3/(2k))/3<1-2d`$. For $`1+4/k\le\lambda<3`$ use Step 16 at $`m=1`$.
Below two use $`q=4`$ for $`k\ge17`$, otherwise three, since $`\alpha>6`$. From two use $`q=6`$ for $`k\ge17`$,
otherwise four, since $`\alpha>k+2`$. In each case $`2d\le\lambda/q\le1/2`$ for the larger sizes and at most $`3/4`$ otherwise,
so the stated time bounds follow including the adjustment.

19. **Middle [16].** Let $`1/2<\lambda<1+4/k`$. For $`\alpha\ge3-2d`$ use Step 16 at $`1/2`$.
Otherwise $`\lambda<1+1/k`$. If $`\|\alpha\|\ge2d`$, $`x=1/2`$ works directly.
Else $`\alpha=l+\delta`$, $`l=1,2`$, $`|\delta|<2d`$. When $`|\delta|\ge d`$ move from $`1/2`$ in the sign of $`\delta`$
by $`(d-|\delta|/2)/(2+\delta)`$. Even indices $`l+j`$ have absolute offset at least $`d`$ from their original integers.
All offsets from the original half-grid are at most $`d+(k+2d)d/(4-4d)\le1/2-d`$. In these half-grid cases
$`\lambda/2`$ lies between $`1/4`$ and $`1/2+2/k`$ and the movement in $`t`$ costs at most $`d`$.

20. **Near integers [19].** For $`|\delta|<d`$ take complementary units $`u,D-u`$ within two of $`D/2`$.
Use the nearest integers for odd $`D`$, offsets one for $`4\mid D`$, offsets two otherwise for even $`D`$.
Their inverses are complementary. Select $`u`$ with inverse below $`D/2`$ for $`\delta\ge0`$, above otherwise.
At $`x=u/(D+2\delta)`$, index $`i=l+j`$ has phase $`iu/D+(1-2i/D)\delta x`$.
For $`1\le i\le k`$ this moves both unit contacts away from zero and perturbs other nonzero residues by less than $`d`$.
Here $`(D-4)/(4(D+2d))<t<(1+1/k)(D+4)/(2(D-2d))`$, inside the claimed bounds for $`k\ge10`$.

21. **Limit and contrasts [1,16–20].** For $`\{1,3,4,\ldots,D\}`$, any good $`t\le(1-d)/2`$ also clears speed two.
This contradicts the smallest circular gap among $`0,t,\ldots,Dt`$ being at most $`1/(D+1)`$. Thus the progression supremum tends
to $`1/2`$ for integers and reals. With arbitrary individual starts even speeds $`N+j`$, $`0\le j<k`$, starts $`j/k`$, delay arbitrarily
for fixed $`k\ge2`$. Through $`R`$ laps some distance is at most $`1/(2k)+(k-1)R/N<d`$ for sufficiently large $`N`$.
Also a chain using only first positive intervals advances by factors below $`(k+2)/k`$, so cannot cross $`[1,k]`$ for $`k\ge6`$
(check six and seven, then use $`\exp(2)<8`$). The greedy grid in 'samples' tests 13000 progressions per requested size.
Unrestricted growth and a general ratio cutoff remain open. All searches are exact and independent of unmerged results.
