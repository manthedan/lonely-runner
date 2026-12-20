# THM_SMOOTH_FLOW

[THM_SMOOTH_FLOW](../claims.jsonl) · AI-assisted proof for independent review.

Step 1 [uses OBJ_DIVISOR_FLOW, OBJ_SHARED_PREFIX]. Use [Divisor Flow](THM_DIVISOR_FLOW.md) Steps 1–2, replacing $`VP\le U^2 N^{-\delta}`$ by

```math
V\le U^2 N^{-\delta},\qquad
p\mid d,\ p\text{ prime}\quad\Longrightarrow\quad p\le N^{\delta/1000}
\tag{1}
```

on the chosen branches. Then its same conclusion holds: $`\gtrsim R^2`$ branches have a common direction mod $`e\asymp_* L=P/R`$ containing $`\gtrsim U`$ points, with $`e\mid d`$ for every such branch. Only the **labels of the branches** must be smooth; the primitive points are unrestricted.

Step 2 [uses THM_DIVISOR_FLOW]. Repeat Steps 3–6 there, dividing out a maximal common modulus on extraction and supposing $`[L]>0`$ after renaming. Those steps require no bound on $`VP`$. In particular (1) there excludes $`n_a\gtrsim U`$ at any positive-exponent divisor of the retained branches. In base-$`N`$ limiting exponents put $`u=[U]`$, $`v=[V]`$, so $`v\le2u-\delta`$ and $`[P]\le u-\delta`$ even after renaming.

Step 3 [uses Step 2]. Put $`\lambda_0=\min([L]/2,\delta/100)`$. Minimize $`[D]`$ among subsequences with $`\gtrsim R^2`$ branches admitting a divisor $`d_0\sim D`$ with $`[G(d_0,j\bmod d_0)]\ge\lambda_0`$, with $`G(a,c)=a n_a(c)/U`$. Use common dyadic bands and diagonal selection as there. We may require for each fixed $`\eta>0`$

```math
a\mid d_0,\quad a\le D N^{-\eta}
  \quad\Longrightarrow\quad G(a,j\bmod a)\le N^{\lambda_0-\kappa(\eta)} \tag{2}
```

for some $`\kappa(\eta)>0`$, since failure retaining the same order of branches would reduce $`[D]`$. Let $`\lambda\ge\lambda_0`$ be the common limiting exponent of the selected gains. Then $`\lambda\le\lambda_0+2\delta/1000`$: if $`[D]>2\delta/1000`$, remove factors until their product first reaches $`N^{\delta/1000}`$. By (1) the product is at most $`N^{2\delta/1000}`$, while the remaining divisor has count at least the original count. Use (2). Smaller $`[D]`$ gives the bound directly.

Step 4 [uses Steps 2–3, THM_DIVISOR_FLOW]. Write the selected counts as $`\asymp_* U/B`$, $`[B]=[D]-\lambda>0`$ by Step 2. As in Divisor Flow Step 7 this gives $`\asymp_* B^2`$ distinct directions at moduli $`\sim D`$. Use $`(d,j)`$ for these members of $`\mathcal S`$. On their divisors impose $`G(a,j\bmod a)\lesssim D/B`$ by applying the counting argument of Divisor Flow Step 6 to $`\mathcal S`$ itself. Retain properties (1) of that proof and (2) here. The incidence $`r(x)`$ and sums $`D_{\mathcal S}(x)`$ of its Steps 8–9 now obey

```math
\sum_x r(x)\gtrsim UB,\qquad
r(x)\le D_{\mathcal S}(x)\lesssim B,\qquad
D_{\mathcal S,\ a\le D N^{-\eta}}(x)\lesssim B N^{-\kappa(\eta)}. \tag{3}
```

Recall that the last two sums give each $`a\mid d`$ with $`x\bmod a=j\bmod a`$ weight $`a/d`$.

Step 5 [uses Step 4]. The following conditional form holds even for $`x`$ outside the conditioning class. Fix a direction $`c`$ mod $`s`$ with $`H=n_s(c)`$. Then

```math
\sum_{\substack{(d,j)\in\mathcal S\\s\mid d,\ j\bmod s=c}}
\ \sum_{\substack{a\mid d\\x\bmod a=j\bmod a}}
  \frac{\operatorname{lcm}(s,a)}d
  \lesssim H B/U. \tag{4}
```

For fixed $`a`$ in the sum, the direction modulo $`\operatorname{lcm}(s,a)`$ is determined, with count $`m\gtrsim U/B`$. There are $`\lesssim(mB/U)^2`$ refinements by determinant pairing. Each weight is $`\lesssim U/(mB)`$ by the gain bound of Step 4. The sum of these $`m`$ over $`a`$ is $`\lesssim H`$ by pairing $`x`$ with the other points of the class mod $`s`$, ignoring itself at cost at most two.

Step 6 [uses Step 2]. Put $`\xi=[D]`$, $`q_*=u-\delta/2`$. Then $`0<\xi\le u-\delta`$. Take the least integer $`k`$ with $`k\xi\ge q_*`$, and put $`\alpha=k\xi-q_*`$. If $`\xi-\alpha<\delta/8`$, decrease $`k`$ by one and set $`\alpha=0`$ (the initial $`k`$ then exceeded two). Thus $`k\ge2`$, with $`\xi-\alpha\ge\delta/8`$ whenever $`\alpha>0`$. Always

```math
u-5\delta/8\le k\xi-\alpha\le u-\delta/2. \tag{5}
```

Step 7 [uses Steps 3–6]. In each selected member choose a divisor $`a`$ with exponent in $`[\alpha-\delta/1000,\alpha]`$ using (1), stopping just before exceeding $`N^\alpha`$ (use $`1`$ at $`\alpha=0`$). Keep a dyadic scale $`a\sim A`$ and common dyadic count $`n_a(j\bmod a)\sim H`$, retaining $`\gtrsim B^2`$ members. A prefix $`(a,c)`$ so obtained has $`\lesssim(H B/U)^2`$ refinements. There are $`\lesssim A^2`$ prefixes and also $`\lesssim (U/H)^2`$ by pairing. Thus $`H\gtrsim U/A`$ and $`\sum_{a,c} n_a(c)\lesssim U^2/H`$ over the chosen prefixes.

Step 8 [uses Steps 4,7]. Count ordered pairs of members, incident at a point $`x`$, with the same chosen prefix. Restrict first to $`r(x)\gtrsim B`$ while retaining $`\gtrsim UB`$ incidences from Step 7, using the full family in $`r`$. Cauchy over the $`\lesssim U^2/H`$ possible pairs (prefix, point) gives $`\gtrsim H B^2`$ incident ordered pairs. Here $`B H/U`$ grows by a fixed power: at $`\alpha=0`$ it equals $`B`$ up to subpowers, otherwise use $`\xi-\alpha\ge\delta/8`$ and $`\lambda<\delta/50`$.

Step 9 [uses Steps 4–8]. Regroup by the **exact** $`s=(d_1,d_2)`$ and the common direction mod $`s`$, of count $`H_s\le 2H`$. Retain $`\gtrsim H B^2`$ incident pairs in a single dyadic band of $`s`$ with $`H_s\asymp_* H`$. Indeed for fixed first member and $`x`$, there are $`\lesssim1`$ choices of $`s`$ and $`\lesssim H_s B/U`$ second members per choice by (4). Hence $`H_s`$ power below $`H`$ is negligible by (3); take a slow diagonal. Since $`a\mid s`$ and $`sH_s/U\lesssim D/B`$, we have

```math
\alpha-\delta/1000\le[s]\le\alpha+\lambda.
```

Even without specifying a point $`x`$, there are $`\lesssim B^2(H B/U)^2`$ such ordered pairs, by counting refinements per $`s`$ and first member.

Step 10 [uses Steps 2,4,8,9]. Append $`k-2`$ further members incident at $`x`$, requiring all pair gcds other than $`s`$ below $`N^\theta`$, for any fixed $`\theta>0`$. As in Divisor Flow Step 8 each old modulus excludes a power-smaller number than $`B`$ by (4) and Step 2. Thus the count over $`x`$ is $`\gtrsim H B^k`$. Combining compatible tuples at $`q=\operatorname{lcm}(d_1,\ldots,d_k)`$ gives multiplicity functions $`F_q`$ of subpower sup by divisors. By Step 9 and counting choices for the additional members,

```math
\sum_q\|F_q\|_2^2\lesssim (H/U)^2 B^{2k},\qquad
\sum_x\sum_q F_q(x\bmod q)\gtrsim H B^k.
```

Step 11 [uses THM_DET_DELTA, Steps 6,9,10]. Take $`\zeta=\delta/20`$ and $`k^2\theta<\min(\zeta,\kappa(\zeta/k)/2)`$. By (5) and the gcd restrictions,

```math
u-3\delta/4<[q]<u-\delta/3.
```

As in Divisor Flow Step 11 the exact-conductor terms at $`l\mid q`$ with $`l\ge q N^{-\zeta}`$ contribute a power-smaller total than $`H B^k`$. Indeed their squared evaluation norm is $`\lesssim U N^{-2\zeta}`$, and the input sum of squares is $`\lesssim(H/U)^2 B^{2k}`$ using Cauchy at each $`l`$ over $`q`$ with $`l\mid q`$.

Step 12 [uses Step 10]. For a remaining term (5) of Divisor Flow, now with $`m\mid l`$ the modulus in its indicator, put $`a_i=(m,d_i)`$. Then

```math
\prod_i (a_i/d_i)\le m/q\le N^{k^2\theta}
  \frac{a_1}{d_1}\frac{\operatorname{lcm}(s,a_2)}{d_2}
\prod_{i=3}^k \frac{a_i}{d_i}. \tag{6}
```

Use $`\operatorname{lcm}_i(a_i)=m`$, $`\prod_i d_i/q\le s N^{k^2\theta}`$ and $`\prod_i a_i/m\ge(s,m)=(s,a_2)`$. The lower bound follows from $`q/m\mid\prod_i(d_i/a_i)`$. Thus some $`a_i\le 2D N^{-\zeta/k}`$. In fact $`q/m>N^\zeta`$, so one can use $`\eta=\zeta/(2k)`$ in (3) and take $`\theta`$ small enough also for $`\kappa(\eta)`$.

Step 13 [uses Steps 4–5,9,11–12]. If only $`a_2`$ is small among the first two, exchange their order. In (6) sum first over the second member at fixed first member and $`s`$ using (4), costing $`\lesssim HB/U`$. The first member permits $`\lesssim1`$ values of $`s`$. Use (3) on each other position, including a restricted factor with saving $`N^{-\kappa(\eta)}`$. This majorizes the absolute low-conductor sum pointwise since $`m`$ is determined by $`(a_i)`$, the number of possible $`l`$ costs subpowers, and the indicator at $`m`$ implies each at $`a_i`$. The total is power-smaller than $`H B^k`$, contradicting Step 10. This proves Step 1.

Step 14 [uses THM_MARKED_FLOW, THM_DIVISOR_FLOW, Step 1]. Thus Divisor Flow Steps 13–16 apply to marked dilations all of whose prime factors are $`\le N^{\delta/2000}`$, replacing its condition (6) by

```math
W/(N A')\le N^{-\delta},\qquad
hW/(N A'^2 P)\le N^{-\delta},
```

and requiring $`T\ge N^\delta`$. Indeed the projected ellipse has area $`\lesssim NhP/W`$, point count $`\asymp_*NA'P/W`$, and the branch moduli divide the dilations. Apply Step 1 with slack $`\delta/2`$.

Step 15 [uses Step 1]. For another application take [Contact Energy](THM_CONTACT_ENERGY.md) Steps 1–2 at maximal limiting $`[A]`$, and assume $`HW/(NA^2)\le N^{-\delta}`$ in that theorem's notation, with its $`\delta>\epsilon`$. Then the lower bound in its (1) fails without any character-sum assumption when restricted to moduli with prime factors $`\le N^{\delta/4000}`$.

Step 16 [uses Step 15, THM_CONTACT_ENERGY]. Otherwise, select a dyadic modulus and class-count band $`m\sim P`$, $`B_{m,j}\sim J\gtrsim TN^\delta/P`$ contributing $`\gtrsim T^2`$ in (1) per time on measure $`\gtrsim\sigma`$, by the pair upper bound there. At each time divide each vector by its content, obtaining $`U\asymp_* T`$ primitive points with distinct directions in a centered ellipse of area $`\lesssim NH/W`$. On every contributing branch select $`\gtrsim J`$ members with common divisor $`b`$ given by the gcd of their contents with $`m`$. Modulo $`m/b`$ their primitive vectors all have direction $`[1:-j]`$ by the branch congruence. Branch multiplicity is subpower since $`b\lesssim1`$. This gives $`\gtrsim (U/J)^2`$ distinct directions in one dyadic band $`\asymp_*P`$. Apply Step 1 with $`R=\max(1,U/J)`$ and slack $`\delta/4`$.

Step 17 [uses Step 16]. We get $`\gtrsim T`$ hits in a direction $`[1:-i]`$ mod $`e\asymp_* P J/T\gtrsim N^\delta`$. Lift to $`(t+i)/e`$; hits have width $`\lesssim1/(We)`$, distinct centers, and contents dividing the original ones. As in Divisor Flow Step 16 this gives measure $`\gtrsim \sigma/(P J/T)^2`$ with the same count threshold up to subpowers. It is a new sample of excess $`A P J/T`$, contradicting maximality.
