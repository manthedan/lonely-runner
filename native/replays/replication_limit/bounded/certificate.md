# Arithmetic lemma for the calibrated comparison

Use [Steps 2 and 6–10](blueprint.md), including their mesh, density 2 and fixed finite sieve R. The lemma is uniform over every integer multiplier $`t\ge3`$ with $`t\le T`$, every $`y\ge0`$ and every residue of the source $`q_i`$. In site units $`D_0W(r_i)`$ the main terms for the two reserves minus all indicated losses exceed $`\epsilon=10^{-4}`$. This page specifies the inequalities in [verify.py](verify.py).

## A1 [moments and exact constants]

Put $`\lambda_p=p/(p-1)`$, $`M_{k,p}=1+(\lambda_p^k-1)/p`$. For $`k=1,2,4,8,12,20`$, respectively, the products $`\prod_{p>2}M_{k,p}`$ are below
$`D_k=1.297,1.775,4,35,500,264000`$.
Multiply through 3000 rounding up to millionths. For $`p>3000`$, $`\lambda_p^k\le(1-k/(p-1))^{-1}`$, so the remaining product is at most $`\exp(k/(3000-k))\le1+k/(3000-2k)`$, by summing $`1/(p(p-1))`$ over all integers beyond 3000. Write $`D'_k=D_k/\prod_{p\in I}M_{k,p}`$ for the bounds beyond $`I=\{3,5,7,11\}`$.
Condition on those four flags, whose inverse product is w, writing $`V=wZ`$. Bound $`\mathbf E(V-2)_+`$ conditionally by the smaller of $`(w-2)_++w(D'_1-1)`$ and $`19^{19}w^{20}D'_{20}/(20^{20}2^{19})`$, the latter by maximizing $`(v-2)_+/v^{20}`$. Independence makes these valid conditional bounds. The average is below $`1/200`$.
For logs reduce by powers of two to $`1\le v\le2`$, sum $`2\sum_{j=1,3,\ldots,13}z^j/j`$ for $`z=(v-1)/(v+1)`$, and bound the remainder by $`2z^{15}/(15(1-z^2))`$. Upper endpoints may be rounded up to millionths. All displayed terminating decimals are rational.

## A2 [single gains including adaptive high-position losses]

Let m on this page denote the source's divisor mask in I (in the proof itself this is m'), and $`\beta_m`$ as in Step 10. Write $`J(i,j)=\log(j/i)+1/j-1/i`$ for $`j\ge i`$. For $`y\le Y=11/8`$ the raw single gain is

```math
y\{\beta_m(15)J(2,3)+\beta_m(1155)J(3,\min(t,7))\}.
```

Indeed at coordinate z the length in F is $`i(1/z-1)`$ for source depth i before sieving. For $`y>Y`$ the net single gain is at least

```math
y\,(0.186/\beta_1(m))(J(2,t)-0.04).
```

Here the full filter contribution to density is $`\eta=\prod_{2<p<401,p\nmid q_i}(1-1/p)>0.186/\beta_1(m)`$. For an earlier attacking row l with actual multiplier b' write $`j/b'=u/v`$ reduced, $`j=c u,\ b'=cv,\ F=vh,\ i-l=u h`$. Then $`v\ge401`$, h is odd, sieved prime to $`q_i`$ and free of primes below 401. For fixed u,h the row is fixed. At most $`b'/\max(401,u)`$ values c are possible, each covering width at most $`2/b'`$. Count h up to $`i/u`$ with density $`\eta W(r_i)/2`$ for each $`u\le T`$. Hence the loss divided by $`y\eta`$ is at most $`\sum_{u\ge1}2/(u\max(401,u))\le2(2+\log401)/401<0.04`$. Do not charge these attacks again.

## A3 [pair gains including absent partners]

Use the two triples $`(l,h,Q')=(1/3,1/2,3),(1/7,1/3,1155)`$. With $`H_s,g_s`$ from Step 10, add

```math
\sum_{(l,h,Q')}\beta_m(Q') (h-\max(l,1/t))_+\,
\mathbf E_s[H_s(1-g_s y)_+].
```

The target mask s has independent flags of probabilities 0 for $`p\mid m`$, $`1/(p-1)`$ for $`p\nmid m,\ p\mid Q'`$, and $`1/p`$ otherwise. These follow by counting the partner difference among the permitted residues at each prime. Both larger and smaller partners are counted, once each.
For $`t\ge18`$ the total of A2–A3 is above 0.259. The near gain is already bounded so at $`t=7`$ by checking all 16 masks, interval endpoints and the corners $`1/g_s`$. For the far gain use $`t=18,y=Y`$, by monotonicity.

## A4 [outgoing rows]

For every $`1\le j<t`$, put $`a=j/t=u/v`$ reduced and $`[L,U]=[(j-1)/t,(j+1)/t]`$. An internal contact at larger depth d has

```math
d-i=u n,\qquad \Delta=v n,\qquad (n,q_i)_R=(v,q_d)_R=1.
```

The subscript denotes the sieve. Equivalence follows from $`q_d=q_i-u n`$. Write $`x=d/D_0>y`$. A single has $`x\ge x_0=y/(1-a)`$, $`z<a+ay/(x-y)`$. A pair has $`x<x_0`$, with upper z bound 1. Within each parity of $`\Delta`$, the coefficient in x, in site units, is at most $`\beta_m(v)/u`$ before the width and any additional filters. Indeed for odd $`\Delta`$ both v and n are odd. For even $`\Delta`$, $`q_d`$ must be odd. If v is odd this forces n even and $`q_i`$ odd, otherwise u is odd and just one parity of n works. For odd primes require n prime to $`q_i`$, and at each $`p\mid v,\ p\nmid q_i`$ exclude one further residue by $`q_d=q_i-un`$. Keep the density reduction at least for primes in I. The progression $`x=y+un/D_0`$ supplies $`D_0/u`$ indices per unit x, and the parity factor cancels the chart density 2. In conditional expectations keep the exclusions at all sieve primes. All target occupancy restrictions may now be dropped for an upper bound on losses.

## A5 [conditional flag estimates for baseline losses, uses A1,A4]

Conditional on these residue restrictions, at odd p the target flag is forced on for $`p\mid(q_i,u)`$, forced off for every other $`p\mid q_i u v`$, and otherwise has mean $`1/p`$, independently over p. Beyond I write $`Z_u=\prod_{p>11,p\mid u}\lambda_p`$. Thus the kth moment of the target inverse product beyond I is at most $`Z_u^kD'_k`$, even if the source has unspecified additional flags.
For even $`\Delta`$ use only $`[L,U]\cap[1/2,1]`$, and zero if $`v=2`$ since the midpoint i is occupied. The oriented cut in Step 4 requires $`\rho(r_d)>2`$ as the smaller depth is at most half and its height is at least 1 (include equality by relaxation). Also $`x\le AV(r_d)`$. Thus an upper x length, before multiplying by the band width and A4 coefficient, is

```math
A\mathbf E_{w}\min_k (A/2)^{k-1}(w Z_u)^k D'_k,
```

where w is the small inverse product from I with the conditional law above. Indeed the length is at most $`AV{\mathbf{1}}_{AV\ge2}`$, and each kth power gives a valid bound conditionally.

## A6 [odd baseline and first prime of the actual difference, uses A1,A4–5]

Here v is odd. For the Step 8 weight as a function of x, its first two length moments are $`\int_0^\infty kx^{k-1}f_p(x/(AV B_-))dx=(AV B_-)^k c_{p,k}`$ with
$`c_{p,1}=p\log\lambda_p,\ c_{p,2}=\lambda_p`$, by direct integration. The prime p is the first divisor of $`vn`$, possibly earlier than $`p_0=\min\{p:p\mid v\}`$. Replacing a stop by a later one including the skipped prime increases the weight pointwise.
Let $`d_{q,k}`$ be the conditional expectation of $`\lambda_q^{k(r_d)_q}`$ in A5. For $`k=1,2`$ start with

```math
F=c_{p_0,k}\prod_{11<q<p_0}\lambda_q^k.
```

This ignores earlier stops beyond I and bounds the corresponding product factors in full. For primes $`q\in I,\ q<p_0`$, in decreasing order replace F by

```math
\frac1{d_{q,k}}\begin{cases}
  \lambda_q^k F & q\mid m,\\
  [c_{q,k}+(q-1)\lambda_q^k F]/q & q\nmid m.
\end{cases}
```

Finally use $`H_k=A^k Z_u^kD'_k\,F\prod_{q\in I} d_{q,k}`$ as the moment bound.
Indeed this recurrence measures the additional factors relative to the ordinary V moments. At a stop $`q\mid n`$, the q flag is off and later flags still contribute their ordinary moments. If no stop, the product of the q factors from V and $`B_-`$ is $`\lambda_q`$, whether q is present or absent. Stop probability is 0 for $`q\mid m`$, otherwise $`1/q`$. Independence across primes proves the recursion, also when q divides u.

## A7 [odd widths on all positions, uses A6]

The averaged weight is decreasing, at most 1 and equal to 1 through A. Its integral above $`x_0`$ is at most

```math
R_0=\min(H_1-\min(A,x_0),\,H_2/(4x_0))
```

with the second omitted at zero. Indeed a decreasing weight is a mixture of interval indicators and $`(d-x_0)_+\le d^2/(4x_0)`$. For fixed y the band width above half decreases in x, so shift this allowed mass against $`x_0`$.
Write $`\mathcal L(y,a,b,c,s,w)`$ for the integral over $`s<r<s+w`$ of $`(\min(c,a+ay/r)-b)_+`$, zero for empty ranges. The resulting width integral is bounded by $`\mathcal L(y,a,\max(L,1/2),U,ay/(1-a),R_0)`$, to multiply by A4's coefficient.
Function lens integrates the constant width up to $`r=ay/(c-a)`$ when $`c>a`$, then $`a-b+ay/r`$ up to $`ay/(b-a)`$ when $`b>a`$, with absent upper cutoffs treated as infinity. Use the constant clipped value for y zero. On any interval of y take $`R_0`$ at the left endpoint and the other y occurrences at the right, since $`y/(ay/(1-a)+r')`$ increases in y for fixed $`r'>0`$.

## A8 [attacks on reserves, uses A2–4]

Only odd v contribute. For each band $`(l,h,Q')`$ of A3 require $`(v,Q')=1`$ and use coefficient $`\beta_m(vQ')/u`$. This counts the extra restrictions on n. Sum the following two costs with that coefficient.
* For lower z in the band, if $`Q'=3`$ and $`5\mid v`$, only the pair reserve is possible. Use the overlap width with $`[L,U]`$ times $`\max(0,\min(1-y,ay/(1-a)))`$, since a reserving endpoint is at position below 1 by Step 10. Otherwise include both singles and pairs by $`\mathcal L(y,a,\max(L,l),\min(U,h),0,(Y-y)_+)`$. It includes pairs since the cap there is at least 1. Ignoring any extra filter on singles only increases the bound.
* For upper z use the overlap with $`[1-h,1-l]`$ times $`\max(0,\min(2-y,ay/(1-a)))`$. These are pairs with their larger endpoint below 2 by Step 10.
Use left endpoints of y intervals in decreasing terms and right endpoints in increasing ones. Above Y only the last bullet can apply, and $`2-Y`$ bounds its length. In A7 there use the full band width times $`R_0`$ at Y. All costs A5–A8 overcount when targets or pairs are absent.

## A9 [divisor bound, uses A1,A4–8]

Write $`z_u=\prod_{2<p\mid u}\lambda_p`$ over odd prime divisors, $`B_v=\prod_{2<p\le v}\lambda_p`$. For $`v\mid t,\ v>2`$, each reduced row has z width $`2/t`$. On the part above half $`u\ge\lfloor v/2\rfloor\ge v/3`$. The even and odd baseline costs together are bounded by this width times

```math
A D_1 z_u(1+B_v)/u.
```

Indeed drop the even flag threshold and for the odd length bound the sieve support through the first prime of v. Reserve charges together are at most width times $`2/u`$ since their bands are disjoint, and need $`u\ge v/14`$ since $`u+1>v/7`$. Summing even over non-reduced numerators gives a total at most

```math
t^{-1}\sum_{v\mid t,v>2}(8B_v+24).
```

In fact $`\sum_{u\le w}z_u\le D_1w`$ by expanding squarefree divisors, so above $`v/3`$ the harmonic sum weighted by $`z_u`$ is at most $`D_1(1+\log3)`$ by partial summation. The unweighted sum from $`v/14`$ is at most $`1+\log14`$.
We have $`B_v\le2v^{1/4}`$ by direct checking through 210. Above 210 add at most $`(48/210)(1+\log(v/210))`$ to $`\log B_{210}`$, counting the 48 units per block of 210 in $`\sum 1/(p-1)`$. Also $`\tau(t)\le9t^{1/4}`$ by maximizing $`(j+1)^4/p^j`$ separately for primes below 16 through exponent 5. Subsequent ratios are below 1 and other primes have maximum 1. Thus for $`t\ge2^{19}`$ the cost is below 0.258 as $`t^{1/4}>26`$. Compare A3.

## A10 [finite screens, uses A9]

Below that cutoff the sieve in verify.py sums the same pre-harmonic bounds, keeping only $`B_{p_0}`$ in the odd part, dropping odd and reserves for even v, and dropping reserves if $`3\mid v`$. The reserve sum starts at $`\max(1,\lfloor v/3\rfloor)`$ if v meets 1155, otherwise $`\max(1,\lfloor v/7\rfloor)`$. Use $`AD_1<1.324`$. Integer arrays for $`z_u,B_{p_0},z_u/u,1/u`$ round upwards in units $`10^{-5}`$. This leaves 156 multipliers, maximum 420, retaining all through 17.
The second screen keeps exact bands $`[L,U]`$ and reduced numerators. In A5 force every prime of u, use all remaining allowed flags independently at their original probabilities and set the A4 density factor $`\beta`$ to one. This dominates any mask by monotonicity of the moment minimum. In A6 bound $`VB_-`$ by the full product below $`p_0`$ times the part of V at and above $`p_0`$, ignoring earlier stops. The latter has expectation at most $`D_1\prod_{q\mid u,q\ge p_0}\lambda_q`$. Use lengths Y and 2 in A8. Both screens discard only costs below 0.258 with $`t\ge18`$.

## A11 [real intervals, uses A1–A10]

For each survivor, all 16 masks and $`0\le y\le Y`$, lower-bound A2 at the left endpoint, A3 at the right, and subtract the upper estimates of A5–A8 for all rows. Bisect until the difference exceeds $`\epsilon`$, failing at depth 15. For $`y>Y`$ compare A2 at Y (far formula) to the far bounds in A8 including unchanged A5. The [exact replay](results.txt) gives 38 final multipliers and 2987 certified near intervals. There is no grid interpolation.

## Checks and rejected trials

The initial exploratory sieve failed to pay for the part before an earlier cofactor prime cuts off the interval. A preliminary rewrite also lost later ordinary moments at an earlier stop. The residue control caught this at mask 1, $`u=1,v=7`$. A6 retains those moments. Direct enumeration modulo 1155 now checks 1600 small-prime moment identities, both orders included. Several initial reserve choices failed the lower-bound test, especially at 3, 7 and 13. These were tests of sufficient inequalities, not counterexamples to the optimization.
Independent four-prime enumeration checks 80 sieve price means, 480 pair payment identities in both directions and all 16 missing-site budgets. The principal risk remains the upper estimate on attacked mass when residue classes, holes and colors are jointly selected. A4 drops the target-color restriction only in charging losses. A6 accounts for the dependence between the prime weight and the target flags. No independence between selected sites is assumed. The full-race controls include the strict improvement at $`N=182,H=\{2,16\}`$ from [the switch verifier](../../replication/chair/switch/verify.py). They compare exact finite charts to the oracle. Finite and leading scores differ even on all 70 smaller controls. Nine additional 121-digit N cases use the exact charts alone. These tests do not prove the limit or verify the separate unrestricted projection. AI draft, no human audit or formal check.
