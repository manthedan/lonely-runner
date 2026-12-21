# THM_SMOOTH_RECORDS

[THM_SMOOTH_RECORDS](../claims.jsonl) · AI-assisted proof for independent review.

Step 1 [uses OBJ_TRANSVERSE_SPECTRUM]. Fix $`0<\alpha<\beta`$, $`\alpha+\beta<1`$, $`\kappa>0`$. Write $`\lesssim,\asymp_*`$ for uniform subpower losses. Set $`W=N^\alpha`$, $`Y=Nh=N^{1+\beta+o(1)}`$, $`X=YW`$. Take three lists $`V_i\subset[Y/2,Y]`$ each of at most $`N`$ distinct integers. Neither $`V_2`$ nor $`V_3`$ may have $`\ge N^{1-\kappa}`$ labels on a centered integral rank-two progression of volume $`\le N^{1+\kappa}`$. Use any subpower windows $`|m_i|\asymp_* W`$, signs arbitrary. Count records

```math
m_1 v_1+m_2 v_2+m_3 v_3=0,\quad v_i\in V_i,\quad
\min_{i<j}(v_i,v_j)\lesssim1,\quad P^+(|m_1|)\le N^\theta
```

such that $`d\mid m_1,\ (d,m_2v_2v_3)=1`$ for some product $`d`$ of one prime from each of $`k`$ fixed disjoint pools at exponents $`s_i>0`$ with sum $`u`$.

Step 2 [uses Step 1]. For all sufficiently small fixed $`u>0`$ there are $`\theta,c>0`$ depending only on $`\alpha,\beta,\kappa,u`$ such that the count is $`\le N^{2-c}W`$. The order $`u`$ before $`\theta`$ permits enough tiny prime positions that no individual prime need exceed the smoothness cutoff. We prove a uniform saving for the central terms even with **no** smoothness or divisibility condition on the first multiplier.

Step 3 [uses Step 1]. A failure up to subpowers permits fixing the indicated pair and its gcd $`g\lesssim1`$. Keep only labels divisible by $`g`$ there and independently assign each prime uniformly to one of the two positions. Keep a label if all primes in its quotient by $`g`$ were assigned to its position. The given records survive with probability $`\gtrsim1`$ by the divisor bound, so we retain the count on sublists where that pair always has gcd $`g`$. The same argument gives uniform power estimates by contradiction on sequences. On fixing dyadic multiplier bands use fixed nonnegative smooth majorants supported away from zero, at scales $`W_i\asymp_*W`$, greater than one on the bands.

Step 4 [uses THM_TRANSVERSE_SPECTRUM, Step 3]. Take $`0<\tau<\min(\alpha,1-\alpha-\beta)/10`$ and $`u`$ in the range there. Use $`F_i,G_i,Z_i,R_i`$ of that theorem with unit coefficients, restricting lists 2 and 3 to units at the current $`d`$. Put $`\zeta_{d,m}=\psi_1(m/W_1)1_{P^+(|m|)\le N^\theta}`$ in $`H_d`$. By orthogonality, division of the retained count by $`N^3`$ is bounded above by

```math
\sum_d\sum_{b\mid d}\mu(b)
\int H_d(t)G_2(bt;W_2/b)G_3(t;W_3)\,dt.
```

Indeed summing in $`b`$ imposes $`(m_2,d)=1`$ and a record may be counted repeatedly. The contribution from $`R_2R_3`$ saves a power against $`W/N`$ by Transverse Spectrum Steps 3,14 for sufficiently small $`\theta>0`$.

Step 5 [uses Step 4]. For each $`d,b`$ what remains is the sum of integrals with $`Z_2G_3,\ Z_3G_2,\ -Z_2Z_3`$ in place of $`G_2G_3`$. We prove a saving independent of $`u,\theta`$ for these integrals individually for all sufficiently small $`u`$. Otherwise by taking $`u\to0`$ sufficiently slowly one integral has magnitude $`\gtrsim W/N`$ with $`d,b\lesssim1`$ and all previous subpower bounds still valid. This part of the argument therefore uses only

```math
w_l=e_l v_l,\quad(e_1,e_2,e_3)=(1,b,1),\quad
L_l=W_l/e_l\asymp_* W,\quad (w_1,w_2,w_3)\lesssim1.
```

In what follows $`i=2`$ or $`3`$ denotes a chosen central factor, $`j`$ the other of these two. The estimates tolerate arbitrary subpower scalar weights in the first multiplier.

Step 6 [uses Step 5]. For any $`q\ge1`$ and finite complex coefficient sequences $`a_n,b_m`$ on the integers with nonnegative majorants $`A_n,B_m`$, write $`a(t)=\sum_n a_n e^{2\pi i n t}`$, etc. Then

```math
\left|\sum_{r\bmod q}^* a(r/q)b(r/q)\right|
  \le\sum_{f\mid q}\tau_0(q/f)
  \left|\sum_{r\bmod f}^* A(r/f)B(r/f)\right|, \tag{1}
```

where $`\tau_0`$ counts divisors and stars require reduced fractions. Indeed bound the absolute Ramanujan sum at $`n+m`$ by $`\sum_{s\mid q,\ s\mid n+m}s`$. After inserting the positive majorants, each $`s`$ gives a sum over **all** residues modulo $`s`$ by orthogonality. Reduce the fractions to denominators $`f\mid s`$ and apply the triangle inequality only after summing the primitive numerators. In particular a common real offset can be absorbed by phases on the left while the right uses untwisted coefficients.

Step 7 [uses Steps 5–6]. Put $`c_{l,q}=\#\{w_l:q\mid w_l\}`$ on the retained lists. When $`t=r/q+\lambda`$ with $`(r,q)=1`$, the central condition at $`e_i t`$ uses $`q'=q/(q,e_i)`$, hence selects precisely $`q\mid w_i`$ if $`q'\le h L_i N^\tau`$ and $`|\lambda|\le N^\tau/(YW_i)`$. In particular $`q\le hW_i N^\tau`$. The corresponding original arcs are disjoint across fractions even across the two roles by $`hW N^{3\tau}/N`$ power-small. On one such arc both central conditions and the central value of role $`i`$ are independent of $`r`$. The latter has absolute value

```math
\lesssim_j (W/N)c_{i,q}(1+X|\lambda|)^{-j}
```

for any fixed derivative order by Poisson summation and $`N^\tau/L_i=o(1)`$.

Step 8 [uses Steps 6–7]. Let $`G_l^*`$ for $`l=1,j`$ use all retained scaled labels $`w_l`$ and all multipliers with the smooth nonnegative majorant at $`L_l`$, normalized by $`N`$. In the chosen integral fix $`q,\lambda`$. Apply (1) to roles $`1,j`$, absorbing offsets into coefficients and discarding the restriction $`d\mid m_1`$, smoothness, and any central selection in $`j`$ from the majorants. Integrate Step 7's bound. Since $`\sum_{q:f\mid q}c_{i,q}\lesssim c_{i,f}`$ by divisors, our integral has absolute value at most, up to subpowers,

```math
\frac1X\sum_{f\le h W_i N^\tau} C_{i,f}
  \left|\sum_{r\bmod f}^* G_1^*(r/f)G_j^*(r/f)\right|,
  \qquad C_{l,f}=W c_{l,f}/N. \tag{2}
```

All coefficients on the right are common to the fractions at fixed $`f`$ and in fact independent of $`q,\lambda`$.

Step 9 [uses Step 8]. Split each $`G_l^*`$ at $`r/f`$ into the multiples of $`f`$ and the residual $`U_l(r/f)`$ using $`f\nmid w_l`$. A contribution with multiples in either factor has magnitude $`\lesssim W^3/X`$. Indeed, if $`f`$ divides the labels in roles $`i,l`$, then $`(f,w_{l'})\lesssim1`$ for the remaining role by Step 5. The sum over reduced numerators on that role costs at most $`\lesssim W`$ by the Ramanujan bound $`(f,m w_{l'})\lesssim(f,m)`$ summed over the nonzero multipliers. This holds also for a restricted label list. Now $`\sum_f C_{i,f} C_{l,f}\lesssim W^2`$ by divisors. The saving relative to $`W/N`$ is $`W/h`$.

Step 10 [uses Steps 7–9]. Give each reduced fraction of (2) mass $`1/X`$, denoting integration by $`\mathbb E_*`$. For $`l=1,j`$ we have

```math
\mathbb E_* C_l^2+\mathbb E_* C_i^2\lesssim W/N,\quad
\mathbb E_* C_i^2|U_l|\lesssim W/N,\qquad
\mathbb E_* |U_l|^2\lesssim W/N.
```

The first uses $`f c_{l,f}\lesssim Y`$ and $`\sum_f c_{l,f}\lesssim N`$. For the second, if $`f\nmid w_l`$, then $`\sum_{r\bmod f}^* W(1+L_l\|r w_l/f\|)^{-2}\lesssim f`$ by summing nonzero residues at step $`(w_l,f)`$ with at most that multiplicity. Use Poisson and the first bound. For the last use the first bound and sampling on the full sum. The fractions are separated by more than $`2/X`$. Parseval for $`G_l^*`$ and its first two derivatives normalized by $`X`$ per derivative costs $`\lesssim W/N`$ by nonzero product multiplicity. The interval Sobolev inequality gives this same second moment for the supremum on each $`1/X`$ neighborhood, also for the normalized first derivative.

Step 11 [uses THM_LIFT_TAIL, Step 10]. Also $`\mathbb E_*|U_l|^3\lesssim W/N`$. At a level $`A`$ of positive exponent, $`|U_l|\gtrsim A`$ gives $`\gtrsim NA/W`$ hits at radius $`\lesssim1/W`$ surviving one largest-center deletion for the scaled labels $`w_l`$. Indeed a center carrying half has denominator $`\lesssim hW/A`$ and distance $`\lesssim1/X`$ from $`r/f`$. It would equal $`r/f`$ by separation, which is impossible for residual labels. These hits persist on the $`1/X`$ neighborhood with a common enlarged width and the same distinct centers in real lifts. Thus the raw tail bounds the sampled mass by $`\lesssim W/(N A^3)`$. Combine dyadic selection with Step 10.

Step 12 [uses Steps 9–11]. If (2) is $`\gtrsim W/N`$, take dyadic levels $`B,D_1,D_j`$ of $`C_i,|U_1|,|U_j|`$ giving this lower bound after passing absolute values into the residual numerator sum. All variables are polynomially bounded and extremely small terms can be dropped. Comparing with the mixed and cube bounds gives

```math
B\lesssim\min(D_1,D_j),\qquad D_1^2\lesssim BD_j,\qquad D_j^2\lesssim BD_1.
```

Hence the levels are comparable up to subpowers, with $`B\gtrsim1`$ by the squares, giving a set of sampled mass $`\gtrsim W/(NB^3)`$. The denominators used satisfy

```math
f\lesssim hW/B,\qquad \#\{f\}\lesssim W/B \tag{3}
```

by $`C_{i,f}\gtrsim B`$.

Step 13 [uses THM_RAW_COLLAPSE, THM_LOW_HITS_INPUT, Steps 11–12]. Suppose $`B`$ grows by a power, $`M=\max(1,W/B)`$. The disjoint neighborhoods have measure $`\gtrsim M/(NB^2)`$, covered by strips of radius $`\lesssim1/X`$ and total dimensionless cost $`\lesssim hM^2`$ by (3). On them $`\gtrsim N/M`$ hits survive deletion in role $`j`$. Use Raw Collapse Step 1 first bullet on labels $`w_j`$ with height parameter $`e_j h`$ and width $`1/W`$, absorbing subpowers in the cost and radius. Here $`M^2/N`$ saves a power. If $`M`$ is subpower instead, use Low Hits directly as $`e_j h\le N^{1-\epsilon}`$ for some $`\epsilon>0`$. In either case we obtain $`\gtrsim N`$ labels in a centered rank-two progression of volume $`\lesssim N`$. To return to $`v_j`$ one can first replace the times by $`e_j t`$ in both applications: real centers multiply injectively, the measure cannot decrease, and in the strip case $`f`$ is replaced by $`f/(f,e_j)`$ with radius multiplied by $`e_j\lesssim1`$. Thus take the conclusions directly on $`V_j`$, contradicting Step 1.

Step 14 [uses THM_TAGGED_DICHOTOMY Step 11, Steps 10,12]. If $`B\asymp_*1`$, retain sampled mass $`\gtrsim W/N`$ with the derivative supremum from Step 10 in role $`j`$ bounded by a common subpower, and likewise $`C_{j,f}`$ by its square. The derivative of the multiples part divided by $`X`$ is $`\lesssim C_{j,f}`$. Thus $`|U_j|\gtrsim1`$ persists on intervals of subpower times $`1/X`$ radius centered at these fractions, keeping measure $`\gtrsim W/N`$. At transformed times $`e_j t`$ the deterministic residual agrees with this fixed omission: (3) places $`f/(f,e_j)`$ below $`h L_j N^\tau`$, and the transformed offset is within the cutoff. The intervals supply an assignment of cost $`\lesssim W/N`$ by (3) after transformation. By [Diagonal §3](../../archive/legacy/rational-products/diagonal.md#3-a-denominator-band) and [Ordinary §1](../../archive/legacy/rational-products/ordinary.md#1-a-common-geometry) as verified in Tagged Dichotomy Step 11, the large residual in role $`j`$ forces $`\gtrsim N`$ labels on a translated progression of length $`\lesssim N`$. This contradicts Step 1.

Step 15 [uses Steps 4–5,13–14]. The uniform per-term central saving follows. Choose $`u`$ below half its exponent so the $`\lesssim N^u`$ choices of $`d,b`$ can be summed, and apply Step 4 at this fixed $`u`$. This proves Step 2.
