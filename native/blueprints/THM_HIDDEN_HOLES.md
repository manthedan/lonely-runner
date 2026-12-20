# [THM_HIDDEN_HOLES](../claims.jsonl)

AI-assisted proof for independent review.

Step 1 [localized obstruction]. Write $`\rho(r)=\prod_{p\mid r}(1-1/p)`$ on profinite marks. On integers this is $`\varphi(r)/r`$. Let $`V_n\subset[1,5n/2]`$, $`|V_n|\le n+o(n)`$, $`p_n(V_n)\to0`$, and take a Case 1 weak limit $`f`$. There exist **absolute** $`\delta>0`$ and $`B<\infty`$ with the following property. For some dyadic interval $`I`$ of length at least $`\delta`$ compactly inside $`(5/4,2)`$ or $`(2,9/4)`$, some $`c\in\{1,3\}`$ and some odd prime $`p\le B`$, among labels $`u`$ with $`u/n\in I,\ u\equiv c\bmod4`$,

```math
\liminf \frac1n\#\{u\notin V_n:p\mid u\}\ge\delta,\qquad
\#\{u\notin V_n:\rho(u)>1-\delta\}=o(n). \tag{1}
```

Thus if all positive-density omissions in both odd classes on these intervals persist at arbitrarily small totient losses, the list is $`o(n)`$ from $`[1,n]`$ or $`2[1,n]`$ by THM_CASE2_ALL_HEIGHT. No restrictions on the even labels or profinite conductor are imposed.

Step 2 [compact family]. For $`m=1,2`$ the limiting proportions of missing labels from $`m[1,n]`$ exist by the weak limit and are bounded below by a common absolute constant. A zero proportion gives that grid profile, which tiles on signed extension with spacing 2 and mark step 1, contradicting Case 1. Every small enough positive proportion is impossible by the uniform form of THM_QUADRATIC_ISOLATION. Consequently any weak limit of such profiles is again an actual Case 1 profile. Indeed choose a diagonal of realizing sets along a countable determining family of continuous compactly supported tests. The lower bounds on grid distances persist by interval and cylinder approximation, so THM_CASE2_ALL_HEIGHT excludes Case 2.

Step 3 [reduction]. We first prove that for some absolute $`\epsilon>0`$ every such profile has $`c,I`$ as above with

```math
\int_{I\times\{r\equiv c\bmod4\}}(1-f)\ge\epsilon,\qquad
\int_{I\times\{r\equiv c\bmod4,\ \rho(r)>1-\epsilon\}}(1-f)=0. \tag{2}
```

If false, take profiles $`f_j`$ failing (2) at $`\epsilon_j\downarrow0`$, with weak limit $`f`$ as in Step 2. Write $`R_c`$ for the conditional density of $`f`$ at $`c\bmod4`$, $`R=(R_1+R_3)/2`$, and $`S`$ for the even density. Let $`Y_c`$ be the relative closed support of $`(1-R_c)\,dx`$ in $`(5/4,2)\cup(2,9/4)`$ and $`Y=Y_1\cup Y_3`$.

Step 4 [finite observations]. For each fixed $`y\in Y_c`$ we can realize the same $`f`$ on a diagonal sequence with one omitted $`u\equiv c\bmod4`$ per list satisfying

```math
u/n\to y,\qquad \rho(u)\to1,\qquad J_u=o(n), \tag{3}
```

where $`J_u`$ is from THM_RIGHT_CONTACT Step 1, also defined for $`u<2n`$. When $`y<2`$ we can in addition demand that, apart from $`o(n)`$ labels $`v`$ with $`v/n\in(5/4,2),\ v\equiv c\bmod4`$,

```math
\text{at least one of } v,\ (u+v)/2,\ |u-v|/2
\text{ belongs to }V_n. \tag{4}
```

To see this, in any prescribed small neighborhood of $`y`$ take a compactly contained dyadic interval with positive missing mass in class $`c`$ under $`f`$. This works even at dyadic endpoints by absolute continuity. Its missing mass for $`f_j`$ exceeds $`\epsilon_j`$ eventually. Failure of (2) gives positive rough missing mass there, meaning $`\rho>1-\epsilon_j`$, possibly tiny. For fixed $`j`$ transfer to realizing sets first testing the product through $`P`$ and then allowing loss $`\epsilon_j`$ on larger primes. The mean tail loss over labels is $`O(1/P)`$ by counting multiples. Taking $`P`$ sufficiently large gives a positive proportion of omitted candidates with $`\rho(u)>1-2\epsilon_j`$.

Step 5 [uses 4, THM_RIGHT_CONTACT Step 7]. Over omitted candidates $`\sum J_u=o(n^2)`$ by the shifted clearance count there, which works on these compact height ranges. For (4) put $`q=(u+v)/2`$, $`h=(u-v)/2`$. For $`(u,h)=1`$ we have $`(q,h)=1`$, and the only eligible labels at the inverse fraction modulo $`q`$ are $`q,u,v,|h|`$, since $`q<2n,\ 2q-|h|>5n/2`$. Failures over coprime pairs cost $`o(n^2)`$ by the same count (including denominator $`q`$, which is omitted at failure). For a chosen $`u`$ the noncoprime exceptions cost $`O(u-\varphi(u)+1)`$ by bounded multiplicity modulo $`u`$. Average the first two counts over the positive proportion from Step 4, and diagonalize with neighborhoods shrinking after choosing each precision. This proves (3)–(4). The same construction works for $`y`$ approaching 2 from one fixed side, by choosing intervals strictly on that side.

Step 6 [left folds]. At each left-side $`y\in Y_c`$, (4) gives for almost every $`v\in(5/4,2)`$

```math
1-R_c(v)\le R((y+v)/2)+S(|y-v|/2). \tag{5}
```

Indeed test (4) on intervals of $`v/n`$. As the integer $`v`$ steps by four, the midpoint runs over all odd labels there and the signed difference over all even ones on its image. Split at the change of sign. The endpoint argument of THM_BINARY_CONTACT Step 5 now gives

```math
\int_I R+\int_0^{|I|/2}S\ge |I|/2 \tag{6}
```

on every interval $`I\subset(5/4,2)`$, taking the hull of $`Y_c\cap I`$ for each $`c`$. A zero-length hull costs nothing since $`R_c=1`$ a.e. outside.

Also (3) gives every folded inequality in THM_BINARY_CONTACT Step 6. In fact $`u`$ has no multiple in the list and all but $`o(n)`$ residues $`h`$ modulo $`u`$ have a signed representative $`h+ku\in\pm V_n`$. This follows at zero shift since $`u<2n`$. Testing $`h/n`$ on intervals with prescribed parity gives the two inequalities. If $`Y`$ approaches 2 from the left, use the varying sequence of Step 5 and take $`u\to s`$ in profinite marks, necessarily a unit. Testing on intervals strictly inside $`(0,2)`$ with arbitrary fixed residue classes gives

```math
\sum_{k\in\mathbb Z}F(t+2k,r+ks)\ge1\quad\text{a.e.},
```

where $`F`$ is the signed extension of $`f`$. Its left integral is at most two, hence equality holds and $`s`$ is a tiling step, impossible in Case 1.

Step 7 [right limit]. Thus $`R=1`$ on some left neighborhood of 2. If $`Y`$ approaches 2 from above, use (3) with $`u=2n+D,\ D=o(n)`$ positive. With $`z,a,R_{\mathrm{disc}}`$ as in THM_RIGHT_CONTACT Step 2,

```math
R_{\mathrm{disc}}(h)=z(h)-1+a(h)-a(h/2),\qquad
\sum_h|R_{\mathrm{disc}}(h)|=o(n).
```

Indeed negative terms have size one and cost $`O(1+D+J_u+u-\varphi(u))`$ by Steps 2–5 there, and the signed total is at most $`o(n)`$. Take even $`h`$ with $`\lambda n<h<2\lambda n`$ for sufficiently small fixed $`\lambda>0`$. Apart from $`o(n)`$ exceptions all three $`u-h,u-2h,u-4h`$ belong to the list by the left saturation. Hence $`a(h)=a(2h)=a(4h)=0`$ and $`z(2h)=z(4h)=1`$ off $`o(n)`$ exceptions, so $`2h,4h`$ are both missing. This is impossible since almost every $`m`$ in this range of $`2h`$ has $`m`$ or $`2m`$ selected by the pure test for $`m/n<1/4`$. For that count use any fixed denominator interval in $`(5n/2+2m,3n)`$ common to the range. Every $`m`$ with $`m/\varphi(m)\le K`$ has $`\gg_K n`$ coprime partners by inclusion-exclusion and $`2^{\omega(m)}=n^{o(1)}`$ as upper bound. Exceptions cost $`O(n/K)`$ by expanding $`m/\varphi(m)`$ in divisors. Let $`K\to\infty`$.

Step 8 [uses 3–7]. We have two positive widths of odd saturation. Steps 6–7 of THM_BINARY_CONTACT now give $`R=1`$ a.e. on $`(7/4,9/4)`$. Indeed the left argument uses only (6) and the folded inequalities at a support endpoint. For a right width $`b<1/4`$ take the diagonal (3) at $`2+b`$. The reflected cost $`M_u(2D)=o(n)`$ as there, and $`E(2D)\ge (b/3-o(1))n`$ by disjoint pairs $`m,2m`$ for odd $`\nu_2(m)`$ with $`m/n<b`$. Use the pure test just proved on compact subintervals and sum the densities $`2^{-j-1}`$ over odd $`j`$. This contradicts the ternary cost as before. None of these comparisons imposes (1) of THM_BINARY_CONTACT.

Step 9 [unrestricted averaging]. In any strict frame at height $`5/2`$ with the two marks fixed at 2 and 3 in primitive pairs, the sum of fused ray activation probabilities averaged over unrestricted higher primes is at least one, almost everywhere. Indeed the primitive rays have pair determinants of magnitude below five by the area bound on the open rectangle. They are distinct modulo 5, hence number at most six. Apply THM_ONE_PUNCTURE Step 7 with the 5-coordinate retained and the unused-direction tilts at primes at least seven to the THM_ALL_RAYS disjunction. In particular we may replace each ray activation by the sum of its individual terms, each using unrestricted high marks if its multiplier has prime factors at most three.

Step 10 [new dual]. Use exactly the Q, D and L rules of THM_BINARY_CONTACT Steps 8–9 with $`m=36`$ in place of 28, Q indices $`0\le i<12`$ and $`K=2`$ below $`i=9`$ or $`3`$ otherwise, D indices $`7\le i<36`$, and $`j\le\lfloor89/i\rfloor`$. Use the common independent unit rotation of the two lifts at 2. At 3 use a Haar pair $`(X,Y)`$ conditioned on $`-sX+rY`$ being a unit, where the two new integers $`r,s`$ preceding the multiplier in each line of hidden_holes are not both zero modulo 3. With $`g=\gcd(j,k)`$ for the signed pair $`(j,k)`$, call a term transverse when $`(jr+ks)/g\not\equiv0\bmod3`$. For transverse terms the primitive output is Haar at 3, independently of the conditioning. For all other terms it is uniform on the units by common unit invariance.

Every $`g`$ has odd part one or three and in the second case the term is transverse. Thus the output distribution at 3 is Haar, unit Haar, or Haar on $`3\mathbb Z_3`$ according as the first kind is transverse or not, or the second kind applies. This splits each of the six valuation classes into two classes with weights $`(2,1)/3`$ in the objective and row weights as just specified. Step 9 applies before enlarging the lists, and the real line limits and signed bin integration are unchanged.

Step 11 [exact comparison and conclusion]. The 16 Q, 68 D, 75+119 L rows give 1,513 Haar, 338 unit and 35 divisible terms. With scale $`10^7`$ the sum of gains is 271407947 and the signed excess on forced bins plus positive excess elsewhere is $`-18873562069/210`$. Thus by Step 8 and the same subtraction,

```math
\int f\ge \frac{75869230939}{75600000000}>1,
```

a contradiction proving (2). The aperture_marks oracle also checks 5,488 endpoint pairs, 4,720 pure lists and 510 telescope cases.

Step 12 [uses 2]. Transfer the first count in (2) to integers by weak convergence. The second count with threshold $`\rho\ge1-\epsilon/2`$ is $`o(n)`$ by the closed-set upper bound, since $`\rho`$ is the infimum of its finite continuous products. Choose absolute $`B`$ so large that fewer than $`\epsilon n/4`$ labels up to $`5n/2`$ lose $`\epsilon/2`$ in reciprocal sum beyond $`B`$, by the mean tail estimate. At least $`\epsilon n/2`$ omissions asymptotically are then divisible by one of the odd primes through $`B`$, and a single prime retains at least $`\epsilon n/(3B)`$ along the given weak limit since each such count has a limit. Taking $`\delta`$ small enough gives (1).
