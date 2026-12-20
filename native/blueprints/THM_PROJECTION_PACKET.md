# THM_PROJECTION_PACKET

[THM_PROJECTION_PACKET](../claims.jsonl) · AI-assisted proof for independent review.

Step 1 [uses OBJ_PROJECTION_PACKET]. On a sequence $`N\to\infty`$ let $`\lesssim,\gtrsim,\asymp_*`$ allow uniform $`N^{o(1)}`$ factors. Use polynomial scales

```math
1\le A\le W,\quad Y\ge1,\quad X=YW,\quad T=NA/W,\quad
\sigma=1/(TA^2),\quad K=X\sigma.
```

Fix $`[A]=\lim\log_N A=a>0`$, $`T,K\ge N^\epsilon`$ with fixed $`\epsilon>0`$. There are at most $`N`$ distinct integer labels $`v\in[Y/2,Y]`$. Say $`W`$ occurs if on measure $`\gtrsim\sigma`$ on the circle there are $`\gtrsim T`$ hits $`|vt-n|\lesssim1/W`$ after deleting all hits of one most populated center $`n/v`$ (use real lifts). Suppose $`W`$ occurs and no polynomial $`W'\ge A`$ on a subsequence with $`[W']<[W]`$ occurs on these labels, with $`A`$ unchanged and $`T,\sigma`$ recomputed. This minimality applies even when the new level is $`\asymp_* N`$ or the recomputed $`K`$ drops below $`N^\epsilon`$.

Step 2 [uses Step 1]. Take any union $`E`$ of $`\asymp_* K`$ cells of the equal partition of mesh $`\asymp 1/X`$, each meeting the event. Such unions exist, and all their points qualify with an enlarged constant on the width. Fix $`\theta>0`$ with $`4\theta<\epsilon`$, $`\delta>0`$. Let $`\mathcal P`$ consist of all positive integers with no prime factor greater than $`N^\theta`$. For $`1\le Q`$ with $`Q\sigma\le N^{-\delta}`$, sum over ordered $`d,e\in[Q,2Q)`$ with $`g=(d,e)`$ such that at least one of $`d/g,e/g`$ belongs to $`\mathcal P`$ and is $`\ge N^\delta`$. Then for some $`c>0`$

```math
\sum_{d,e}\int 1_E(dz)1_E(ez)\,dz
\ \le\ N^{-c} Q\sigma. \tag{1}
```

The argument first rules out simultaneous projected mass at every intermediate scale, then treats the dense branch at fixed amplitude by passing to a strictly shorter multiplier.

Step 3 [uses Step 1]. For the representatives $`\mathcal T`$ of the cells and any $`q\ge1`$, $`U\ge1`$, the number of representatives within $`U/X`$ of any fraction of denominator $`q`$ is $`\lesssim qU/A`$. Indeed take the whole cells, use real lifts within $`O(U/X)`$ of $`j/q`$, and ignore every hit centered at that fraction. A remaining hit requires $`0\ne qn-jv\ll_* qU/W`$ in absolute value. For each label there are $`\lesssim qU/W`$ possible pairs $`(j,n)`$ with $`0\le j<q`$: the difference is a multiple of $`(v,q)`$ and for each difference the numerator has at most $`(v,q)`$ choices. Each pair costs $`\lesssim1/X`$ measure. Divide the total by the required $`\gtrsim T`$ hits. In particular any $`\gtrsim K`$ representatives have assignment ratio $`\lesssim1/A`$, where one takes the supremum of covered count divided by their number plus $`\sum qU`$ over families of such arc systems.

Step 4 [uses THM_BRANCH_TRANSPORT Step 2]. Work at any dyadic $`B\gtrsim N^\delta`$ with $`B\sigma\lesssim N^{-\delta}`$. For each $`r\asymp B`$ and bin $`y`$ of mesh $`\asymp B/X`$, count by $`m_{r,y}`$ the points $`t\in\mathcal T`$ with $`\|rt-y\|=O(B/X)`$, using a sufficiently large fixed constant. Then

```math
\sum_{r,y} m_{r,y}^2\lesssim KB,\qquad
\sum_y\left(\sum_r m_{r,y}\right)^2\lesssim K B^2. \tag{2}
```

Here and for every analogous use the projection bound follows from the proof of Branch Transport (1), with ordinary subpower losses in $`N`$ by the divisor bound. For any $`J`$ spaced inputs at resolution $`X_0`$ with $`J B/X_0`$ power small, the same bounds use $`J`$ instead of $`K`$.

Step 5 [uses Step 4]. We claim the second bound of (2) saves a power on restricting to $`r\in\mathcal P`$. If not, pass to a subsequence with $`\gtrsim K B^2`$. Keep dyadic $`m_{r,y}\asymp G`$ and then dyadic numbers of such $`r`$ at $`y`$, retaining this lower bound by Cauchy. Comparison with the first bound gives $`\gtrsim B`$ labels $`r`$ at each such $`y`$, and $`\asymp_* K/G^2`$ such bins. Also $`G\lesssim B`$ by spacing.

Step 6 [uses Steps 1,5]. First suppose $`G\asymp_*B`$. At each retained bin choose a real lift $`u`$ of any point of that bin. For every contributing $`(r,t)`$ put $`rt=u+j+O(B/X)`$, $`j`$ integral. Project the hits at $`t`$ to $`(v,n')`$ with $`n'=rn-jv`$ and width $`\lesssim B/W`$ at $`u`$. Even after deleting any one center at $`u`$, each incidence gives $`\gtrsim T`$ hits since the affine change of center within it is injective. One projected hit occurs $`\lesssim B`$ times: at fixed $`r`$, the condition $`jv\equiv-n'\pmod r`$ gives at most $`(v,r)`$ digits, each with $`O(1)`$ input points by spacing, and $`\sum_{r\asymp B}(v,r)\lesssim B`$ by the divisor bound. Thus $`\gtrsim BT`$ hits survive on measure $`\gtrsim\sigma/B`$. Since at most $`\lesssim N(1+B/W)`$ hits are possible, $`B\lesssim W/A`$. Hence $`W'=\max(A,W/B)`$ occurs and has strictly smaller limiting exponent, a contradiction.

Step 7 [uses Steps 4–5]. Otherwise $`L=B/G`$ grows by a power. There are $`\gtrsim KL`$ incidences from $`\mathcal T`$ to $`\lesssim K(L/B)^2`$ bins. A fixed $`r,t`$ reaches only boundedly many bins. Retain $`\gtrsim K`$ inputs, each with $`\asymp_*L`$ distinct r-labels: inputs of degree $`>L N^\eta`$ for any fixed $`\eta>0`$ are negligible by (2) on that subset and Cauchy against the bin count, and one lets $`\eta`$ decrease sufficiently slowly.

Step 8 [uses Step 7]. Write each $`r`$ as an ordered product of boundedly many integers $`\le N^{2\theta}`$ by grouping consecutive primes until a product first reaches $`N^\theta`$ and allowing a last smaller product. Pad by ones. Pigeonhole dyadic sizes, retaining $`\gtrsim K`$ inputs each with $`\gtrsim L`$ labels. For every position write $`r=p b`$ with its factor $`p\asymp P`$, $`b\asymp D=B/P`$. Bin $`pt`$ at mesh $`P/X`$ into a cell $`u`$. Let $`L_2(u)`$ count **all** integers $`b\asymp D`$ sending the representative of $`u`$ within $`O(B/X)`$ of a retained target, allowing the extra rounding error. Keep common dyadic sizes $`L_2`$ for these counts for every position simultaneously, retaining $`\gtrsim K`$ inputs with $`\gtrsim L`$ labels each. Now at each input some position has a number of choices of $`p`$ growing by a fixed power, by the product bound. Fix this position on $`\gtrsim K`$ inputs.

Step 9 [uses Steps 4,8]. If $`J`$ intermediate bins are used there, then $`J\lesssim KP`$ initially. If $`J B/X`$ is not power small this crude bound does not suffice, so keep the mean term in the projection estimate: after subtracting $`O(J B/X)`$ per $`(b,y)`$ the positive remainders have squared sum $`\lesssim JD`$, by the same proof as (2) at resolution $`X/P`$. Cauchy over final targets gives

```math
J L_2 \lesssim K(L/B)^2 D J B/X+\sqrt{KJ}\,L/P.
```

Since $`L/L_2\lesssim P`$ by counting labels at an input, the first term divided by $`J L_2`$ is $`\lesssim KB/X`$ and can be absorbed. Consequently $`J\lesssim K(L/(P L_2))^2`$. The projection estimate in the first position and Cauchy now bound the total number of distinct $`(t,p)`$ by $`\lesssim P\sqrt{KJ}\lesssim KL/L_2`$. Thus $`L_1=L/L_2`$ grows by a fixed power.

Step 10 [uses Steps 3,8,9 and THM_DENSE_GRAPH_INPUT]. The graph from $`\gtrsim K`$ inputs at mesh $`1/X`$ has $`\gtrsim L_1`$ labels $`p`$ each into $`\lesssim K(L_1/P)^2`$ bins of mesh $`P/X`$. Use Dense Completion with size parameter $`N'=XP/K`$ and height $`h'=K/P^2`$. Both grow by fixed powers, $`N'`$ has polynomial size, and $`P^3/N'=P^2\sigma`$ saves a power by Step 1 and $`4\theta<\epsilon`$. Thus Step 3 supplies the required assignment bound; truncate labels to $`\min(P,L_1)`$ up to subpowers. The conclusion $`L_1\lesssim1`$ contradicts Step 9. This proves the claimed power saving in (2).

Step 11 [uses Steps 2,4,10]. For the integral in (1) replace $`d,e`$ by coprime $`r=d/g,s=e/g`$ by Haar invariance. At fixed dyadic $`r,s\asymp B`$, count simultaneous memberships $`rz\in E`$, $`sz\in E`$. Their cells $`t,t'`$ require that $`st,rt'`$ lie near one common bin $`y`$ of Step 4. Each pair costs at most $`O(1/(XB))`$ in measure, since for two possible lifts $`z,z'`$ both $`r(z-z')`$ and $`s(z-z')`$ are within $`O(1/X)`$ of integers. Their nearest integers have zero cross difference since $`B/X=o(1)`$, and coprimality gives $`\|z-z'\|=O(1/(XB))`$. Sum the bin counts by Cauchy using the improved (2) on the smooth labels and the unrestricted bound on the others, and allow $`O(Q/B)`$ choices of $`g`$. This proves (1) by dyadic summation, with a uniform power since failure on any subsequence would supply the dyadic lower bound in Step 5.

Step 12 [uses Steps 2,11]. In particular use any set $`\mathcal D\subset[Q,2Q)`$ of $`\gtrsim Q`$ products of a fixed number of primes in $`[N^\delta,N^\theta]`$. Then, for $`F(z)=\sum_{d\in\mathcal D}1_E(dz)`$,

```math
\int F(F-1)\le N^{-c} Q\sigma.
```

Distinct products have reduced ratios satisfying Step 2, since neither integer divides the other. Thus almost every occurrence of a projected high event, even in multiplicity measure, has a unique multiplier in this packet. No assertion of uniqueness for all integer multipliers is used.
