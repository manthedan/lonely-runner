# THM_DIVISOR_FLOW

[THM_DIVISOR_FLOW](../claims.jsonl) · AI-assisted proof for independent review.

Step 1 [uses OBJ_DIVISOR_FLOW]. For $`N\to\infty`$ use polynomial positive parameters, brackets for limiting base-$`N`$ exponents after extraction, and $`\lesssim,\gtrsim,\asymp_*`$ for uniform subpower losses. Take $`U`$ pairwise nonparallel primitive integer points $`\mathcal X`$ in an origin-centered ellipse of area $`V`$. A branch is a pair $`(d,j)`$ with $`d\in[P,2P)`$ integral and $`j`$ a projective direction mod $`d`$. Denote by $`n_a(c)`$ the number of points of direction $`c`$ mod $`a`$. For fixed $`\delta>0`$ assume

```math
R\ge1,\quad T=U/R\ge N^\delta,\quad
1\le P\le U N^{-\delta},\quad VP\le U^2 N^{-\delta}.
```

Let $`\mathcal D`$ consist of $`\gtrsim R^2`$ distinct branches each with $`n_d(j)\gtrsim T`$. Put $`L=P/R`$.

Step 2 [uses Step 1]. There is a single $`e\asymp_* L`$ and direction $`c`$ mod $`e`$ with $`n_e(c)\gtrsim U`$ such that $`\gtrsim R^2`$ branches have $`e\mid d,\ j\bmod e=c`$. Here and below conclusions up to subpowers hold along the sequence, by ruling out subsequences with any fixed power loss. This is a common divisor assertion even if no second large prime factor exists.

Step 3 [uses Step 1]. Any two distinct points share at most $`N^{o(1)}`$ directions over all moduli, by the divisor bound on their nonzero determinant of size $`O(V)`$. Thus the number of directions, counting their moduli too, containing $`\gtrsim H`$ points is $`\lesssim(U/H)^2`$ for $`H`$ of positive exponent. The number of original branches refining any one direction with count $`n`$ is $`\lesssim(n/T)^2`$. Also a direction mod $`a`$ has $`\lesssim(P/a)^2`$ refinements for $`a\mid d`$ and $`d\sim P`$, by counting multiples and reduction fibers of size $`\nu_d/\nu_a`$, $`\nu_d=d\prod_{p\mid d}(1+1/p)`$.

Step 4 [uses Step 3]. Maximize $`[e]`$ among subsequences with one such common divisor and direction for $`\gtrsim R^2`$ branches and $`n_e(c)\gtrsim U`$, initially $`e=1`$. This maximum is attained on extraction by taking successive tolerances $`1/m`$ on exponents and losses. By Step 3, $`[e]\le [L]`$. Suppose strictly less. Keep these branches and just the points in this direction. Write the latter in a basis of the index-$`e`$ lattice defined by the direction (one primitive linear congruence). They remain primitive and the ellipse area is divided by $`e`$. Two points in the class agree mod $`ed'`$ exactly when their transformed points agree mod $`d'`$, by dividing the determinant by $`e`$. Thus the branches descend injectively to modulus $`d/e`$ without any coprimality condition.

Step 5 [uses Step 4]. Rename the parameters $`U,V,P,L`$ using this smaller set, area $`V/e`$, scale $`P/e`$ and ratio $`P/(eR)`$, with $`R`$ unchanged. The hypotheses remain true with decreased $`\delta`$ and $`[L]>0`$. For each fixed $`\eta>0`$ we may now require on all retained branches

```math
a\mid d,\quad a\ge N^\eta\quad\Longrightarrow\quad n_a(j\bmod a)\le U N^{-\gamma(\eta)} \tag{1}
```

for some $`\gamma(\eta)>0`$, deleting at most $`R^2 N^{-\gamma(\eta)}`$ branches. Otherwise on extraction $`\gtrsim R^2`$ branches admit $`n_a\gtrsim U`$. By Step 3 one such direction works for $`\gtrsim R^2`$ of them. Lifting its determinant condition back gives a larger common modulus in Step 4. Use successively $`\eta=1/m`$ and a slow diagonal to impose all fixed thresholds.

Step 6 [uses Step 3]. Define the gain $`G(a,c)=a n_a(c)/U`$. Uniformly on every divisor of the retained branches we may impose

```math
G(a,j\bmod a)\lesssim L. \tag{2}
```

Indeed group by dyadic $`a\sim A`$, $`n_a\sim H`$, where $`H\gtrsim T`$. The branch count is $`\lesssim(U/H)^2(P/A)^2`$, saving a fixed power against $`R^2`$ for a fixed power violation. Each top branch has gain $`\gtrsim L`$ itself.

Step 7 [uses Steps 5–6]. Minimize $`[D]`$ on further subsequences so that $`\gtrsim R^2`$ branches each have a divisor $`d_0\sim D`$ of gain $`\gtrsim L`$. Use the same diagonal as Step 4. For each fixed $`\eta>0`$ we may, retaining $`\gtrsim R^2`$ such branches, assume

```math
a\mid d_0,\quad a\le D N^{-\eta}\quad\Longrightarrow\quad
G(a,j\bmod a)\le L N^{-\kappa(\eta)} \tag{3}
```

for some $`\kappa(\eta)>0`$. Otherwise dyadic selection and diagonal extraction reduce $`[D]`$. Put $`B=D/L`$. Each selected direction mod $`d_0`$ has count $`\asymp_* U/B`$. In particular $`[D]\ge[L]>0`$ and (1) gives $`[B]>0`$. By Step 3 there are $`\asymp_* B^2`$ distinct selected directions counting all these moduli: each accounts for $`\lesssim (R/B)^2`$ original branches. Call this family $`\mathcal S`$, writing its members as $`(d,j)`$ again, now $`d\sim D`$. Their counts are $`\gtrsim T`$.

Step 8 [uses Steps 3,7]. For $`x\in\mathcal X`$ let $`r(x)`$ count incident members of $`\mathcal S`$. For each divisor $`b`$ the incident members with $`b\mid d`$ number

```math
\lesssim n_b(x\bmod b)\, B/U. \tag{4}
```

Indeed fix $`x`$ and pair with all other points of each member, using the determinant bound. Thus $`r(x)\lesssim B`$, $`\sum r\gtrsim UB`$. For any fixed small $`\theta>0`$ and fixed $`k\ge1`$, the number of ordered incident $`k`$-tuples, summed over $`x`$, with all pairwise gcds of the moduli $`<N^\theta`$ is $`\gtrsim U B^k`$. Restrict to $`r(x)\gtrsim B`$ retaining half the incidences. Each previously chosen modulus excludes a power-smaller number of choices by (4), (1) and its divisor count.

Step 9 [uses Steps 3,6,7]. Define the nonnegative sum

```math
D_{\mathcal S}(x)=\sum_{(d,j)\in\mathcal S}\ \sum_{a\mid d}
(a/d)1_{x\bmod a=j\bmod a}.
```

Then $`D_{\mathcal S}(x)\lesssim B`$ uniformly. Restricted to $`a\le D N^{-\eta}`$ it is $`\lesssim B N^{-\kappa(\eta)}`$. Indeed in a dyadic part $`a\sim A`$, $`n_a(x)\sim H`$ contributing, there are $`\lesssim U/H`$ possible $`a`$ by pairing with $`x`$. Each has $`\lesssim(H B/U)^2`$ refinements in $`\mathcal S`$ by Step 3 with threshold $`U/B`$. Their weighted total is $`\lesssim B (AH/U)/L`$. Use (2),(3).

Step 10 [uses Steps 5,7,8]. Choose a fixed $`k\ge1`$ with

```math
(V/U)N^{2\zeta}\le D^k\le U N^{-2\zeta}
```

for some $`\zeta>0`$. Indeed take the first power crossing $`(V/U)N^{\delta/4}`$, starting at $`D`$, and use the two upper bounds of Step 1 with $`D\lesssim P`$. In Step 8 choose $`\theta`$ so small that $`C\theta<\min(\zeta/4,\kappa(\zeta/(2k))/2)`$, where $`C=1+\binom k2`$. Combine each compatible tuple into one direction $`j`$ modulo $`q=\operatorname{lcm}(d_1,\ldots,d_k)`$ by CRT. Then

```math
D^k N^{-C\theta}\le q\le(2D)^k,\qquad
\prod_i d_i/q\le N^{C\theta}.
```

For each $`(q,j)`$ the tuple multiplicity is subpower by divisors. Let $`H_q`$ be its multiplicity function. Then $`\sum_q\|H_q\|_2^2\lesssim B^{2k}`$ in counting measure and $`\sum_x\sum_q H_q(x\bmod q)\gtrsim U B^k`$.

Step 11 [uses THM_DET_DELTA, Step 10]. Split each $`H_q`$ into contributions of exact conductor $`s\mid q`$. This means orthogonal projection onto functions lifted from modulus $`s`$ with zero sums on every reduction fiber to $`s/p`$ for $`p\mid s`$. By [Determinant Delta Step 1](THM_DET_DELTA.md), the contribution of a point mass at $`j`$ is

```math
\sum_{a\mid s}\mu(s/a)(\nu_a/\nu_q)1_{x\bmod a=j\bmod a}. \tag{5}
```

For $`s\ge D^k N^{-\zeta}`$ the squared evaluation norm is $`\lesssim U N^{-\zeta}`$ by Determinant Delta Step 12 on dyadic shells. Sum the projected functions at each such $`s`$ in the counting norm mod $`s`$. Cauchy with weights $`\nu_s/\nu_q`$ costs $`\sum_{q:s\mid q}\nu_s/\nu_q\lesssim1`$ on the stated polynomial range, leaving the lifted squared norms by multiplication by $`\nu_q/\nu_s`$. Thus by orthogonality the total input norm squared is $`\lesssim B^{2k}`$, and the high-conductor sum over $`x`$ is $`\lesssim U B^k N^{-\zeta/2}`$.

Step 12 [uses Steps 9–11]. For all remaining terms $`a\mid s`$, set $`a_i=(a,d_i)`$ in the tuple. We have $`\operatorname{lcm}(a_i)=a`$ and

```math
\nu_a/\nu_q\le a/q\le N^{C\theta}\prod_i(a_i/d_i).
```

Also $`\prod_i a_i/a\le \prod_i d_i/q`$ prime by prime. Thus at least one $`a_i\le D N^{-\zeta/(2k)}`$. Bound (5) absolutely, paying a divisor loss for $`s`$ and using that the incidence for $`a`$ implies all $`k`$ incidences for $`a_i`$. Each tuple and vector $`(a_i)`$ determine $`a`$. Dropping compatibility and gcd restrictions leaves at most $`N^{C\theta+o(1)}`$ times the product of $`k`$ Step 9 sums with a restricted factor in one of $`k`$ places. This is power-smaller than $`B^k`$ pointwise. Together with Step 11 it contradicts Step 10, proving Step 2.

Step 13 [uses THM_MARKED_FLOW, Step 2]. In [Marked Flow](THM_MARKED_FLOW.md) assume $`V_0\subset[1,Nh]`$ is the original label list (called $`V`$ there), $`h\ge1`$, and

```math
W/(N A')\le N^{-\delta},\qquad hW/(N A'^2)\le N^{-\delta}. \tag{6}
```

Both hold for some $`\delta>0`$ if $`hW\le N^{1+o(1)}`$. If $`I\gtrsim\sigma L`$, let $`R=P/L`$. Then $`R\gtrsim1`$ and $`L\gtrsim1`$ by the preimage count there. There is a set $`Z`$ of measure $`\gtrsim\sigma/R`$ with $`\gtrsim TR`$ hits of $`V_0`$ at distinct centers at width $`\lesssim R/W`$, and

```math
\int_E\sum_{r\asymp_* R}1_Z(rt)\,dt\gtrsim \sigma. \tag{7}
```

Thus every saturation, allowing arbitrary composite dilations and comparison lists, gives one at the original excess $`A`$ and shorter width denominator $`W/R`$.

Step 14 [uses THM_MARKED_FLOW, THM_LIFT_TAIL]. By Marked Flow Steps 7,11 there is a set $`\mathcal Y`$ of measure $`\gtrsim\sigma'=\sigma L^3/P`$ with $`S_1\lesssim TR`$ and $`\gtrsim R^2`$ marked preimages each using $`b=(v,d)\lesssim1`$ on $`\gtrsim T`$ projected hits at distinct centers. Indeed inside $`\{S_1\gtrsim TR\}`$ their (3) saves a power on $`b\ge N^\eta`$ and on $`S_1>TR N^\eta`$ for each fixed $`\eta>0`$, the latter by the raw tail. Use a slow diagonal. At each $`y\in\mathcal Y`$ divide the projected vectors by their contents and keep one primitive point per center, so $`U\le S_1+1\lesssim TR`$. Each selected preimage $`t=(y+j)/d`$ gives a branch with modulus $`d/b`$, direction $`[1:-j]`$, containing $`\gtrsim T`$ of these points. Indeed the projected vector is $`(v,dn-jv)`$, and after dividing both entries by $`b`$, the first entry is a unit modulo $`d/b`$. A further content division preserves that direction.

Step 15 [uses Steps 2,3,14]. The multiplicity of the branch map is subpower since a given $`b`$ leaves at most $`b`$ possible digits. A single dyadic band at $`P_0\asymp_*P`$ thus gives $`\gtrsim R^2`$ distinct branches, so $`U\asymp_*TR`$ by Step 3. The primitive points lie in a centered ellipse of area $`\lesssim NhP/W`$ by shearing away $`y`$. Hence (6) supplies the two upper bounds of Step 1 with reduced slack. Apply Step 2 with $`R`$ capped from below at 1. This gives $`e\asymp_* L`$ and digit $`0\le i<e`$ such that $`\gtrsim R^2`$ selected preimages have $`e\mid d`$ and $`j\equiv i\bmod e`$, while $`\gtrsim TR`$ primitive points have that common direction. The losses can be taken uniform in $`y`$ by applying the theorem to worst choices on any failing subsequence. Choose witnesses measurably by a fixed ordering on the finitely many possibilities.

Step 16 [uses Step 15]. Put $`z=(y+i)/e`$ in $`Z`$. For the indicated points the original projected vectors have the same linear congruence, so dividing the projected error by $`e`$ gives $`\gtrsim TR`$ hits of $`V_0`$ at distinct centers at $`z`$. Integrate this map over $`\mathcal Y`$. Its Jacobian costs $`\lesssim L`$, and for a fixed output there is at most one input per $`e`$. Thus $`|Z|\gtrsim\sigma'/L^2=\sigma/R`$. For each retained preimage take $`r=d/e`$. Then $`rt=z`$ modulo one. The Jacobian to $`t`$ costs $`\lesssim P`$, and each $`(t,r)`$ occurs $`\lesssim L`$ times by choosing $`e`$. This proves (7) since $`\sigma'R^2/(PL)=\sigma`$.

Step 17 [uses THM_MARKED_FLOW, Step 13]. Suppose $`hW\le N^{1+o(1)}`$. For this sequence $`V_0`$, fix $`[A]>0`$ and take $`[W]`$ minimal for saturation at this excess. This means that among all subsequences with the same limiting excess exponent, distinct-center hits as in Marked Flow Step 1 and $`|E|\gtrsim\sigma`$, this width denominator exponent is smallest. One can take the minimum by diagonal extraction when the admissible family is nonempty and $`T\ge N^\epsilon`$ initially, since decreasing $`[W]`$ increases $`[T]`$. For any fixed $`\eta>0`$ and all polynomial $`P\ge1`$,

```math
\int_E\sum_{d\sim P}\frac{X_B(dt)}{\mu}
1_{X_B(dt)/\mu\ \ge\ N^\eta\max(1,A/P)}\,dt
  \le \sigma A N^{-c}
```

for some fixed $`c>0`$. Otherwise a dyadic band saturates with $`R\gtrsim N^\eta`$ and Step 13 contradicts minimality at the same $`[A]`$ (cap $`A`$ at $`W/R`$ if needed at subpower cost since $`TR\lesssim N`$), decreasing the fixed slack if needed. In particular this applies above any power amplitude for $`P\ge A`$. Below this threshold, at $`P\le A N^{-2\eta}`$, the order $`A/P`$ is attained up to subpowers with $`B=V_0`$ and sufficiently enlarged width: every original hit projects for every $`d`$, giving total integral $`\gtrsim\sigma A`$ at that order.
