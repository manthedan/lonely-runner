# Wave 76C · Simultaneous returns for several lower grids

## THM_W76C_DIVISION

**Step 1 [OBJ_W76C_RETURNS].** Fix an integer $`J\ge1`$ and real $`0<c\le1,\ C\ge2,\ R\ge1,\ 0<\rho<1/2`$.
Let integers $`N\to\infty`$, positive integer steps $`g_1,\ldots,g_J`$ and real $`M\ge CN\max_i g_i`$ vary. Put $`g_0=1`$.
Take the **entire** lower grids $`A=\bigcup_{i=1}^J g_i([cN,CN]\cap\mathbb Z)`$ and at most N distinct integers $`B\subset[M,RM]`$. Overlap is harmless.
Write $`W_\rho=\{(a+x/N)/j\bmod1: a,j\in\mathbb Z,\ 2\le j\le\rho N,\ (a,j)=1,\ 0<x<\rho\}`$.
Call t successful if $`g_i t\in W_\rho`$ for all $`0\le i\le J`$ and $`\|vt\|>1/N`$ for all $`v\in A\cup B`$, with distance to integers.
Suppose the Lebesgue measure of success modulo one tends to zero. We derive the covering law of OBJ_W69C_DIVISION from a subset of B alone.

**Step 2 [uses 1, THM_W68C_MIXED_BAND proof Step 6].** From B at stage i remove a piece maximizing the number of remaining labels in $`h_i+p_i[ iN ]`$ over $`h_i\in\mathbb Z,\ p_i\in\mathbb N_{>0}`$. Here $`[L]=\{1,\ldots,\lfloor L\rfloor\}`$.
Extract so each removed size divided by N tends to $`\alpha_i`$. Their sum is at most one. Stop at an index tending to infinity slowly enough that the sum of absolute errors through it tends to zero.
Put the remainder and all zero-limit pieces in S. Uniformly over translations and positive integer steps, any progression of $`\lfloor LN\rfloor`$ terms meets S in $`o(N)`$ labels for fixed L.
Indeed the zero-limit pieces cost $`o(N)`$ in total and maximality bounds the remaining upper proportion by each fixed $`\alpha_i`$ for $`i\ge L`$. Send i to infinity.
Extract $`\xi=\lim N^{-1}\sum_{v\in S}\delta_{v/M}`$ weakly on $`[1,R]`$.

**Step 3 [uses 1–2].** Group the steps $`g_0,\ldots,g_J`$ and the $`p_i`$ of positive limiting mass by eventually constant rational ratio.
This is an equivalence relation after diagonal extraction deciding every fixed ratio for every pair. Across groups $`\max(p,q)/\gcd(p,q)\to\infty`$ since only finitely many reduced ratios have bounded height.
In each group containing lower steps (including the auxiliary step one), take G to be the gcd of those lower steps. Each is $`qG`$ with fixed integer q eventually, by clearing the fixed ratios and dividing by their common gcd. Let Q be the largest q there.
Use $`c_G=c`$ there since $`M\ge CNG`$. Else take G to be a representative $`p_i`$ and $`c_G=\alpha_i/(2R)`$, since its piece spans at least $`\alpha_i NG/2`$ eventually and at most $`RM`$.
Thus every fixed tail piece in the group has labels at least $`c_G NG`$ and step $`rG/s`$ for fixed positive integers r,s. Representatives remain pairwise separated.

**Step 4 [uses 3, INPUT_SEPARATED_GRIDS, THM_W68C_PROGRESSION_MISS].** Fix positive integers D,H and $`\tau>0`$. Put $`K=D+RH`$. Take t uniform modulo $`N!`$.
For a finite selection of groups including every lower group require one centered return per selected G,
$`\epsilon_G\le x=N(jGt-a)\le2\epsilon_G,\quad 2\le j\le c_G\epsilon_G N/(2(K+1)),\quad (a,j)=1`$.
The integers a,j are local to each group. Use fixed $`0<\epsilon_G<1/4`$, further requiring $`\epsilon_G<\min(1/(4CQ),\rho/(4Q))`$ in lower groups and there imposing $`j\ge2Q`$.
Denote the intersection by E. Each event has positive limiting mass by the cited return estimate and frame convergence. Discarding bounded j costs $`O(1/N)`$.
These are primitive columns of ordinary centered lattices $`(j/N,N(jGt-a))`$ in fixed rectangles with null Haar boundaries. Thus E has positive limiting probability by INPUT_SEPARATED_GRIDS.

**Step 5 [uses 4, deterministic lower clearance].** On E write a lower label as $`v=bG`$ with $`cN\le b\le CQN`$. For every such integer b,
$`c\epsilon_G\le bx/N\le2CQ\epsilon_G<1/2`$. Hence
$`j\|vt\|\ge\|jvt\|=bx/N`$ and $`\|vt\|\ge2(K+1)/N`$.
For all real $`|u|\le H`$ and integers $`1\le d\le D`$ put $`t' = t+u/(NM),\ z=t'/d`$. Any $`v\le RM`$ with $`\|vz\|\le1/N`$ satisfies

```math
\|vt\|\le d\|vz\|+v|u|/(NM)\le K/N.
```

Thus no lower label hits at any such z. Also $`x'=N(jGt'-a)`$ differs from x by at most $`jGH/M<\epsilon_G/2`$.
For every lower step $`qG`$, reduce $`qGz=(qa+qx'/N)/(jd)`$ by $`e=\gcd(qa,jd)\le qd`$ by primitivity.
Then $`2\le j/q\le jd/e\le jD<\rho N`$ and $`0<qx'/e<\rho`$. All the required returns hold simultaneously, including at step one.

**Step 6 [uses 3–4, INPUT_AFFINE_COLORS, THM_W68C_MIXED_BAND proof Step 8].** A K-hit means $`\|vt\|\le K/N`$. For each fixed positive-mass piece its any-hit probability given E differs by $`o(1)`$ from that given its own return alone, or the unconditional probability for an unselected group.
Indeed test this one piece alongside the centered frames. If $`s_0h_i=G\ell`$ for fixed positive integer $`s_0`$ and integral $`\ell=O(N)`$, clear denominators to write $`wv=Gm`$ for fixed w and $`|m|=O(N)`$.
Otherwise use $`sv=Gm+s h_i`$ with $`m=r n,\ n\in[iN]`$. Decide existence of each fixed denominator and horizontal bound diagonally first.
In the second case there is no nonzero relation $`Gm+h_i b=0`$ with $`|m|/N+|b|`$ bounded on any subsequence. This verifies the rank-one restriction for the single offset.
In either presentation $`wv=Gm+h_i b`$ (omit the offset in the first), mark selected horizontal indices. Test $`|N((Gm+h_i b)t-n')|\le wK`$ with $`w\mid n'`$ at that fixed layer.
These are bounded continuity tests at fixed levels. Enclose indices strictly inside a larger box and bound endpoint strips of width $`\delta`$ by $`O(\delta)`$ using uniform time for each selected label.
The cited independence across separated groups applies in every joint limit, with empty outside list. Dividing by the positive frame probability proves the comparison. No joint independence among pieces of one group is needed.

**Step 7 [uses 2,4,6, THM_W68C_PROGRESSION_MISS].** Select finitely many groups so $`2K\sum_{\mathrm{unselected}}\alpha_i<\tau/3`$, retaining all lower groups. This pays for unselected pieces by Step 6.
For each selected piece i the limiting upper conditional cost is bounded by both
$`64(K+1)\alpha_i`$ and $`128r\epsilon_G(K+1)(i+s)`$ by the one-label and progression estimates. Omitting bounded j does not affect either limit.
Choose a finite prefix making the sum of the first bounds beyond it less than $`\tau/3`$. Then shrink the finitely many return parameters so the second bounds on selected prefix pieces sum to less than $`\tau/3`$.
To sum these limiting bounds, first fix E with limiting mass $`p>0`$. Beyond a further cutoff L the conditional union costs in limsup at most $`2K\sum_{i>L}\alpha_i/p`$ by raw size convergence. This vanishes as L grows.
Hence given E the probability of any K-hit on $`B\setminus S`$ has limsup at most $`\tau`$. By Step 5 this one exception controls **all** divisions and shifts simultaneously. Only E is conditioned on.

**Step 8 [uses 1,5,7].** For each such d,u the time z is uniform modulo one before conditioning since $`d\mid N!`$ eventually, regardless of the shift.
Given E the probability of success at z is therefore at most the original success measure divided by $`\Pr(E)`$, tending to zero uniformly.
Consequently the conditional probability that S misses z (all its distances exceed $`1/N`$) has limsup at most $`\tau`$, uniformly in the box. This uses no invariance of E under division.

**Step 9 [uses 2,4,8, THM_ADELIC_ATLAS proof Step 7, THM_PACKET_PAIRS, THM_W69C_DIVISION proof Step 5].** Record each integral lift of $`v\in S`$ at $`x=N(n-vt)/y,\ y=v/M`$ with length $`a=2/y`$ and profinite numerator n. Group equal rational centers $`n/v`$ into packets.
Take a joint limit with all representative frames before conditioning. Bounded position windows use bounded phase gates, with compact labels y. On each window retain the partition and ordered finite lists even at limiting ties. Bounded expected letter counts give tightness there. The expected letter measure is dominated in the limit by
$`dx\,\lambda(da)\,dn`$, dn Haar probability, with $`\lambda`$ the image of $`y\xi(dy)`$ under $`2/y`$.
Indeed each label contributes $`y/N`$ per unit position with uniform residues at each fixed level before passage by truncation.
By translated sparsity and centered frame separation, the cited packet theorem preserves packet intensity and its exact ordered distinct-packet product under every Step 4 conditioning in this joint limit. Extend bounded scores by monotone truncation to letter counts.
The unconditioned packet law is invariant under translation and under $`P_d`$ retaining $`d\mid n`$ and dividing position and numerator by d, dropping empty packets. These are time shift and time division, since each fixed residue period divides $`N!/d`$ eventually.
Each operation acts separately on packets, so the two conditioned packet moments transform exactly as the unconditioned ones. They read bounded enlarged windows with null boundary and clopen residue tests.
Subtracting u from positions then applying $`P_d`$ gives exactly the hits at z as intervals covering zero. Step 8 passes to this limit by the letter bound at endpoints.

**Step 10 [uses 8–9, THM_W69C_DIVISION proof Step 6].** For integer $`h\to\infty`$ draw d uniformly on products of the first h primes with exponents from zero through h independently. Let D be their maximum product, $`H=hD,\ \tau=1/h`$.
Under the corresponding common conditioning in Step 9 subtract independent uniform $`u\in[-H,H]`$ then apply $`P_d`$. The miss probability is at most $`1/h`$.
Translation by s changes the law in total variation by at most $`|s|D/H`$. Applying fixed $`P_e`$ costs at most the total variation between d and ed, tending to zero by shifting the exponent boxes.
Extract a local weak limit. The common packet moments bound local second moments of packet counts, and the common letter bound controls large packet sizes. Thus bounded windows are tight by compactness of marks at bounded counts.
First packet moments pass by uniform integrability. Distinct-packet moments are bounded by the product by truncating nonnegative continuous tests, excluding mergers by diffuseness. Letter bounds and different-packet letter pair domination by their square follow by truncation.
Consequently the operations pass as in Step 9. The law is stationary and invariant under every $`P_e`$. Closed coverage of zero passes by bounded lengths, then stationarity and local finiteness give full coverage by rational tests.
This proves the extraction with cost $`m=\int a\,d\lambda=2\xi([1,R])`$.

## THM_W76C_MULTIGRID

**Step 11 [uses 1–10, THM_W75C_WALK, THM_W72C_CONTACT, THM_W74C_NEIGHBORS].** For fixed parameters of Step 1 impose $`|B|\le\theta N`$ with the following allowed upper bounds.

| R | $`\theta`$ | strict lower bound on m | input |
| --- | --- | --- | --- |
| 2 | 809/1000 | 809/500 | Wave 75C |
| 5/2 | 1601/2000 | 1601/1000 | Wave 72C |
| 3 | 159/200 | 159/100 | Wave 75C |
| every fixed R | 15061/20000 | 15061/10000 | Wave 74C |

Scale positions and lengths together by $`R/2`$ to obtain lengths in $`[1,R]`$, dividing the pushed intensity coefficient by the same factor. This preserves cost, domination and division.
Vanishing success measure would give Step 10 with $`m\le2\theta`$, contradicting the corresponding strict bound.
Therefore some $`\eta>0,N_0`$ depending only on $`J,c,C,R,\rho`$ work for all $`N\ge N_0`$ and all scales, since failure would give a vanishing sequence before any extraction.
For every nonempty $`V\subseteq A\cup B`$, the same successful times for $`A\cup B`$ give strict measure at least $`\eta`$ and hence $`L(V)>1/N`$, in particular at $`N=k+1`$.
