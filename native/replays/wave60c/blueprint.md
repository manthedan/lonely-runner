# Wave 60C — Counting faster neighbors, six offsets and unaligned replacements
Base fd0ab90527d99a827d2cf2e15550015677bc584b. All three results await audit.
## A finite argument for a uniform margin
Step 1 [definitions]. On circumference $`k\ge3`$ take $`X_i=k(\alpha_i+v_i t)`$ for distinct integers and arbitrary phases, with uniform time modulo one.
A gap is the directed distance from one point to its next neighbor in cyclic order, with zero gaps allowed at ties.
Let $`W`$ be the largest cyclic gap over time. Centering an empty arc gives $`W/2=k\max_{s,t}\min_i\|s+\alpha_i+v_i t\|`$, minimized over phases to give $`k\Gamma(V)`$. Write $`a_k=\inf_V k\Gamma(V)`$.
Assume $`W\le2+\rho`$ where $`u=10^{-3000000},\ \rho=u^{100}`$. Steps 2–5 quantify the persistence idea of Wave 58D directly. We then count a single change of neighbor across many speed ranks.
Sample a uniform label at uniform time. The chance of another label from a fixed class of proportion $`P`$ at directed distance in an interval of length $`l`$ is at most $`Pl`$ even conditional on the sampled label, by uniform differences.
With independent uniform spatial origin, pairs are independent uniform positions. A window of length $`l\le k`$ has class count of mean $`Pl`$ and variance at most $`Pl`$.

Step 2 [THM_W56E_NO_CROSSING, Step 1]. Give each inverse branch of the directed displacement $`x\in(0,k)`$ of an ordered pair mass $`1/(k^2|v_i-v_j|)`$. Let $`I(x)`$ denote adjacency there. Ignore ties on null sets.
The sampled outgoing gap has density $`g(x)=\sum\mathrm{mass}\,I(x)\le1`$ by change of variables, and mean one.
For uniform $`b\in(1,2)`$ join every directed pair at distance $`x<1`$ with $`I(b)=1`$ on its branch. In a unit window with $`n`$ points these joins form a forest by the cited cut argument.
The expected deficit from $`(n-1)_+`$ at fixed generic $`b`$ is $`D(b)=F-g(b)/2\ge0`$, with $`F=\int_0^1(1-x)g(x)\,dx`$, by integrating start weight $`1-x`$ for consecutive pairs and for joins.
Since $`F=\int_1^W(x-1)g(x)\,dx`$, we have $`\int_1^2 2(b-1)D(b)\,db\le2\rho`$ and $`E D\le3u^{50}`$ by splitting at $`1+u^{50}`$.

Step 3 [Steps 1–2]. Let $`A`$ be outdegree and $`B`$ the indicator of outgoing gap below one. Slide the window's left end past the label. The deficit jumps by $`A-B`$.
Except with probability at most $`4e`$ for $`e=u^{20}`$ there is no other boundary event within $`e`$ on either side. These isolated jumps contribute at most $`2E D/e`$ to $`E|A-B|`$ by integrating the two adjacent intervals, of overlap at most two.
Partition into cells of length $`d=u^6`$ with uniform origin. With probability at most $`4ed`$ a random cell has a nonisolated label.
All joins of length below $`1-d`$ starting in that cell fit in one unit window. Their count has second moment at most two by the forest and Step 1.
Thus nonisolated labels contribute at most $`4e+\sqrt{8ed}/d+d`$ by Cauchy–Schwarz and the pair bound for longer joins. Hence $`E|A-B|\le2u^6`$.

Step 4 [Steps 2–3]. Replace each join by its outgoing consecutive gap. Mean shortening per label is at most $`E g(b)/2-\Pr(B=1)+F+2u^6\le5u^6`$ since $`E A=E g(b)`$ and join lengths have constant mean counting density on $`(0,1)`$.
A skipped point costs $`u^3`$ unless the second gap is smaller, probability at most $`u^3`$ by cyclic reindexing. Thus mean skipped joins are at most $`7u^3`$ by Step 3, counting each nonconsecutive join once.
Indeed at exceptional starts the expected join count is at most $`u^3+2u^6`$ by comparison with $`B`$. The symmetric difference from consecutive short edges is bounded by twice the skipped count plus $`|A-B|`$.
Consequently $`\sum\mathrm{mass}\int_0^1\int_1^2 |I(x)-I(b)|\,db\,dx\le16u^3`$ by symmetric difference.
Rounding each branch on $`(0,2)`$ to its majority costs at most $`32u^3`$ in weighted integral, since for two half averages $`p,q`$ the cost $`\min(p+q,2-p-q)\le2(p+q-2pq)`$.

Step 5 [Step 4]. Call a sampled gap good if inside $`(0,2)`$ and on every subinterval there containing its length the missing fraction of adjacency is at most $`u`$.
Failure probability is at most $`M=200u^2`$. Charge lengths at least two to $`\rho`$ and minority ones to rounding. On majority-one branches charge at most $`3/u`$ times missing length.
Indeed cover compact subsets of the exceptional set by finitely many relatively open violating intervals, select disjoint longest first and triple them to cover. Endpoints of intervals may be perturbed by strict violation.
For consecutive gaps $`x,y`$, if $`y`$ is good in $`[a,2-a]`$ with $`100u<a\le1`$, the absolute slope of $`x`$ is at most $`8/a`$ times that of $`y`$.
Otherwise shrink $`x`$ to $`-a/4`$ in a lift. The change of $`y`$ is below $`a/2`$, and during at least fraction $`a/12`$ the left endpoint invades $`y`$. Spatial reflection gives the reversed rule.

Step 6 [Steps 1,5]. Normalize velocities by a positive affine map so ranks $`1+\lfloor k/100\rfloor`$ and $`k-\lfloor k/100\rfloor`$ are zero and one. Only ratios of slopes matter. For the remaining steps capital letters denote labels and corresponding lowercase letters their normalized velocities, with $`j'`$ for $`J`$. Adjacency always refers to actual neighbors unless specified.
For $`0\le j\le100000`$ put $`P_j=10^{-3-6j}`$. Select the top $`\lceil kP_j\rceil`$ labels, actual proportion $`P`$, threshold velocity $`A_j\ge1`$. Put $`\delta=P/100,\ \tau=P/10^6`$.
At sampling probability at least $`0.7P`$ the middle label $`I`$ is selected, both neighbors $`J,L`$ are in $`[0,1]`$ in velocity, adjacent gaps $`x,y`$ are good in $`[1/100,2-1/100]`$ and $`|x+y-2|\ge\delta`$.
Indeed the exclusions cost at most $`P(6\cdot0.02+2(0.02+\rho))+2M+2\delta`$. For the last term reindex by $`J`$ and use the pair bound to its second successor.
Also $`A_j\le1+800/P`$. With positive probability a selected label has its next two velocities in $`[0,1]`$ and the second gap good in $`[\delta,2-\delta]`$ by excluding at most $`12(0.02)P+2\delta+\rho+M`$. Apply Step 5.

Step 7 [Steps 1,5–6]. At level zero also require both adjacent absolute slopes in normalized velocities at least $`B=10^{-4000000000}`$. At least $`P/2`$ sampling probability remains.
Indeed take a uniform window of length $`R=\min(k,10^8)`$. Except with probability below $`1/100000`$ it contains a velocity at most zero, at most $`2R`$ points and only good internal gaps in $`[10^{-16},2-10^{-16}]`$.
Use Chebyshev with failure bounds $`100/R,1/R`$ (zero for the whole circle), then expected bad starts $`R(M+2\cdot10^{-16}+\rho)`$.
For $`k>10^8`$ the selected count has second moment at most $`2(PR)^2`$, hence failed windows lose at most $`PR/100`$ in expectation by Cauchy–Schwarz. For smaller $`k`$ the count is deterministic.
From any selected point satisfying Step 6 in a successful window follow internal gaps to a low velocity. The endpoint velocities differ by at least one. Some step has slope magnitude at least $`1/(2R)`$. Propagate back including the other adjacent gap by Step 5, using Step 6 for that gap.
The loss factor is at most $`(10^{17})^{2R+1}`$. Dividing expected successful counts by $`R`$ proves the claim.

Step 8 [Steps 5–7]. Orient by reversing space and time together if necessary so $`p=i-j'\ge r=i-l>0`$ where $`j'`$ denotes the velocity of $`J`$. Then $`p/r\le800`$. The left gap $`x`$ grows and the right gap $`y`$ shrinks forward.
Here and below each lifted distance is followed linearly, whether or not adjacency persists. Goodness is invariant under the simultaneous reversal by branch correspondence.
We have $`x+y\ge2+\delta`$. Otherwise shrink $`x`$ backwards to $`-\delta/2`$. The right gap stays below two, with $`J`$ intruding throughout the negative part of relative duration at least $`\delta/6`$, contradicting goodness.
At left length two the right length will be $`d=y-(2-x)r/p\ge\delta`$. Resample on this same right branch at any right length $`y'\in[d/4,d/2]`$.
Suppose there the right gap is actual and good, and the actual preceding gap $`z`$ from $`H`$ to $`I`$ is good in $`[\tau,2-\tau]`$. We claim $`h-i\ge r/(4d)`$.

Step 9 [Step 8]. Earlier, at some left length in $`[2-\tau/2,2-\tau/4]`$ both original gaps are actual. Their combined exceptional left length is at most $`2u(1+800)`$.
In lifts relative to $`I`$, at this earlier time $`H`$ must lie at or below $`J`$. Otherwise it is at or above $`L`$, so going backwards from the resample it traverses at least $`y'`$ of the right gap after traveling $`z`$ to reach $`I`$.
This contradicts goodness at $`y'`$ on the interval up to that penetration, with missing fraction at least $`y'/(z+y')`$. This lift argument allows periodic copies.
Thus $`h>i`$. If $`z<1`$ the distance gain exceeds $`1-\tau/2`$ over time at most $`(d+\tau)/r`$ in normalized units, as required.
If $`z\ge1`$ and $`h-i<r/(4d)`$, continue forward until right length $`-d/8`$. Then $`z`$ stays above $`1-5/32`$, yet $`L`$ invades it for at least one fifth of this displacement interval. This proves the claim.

Step 10 [Steps 6–9]. Give each source sample all its proposed resamples with Lebesgue measure in $`y'`$, without normalization. An actual right adjacency event of sampling probability at most $`Q`$ in each orientation receives at most $`4Q`$.
Indeed fix orientation and ordered right branch. Source length ranges over at most two, with constant branch mass as in Step 2. Integrate in source and target lengths on the branch. Target right adjacency makes the branch unique at a sampled label and time. Sum both orientations.
For nonadjacent right proposals instead charge directly at most $`2u`$ per source by original goodness. For actual targets failing either goodness or the $`z`$ restriction charge at most $`4(2M+P(2\tau+\rho))`$ by Step 1 and cyclic reindexing.
All successful targets have a strictly faster selected neighbor. Their weight is at most $`4\cdot 3P^2`$ by Step 1 per orientation summed as above (in either orientation the one-sided bound is $`3P^2`$).
Hence sources with $`d>1000P`$ have probability below $`P/10`$ by dividing the total bound by $`250P`$. Remaining sources supply at least $`P^2/1100`$ successful weight by multiplying $`0.4P`$ by $`\delta/4`$ and subtracting the failure charges.

Step 11 [Steps 6–10]. Therefore at least fraction $`P/13200`$ of all velocities are at least $`A_j+b_j/(4000P)`$ where $`b_0=B`$ and $`b_j=A_j-1`$ thereafter, by applying the same target pair bound to that faster class. Indeed for faster fraction $`f`$ this part of the weight is at most $`12Pf`$.
Inductively these increments are positive. A singleton selected set is impossible by Step 10, so $`P\le2P_j`$. Since $`P/13200>P_{j+1}`$, rounding up the count at the new threshold gives $`A_{j+1}-1\ge b_j/(8000P_j)`$ for $`j<100000`$.
Multiplication yields $`A_{100000}-1\ge B\,10^{\sum_{j=0}^{99999}(6j-1)}>800/P_{100000}`$, contradicting Step 6. Hence $`a_k\ge1+10^{-300000000}/2`$ universally for $`k\ge3`$.

## Six offsets
Step 12 [THM_W52B_TRANSLATION_GAMMA]. Return to circumference one and denote the maximal gap by $`w`$. Normalize the offsets to start at zero with gcd one and diameter $`D`$.
For $`D\le11`$ the replay proves $`w\ge16/35`$ with strictness except on the progression. On $`0,\ldots,5`$ the phases $`(0,2,5,19,9,0)/35`$ attain equality.
Here are the exhaustive pruning rules. Reflect offsets to the lexicographically smaller list by time reversal, make endpoint phases zero by affine gauge, and write $`v`$ for the first interior offset.
Time shifts by $`1/D`$ and simultaneous phase negation (reverse time and space) reduce its phase to $`[0,\gcd(v,D)/(2D)]`$. Bisect all four remaining phase axes recursively, keeping closed boxes touching that range.
For side $`1/n`$ the center value minus $`1/n`$ bounds $`w`$ below by circle Lipschitz continuity of the free shift maximum. Evaluate centers at every pair collision since gaps are affine in between. Discard when this bound exceeds $`16/35`$.
All 244 nonprogression representatives terminate by depth eight. For progressions use the active rows of the cited result, which determine the gap at a minimizing phase modulo one.
A minimum has denominator at most $`5!\,5^5`$ by the determinant expansion on five integer rows of entry size at most five in the first-two-zero gauge. Any smaller minimum differs from $`16/35`$ by at least $`1/(35\cdot5!\,5^5)`$ by cross multiplication.
For this case lower the discard threshold by that amount. All boxes disappear by depth 23. The two searches evaluate 141992 centers.

Step 13 [Step 12]. Assume $`D>11`$ and $`w\le w_0=1/3+e`$ with $`e=1/300`$. At uniform common shift and time give each point its base color in three successive thirds, and a second color if in the initial length $`e`$ of its third, namely the preceding color.
Every color must occur since the corresponding extended arcs have width $`w_0`$. At three time shifts by thirds each speed class mod three translates its color set by the shift index times its residue.
Consequently one class must show all colors or the three color set sizes sum to at least five. Indeed if the three nonempty complements have total size at least five, one can select a missing color from each with sum zero mod three.
This follows by adding a full set or two sets of size at least two. Such triples are exactly affine functions on the three residues, forcing a simultaneous miss.
A missing speed class thus forces one full class. A base pair matches with probability $`1/3`$ and extra colors have probability $`3e`$ per point, independently for any two points by uniform differences.

Step 14 [THM_W54A_FIVE, THM_W56E_SIX, Step 13]. The split 600 is excluded by normalization. In 510 the five must always be full, impossible by their maximal gap at least $`1/2`$.
In 420 or 411 without extras the four must be full. Their mean of two base matches exceeds the upper bound $`1+5\cdot18e`$. In 330 each base triple is full with probability at most $`1/3`$ by the cited six-offset triple estimate, and $`2/3+18e<1`$.
In 321 the triple cannot be monochrome without extras on the triple unless at least one remaining point has an extra color. This costs at most $`9e`$.
But the triple occupies one common single-color interval of length $`b=1/3-e`$ with probability above $`9e`$. Normalize its speeds to $`0,h,H`$ with coprime positive $`h<H`$. Given independent extreme positions in the same such interval (probability $`3b^2`$), the middle is their weighted average plus a fixed phase on a uniform rotated $`H`$-grid.
For $`H\ge4`$ the conditional chance is at least $`\lfloor bH\rfloor/H\ge1/7`$. For $`H=3`$ a miss requires the weighted average modulo $`1/3`$ in a strip of length $`e`$, of probability at most $`2e/b`$ by conditioning on the smaller weight term.
For $`H=2`$ the triangular midpoint law on length $`b`$ loses at most the mass of its central $`1/2-b`$, the excluded length modulo $`1/2`$. Otherwise one choice works, giving unconditional probability at least $`3(2b-1/2)^2/2`$.

Step 15 [Step 13]. In 222 let $`Z`$ count base matching pairs. The sum of color set sizes is always at least five even with a full pair, since the other two pairs contribute at least one each. Its base value is $`6-Z`$.
Thus $`E(Z-1)_+`$ is at most the mean gain in total sizes, $`9(2w_0-w_0^2)-5=12e-9e^2`$ by pair independence. Since $`E Z=1`$, the mean absolute deviation is twice this positive-part expectation or less. Hence every nonconstant Fourier coefficient of $`Z`$ has magnitude below $`2/25`$.
For pair speeds $`a,a+d`$, the coefficient at common-shift frequency $`m`$ and time frequency $`ma+nd`$ has magnitude $`3|S(n)S(m-n)|`$ for $`3\mid m`$ and integer $`n`$, where $`S(n)=\sin(\pi n/3)/(\pi n)`$ and $`S(0)=1/3`$.
Indeed the three diagonal third-by-third squares have these coefficient magnitudes by separating the two integrals and summing the translations. Pull back their indicator by the two-position map, which preserves Haar measure. Frequencies outside this image lattice vanish by kernel translation.
At $`m=0`$ take the least difference if unique, else the largest if unique. In the latter case the two smaller contributions are each at most a quarter of the leading $`9/(4\pi^2)`$. Either contradicts the bound.

Step 16 [Steps 12,15]. Thus all differences equal $`d`$. At $`m=3`$ group the three starts $`a`$ by $`3a\bmod d`$. If a singleton exists take its frequency $`3a+d`$ of magnitude $`9/(8\pi^2)`$.
Otherwise $`d=3`$ since $`3\mid d`$ and $`d/3`$ divides all offsets. The three starts have span $`D-3>8`$, so an outer start is separated from both others by at least five.
Take $`n=1`$ on the left or $`n=2`$ on the right for this isolated start. Each other index is at most $`-4`$ or at least six respectively, contributing at most $`1/14`$ of the leading magnitude.
The remainder still exceeds $`2/25`$ using $`\pi^2<10`$. This proves $`101/100\le a_6\le48/35`$. Whether any larger diameter beats the progression remains open.

## A density obstruction without exact alignment
Step 17 [BARRIER_W56E_ALL_DENOMINATORS]. For $`N`$ seed speeds $`2,4,\ldots,2N`$ at radius $`r=1/(N+1)`$ retain twice-odd speeds unchanged. Replace multiples of four by $`K\le R=\lfloor N/2\rfloor`$ distinct seed multiples of four or arbitrary positive odd speeds with arbitrary real phases $`\alpha_v`$.
Give each row $`q=4,8,\ldots,4R`$ a list of these columns. Require every unit $`l\bmod q`$ and every $`z\in[-1,1]`$ covered by some listed $`v`$ with $`\|v(l+rz)/q+\alpha_v\|\le r`$.
This suffices by the even seed argument of BARRIER_W56E_ALL_DENOMINATORS. The least even hit has unit numerator if its speed is divisible by four, by dividing out any common factor with half the speed.
Assume total list size $`O(N^{2-\eta})`$ for fixed $`0<\eta<1`$. We prove $`\limsup(R-K)/N<1/10`$. No height or denominator restriction is imposed on the columns or phases.

Step 18 [Step 17]. Give rows mass one split uniformly over units and signs, with $`|z|`$ uniform on $`[1-\epsilon,1]`$ where $`\epsilon=N^{-\eta/10}`$. Write $`v/q=m/d`$ in lowest terms. In the following estimates $`N^{o(1)}`$ factors are uniform.
Use $`\tau(n),n/\varphi(n)=N^{o(1)}`$ for $`1\le n\le2N^5`$ with $`\tau`$ the divisor count. Indeed $`n/\varphi(n)\le\tau(n)`$ and for each positive exponent $`c`$ the factors $`a+1\le p^{ca}`$ except at finitely many primes with bounded maximal ratio.
Discard hits from $`v>N^4`$ at cost $`o(N)`$. For each incidence and fixed unit and sign, covered fraction is $`O(r+q/(v\epsilon))`$ by counting periods in the phase interval.
For remaining speeds discard $`d>N^{1-\eta/2}`$. At fixed signed displacement the unit fraction is at most $`(1+2rd)/\varphi(d)`$ by uniform projection of units, costing $`o(N)`$ altogether by list sparsity.

Step 19 [Step 18]. Discard $`v/q>N^{\eta/4}`$ among remaining incidences. At each $`v,d`$ at most $`\tau(dv)`$ rows are possible since $`q\mid dv`$.
The average over units and displacement for each sign is $`O((dr+q/(v\epsilon))/\varphi(d))`$. Indeed the swept interval of length $`L=rv\epsilon/q`$ encounters at most $`1+d(L+2r)`$ grid centers on the real lift, each costing at most $`2r/L`$ before the unit divisor.
Summing over denominators per column costs $`N^{o(1)}O(N^{-\eta/2}+N^{-\eta/4}/\epsilon)=o(1)`$.
For all surviving hits the reduced rational $`-vl/q`$ is within $`2N^{-1+\eta/4}`$ of $`\alpha_v`$ modulo one.
In a dyadic block $`T\le d<2T`$ there are $`O(1+T^2N^{-1+\eta/4})`$ such rationals by separation. Each contributes at most $`N^{o(1)}/T`$ by row divisibility and unit projection.
Thus discarding $`d>N^{\eta/20}`$ costs $`o(1)`$ per column by summing the blocks to $`N^{1-\eta/2}`$. Indeed the block costs are $`N^{o(1)}O(T^{-1}+T N^{-1+\eta/4})`$. All surviving hits of a column now have one common rational center $`p`$ by the same separation.

Step 20 [BARRIER_W56E_ALL_DENOMINATORS, Steps 18–19]. Write $`\alpha_v=p-rh`$ using the nearest lift. For fixed $`s=|z|`$ the signed numerator $`j=\pm m`$ must satisfy $`|sj-dh|\le d`$ since the residual cannot wrap. It contributes at most $`1/(2\varphi(d))`$ and fixes its row.
These integers lie in a window of length $`2d/s<2d+1`$ for large $`N`$. Thus their span is at most $`2d`$. This is exactly the signed endpoint price constraint, even though the window center can depend on $`s`$.
Explicitly, overload requires the entire available unit window on $`[x,x+2d]`$ with both endpoints units and no zero member, costing surcharge $`1/(2\varphi(d))`$. The same row eligibility and divisibility tests apply, since $`q=dv/|j|`$. Equivalently recenter the signed span at its midpoint, which gives an exact-alignment endpoint label for every surviving incidence at this $`s`$.
Consequently at each $`s`$ the sum of column prices is at most $`K+CN+o(N)`$ with the same $`C<1/10`$ from Steps 14–16 of the cited barrier, which bound aggregate surcharges independently of the centers.
Integrating and restoring discarded mass proves Step 17. To reach saving density at least a tenth along a sequence requires $`N^{2-o(1)}`$ incidences there. Dense lists, covers using only portions of rows, and the unrestricted ordinary shifted constant remain open.
