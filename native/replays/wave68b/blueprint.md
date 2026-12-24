# Wave 68B · Shell parity and strict signed transport

Step 1 [setup]. Take $`k\ge2`$ distinct positive integer speeds $`V`$ of gcd one, $`L(V)=\max_t\min_{v\in V}\|tv\|`$ on the unit circle. At integer $`N\ge3`$ seek $`L(V)>1/N`$.
For a prime $`p`$ write $`R=\max\nu_p(v)`$, depth $`d=R-\nu_p(v)`$, unit $`u=v/p^{R-d}`$. Shell $`j`$ uses uniform unit numerators over $`p^{R+j}`$, immediately to the right.
At reduced speed denominator $`Q=p^{d+j}`$ a hit means the centered residue of $`au`$ lies in $`[-Q/N,Q/N)`$. Thus a point without hits gives strict clearance by a sufficiently small positive shift, simultaneously for all speeds.

## THM_W68B_SHELL_TRANSPORT · Majority in the top two adjacent dyadic levels

Step 2 [1]. Set $`p=2,\ N=k+1,\ k\ge16`$. Suppose $`m=\#\{d\ge2\}<k/2`$. Write $`2B<N\le4B`$ with $`B`$ a power of two.
We prove strict clearance if $`k`$ is even or $`7N>16B`$. For $`N=4B`$ use Step 9. Otherwise $`x=4B/N`$ is non-dyadic and $`c=1-x/2\in(0,1/2)`$.
Index shells by $`l=2^{j-1}=1,2,\dots,B/2`$ (powers of two only). The top two levels never hit. Suppose every point is covered, with mean excess $`e_l\ge0`$ above one hit in shell $`l`$.

Step 3 [2, THM_W67C_BAND_TRANSPORT]. For each remaining speed set $`t=2^d/(2B),\ y=xt`$. Shell weights $`l`$ count the grid of numerators modulo $`2^R B`$ excluding multiples of $`B`$.
A speed contributes $`(\lfloor B2^d/N\rfloor-\lfloor 2^d/N\rfloor)2/2^d`$ to the weighted sum by counting both sides of zero. Hence, strictly by the omitted fractional parts (a cover needs $`m>0`$),
$`F:=\sum_l l e_l < 2Bm/N-(B-1)-\sum_{t\ge2}\lfloor y/2\rfloor/(Bt)\le c-\sum_{t\ge2}\lfloor y/2\rfloor/(Bt)`$, summing over speeds.
For even $`k`$ use $`m\le(N-3)/2`$ to obtain $`F<1-3B/N`$, settling $`N\le3B`$. Thus we need only $`c>1/8`$.

Step 4 [2–3]. Choose $`l=2`$ or $`4`$ with $`1/(2l)<c<1/l`$. Group odd numerators by $`a\bmod 4B`$ (if necessary repeat a shell over a common multiple).
Let $`C_l(a)`$ be $`l`$ times the conditional mean hit count. Put $`I(z)=\{1,3,5,\ldots\}\cap[1,z]`$. Each speed contributes
$`t^{-1}\#\{(r,\pm):r\in I(ly),\ au\equiv\pm r\bmod 4B\}`$.
Indeed its denominator is $`4Btl`$. For $`tl\ge1`$ the compatible residues have conditional probability $`1/(tl)`$ each, and for $`tl<1`$ the interval is empty.

Step 5 [4]. Subtract $`\sum_{b\in I(lx)} C_1(a/b)`$ from $`C_l(a)`$ using modular division. There are $`l-1`$ summands. For $`t=1`$ the contributions cancel exactly since $`I(x)=\{1\}`$. For $`t<1`$ the difference is an even integer.
For $`t\ge2`$ its mean absolute value is at most $`J_l(y)/(Bt)`$, where $`J_l(y)`$ is the sum of absolute multiplicity differences between $`I(ly)`$ and the multiset $`I(lx)I(y)`$. Each unmatched positive integer costs at most two of $`2B`$ residues.
Under coverage the difference equals one plus the difference of two nonnegative excesses. One is at distance at least one from every even integer, so averaging the triangle inequality gives
$`1\le l e_l+(l-1)e_1+\sum_{t\ge2}J_l(y)/(Bt)`$.

Step 6 [5, exact defect]. We claim $`cJ_l(y)\le\lfloor y/2\rfloor`$. For $`t=2,4,8`$ enumerate $`i=\lfloor ly\rfloor`$ from $`2t(l-1)`$ through $`(2l-1)t-1`$.
Use odds through $`i`$ and through $`\lfloor i/l\rfloor`$ respectively. Maxima of $`(1-i/(2lt))J_l/\lfloor i/(2l)\rfloor`$ are $`(3/4,21/32,75/128)`$ for $`l=2`$ and $`(1,11/12,2/3)`$ for $`l=4`$ (replay fibers).
For $`t\ge16`$ and $`l=2`$, $`J_2\le y/2+1\le 2\lfloor y/2\rfloor`$. For $`l=4`$ the product uses multipliers $`1,3,5`$. Its distinct intersection with $`I(4y)`$ contains $`I(y)`$, odd multiples of three in $`(y,3y]`$, and odd multiples of five in $`(y,4y]`$ after deleting multiples of fifteen through $`3y`$ in that last interval.
These give at least $`y/2-1/2+y/3-1+3y/10-1-y/15-1=16y/15-7/2`$. Thus $`J_4\le 7y/2+2-2(16y/15-7/2)=41y/30+9\le4\lfloor y/2\rfloor`$ since $`y\ge24`$.
Multiplying Step 5 by $`c`$ now contradicts Step 3 since $`c(l-1)<1`$.

Step 7 [3–6, barriers]. For $`l=8,t=8`$ the same cell maximum is $`59/56`$ at $`i=112`$, where $`J_8=59`$. Taking $`N`$ even just below $`16B/7`$ as $`B\to\infty`$ approaches that ratio, defeating this termwise estimate.
For $`N=4B-2`$ take $`R=\log_2(2B)`$ and $`q/2`$ speeds of each depth with $`q=2^d=4,8,\ldots,2B`$, plus $`B,B-1`$ at depths zero and one. Use initial odd units in each level.
Every shell with $`1\le j\le\log_2 B`$ has mean exactly one. Indeed with $`h=lq/(2B)`$ the odds through $`xh`$ number zero for $`h<1`$, one for $`h=1`$ and $`h/2`$ for $`h>1`$ since $`h(x-1)<1`$. Their contribution is this count divided by $`l`$. Summing gives $`1/l+(2+4+\cdots+l)/(2l)=1`$ (empty sum for $`l=1`$).
Thus no mixture of uniform shells with $`1\le j\le\log_2 B`$ gives a positive first-moment bound here. Without a location restriction, two levels do not imply strictness. For even $`k\ge4`$ in $`[k]`$ valuations zero and one carry a majority, yet among $`0,t,\ldots,kt`$ a gap is at most $`1/(k+1)`$, attained as the minimum at $`t=1/(k+1)`$.

## Sharp directed covers at prime powers

Step 8 [1]. For $`N=p^s,\ s\ge2`$ on shell one set $`a=\#\{d=s-1\}, b=\#\{d\ge s\}`$. The expected hit count is $`a/\varphi(N)+2b/N`$.
Depths below $`s-1`$ are safe. At equality of denominators only residue $`-1`$ hits, and above it the half-open interval contains a whole number of periods modulo $`p`$. A mean below one suffices.
For $`p=3`$ the smallest number of outsiders $`a+b`$ able to cover is $`(N+1)/2`$. Take $`R=s`$ and units $`2^{-i}\bmod 3N`$ for even $`0\le i<N`$. Bad absolute products are $`1,2`$.
Modulo sign, two generates the units since $`\nu_3(4^{3^j}-1)=j+1`$ by cubing, and the group has order $`N`$. The consecutive pairs of exponents cover it.

Step 9 [8]. For $`N=2M,\ M=2^S`$ a power of two, $`S\ge2`$, fewer than $`M`$ speeds at depths $`d\ge S`$ suffice for strict clearance. This proves the deferred case of Step 2.
For $`S\ge3`$ even $`M`$ speeds at depths $`d>S-3`$ suffice. Otherwise a cover on shells one through three requires all these $`M`$ speeds at $`d\ge S`$ by shell one. The other depths are safe throughout. Every shell then has mean one by Step 8's residue count and must be covered exactly once.

Step 10 [9]. Let $`D`$ be the deepest depth. Use shell two if $`D>S`$ and shell three if $`D=S`$. Put $`Q=2^{D+j}`$. In the units modulo $`Q`$ up to sign, the deepest hits are the multiset product of the inverse units with $`I(Q/N)`$ (the endpoint is even).
The group is cyclic of order $`n=Q/4`$ generated by three since $`\nu_2(3^{2^i}-1)=i+2`$ for $`i\ge1`$ by squaring. The half turn adds $`Q/2`$ to odd residues. All shallower counts are invariant under it, hence so is the deepest product.
In exponent polynomials of degree below $`n`$, invariance means divisibility by $`X^{n/2}+1`$, irreducible by Eisenstein at two after translating by one (intermediate binomial coefficients even). This divisor of $`X^n-1`$ must divide one factor.
The interval contains one and omits its half turn. Thus inverse units come in pairs agreeing up to sign modulo $`Q/2`$. On the preceding shell each pair hits together at some point, since its denominator $`Q/2>N`$, contradicting exact coverage.

Step 11 [9–10, sharpness]. At $`R=S`$ take depth $`S`$ inverse units $`3^i\bmod 8M`$ for even $`0\le i<M`$ and odd $`M\le i<2M`$. These represent all units modulo $`4M`$ up to sign. Choose signs to give all odd residues modulo $`2M`$ (two lifts per unsigned class).
These $`M`$ speeds cover shells one and two. On shell three their exponents and successors miss just $`M`$ modulo $`2M`$. Add inverse unit $`3^M`$ to cover. In Steps 8 and 11 take distinct positive representatives and include a top speed $`p^R`$.
Thus the minimum outsider counts for one, two and three directed dyadic shells with protected depths $`d\le S-j_{\max}`$ are $`M,M,M+1`$. These thresholds concern grid coverage, with no converse for continuous clearance.

## THM_W68B_SHELL_TRANSPORT · The missing Fourier sample

Step 12 [THM_W67C_BAND_TRANSPORT]. Suppose $`V`$ has both parities and $`0<\delta<1/4`$. Put $`r=1/2-\delta,\ \phi(x)=(r-\|x\|)_+/r^2`$. On $`\Lambda=\ker_{\mathbb Z}V`$ write $`\Sigma m=\sum m_i`$ and $`w_m=\prod_i\widehat\phi(m_i)`$, with $`\widehat\phi(h)=(\sin(\pi rh)/(\pi rh))^2`$ continued by one.
These nonnegative coefficients are summable. With $`z=\mathbf1/2`$, integration gives $`G(x)=\int_0^1\prod_i\phi(v_i t+x_i)\,dt=\sum_{m\in\Lambda}w_m e^{2\pi i m\cdot x}`$.
Write $`D=G(z)=\Delta_h(V,\delta;0)`$. Continuity gives $`D>0`$ iff $`L(V)>\delta`$. Thus Steps 2–11 supply strictness for $`\delta\le1/N`$ under their clearance hypotheses.

Step 13 [12]. For even $`Q`$ form $`T_Q=(-1)^{Q/2+1}\sum_{0\le a<Q,\ a\ne Q/2}(-1)^aG(a\mathbf1/Q)`$. Orthogonality gives
$`D-T_Q=(-1)^{Q/2}Q\sum_{\Sigma m\equiv Q/2\bmod Q}w_m`$.
Thus $`T_{4j}\le D\le T_{4j+2}`$ for $`j\ge1`$. Both errors are $`O_{V,r}(Q^{-3})`$. Indeed at exact sum $`s\ne0`$ some coordinate has size at least $`|s|/k`$ and a second at least $`|s|/(k^2\max V)`$ by the relation.
For fixed other coordinates the two equations determine those two coordinates since speeds differ. Their weights cost $`O_{V,r}(|s|^{-4})`$, the others sum absolutely, and there are finitely many pairs. Sum over $`s=Q(j+1/2)`$.
Hence strictness is equivalent to some positive dyadic $`T_Q`$ with $`Q\ge4`$. No bound on the required order in terms of $`k`$ alone is inferred.

Step 14 [12, THM_W67C_BAND_TRANSPORT]. For finite-index $`H\subseteq2\Lambda`$ write the even and odd sequences on representatives plus $`H`$ as $`a_j,b_i`$ (representative zero included), totals $`A_j,B_i`$, $`n`$ blocks each by mixed parity.
A signed lift has real $`\ell^1(H)`$ kernels $`K_{ij}`$ with balanced totals $`P_{ij}=\sum K_{ij}`$ (each row and column sums to one) and $`\sum_j K_{ij}*a_j\ge b_i`$. Necessarily $`PA\ge B`$.
Conversely $`a_0`$ is invertible. Its Fourier series averages $`G`$ over shifts annihilating $`H`$ modulo those annihilating $`\Lambda`$ by finite character orthogonality (extend characters by integer diagonalization and taking roots).
These shifts include all coordinate half-shifts. Some shift puts every coordinate within $`1/4<r`$ at time zero, so the average is strictly positive. Choose $`C`$ larger than the maximum and truncate $`f=\delta_0-a_0/C=g+h`$ with $`g`$ finite and $`\rho=\|\widehat f\|_\infty+2\|h\|_1<1`$.
Powers of $`g`$ have $`O_g((1+l)^k)`$ support at order $`l`$ and coefficients bounded by $`\|\widehat g\|_\infty^l`$. Binomial expansion bounds $`\|f^{*l}\|_1`$ by $`O_g((1+l)^k\rho^l)`$, giving the geometric inverse.
Start with $`P_{ij}\delta_0`$. For $`u_i=b_i-\sum_jP_{ij}a_j`$ add to column zero $`a_0^{-1}*\sum_{h\ne0}u_i(h)(\delta_h-\delta_0)`$. Totals persist and slack equals $`((PA)_i-B_i)\delta_0`$.

Step 15 [13–14, BARRIER_W67C_ONE_BIT]. For $`0\le\alpha<1`$ and required slack $`\sigma\ge0`$ per row block, a lift with $`P_{ij}\ge\alpha/n`$ exists exactly when for every $`1\le h\le n`$
$`(1-\alpha)S_h(A)+\alpha h\bar A\ge S_h(B)+h\sigma`$, where $`S_h`$ sums the largest $`h`$ entries and the bar denotes mean.
Write $`P=(1-\alpha)P'+\alpha\mathbf1\mathbf1^t/n`$ with $`P'`$ doubly stochastic. Apply the ordinary prefix criterion to supply $`(1-\alpha)A+\alpha\bar A\mathbf1`$ and target $`B+\sigma\mathbf1`$.
Necessity follows by summing the largest target rows. For sufficiency raise the smallest targets to a common floor making totals equal. Concavity of sorted supply prefix sums preserves the inequalities across the raised tail.
Bracket the largest new target between adjacent sorted supplies and mix those two rows doubly stochastically to realize it (remove exact matches directly). Remaining prefixes before the pair dominate by order and longer ones by subtracting the matched entry. Iterate and undo sorting.

Step 16 [13–15]. Erasing $`G(z)`$ in finite Fourier inversion gives $`A^*=A-D\mathbf1/(2n),\ B^*=B+D\mathbf1/(2n)`$ since the erased character is parity of sum. These vectors have equal totals.
At $`\sigma=D/n`$ the test uses only $`A^*,B^*`$, even if some entries are negative (translate both uniformly). Any resulting mixer maps $`A^*`$ to $`B^*`$ and works unchanged for the true masses. Step 13 separately proves strict slack when $`T_Q>0`$.
For fixed $`k,r,n`$ an infinite positive family is $`V=(1,b,\ldots,b^{k-1})`$ for sufficiently large even $`b`$ with any such period of that block number. The first nonzero relation coordinate is divisible by $`b`$, so nonzero mass is at most $`2kr^{1-k}/(\pi^2r^2(b-1))`$ by summing the square tail and $`\sum_h\widehat\phi(h)=1/r`$. Below $`1/n`$ the uniform matrix gives strictly positive slack in every block.

## BARRIER_W68B_PARITY_REFINEMENT · Exact witnesses and persistent cuts

Step 17 [12–16]. Take $`H_q=2\Lambda\cap\ker(\Sigma\bmod q)`$ for $`q=2,4,8`$. In each attainable parity vector $`c`$ (those orthogonal to $`V\bmod2`$ by primitivity), all $`q/2`$ compatible sum residues occur by doubling an odd relation. Thus $`n=q2^{k-3}`$.
Let $`a,b,e`$ be normalized Walsh sums against $`(-1)^{u\cdot c}`$ of $`G(u/2+j\mathbf1/8)`$ for $`j=0,1,2`$ respectively with $`G(z)`$ erased. Use one $`u`$ per pair differing by $`V\bmod2`$ (half-time translation).
Order two gives $`a`$. Order four gives $`(a\pm e)/2`$ for even sum and $`a/2`$ twice for odd. Order eight gives $`(a+2b+e,a-2b+e,a-e,a-e)/4`$ for even and $`(a\pm\sqrt2 b)/4`$ each twice for odd.
Indeed Walsh inversion isolates parity, then use the real part of the cyclic sum filter on compatible residues. Negation removes sine terms. The replay compares quadratic numbers by signs and squared magnitudes.
Integrate exactly by cutting at every tent knot $`v_i t+x_i\equiv0,\pm r`$. On each interval multiply the affine height polynomials in the rescaled unit variable and integrate monomials. The replay scales unnormalized heights by $`D_0\operatorname{lcm}(V)`$ for a common phase and radius denominator $`D_0`$.

Step 18 [13,16–17]. Use the seven EX_W67C_ONE_BIT cases in order, then $`(1,2,5,6,7,8)`$ at $`99/700`$ (see CASES). All have positive $`T_Q`$ at orders $`1024,1024,32,32,64,512,32,256`$ respectively. Use $`T_{510}`$ for upper bounds.
With $`\alpha=1/1024`$ and uniform slack $`D/n`$ the order-four test passes the first seven, and order eight passes cases 3,4,5,7. At the critical endpoints $`1/(k+1)`$ of $`[5],[6]`$ the order-four test still passes, although $`D=0`$ by Step 7's pigeonhole argument (valid at every size).
Case 8 fails even at $`\alpha=\sigma=0`$ for orders two and four at lengths 5 and 30, using $`S_h(A^*)-S_h(B^*)+hT_{510}/n<0`$.

Step 19 [17–18,20, persistent cuts]. For cases 1,2,6,8 respectively take $`h=16,32,24,18`$. The order-eight supply bound $`S_h(A^*)+hT_{510}/(2n)`$ is strictly below the sum of the $`h`$ largest odd masses grouped by (coordinate parity, exact sum) restricted to $`|m_i|\le5`$, even rounding weights down as in Step 20.
The replay accumulates products by partial dot product, sum and parity, discarding infeasible remainders. Refining supply can only decrease its top $`h`$ sum, and merging exact-sum demands can only increase theirs. Thus every $`H_q`$ with $`8\mid q`$ fails in these cases.

Step 20 [12, rational rounding]. Bound $`\pi=16\arctan(1/5)-4\arctan(1/239)`$ by ten and eleven alternating terms (identity by tangent doubling twice and subtraction, angle $`\pi/4`$ in the first quadrant).
For coordinate $`j\ne0`$ take $`x=\pi_{\mathrm{lo}}\|rj\|`$. The sine sum through degree fifteen at $`x`$ is nonnegative and bounds $`|\sin(\pi rj)|`$ below by monotonicity and alternating remainders. Divide by $`\pi_{\mathrm{hi}}r|j|`$, square and round down to multiples of $`10^{-12}`$. Use one at zero.

Step 21 [13–15,20, all refinements]. Take $`V=(3,4,7,11),\ \delta=1999/10000`$. Then $`T_{128}>0`$ and $`\sum A=(G(0)+D)/2\le(G(0)+T_{510})/2<1696525/10^6`$.
Enumerate relations with $`|m_i|\le18`$ in basis $`(1,1,-1,0),(0,1,1,-1),(5,-1,0,-1)`$. Indeed for $`m=(a,b,c,d)`$ the coefficients are $`h=(2a+c-b)/11`$ in position three (integral by the relation), $`i=a-5h`$ in position one and $`j=c+i`$ in position two.
Sort each side by decreasing rounded product then decreasing coefficient triple. At a node retain the first 500 odd atoms and try even prefix sizes $`5,9,13,15,17,19,25,31,41,51,75,100,150,250,500`$ in order.

Step 22 [21]. Start with no assumed identifications. Node rows are differences in $`H`$ in basis coordinates. Reduce atoms by subtracting integer row multiples in increasing pivot order, grouping equal remainders. Let $`U,W`$ be the resulting even and odd group masses.
At each visited node a tested size has some $`h\le\min(\#U,\#W)`$ with $`\sum U-S_h(U)+S_h(W)>1696625/10^6`$. Use the first such size. If retained even groups stay distinct modulo $`H`$, at least $`\sum U-S_h(U)`$ lies outside the largest $`h`$ supplies and the largest $`h`$ demands contain at least $`S_h(W)`$.
Otherwise two distinct even remainders coincide modulo $`H`$. Branch on every such possible pair by adjoining their difference whenever all coordinates are even, necessary since $`H\subseteq2\Lambda`$. Euclidean row operations preserve membership in $`H`$. This exhaustive recursion terminates in 29 distinct row states (every_refinement).
Thus for every such $`H`$ a prefix deficit exceeds $`1/10000`$. Even a signed balanced $`P`$ satisfying $`PA\ge B`$ needs negative mass $`\eta=\sum(-P_{ij})_+>1/20000`$.
Indeed clip the column sums over the selected $`h`$ rows to $`[0,1]`$. The negative mass removed and excess above one removed are each at most $`\eta`$ by balance. Trim to sum at most $`h`$ if necessary. The total decrease ignoring increases is the larger of the two removed masses, so output is at most $`S_h(A)+\eta\max A`$, where $`\max A<2`$.

Step 23 [2–22, OPEN_W68B_REMAINING]. Seek strict clearance in the remaining odd two-level range and a uniform positive lower certificate in Step 13 for residual $`0<\delta<1/(k+1)`$. The obstruction excludes nonnegative totals for parity refinements on a specific input, leaving unrestricted signed totals and other periods available.
