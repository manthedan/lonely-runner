# Wave 28B — coprime contact and sparse exceptional primes (PROVED_UNAUDITED)

1. **Scope.** Throughout take actual almost-covers at $`C=9/4`$ with $`|V_n|\le n+o(n)`$, $`p_n\to0`$, and weak limit $`f`$ as in THM_HIDDEN_HOLES.
Write $`J=(7/4,9/4)`$, $`K=(2-5/24,2+5/24)`$, $`J^+=(2,9/4)`$. Ignore individual endpoints.
Let $`S`$ be any set of primes $`\ge5`$ with $`r=\prod_{p\in S}(1-1/p)\ge4/5`$.
Use $`U`$ for marks avoiding $`S`$ and $`\rho_*`$ for the totient product outside $`S`$, including 2. Unstarred $`\rho`$ uses all primes.
Missing mass means integral of $`1-f`$ on the specified positions and marks. Full means $`f=1`$ almost everywhere there.

2. **Claims.**
* In Case 1, for every such $`S`$ at least one of these tests fails on some open subinterval $`I`$ (Steps 8–17).
  * On $`J`$, positive odd missing mass in $`U`$ on $`I`$ implies positive missing mass there with $`\rho>1-\eta`$ for every $`\eta>0`$.
  * On $`K`$, positive odd missing mass on $`I`$ implies positive missing mass there with $`\rho_*>1-\eta`$ for every $`\eta>0`$.
* Even without Case 1, fullness on $`(5/4,9/4)`$ for odd marks in $`U`$ prime to 3 is impossible (Steps 15–18).
Thus odd fibers on $`J`$ depending only on 2 and $`S`$ suffice for grid stability. No condition is needed on even labels or off $`J`$.
Indeed the tests then follow by independence and positive probability of arbitrarily small outside loss (exclude finitely many primes and use the mean tail).
Apply THM_CASE2_ALL_HEIGHT along the limit. This includes every single $`p\ge5`$ together with the entire 2-adic factor.
The last claim excludes the proposed long unit strips for moduli 12, 20, 28, 60 and 120. Arbitrary 3-dependent holes remain open.

3. **Integer tests** [THM_HIDDEN_HOLES Steps 4–7, THM_RIGHT_CONTACT Step 7]. Write speeds in units of $`n`$ in interval conditions.
Except for $`o(n)`$ inputs, $`m<3/8`$ implies $`m`$ or $`2m`$ selected (use denominators in $`(9/4+2m,3)`$).
Also almost every input below 1 has a selected multiple. On compact subintervals a missing input with no selected multiple clears at every reduced fraction with that denominator by a fixed margin times $`1/n`$.
Use intervals of radius $`\gg n^{-2}`$, bounded overlap and discard the small-totient tail as in THM_HIDDEN_HOLES Step 7. Exhaust open ranges.
In particular $`3/4<m<1`$ forces $`m`$ or $`2m`$. Counts of exceptions remain negligible under any fixed nonconstant affine substitutions here.

4. **Extracting a denominator.** At a boundary approached by positive missing mass at arbitrarily small specified loss, choose omitted odd $`q`$, $`q/n\to y\in\overline J`$, $`J_q=o(n)`$ and loss tending to zero. At a one-sided boundary choose the candidates strictly on that side. Each $`q`$ has no selected multiple since $`2q>9n/4`$.
Use Step 3's references and $`\sum J_q=o(n^2)`$, first at fixed positive candidate density, then diagonalize.
For transfer of a strict product threshold first tighten it slightly retaining positive mass, truncate through $`P`$, and bound mean tail loss by $`O(1/P)`$ by counting multiples.
Conversely fullness transfers with any slightly stricter threshold by the closed-set upper bound for missing measures. Avoidance of $`S`$ transfers in both directions by truncation since $`\sum_{p\in S}1/p<\infty`$.
Pass to subsequences fixing every prime's divisibility of $`q`$ in the limit. Put $`u=\lim\varphi(q)/q`$ and $`M=\lim n^{-1}\#\{v\in V_n:(v,q)=1\}`$.

5. **Complement budget.** If odd marks are full on $`(2-h,2+h)`$, $`0\le h\le5/24`$, then

```math
M-u\le(1-u)(3/8-2h/3).
```

Among inputs sharing a prime with $`q`$, density $`1-u`$ independently of fixed binary classes by inclusion-exclusion with error $`O(2^{\omega(q)})=o(n)`$, count the following disjoint costs, normalized by this density.
Low inputs below $`3/8`$ of even 2-valuation give $`1/4`$ by disjoint doubling pairs. Inputs in $`(3/4,1)`$ give $`1/4`$ more by doubling.
Odd inputs in $`(1/2,3/4)`$ give $`1/8`$ by multiples 1 through 4. Their four images are mutually disjoint and miss the preceding costs (the low outputs above $`1/2`$ and middle doubles are even).
All outputs still share a prime. The full odd strip costs $`h`$, overlapping only the third image of these last inputs, on a preimage of odd density-length $`h/3`$ at most.
Subtract this lower bound from the total cap. The argument also works for $`u=1`$ without division.

6. **Coprime contact** [THM_RIGHT_CONTACT Steps 2–6]. Count only $`0<v<q/2`$ prime to $`q`$. Write $`z(v)`$ for signed multiplicity modulo $`q`$, $`a=1_{z=0}`$, $`B(v)=(z(v)-1)_+`$.
For $`q<2n`$, $`z\ge1`$ except $`o(n)`$ times by zero shift, since $`q`$ has no selected multiple. Hence $`M-u=u(y/2-1)+\lim n^{-1}\sum B`$.
For $`q=2n+D>2n`$, $`D<n/4`$, write $`R(v)=B(v)-a(v/2)`$ with modular division. Doubling permutes coprime pairs up to sign, so $`\sum R=\#V_{\mathrm{coprime}}-\varphi(q)/2`$.
By the cited classification, outside $`o(n)`$ exceptions each negative $`R`$ costs one. It comes from $`a(j)=1`$, $`0<j<q/2`$, at the index $`\pm2j`$, with either $`j\le D`$, or $`0<b=q-2j\le D`$ odd and selected. The ternary alternative vanishes since $`3(n-D)>9n/4`$.
The odd $`j\le D`$ costs and the latter $`b`$ costs use distinct coprime odd integers up to $`D`$, hence cost at most $`uD/2+o(n)`$, cancelling the offset from $`\varphi(q)/2`$.
Every remaining negative needs even coprime $`j\le D`$ with $`q-j`$ missing. Thus $`M-u`$ bounds from above any retained positive $`R`$ sum divided by $`n`$, less this last count divided by $`n`$, up to $`o(1)`$.

7. **Gains at even indices.** At any coprime even $`v<q/2`$ with $`v/n\le1/2`$, two selected reflections $`q\pm v`$ give a gain of one in $`B`$ or $`R`$: if $`a(v/2)=1`$ then $`v`$ is selected by Step 3. Ignore $`o(n)`$ exceptions.
When $`4\mid v`$, a selected $`v`$ with one selected reflection gives a further unit (also when both reflections occur), provided in the right case $`q-v/2`$ is selected, so $`a(v/2)=0`$.
We never retain an unpaid $`B`$ in the right case.

8. **Right edge for $`U`$.** Assume Case 1 and the first test in Step 2. THM_TWO_SIDED_NEAR_UNIT_SAT and the first test give two initial widths of odd fullness in $`U`$ about 2.
If the right width ends at $`2+d`$, $`0<d<1/4`$, take Step 4 with $`u=1`$ there by the first test.
Use THM_RIGHT_CONTACT (1) with $`L=D`$. Missing odd reflections cost at most $`(1-r)D/2+o(n)`$ since $`q-v`$ ranges over odd labels in the full $`U`$ interval. No ternary cost occurs.
But selected even speeds through $`D`$ number at least $`D/6-o(n)`$ by Step 3 applied below $`D/2`$ to inputs of odd 2-valuation (density $`1/3`$, disjoint pairs). This exceeds $`D/10+o(n)`$. Thus all of $`J^+`$ is full on odd $`U`$.

9. **Residue bookkeeping.** In Steps 10–13 take Step 4 with outside loss tending to zero. Then the limiting prime divisors form $`D_0\subset S`$ and $`u=\prod_{p\in D_0}(1-1/p)\ge r`$ by summability.
Among inputs coprime to $`q`$ in any fixed binary class, each $`q\pm kv`$ for $`k=1,2,1/2`$ (when integral) avoids $`D_0`$ asymptotically and fails $`U`$ with proportion
$`t=1-r/u`$. Indeed truncate $`S`$, use CRT since each coefficient is a unit there, and bound tails by summability and the outside loss of $`q`$.
This applies on every fixed real interval and for unions of valuations by truncation. Use the union bound for simultaneous requirements.

10. **Left cancellation.** Put $`y=2-d`$, $`0\le d\le1/4`$, $`T=1/4+d`$. Suppose odd $`U`$ is full from $`y`$ to $`9/4`$.
For each odd coprime $`0<b<2n-q`$ put $`l=(q-b)/2`$, $`g=(q+b)/2`$. Both are in the middle doubling range up to negligible endpoints, and coprime to $`q`$.
Writing $`[v]`$ for selection, we have

```math
B(b)+B(l)\ge [b]+[2l]+[2g]-1+[l]+[g]-1\ge[b].
```

Also $`B(2b)\ge[2b][q+2b]`$. Consequently these three indices together pay one by Step 3 whenever $`q+2b`$ is selected. These indices are disjoint across $`b`$: the middle indices start at scale $`3/4`$, and $`2b=2\bmod4`$.
Since $`2d\le T`$, the loss from the budget $`ud/2`$ of Step 6 is at most $`utd/2`$ by Step 9.

11. **Left gains.** For $`m/n<T/2`$ with even valuation $`\nu_2(m)\ge2`$ and $`(m,q)=1`$, both $`q+m,q+2m`$ are selected except for proportion at most $`2t+o(1)`$.
The pairs $`m,2m`$ are disjoint, consist of multiples of four and avoid Step 10. By Step 3 at least one member is selected. Hence the gain divided by $`un`$ is at least $`(1-2t)T/12-o(1)`$ since these valuations have density $`1/6`$.
At the first left departure of odd $`U`$ inside $`J`$, use the first test so $`u=1`$ and $`t\le1/5`$. Steps 5, 6 and 10 give

```math
0\ge M-1\ge (1-2t)T/12-td/2\ge (1/4-d)/20>0.
```

Thus odd $`U`$ is full throughout $`J`$ using only the first test.

12. **Central departure.** Assume also the second test. Let $`d`$ be the maximal symmetric full width on **all odd** marks capped at $`5/24`$. If smaller, take Step 4 at one boundary $`2\pm d`$ using the second test. If $`d=0`$ approach on one fixed side.
Set $`w=1/4-d`$, $`T=1/4+d`$. For even coprime $`v/n<w`$ the two reflections are selected apart from proportion $`\le2t+o(1)`$. This gives $`(1-2t)w/2`$ by Step 7 in units of $`un`$.
On the left this adds to Step 11: for $`v=2b`$ use $`B(2b)\ge[2b][q+2b]+[q+2b][q-2b]`$, and for multiples of four use the corresponding sum.
On the right take the same $`m`$ as Step 11, now requiring $`q-m/2,q-m,q-2m`$ selected. All positions lie in $`J`$ up to negligible endpoints. Hence Step 7 gives an additional $`(1-3t)T/12`$.
The remaining right negative cost in Step 6 is at most $`td/2`$ in these units since $`q-j`$ is in the full odd $`U`$ range except for the mark restriction.

13. **Comparison.** Steps 5 and 10–12 give, with $`x=1/u\in[1,5/4]`$,

```math
(x-1)(3/8-2d/3)\ge (M-u)/u\ge (1-2t)w/2+(1-3t)T/12-td/2.
```

Replace $`t`$ by its upper bound $`1-4x/5`$. The right minus left is bilinear, positive at three corners of $`[1,5/4]\times[0,5/24]`$ and zero only at $`(5/4,5/24)`$ by corner interpolation. Impossible. Thus odd marks are full on $`K`$.

14. **What is excluded.** The first test can fail only on a region with genuine omissions avoiding $`S`$ but no sufficiently rough omissions. Failure of the second requires omissions with a fixed loss outside $`S`$ and zero missing mass at smaller outside loss on that interval.
Either failure yields positive missing mass divisible by some fixed odd prime outside $`S`$ by truncation. One may restrict to a dyadic subinterval and odd class modulo four retaining positive mass, then transfer as in Step 4.
Unlike simply counting multiples of another prime, the first branch avoids $`S`$ and the second excludes even rough cofactors after removing every $`S`$-factor.

15. **Dual rows** [THM_BINARY_CONTACT Steps 8–10, THM_HIDDEN_HOLES Steps 9–11]. Use 54 bins of width $`1/24`$, with variables the bin averages for valuations $`0,1,2,3,\ge4`$ at 2 and unit/divisible at 3. Costs per bin are $`(8,4,2,1,1)\otimes(2,1)/48`$ before division by 24.
Integrate in $`0<t<1`$. Each signed image with endpoints $`l/24,h/24`$ contributes each traversed bin with weight $`1/|h-l|`$, reflecting negative index $`v`$ to $`-1-v`$. In verify.py each line gives type, bin $`i`$, parameters, residues $`a,b,r,s`$ (here $`r`$ is a digit), optional pivot and integer weight scaled by $`10^7`$.
* Q uses parameter $`k`$ and pure multiples through $`k`$ at $`x=(i+t)/24`$, $`0<t<1`$, choosing denominator between $`\max(k,9/4+kx)`$ and $`k+1`$.
* D uses phase numerator and denominator, retaining $`(j,-l)`$ for $`1\le j\le\lfloor53/i\rfloor`$, $`|j\beta-l|<(i+1)/24`$. Use the cited vertical limit. Equality at the outer bin edge is unnecessary.
* L uses $`q=(i+t)/24`$, input $`(h+st)/24`$ with parameters $`h,s`$ and slope $`\pm4,\pm5`$ (independent of the digit $`s`$). Same lists as the cited L rows, now for $`1<q<2`$ or $`9/4<q<3`$. All slopes are nonzero.
These are enlargements by nonnegative terms. THM_ALL_RAYS applies before enlargement. The translation limits use bounded densities and $`L^1`$ continuity as in the cited steps.

16. **Marks.** Rotate the two independent mod-4 lifts by a common random unit, reading valuation probabilities modulo 16. At 3 condition the pair $`(X,Y)`$ by $`-sX+rY`$ a unit.
For $`(j,k)`$ with gcd $`g`$, the output at 2 before rotation is uniform on $`ja+kb+4g\mathbb Z_2`$. At 3 the primitive output is Haar if $`(jr+ks)/g`$ is nonzero mod 3 and unit Haar otherwise.
The verifier checks $`4\cdot2^{\nu_2(g)}\mid16`$ and that the only other multiplier factor allowed is 3 to exponent one with Haar primitive output. Thus these are exact bin marginals.
Use unrestricted higher primes by THM_HIDDEN_HOLES Step 9 (the determinant bound still holds at lower height).

17. **First certificate.** By Steps 11 and 13 both odd variables are at least $`4/5`$ on bins 42–53 by independence, and one on 43–52.
With these lower bounds and box upper bounds, 45 Q, 51 D and 98 L rows yield

```math
\int f\ge16955622167/16800000000>1.
```

This contradicts the cap, proving the two-test obstruction.

18. **Long-strip certificate.** Split each variable into two laws at $`S`$: $`A`$ is Haar conditioned on $`U`$, $`B=5\,\mathrm{Haar}-4A`$ is a probability by $`r\ge4/5`$. Multiply costs by 4 and 1 respectively and divide by 120 instead of 24.
In each row use $`B`$ on one primitive ray and $`A`$ on all others. The pivot is the zero-based index of the **first occurrence** of the normalized pair in the list after deleting images disjoint from the height box. If no first occurrence matches, use all $`A`$.
There are at most four enlarged directions. At each actual strict frame their active subset has distinct projective directions at every $`p\ge5`$ by the determinant bound.
At $`S`$ sample the designated primitive output with law $`B`$ and a Haar companion in a unimodular basis conditioned to keep every other active ray a unit. This conditioning has uniformly positive probability by $`\prod_{p\in S}(1-3/p)>0`$ and gives primitive pairs (also require the companion a unit when the designated value is divisible).
The joint law is absolutely continuous by the uniform conditioning bound. All other active outputs have law $`A`$ by invariance under simultaneous multiplication by arbitrary local units. If no pivot is active, condition a Haar pair to make all active outputs units. Off $`S`$ above 3 use unused-direction tilts as in THM_ONE_PUNCTURE Step 7. All multipliers are units at $`S`$. Apply before enlargement and take the same line limits.
Under long-strip fullness the odd 3-unit $`A`$ variables are one on bins 30–53. The 82 Q, 90 D and 133 L rows give

```math
\int f\ge9215763607399/9072000000000>1.
```

19. **Quantitative form.** Write $`F_A`$ for the conditional odd 3-unit mean on $`U`$. Without fullness, each of the 24 forced-bin multipliers above is at most $`4/3`$ by exact replay. Replace each forced lower bound by its actual bin value.
Hence mass falls below the certified lower bound by at most $`(4/3)(24/120)\int_{5/4}^{9/4}(1-F_A)`$. The cap forces

```math
\int_{5/4}^{9/4}(1-F_A)\ge143763607399/2419200000000.
```

Both duals use nonnegative box multipliers for column excesses or deficits and oracle.verify_lp_dual_exact. Finite replay checks arithmetic, not the analytic limit arguments.
