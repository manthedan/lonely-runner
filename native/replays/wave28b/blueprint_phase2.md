# Wave 28B Phase 2 — paired contacts at height 9/4 (PROVED_UNAUDITED)

1. **Theorem.** Take actual almost-covers of height $`2<C\le9/4`$ with $`|V_n|\le n+o(n)`$ and weak limit $`f`$. Let $`S`$ be any set of odd primes with $`r=\prod_{p\in S}(1-1/p)\ge20/33`$. Let $`U`$ denote avoidance of $`S`$.
Assume on every open subinterval of $`J=(7/4,9/4)`$ that positive missing mass on odd $`U`$ entails positive missing mass with $`\rho>1-\eta`$ for every $`\eta>0`$, using Phase 1 notation.
Then $`|V_n\triangle m[1,n]|=o(n)`$ along the limit for some $`m\in\{1,2\}`$. In particular on odd $`J`$ arbitrary dependence through 2 and $`S`$ suffices, by independence and the positive probability of arbitrarily small outside loss. Even labels and all other positions are unrestricted.
This covers $`S=\{3\},\{3,11\}`$ and all $`\{3,p\}`$ with prime $`p\ge11`$. Only the first Phase 1 test is used. Steps 15–16 remove every restriction below 2 for $`r\ge2/3`$.

2. **Endpoints** [THM_TWO_SIDED_NEAR_UNIT_SAT, Phase 1 Steps 3–4]. Assume Case 1. The first test and two-sided near-unit saturation imply positive widths of odd $`U`$ fullness about 2. Write $`b`$ for the right width, $`0<b\le C-2`$, and $`a`$ for the left width capped at $`b`$. Set $`A=a/b`$, $`T=1+A`$.
Choose free odd $`q_R=2n+D`$ with $`D/n\to b`$, $`J_{q_R}=o(n)`$ and $`\rho(q_R)\to1`$ approaching from above. At the height endpoint use labels just above the height, where all are free and each fixed near-unit threshold has positive density by CRT and the mean tail. The shifted count of THM_RIGHT_CONTACT Step 7 applies on this compact range. A fixed open interval of positive rough missing mass supplies a positive density of candidates by Phase 1 Step 4.
When $`A<1`$ choose $`q_L/n\to2-a`$ similarly from below. Both diagonals can use the same lists by choosing at fixed precision before increasing it. In thresholds involving $`bn`$, changes of $`o(n)`$ labels are immaterial. Write $`[v]`$ for selection.

3. **Right telescope** [THM_RIGHT_CONTACT Steps 2–6]. Use its $`z,a_0=1_{z=0}`$ modulo $`q_R`$, $`B=(z-1)_+`$ and $`R(v)=B(v)-a_0(v/2)`$ with modular division. On $`0<v<q_R/2`$, $`\sum R\le-D/2+o(n)`$.
Except $`o(n)`$ terms every negative has source $`0<h<q_R/2`$, $`v=\pm2h`$, $`a_0(h)=1`$, and either $`h\le D`$ or $`v=q_R-2h\le D`$ odd and selected. Ternary exceptions have $`n-D\le h\le3n/4`$, negligible.
This classification includes $`D/n\to1/4`$ from above. In the outward-shift comparison (3) of that proof the unique signed lift has magnitude $`\le(9n/4)D/(n-D)\le(3/4+o(1))n`$. For lift $`2h`$ with $`h>D`$, only $`e=3`$ could escape, and $`2q_R-3h`$ would require $`h\le2D`$ and exceed height.
For lift $`2h-q_R=-c`$ with $`c>D`$, $`eh-q_R`$ requires $`c\le D`$ by (3), and $`eh\ge3h\ge(9/4-o(1))n`$, leaving only $`o(n)`$ inputs. Higher positive candidates exceed height.

4. **Retain the next interval.** Sum first over even $`v\le D`$. Expanding $`B=z-1+a_0`$ cancels the even subtractions through $`D/2`$, leaving $`+a_0(h)`$ for even $`D/2<h\le D`$. Combine each with $`R(2h)`$ outside the prefix, retaining exactly $`B(2h)`$. These indices are distinct since $`2D<q_R/2`$.
The remaining odd subtractions and negative terms cost at most $`D/2+o(n)`$ since absent odd sources and the selected odd outputs of Step 3 are disjoint in $`[1,D]`$.
Use $`z(v)\ge[v]+[q_R-v]`$ in the prefix and $`B(2h)\ge[2h][q_R-2h]`$. By Phase 1 Step 3 almost every $`h\le D`$ has $`h`$ or $`2h`$ selected. Thus

```math
\sum_{2\mid v,\ v\le bn}[v]+\sum_{2\mid h,\ bn/2<h<Tbn/2}(1-[h])1_U(q_R-2h)\le (1-r)bn/2+o(n).\tag{R}
```

Here $`q_R-2h`$ lies in the full strip up to negligible endpoints and the prefix reflections traverse its right part. Fixed binary classes have independent $`U`$ density $`r`$ by CRT and summable truncation.

5. **Immediate prime-3 proof.** Pair even inputs of odd 2-valuation below $`bn/2`$ with their doubles. These disjoint pairs cost $`bn/6-o(n)`$ in (R).
Even $`h`$ of odd valuation in the second sum are unpaired, hence add $`rAbn/6-o(n)`$ using $`[h]+(1-[h])1_U\ge1_U`$. Thus $`r(3+A)\le2`$. This already excludes $`r\ge2/3`$, including moduli 12, 24, 36 and 72. Otherwise $`A\le3/10`$ under Step 1.

6. **Left budget** [Phase 1 Steps 6,10]. At $`q_L`$, the sum of positive signed-fold excesses $`B`$ on coprime sign pairs is $`\le an/2+o(n)`$ by zero shift and $`\rho(q_L)\to1`$.
For odd $`m<an`$, $`l=(q_L-m)/2`$, $`g=(q_L+m)/2`$, the two middle doubling tests give $`B(m)+B(l)\ge[m]+[2l]+[2g]+[l]+[g]-2\ge[m]`$ up to negligible exceptions.
Those indices are disjoint and avoid the even prefix through $`Tbn\le n/2`$. There $`B(v)\ge[v][q_L+v]`$. Ignoring noncoprimes costs $`o(n)`$ and fullness yields

```math
\sum_{2\nmid m,\ m<Abn}[m]+\sum_{2\mid v,\ v<Tbn}[v]1_U(q_L+v)\le Abn/2+o(n).\tag{L}
```

7. **Chains.** Divide both inequalities by $`bn`$ and subtract their bounds, calling the differences $`L,R`$. Index chains by odd core $`m`$, $`x=m/(bn)\in(0,1)`$ with measure $`dx/2`$, bits $`v_j=[2^jm]`$. Define $`k`$ by $`2^{-k-1}<x<2^{-k}`$, $`d=1_{x<T2^{-k-1}}`$, $`e=1_{x<A}`$. Ignore null endpoints.
Put $`H_j=1_U(q_L+2^jm)`$, $`P=1_U(q_R-2^{k+1}m)`$. For $`w>0`$ the integrand of $`L+wR`$ before subtracting $`(A+w(1-r))/2`$ is

```math
e v_0+\sum_{j=1}^{k+d}H_jv_j+w\left(\sum_{j=1}^k v_j+1_{k\ge1}dP(1-v_k)\right).\tag{1}
```

Adjacent bits sum to at least one by the low doubling test since the smaller input is at most $`Tbn/2\le n/4`$. Each finite cell incurs only $`o(n)`$ exceptions. Discarding chains $`k\ge20`$ gives a lower bound.

8. **Marginal minimum.** Without conditioning, $`H_j,P`$ have mean $`r`$. For each fixed prime the two endpoints are eventually units since their totient losses vanish. If $`3\in S`$, normalize $`q_L`$ to 1 modulo 3 by common unit scaling of marks and fix $`s=q_R/q_L\bmod3`$. Average over the three normalized core digits.
The conditional means are $`3r/2`$ when $`1+2^jm`$ or respectively $`s-2^{k+1}m`$ is nonzero modulo 3, and zero otherwise. All such statements follow by CRT on the core, with omitted tails bounded by $`\sum_{p\in S,p>M}1/p`$ times a fixed cell constant.
Replace $`r`$ by $`r_0=20/33`$ for lower bounds and denote the resulting means by $`h_j,p`$. On each cell take bit averages $`z_j`$ and replace the two products by $`(z_j+h_j-1)_+`$ and $`(p-z_k)_+`$ respectively. Keep $`z_{j-1}+z_j\ge1`$.
The cell estimates are limiting ones, obtained by passing to a subsequence of the finitely many averages. Minimize by path recursion over $`\{0,1-u,u,1\}`$ with $`u=r_0`$ or $`3r_0/2`$ conditionally. Indeed split at the kinks. A vertex on each linear cell has every component of tight adjacency edges anchored at a box endpoint, else alternating perturbations are possible. Start with $`e z_0`$ and at each next state add the local cost to the minimum compatible predecessor.

9. **Correlation improvement.** Write $`\theta=\prod_{p\in S}(1-2/p)`$. Consecutive $`H`$'s have joint mean $`\theta`$, and $`P,H_j`$ have joint mean at least $`\theta`$. Write $`\chi=\mathbb E H_1H_3`$.
If $`3\in S`$ then $`\theta\ge r-1/3`$ by a union bound off 3, and $`\chi\le3r^2/2`$ since only the roots at 3 coincide. Otherwise $`\chi\le r^2`$ and $`\theta\ge4r^2/5`$ since $`\sum_{p\ge5}(p-1)^{-2}\le1/16+1/8`$ over primes.
For $`w\ge2`$ use the larger of Step 8 after averaging and these unconditional lower bounds for (1), evaluated at $`r_0`$ using the preceding estimates (each resulting expression is increasing).
* $`k=d=1`$: $`wr+\theta+e(1-r)`$ from $`wP+H_1H_2+e(1-P)`$.
* $`(k,d,e)=(2,1,1)`$: $`w+2r+\theta-\chi`$ from $`w+PH_2+\max(H_1,H_3)`$.
* $`(k,d,e)=(4,0,1)`$: $`2w+r+\theta`$ from $`2w+H_1+H_3H_4`$.
The integer pointwise comparisons are exhausted in verify_phase2.py at weights 2 and 3. The right-count coefficient minus that of each bound is nonnegative by the same binary tests, so the comparisons persist for larger weights.

10. **Certificate.** For $`A\in[0,1/8]`$ take $`w=1`$. Next take $`w=2`$ up to $`11/40`$ if retaining 3, otherwise $`1/4`$, then $`w=3`$ through $`3/10`$.
Cell lengths are affine between the cuts $`2^{-i},1/(2^i-1)`$ for $`1\le i\le20`$ and weight boundaries. The 125 endpoint checks with $`k<20`$ give

```math
L+wR\ge194467/2768240640-o(1)>0,
```

contradicting Steps 4 and 6. THM_CASE2_ALL_HEIGHT proves Step 1.

11. **Exact scalar barrier, scope.** Retain Steps 4–8 with unconditioned means alone, all $`k`$, continuous $`z_j`$, and only adjacent inequalities and the two resulting budgets. Allow $`0<A\le1`$. Its feasibility ceiling in $`r`$ for every $`2<C\le9/4`$ is

```math
r_c=(\sqrt{5065}-37)/56.
```

This scale-independent relaxation has the same ceiling as $`C\downarrow2`$ and does not decide the threshold for the full frame system. For $`r\ge r_c`$ Step 5 still applies by $`z_k+(r-z_k)_+\ge r`$, giving $`A<1/3`$. For $`A\le1/5`$ use $`r=61/100`$, weights 1 then 2 split at $`1/8`$, and the truncated scalar recursion, obtaining gap at least $`4182443/1048576000`$.

12. **Scalar formulas.** For $`1/5\le A\le1/3`$ write $`G_w=\min(L+wR)`$ in this relaxation. Exact summation gives

```math
24G_2=32r-19+(8r-7)A,\qquad96G_3=175r-107+(49r-29)A,\qquad2G_{5/2}=G_2+G_3.
```

Indeed each minimum is affine on $`1/2\le r\le1`$. It is convex by interpolation of feasible averages and joint convexity of the costs, and concave as the minimum over fixed grid patterns from Step 8, affine in $`r`$ with compatibility unchanged in the interior. Continuity includes the endpoints.
The verifier checks $`r=1/2,1`$ at width endpoints and the sole interior cut $`1/4`$. For $`k\ge8`$, $`e=1`$ and the state vector before the terminal transition repeats after two steps up to a common additive increment $`c`$, checked at $`k=8,9`$ and propagated by translation invariance. The two parity tails have geometric weight ratio $`1/4`$, hence cost $`4G/3+4c/9`$ per starting weight for starting path cost $`G`$.
At $`r=11/18`$ the two affine bounds combined with weights $`(17,152)/169`$ give $`11/6084`$ by oracle.verify_lp_dual_exact.

13. **Sharpness.** At $`r_c`$ both affine bounds vanish at $`A=(32r_c-19)/(7-8r_c)\in(1/5,1/4)`$ by $`28r_c^2+37r_c-33=0`$. Their opposite slopes exclude every width for larger $`r`$ by monotonicity and strict increase at fixed width.
Choose a minimizing grid pattern for weight $`5/2`$ on each cell. Both weighted costs at 2 and 3 must then equal zero, hence $`L=R=0`$. The same averages work for every smaller density. For $`r\le1/2`$ the constant half chain also works.

14. **Mixed-prime stress test.** Even keeping exact indicators in (1), $`S=\{3,5\}`$, $`A=1/3`$, $`q_L=q_R=1\bmod15`$ survives these two budgets. For each cell $`k<12`$ and core mod 15 choose the lexicographic minimum of (twice left plus thrice right, left, right) among binary chains satisfying adjacency. Fill all longer chains and unused bits by ones.
The tail costs before the factor $`1/2`$ are at most $`(15,13)/4096`$ by summing $`(k+2,k)2^{-k-1}`$. Replay gives $`L\le-69/2048`$, $`R\le-2059/368640`$. These witnesses concern only the stated budgets at all height scales, without any assertion of full-frame feasibility or realizability.

15. **One-sided strengthening, no $`S`$ needed** [Steps 2–5, THM_TWO_SIDED_NEAR_UNIT_SAT]. In every actual Case 1 profile at the stated heights there exist $`0<c<C-2`$ and $`\eta>0`$ such that on $`(2,2+c)`$ the odd mean averaged over the interval is strictly below $`2/3`$, yet $`\rho>1-\eta`$ is full.
Indeed let $`b`$ be the supremum of such right widths requiring only fullness at *some* positive near-unit threshold. It is positive by initial saturation and at most $`C-2`$. Extract $`q_R`$ with $`q_R/n\to2+b`$ from either side and the two estimates of Step 2. For every neighborhood and every threshold a slightly larger width fails, while each strictly shorter width is full at a possibly smaller threshold. Tightening both before extraction confines positive missing mass to the neighborhood.
Use the telescope of Step 4 without replacing the prefix reflection count by its $`U`$ estimate. Write $`F_o`$ for conditional density on odds. For any $`0<\gamma<b`$, it gives

```math
\sum_{2\mid v,\ v\le bn}[v]+\sum_{2\mid h,\ bn/2<h<(b+\gamma)n/2}(1-[h])[q_R-2h]\le \tfrac n2\int_2^{2+b}(1-F_o)+o(n).
```

The first sum pays $`bn/6-o(n)`$ by Step 5. Additionally take $`h=2\bmod4`$ in the second range, disjoint from those pairs. Combining their two contributions pays at least $`[q_R-2h]`$.
Choose $`\gamma`$ inside the initial left near-unit width. The reflected labels run through one entire odd class modulo eight in $`(2-\gamma,2)`$ up to negligible endpoints. Each such class has positive near-unit mass by CRT and the mean tail, hence positive selected mass by initial saturation and weak convergence on the whole class.
Thus $`\int_2^{2+b} F_o<2b/3`$. Shorten to $`c<b`$ preserving strictness and use the defining fullness there. This gives a right interval with more than one third of its odd labels missing, all sufficiently rough omissions negligible by Phase 1 Step 4.

16. **Consequence.** For $`r\ge2/3`$ the local test of Step 1 is needed only on $`(2,C)`$. Indeed the prefix from Step 15 has positive odd missing mass avoiding $`S`$, contradicting the test. In particular the full $`\mathbb Z_2\times\mathbb Z_3`$ assumption need only hold on odd positions above 2. All even labels and every label below 2 may have unrestricted profinite dependence.
The exact arithmetic replay includes 15,094 outward-lift cases, the four heights $`9/4,17/8,33/16,201/100`$, and residue densities for 12, 24, 36, 72, 120. The mixed example in Step 14 concerns contact budgets only. No unconditional grid conclusion is claimed.
