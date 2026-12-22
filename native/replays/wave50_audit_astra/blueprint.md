# Independent audit of first-arrival laps

Step 1 [scope] The reference is `1b7a178d13410a979d1fc69bc22875cd33802ce0`. The source manifest names its ancestor `f0b26af7`. All five digests match.
Normalize distinct positive speeds by their minimum, so $`v_1=1`$, $`D=k+1`$, $`d=1/D`$ and the new time is measured in laps.
Use $`T=+\infty`$ for an empty good set. Otherwise the good set is closed away from zero and has a least point. No general existence theorem is assumed.

## Step 2 — `THM_W50O_GAP` — AUDITED

The first speed excludes $`(0,d)`$. At $`d`$ each fractional part is $`(v_i\bmod D)/D`$, proving the exact closed residue test.
If $`v_k\le k`$ all ratios already lie in $`[1,k]`$. For $`k=1`$ the first time is $`1/2`$. For $`k=2`$, ratios 2 and 4 give $`1/3`$, whereas 3 gives $`4/9`$.
For $`k\ge2`$, starts of good intervals for speed $`w`$ are spaced by $`1/w`$, each interval having length $`(1-2d)/w`$.
From the left endpoint of a closed good interval for $`v`$, wait less than $`1/w`$ for a start, allowing zero wait.
If $`w/v\ge 2k/(k-1)`$, then $`(1-2d)/v\ge(2-2d)/w`$. A whole interval fits, including equality. Nest from $`[d,1-d]`$ to get the upper bound $`k/D`$.

## Step 3 — `THM_W50O_LOWER` — AUDITED-WITH-REPAIR

Source section 2 Step 1 calls $`R_i>L_{i+1}`$ equivalent to overlap for consecutive open intervals $`(L_i,R_i)`$. This omits $`R_{i+1}>L_i`$ for a pair in reverse order.
The one-sided test still suffices for coverage. For $`0<t<R_{\mathrm{last}}`$ take the first right endpoint exceeding $`t`$. Its left endpoint is negative for the first arc, otherwise strictly below the preceding right endpoint, hence below $`t`$.
The new replay checks **both** inequalities. At $`\varepsilon=1/1000`$, sort all bad arcs by left endpoint and keep those extending the union from zero, requiring strict overlap.
For each adjacent pair verify both cross-products $`(Dm+1)v_j-(Dn-1)v_i`$ and its reverse, weak at zero and strict at the upper endpoint.
Positive ordered speeds and both overlaps persist for $`0<\varepsilon\le1/1000`$ by affinity. At the proposed last endpoint $`(Dm+1)/(Dv_i)`$, check for each $`j`$ the same integer $`n`$ at both ends of the parameter range in
$`(Dn+1)v_i\le(Dm+1)v_j\le(Dn+D-1)v_i`$. This proves attainment throughout.

- $`(1,9/4,33/10,9+\varepsilon)`$ has a seven-arc chain ending at $`31/(5(9+\varepsilon))\to31/45`$.
- $`(1,12/5,55/19+\varepsilon,19/5,5+\varepsilon)`$ has a fifteen-arc chain ending at $`(25/6)/(55/19+\varepsilon)\to95/66`$.

Rational parameters allow integer scaling. These are limiting lower bounds. Strict overlap at zero is unnecessary and no attainment of either supremum is inferred.
For each integer tuple in `DATA`, use original time $`t_* = \tau/v_1`$. Centers through $`\lfloor v_i t_*\rfloor+1`$ suffice for every bad arc meeting $`[0,t_*)`$.
The strict union reaches exactly $`t_*`$ and all endpoint residues pass. The two extra integer samples give $`620000/900001`$ and $`1187500/825003`$.

| $`k`$ | 7 | 8 | 9 | 10 | 11 | 12 | 14 | 16 |
|---|---|---|---|---|---|---|---|---|
| $`\tau`$ | 11125/7439 | 56875/41787 | 5050/3077 | 277500/170357 | 10625/6486 | 236000/161681 | 728/543 | 410000/301597 |
| Extending arcs | 31 | 37 | 46 | 52 | 75 | 85 | 109 | 115 |

The largest tabulated value comes from $`(2000,4596,5642,6479,8056,10239,12308,15043,18006)`$ with $`t_*=101/123080`$ and $`12308t_*=101/10`$.

## Step 4 [uses THM_W50O_LOWER] — `THM_W50O_FOUR` — AUDITED

Write $`(1,x,y,z)`$, $`B=31/45`$. On length $`\ell`$, whole periods plus a remainder cost at most $`2\ell/5+2/(5v)`$ in bad measure for speed $`v`$.
Thus $`\ell>4/y`$ defeats both faster speeds. A closed interval of length $`2/(5z)`$ alone defeats $`z`$ since its bad components are open.
For $`x>20`$, the window $`[1/5,B]`$ has length $`22/45>8/(5x)`$, enough for one period plus a complete good interval of length $`3/(5x)`$.
If $`y>20x/3`$, that length exceeds $`4/y`$. Equality in the ratio stays outside this argument. Sharpness for $`x\le20`$ follows from Step 3.

Step 5 [source partition] In $`u=5t`$ units, `window` intersects closed bands $`[5n+1,5n+4]`$ after division by speeds, using the smallest speed at the left and largest at the right.
Ignoring isolated points can only weaken pruning. For width $`L`$ the tests are $`Ly>20`$ and $`Lz\ge2`$. The floor-plus-one cutoffs overshoot both, and lower bounds on $`y,z`$ follow from ordering.
Bisections share endpoints. An unsuccessful subtree causes subdivision of the entire parent in the first two variables.
For speed bounds $`[l,h]`$ and $`[p,q]`$ in grid units, `moving` uses $`9c\,\mathrm{SC}\le31l`$ and $`n=\lfloor(cp/h-1)/5\rfloor`$.
Then $`5n+1\le cp/h`$ and $`cq/l\le5n+4`$ suffice for the whole box. The contact speed itself has $`c\equiv1\pmod5`$.

Step 6 [source ratio tree] With code indices starting at zero, $`U_{ij}`$ bounds $`v_j/v_i`$ from above. Every product used by `close` follows by transitivity.
For $`u=c/v_i`$, `children` first covers $`v_i<9c/31`$ and restricts the rest to $`v_i\ge9c/31`$. Taking closures adds points harmlessly.
For each other speed let $`a=1/U_{ji}, b=U_{ij}`$. A bad band must satisfy $`5n+1>ca`$ and $`5n-1<cb`$.
Starting at $`\lfloor(ca+1)/5\rfloor`$ skips only indices with $`5n+1\le ca`$. The loop checks both strict tests and omits the negative lower cutoff at zero.
Equality at a bad endpoint is good. With $`i=0`$ only $`c=1`$ is tried and lateness is impossible.
The strict candidate cutoff in `ratio_tree` can omit a useful contact but cannot certify success. Exhaustion or hitting the cap returns failure. Removing a used contact only reduces future choices.
Every selected split pushes **all** returned children. `size` affects order only. The source replay visited 34075 planar boxes, 65571 last-speed boxes and 1279 ratio nodes.
A separate diagnostic compared all 11888 candidate child lists (16228 children) with enumeration from index zero and incremental bound updates. They agreed.

Step 7 [source discarded faces] A rejected pair has $`U_{ij}U_{ji}\le1`$, so either feasibility is impossible or the ratio is fixed on a proper plane, including when one speed is fixed to one.
Only finitely many such planes occur in the terminating replay. Their complement is dense in $`1<x\le20,\ x<y<z`$, also at $`x=20`$ by approaching from below.
The success set is relatively closed by compactness of $`[1/5,B]`$ and continuity of distance to the integers. Thus no discarded face can contain an exceptional speed set.

Step 8 [independent proof] The new verifier avoids discarding faces. It uses speed ticks $`1/S`$ and $`u`$ ticks $`1/H`$, where $`S=2^{20}`$ and $`H=9\cdot2^{28}`$.
Cover $`[1,20]`$ by 152 closed eighths. Round common good intervals inward. For longest tick width $`w`$, keep $`Sy\le\lfloor20SH/w\rfloor+1`$ by Step 4.
Bisect the wider speed range as needed. For **every** common interval $`[s,e]/H`$ of the first three, failure requires a single open bad component of $`z`$ containing it.
Thus $`Sz<2SH/(e-s)`$ and $`(5n-1)SH/s<Sz<(5n+1)SH/e`$ for some integer $`n`$.
For $`l<Sz<h`$ all possible indices lie between $`\lfloor ls/(5SH)\rfloor`$ and $`\lfloor(he+SH)/(5SH)\rfloor`$. Round outward and intersect these unions. Initially $`Sz>Sy`$ strictly.

Step 9 [independent terminal test] Enlarge each surviving box one tick in every direction, then impose strict speed order. All off-diagonal bounds are strict.
For an added bound $`v_j<qv_i`$, a reverse bound with $`qU_{ji}\le1`$ contradicts positivity. Otherwise $`U_{pi}qU_{jr}`$ is a valid additional bound for $`v_r/v_p`$.
Start at $`u=1`$. At each reached $`u=c/v_i`$ verify $`9cU_{i0}\le31`$. Failure of this contact needs $`5m-1<cv_j/v_i<5m+1`$ for another runner.
Here $`m\ge1`$ since $`u\ge1`$, and $`m\le\lfloor(cU_{ij}+1)/5\rfloor`$. Branch on every such blocker and advance strictly to $`(5m+1)/v_j`$.
A counterexample would always supply another child. The stack empties after 18666 planar boxes, 180 enlarged boxes and 1104 chain nodes, ruling this out.

## Step 10 [uses THM_W44C_PEAK, THM_W44C_LAPS] — `BARRIER_W50O_CONSECUTIVE` — AUDITED

For $`D\ge3`$, feasibility of the base forces $`0,t,\ldots,(D-1)t`$ to form a regular polygon by pairwise separation. Exactly the units $`r`$ give peaks $`r/D`$ modulo one.
The units 1 and $`D-1`$ exist, and $`D/2`$ is never a unit. Reflect the largest unit below half to get $`h`$. For $`D=3,4,6,10,12`$ this gives $`2,3,5,7,7`$, skipping nonunits.
For $`c=r^{-1}\bmod D`$, the rising and falling contacts are $`c,f=D-c`$. In $`s=qt`$ near $`p=r/D`$, the constraints are
$`p/(1+e_c/(cq))\le s\le p/(1+e_f/(fq))`$. Other speeds have slack. For fixed real offsets, order and denominator positivity hold eventually regardless of signs.
Blocking requires $`e_f/f>e_c/c`$. Reflection reverses the test, and ties preserve both peaks. Hence $`\limsup\tau\le h/D<1`$ since laps equal $`(1+e_1/q)s`$.
Put offset one on lower-half fallers and zero elsewhere. Mirror pairs use disjoint contacts, killing every lower peak and retaining the first upper one.
Any earlier subsequential limit must be a feasible base peak by continuity, contradicting local exclusion. This attains the limiting ceiling. The one-lap exclusion is eventual for each fixed perturbation, with no uniform small-$`q`$ claim.

The stronger pointwise reading is false. For $`D=5`$, $`q\ge20`$ take $`(q+1,2q,3q-1,4q+8)`$. Bad arcs in one-based (speed index, center) order
$`(1,0),(4,1),(3,1),(2,1)`$ overlap strictly because $`4(q+1)<4q+8`$, $`4(4q+8)<6(3q-1)`$ and $`4(3q-1)<12q`$.
At $`t=3/(5q)`$ the fractional parts are $`3/5+3/(5q),1/5,4/5-3/(5q),2/5+24/(5q)`$, all good. Thus $`\tau=3(q+1)/(5q)>h/D=3/5`$ for arbitrarily large $`q`$.

## Step 11 — Scope and dependencies

- `OPEN_W50O_GROWTH` — OPEN. `THM_W50O_LOWER` supplies finite examples and `BARRIER_W50O_CONSECUTIVE` limits a single construction. Neither settles growth. The historical search lacks a replay and provides no upper bound.
- `OPEN_W50O_FOURTAIL` — OPEN in this bundle. For $`x>20, y\le20x/3`$ the window spans more than $`20\cdot22/45`$ laps of $`x`$. Translating its start introduces phases, so the proposed uniform three-speed result would suffice. It is unproved here.
- The tail implication uses `THM_W50O_FOUR` and explicitly `THM_W50O_LOWER` for integer sharpness. Gap and lower bounds are elementary independent proofs. Historical numerical comparisons are arithmetic only.
- The source uses only fractions and integers. All ten division sites have a fraction operand, including reciprocals of ratio bounds and division by positive window lengths. No floating math calls occur. The independent replay uses no true division operator.
