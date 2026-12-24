# Wave 75C · Projected contact walks

## THM_W75C_WALK

**Step 1 [THM_W69C_DIVISION, THM_W73C_WINDOW].** Let a stationary locally finite line cover consist of distinct packet centers, each with finitely many centered closed intervals of lengths $`1\le a\le R`$ and profinite marks n.
Letter intensity is bounded by $`dx\,\lambda(da)\,dn`$ with Haar probability dn and ordered different-packet pairs by its square. Keeping letters with $`d\mid n`$ and dividing centers and marks by d preserves the law for every positive integer d. Write $`m=\int a\,d\lambda`$.
The fixed Wave 73C Step 12 prices fail at $`a=b=1`$ at both new costs M below. For that corner the exact strict cutoff is the positive root of $`m\overline Z(1)+m^2\gamma S=1`$ with the old support S. Replay proves the left side exceeds one at M by midpoint lower sums on the Step 14 grid with the old mandatory divisors 1,2,3, dropping the tail. Convexity within strips justifies midpoints.

**Step 2 [uses 1, THM_W71C_MATCH, THM_W74C_NEIGHBORS].** Multiply lengths independently by uniform factors in $`[1,1+\epsilon]`$. Elect the longest per packet and grow linearly to full length at time one.
For perturbed lengths $`a\ge b`$ and distance h put $`B=(a+b)/2,\ A=(a-b)/2`$. Count exposed events per unit length. A face at $`h/B`$ loses both inward endpoints. A switch at $`h/A`$ for positive A loses the smaller outward endpoint and recovers the larger inward one.
Losses minus recoveries by type equal twice elected intensity. Signed distances (faces positive, switches negative) integrate to one by telescoping the union growth rate. Each recovery has its own previous face of the recovering endpoint against a shorter letter, with release (that pair's $`h/A`$) no later than recovery since the partner covers until release. Switch losses are permanent.
Use limiting statistics as perturbations vanish. As in Wave 74C Step 6 couple by fixed independent uniforms. Finite comparisons on bounded windows stabilize almost surely and enlarged pair counts dominate. Fixed time ties are null by pair domination and equal-length switches vanish. Perturbations restrict compatibly with division.

**Step 3 [uses 2, OBJ_W75C_WALK].** Stop at any $`0<T\le1`$. Give each elected letter a core of length $`u=T(a-1)`$. Write P for majorant core cost, l for P minus elected core cost, E for P minus core union density.
Scan the physical line left to right at time T. Where covered, label by the first arriving endpoint, distinguishing left and right. Record its *fixed core endpoint* instead of its physical position. Join successive recorded positions by oriented segments, also across uncovered gaps.
Indeed the arrival time is the minimum of the V-shaped functions $`2|x-x_i|/a_i`$. Changes within covered components are precisely centers and exposed contacts through T. Triple ties are null by perturbation. The recorded positions have bounded displacement from the physical scan. Hence almost every location has net crossing count one by telescoping.

**Step 4 [uses 3].** At a center the walk traverses its core forwards. A face jumps from the right core endpoint on the left to the left core endpoint on the right. Its backward length is $`(T(B-1)-h)_+`$.
Every switch travels **forwards** by $`TA-h`$ inside the larger core. At a rightward overtaking it goes from the smaller right endpoint to the larger right endpoint, with the smaller center right of the larger center. Reflection gives the other case. Uncovered gaps give forward jumps.
Inside the core union, multiplicity minus one plus switch crossings is therefore at most the backward face crossings. Outside, switches contribute zero. Integrate by stationarity and pass to limits. For face and switch measures F and S this gives

```math
E\le l+\int(T(B-1)-h)_+\,dF-\int(TA-h)_+\,dS.
```

The kernels vanish after T. This uses neighbors in the entire arrival partition and allows arbitrarily many lengths and repeated recoveries.

## Marked windows on the same cores

**Step 5 [uses 4, THM_W74C_NEIGHBORS Steps 2–5].** Take $`T=5/12,\ X=1/96,\ N=300,\ H=\sum_{d=1}^N1/d`$. For $`R>1`$ rescale space and cores to lengths $`x=X(a-1)/(R-1)`$. Use weights $`w=(20,35,30,50)/50`$ by gcd with six in order 1,2,3,6, multiplicities $`c=(2,2,1,1)`$ and bar average with c/6.
For independent x,y under core cost $`u\,d\lambda/P`$, $`k=2P\bar w>2X`$ and $`G=6079/10000`$, the cited inequality gives

```math
kHE\ge P^2\mathbb E V_k(x,y)-P\overline{w^2}\mathbb E x,\qquad
V_k=G\sum_{d=1}^N\sum_{(i,j)=1}\frac{c_i c_j W}{24d^2}
  \left(1-\frac{(1-d(x+y)/2)_+^2}{1-2dxyW/k}\right).
```

Here $`W=w_{[di]}w_{[dj]}`$ with brackets denoting gcd class. Set the fraction to zero whenever its numerator vanishes. The inner indices are the four classes.
In each divided law prune positive raw cores to a subcover of their union. Elect once per center, remove contained cores and repeatedly delete redundant middle cores with minimum fresh independent priority among intersecting neighbors. Concurrent deletions are disjoint. Local finiteness preserves the union at the limit. Any finally redundant survivor was always redundant and would eventually win among its finite initial neighbors almost surely.
The remaining endpoints increase in center order and multiplicity is at most two since a middle of three would be redundant. Pulling back deletions from division by d costs at most the common deleted cost divided by d. Their union equals the elected union since core length increases with a. Keep common survivors and count with weights x times the mark weight in unit windows. The squared mean loss costs at most k times raw cost shortfall plus kH times deleted cost. In shell d cap the pair kernel subtraction by $`k((x+y)/2-|h|/d)_+/2`$. Surviving overlaps are consecutive, costing at most kH times surviving excess in total. The three losses sum before weighting to E.
For clarity, in shell d the ordered pair kernel is xyW times the unit triangle in h. Its full product integral over all shells cancels the squared majorant mean. The integrated capped subtraction divided by xyW is the parenthesis in the display by similar triangles, since the cap after normalization has intercept-to-slope ratio d(x+y)/2 and absolute slope k/(2dxyW). The diagonal is bounded by the displayed second term before subtraction. Variance nonnegativity gives the inequality.

**Step 6 [uses 5].** Set $`p=3/20`$. For $`P\ge p`$ use $`V_k\ge V_{2p\bar w}`$. The latter kernel is separately concave by the quadratic perspective where the numerator is positive with zero derivative at the join. Write v for its value at X,X. Replay checks twice its value at 0,X is at least v, so chords give $`V_k\ge v(x+y)/(2X)`$.
Also $`pv>X\overline{w^2},\ v>2\bar w H(3/800)`$. If $`m=M`$, Cauchy gives $`\mathbb E x/X\ge P/(TM(R-1))`$ since $`\int d\lambda\le M`$. Thus, including $`P<p`$ by nonnegativity,

```math
E\ge r(P-p),\qquad r=\frac{3p}{800TM(R-1)}.
```

**Step 7 [uses 4–5, BARRIER_W73C_INCIDENCE, EX_W73C_COUPLED].** Test the Wave 73C Step 21 maximizing table at ratio two, cost $`13/8`$. Full elected balances give $`l=0`$. Only long cores contribute, so $`x=X,\ P=143T/320`$. Step 5 forces $`E>148/10^6`$.
In Step 4 the mixed face and switch kernels coincide at $`(T/2-h)_+`$, long faces use $`(T-h)_+`$, and short faces give zero. Replay reconstructs the 486 cells from REF2 with just the nine MOVES2 transfers determined by balances and volume, checking the exact maximizing objective. On a cell $`[s,t]`$ of separation divided by d each face shell outside the switch mask has density $`G\lambda_a\lambda_b c_ic_j/(24d^2)`$ times mixture weight and orientation count on $`[ds,dt]`$. Integration gives $`E<148/10^6`$. Thus this third table also has no stationary lift.

## Pricing the joint inequality

**Step 8 [uses 2,4,6, OBJ_W75C_PRICES].** To exclude costs through M enlarge the majorant to cost M if necessary. Put $`\beta=1/40,\ \tau=\beta T,\ \psi(t)=t+\beta(T-t)_+`$.
Use gcd classes modulo 30 in order $`1,2,3,6,5,10,15,30`$ with multiplicities $`w=(8,8,4,4,2,2,1,1)`$, bar averaging with w/30. Interpolate affine prices Z by rows in thousandths.

| R | M | Z(1) | Z(R)/R | c |
| --- | --- | --- | --- | --- |
| 2 | 809/500 | 580,272,272,272,430,272,272,272 | 693,423,542,265,584,361,450,222 | 272 |
| 3 | 159/100 | 418,275,275,275,326,275,275,275 | 683,469,594,335,591,414,489,303 | 275 |

**Step 9 [uses 8].** Add $`\beta`$ times Step 4 to signed volume. Thus $`1+\beta r(P-p)`$ is bounded above by $`\beta l`$ plus faces with reward $`h+\beta(T(B-1)-h)_+`$ minus switches with reward $`A\psi(h/A)`$.
Subtract half price per loss and add per recovery. The restored elected price plus $`\beta l`$ is at most $`\int\overline Z\,d\lambda`$ since $`Z_i(a)\ge\tau(a-1)`$. At a longer facing incidence add half $`(Z_i(a)-c-(a-1)\psi(q))_+`$ at release q through one, subtract half at recovery time. Step 2 and monotonicity permit this upper bound.
The doubled switch reward is now at most $`c-Z_j(b)+(b-1)\psi(t)`$ for smaller class j. Pair domination gives contribution at most $`(a-b)Q(b)/4`$ per spatially ordered length pair, where $`Q(b)=\overline{\int_0^1(c-Z_j(b)+(b-1)\psi(t))_+\,dt}`$.

**Step 10 [uses 9].** Write $`U=Z_i(a),\ V=Z_j(b),\ C=c+V-\tau(b-1)`$. The doubled face reward is at most

```math
\max(2h-U-V,\ (1-\beta)2h+\tau(a+b-2)-U-V,\ -C).
```

Without a matching addition use the first two branches. With a positive addition put $`2h=(a-b)q`$. On the first branch use $`\psi(q)\ge q`$ to obtain at most $`-c-V`$. On the second use $`\psi(q)\ge(1-\beta)q+\beta T`$ to obtain at most $`-C`$.

**Step 11 [uses 10, THM_W73C_WINDOW Steps 9–11].** In shell d of largest common divisor, marks are d times a primitive pair with classes i,j of weights $`w_iw_j/576`$ on coprime pairs. Haar shell weight is $`\gamma/d^2,\ G<\gamma=1/\zeta(2)<608/1000`$ by summing through 200 with integral tails.
Write $`z_d=(U+V)/(a+b),\ p_d=C/(a+b),\ \sigma=T(a+b-2)/(a+b)`$ using classes of di,dj in U,V,C. Let L average over primitive pairs the integral on $`0<s\le1`$ of

```math
\max_I\sum_{d\in I}\max(s-z_d/d,\ (1-\beta)s-(z_d-\beta\sigma)/d,\ -p_d/d),
```

allowing empty sets and subsets up to $`1/s`$ forcing all divisors among 1,2,3,5 of each member.
Indeed an exposed face survives division retaining both winners. Relative shell densities at $`h=Bds`$ decrease under divisibility as both spatial Jacobians cancel the shell change. More precisely, the relative density at ed is at most that at d at the same s, by applying division by e. This only needs the winners to survive when both of their marks are retained. Taking level sets and substituting h gives bound $`\gamma(a+b)^2 L/4`$ per spatial length pair. Apply prices before passing to limits with perturbed lengths and pushed majorant. Continuity and bounded convergence apply since $`p_d>0,\ 1>z_d>\sigma`$ by affine endpoint checks, so positive summands equal $`s-z_d/d`$.

**Step 12 [uses 9–11].** It suffices to prove positivity throughout $`1\le b\le a\le R`$ of

```math
\frac{ab-M(b\overline Z(a)+a\overline Z(b))/2+\beta r(TM(ab-(a+b)/2)-pab)-M^2(a-b)Q(b)/4}{a+b}
  -\frac{608 M^2}{4000}(a+b)L.
```

Multiply by $`(a+b)/(ab)`$ and average over sorted independent draws from $`a\,d\lambda/M`$. The credit averages to $`\beta r(P-p)`$, contradicting Step 9.

**Step 13 [uses 12].** The subtracted support is convex by maxima of affine sums after multiplication by $`a+b`$. The fraction is concave on rays by convexity of Q. Thus only $`b=1`$ and $`a=R`$ need checks.
Apart from switches the fraction is constant plus $`Dab/(a+b)`$ with $`|D|\le1`$ by replay. Its second derivative on either edge is at most half. On the first edge $`Q(1)=0`$. On the other, differentiating the switch part twice gives upper bound $`M^2R/(R+1)^2`$ since $`Q\ge0,\ |Q'|\le1`$ and its second derivative measure enters negatively. Use curvature bounds half and two respectively. Bisect until both endpoint margins exceed curvature times squared width divided by eight, sufficient by chord interpolation.

**Step 14 [uses 11–13].** With $`J=128`$ use trapezoid upper sums on $`1/(j+1)<s\le1/j,\ j<J`$ with the smallest power of two at least $`128/j^2`$ subdivisions. Keep fixed indices at both ends. Compare empty and the eight choices of 2,3,5 with 1 mandatory, adding every compatible profitable free term. Missing mandatory options beyond j have no effect.
For $`s\le1/J`$ bound mandatory terms at $`1/J`$. For each enabled gcd class i add all positive terms, allowing duplicates. Write $`z=z_i,\ u=(1-z)/(1+z)`$. Their sum is at most

```math
\frac{w_i}{30}\left(1-z-2z(u+u^3/3+u^5/5)\right)+\frac{D_i(1-z)}{30J},
  \qquad D_i=(56,56,48,48,40,40,30,30)_i.
```

Indeed any interval of length l contains at most $`(w_i l+D_i)/30`$ integers of that class by periodicity and checking spans of 1 through 30 consecutive integers. Apply layers to $`s(1-z/(ds))_+`$ through $`ds\le1`$. The integral of $`(1-z/x)_+`$ on the unit interval is $`1-z+z\log z`$, bounded as displayed by the odd series for log. Replay certifies all edge points with margins above $`1/10000`$ and the required chord errors.

**Step 15 [uses 12–14, THM_W69C_DIVISION, THM_W69C_MIXED].** Hence $`m>809/500`$ at two and $`m>159/100`$ at three. Fix $`0<c_0\le1,\ C_0\ge2,\ 0<\rho<1/2`$. Split at most n distinct positive integers between $`[c_0 n,C_0 n]`$ and $`[M_0,RM_0]`$ with $`M_0\ge n`$ and at most $`809n/1000`$ or $`159n/200`$ respectively in the latter.
For all large n a uniformly positive measure of times $`(a+x/n)/j\bmod1`$ with integers a,j satisfying $`2\le j\le\rho n,\ (a,j)=1`$ and real $`0<x<\rho`$ satisfies $`\|vt\|>1/n`$ for every assigned v. Otherwise division supplies Step 1 at cost at most twice the budget. The cited common-offset conclusion follows by the same threshold enlargement.

**Step 16 [uses 7,15, OPEN_W75C_WALK].** Can simultaneous projected walks at several stopping times exclude every law through $`13/8,8/5`$ respectively, and can variable clipping extend the gain to uniform budget $`19/25`$?
