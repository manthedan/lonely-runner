# Calibrating all replacement multipliers against doubling

The bounded comparison uses THM_REPLICATION_CELLS and the [finite arithmetic certificate](certificate.md). See the [main proof](../blueprint.md) for the passage to arbitrary insertions.

## Step 1 [statement]

Use integers $`m\to\infty,\ m=o(N),\ Q\ge1`$. From $`Q[1,N-1]`$ remove $`Qq_d`$ at m distinct depths $`d\in H,\ q_d=N-d`$. Put $`P=N^2p_N`$, where $`p_N`$ is the length of times modulo one with strict clearance of every speed at radius $`1/N`$. First fix integers $`C\ge1,T\ge2`$ and require $`d\le Cm`$, with one replacement $`Qt_dq_d`$, $`2\le t_d\le T`$, per omission. Then

```math
\liminf P/m^2\ge\Gamma_2.
```

Here $`\Gamma_2`$ is the variational constant defined in Step 4. Pure doubles with sufficiently large fixed C approach this bound arbitrarily closely. No limit theorem for general colored patterns is needed. Step 12 gives a uniform penalty, including for misplaced holes. With $`\log^*N=o(m)`$, the [main proof](../blueprint.md) extends the result to unrestricted omissions and insertions.

## Step 2 [finite prime flags, uses A1]

Keep primes through R including 2. All flags are zero or one. Take independent flags $`r_p`$ of mean $`1/p`$ with law $`\mu`$, and flags $`r_d=r(q_d)`$ of divisibility in the race. Put

```math
W(r)=\prod_{2<p\le R}(1-1/p)^{r_p},\quad V=1/W,\quad K(r,s)=(1-r_2)\prod_{2<p\le R}(1-r_p s_p).
```

Write $`b=\log2-1/2,\ A=51/50,\ b_0=193/1000,\ \epsilon=1/10000`$. By A1, $`b>b_0+\epsilon,\ \mathbf EV\le1.297,\ \mathbf EV^2\le1.775,\ A\mathbf E(V-2)_+/2<b(A-1)`$. The first moment bound also gives finite V almost surely for the infinite product by monotone convergence. Here and below R is sufficiently large, fixed before sending m to infinity.

## Step 3 [the finite equation, uses 2]

For $`B(v)=\int_{\min(v,1/2)}^{1/2}u/(1-u)\,du`$ and $`L(v)=\log\max(1,v-1)`$, choose heights $`1\le\rho\le AV`$ satisfying $`D_\rho(\rho(r),r)=b`$, where

```math
D_f(x,r)=x\left[bW(r)+\int K(r,s)B(f(s)/x)d\mu(s)-\int K(s,r)L(f(s)/x)d\mu(s)\right].
```

Indeed for $`1\le f\le AV`$, $`D_f/x`$ is continuous nondecreasing, so a positive crossing of b by $`D_f`$ is unique. At 1 the value is at most b. At $`x=AV(r)`$, the subtracted term including x is at most $`\int(1-s_2)(AV(s)-2x)_+d\mu(s)<b(A-1)`$. The root increases weakly in f. Iterate from 1 and take the componentwise limit. At $`x=\min(2,V(r))`$ the outgoing B term vanishes, so $`\rho(r)\ge\min(2,V(r))`$.

## Step 4 [calibration, uses 3]

For $`0\le h\le1`$ on positive positions and flags with measure $`d\nu=dx\,d\mu`$, define

```math
J_R(h)= b\int xWh\,d\nu+\iint_{0<e<x/2}K(r,s)\frac e{x-e}h(x,r)(1-h(e,s))\,d\nu(x,r)d\nu(e,s).
```

The full version J uses all primes, and $`\Gamma_2=\inf_{\int h=1}J(h)`$. Write $`a(x,r)=x/\rho(r)`$. Lower the linear term by replacing x by $`\min(x,AV(r))`$. Lower the edge factor $`h(1-h')`$ to $`c(h-h')`$, where

```math
c={\mathbf{1}}_{x\le AV(r)}{\mathbf{1}}_{a(x,r)<a(e,s)}.
```

The resulting linear coefficient $`D(x,r)`$ equals $`b a(x,r)`$ for $`a\le1`$ and is at least b for $`a>1`$.
Indeed for $`x\le AV(r)`$ its outgoing integral starts at $`x\rho(s)/\rho(r)`$ if below $`x/2`$. Its subtracted incoming integral on $`z>2x`$ ends at $`\min(x\rho(s)/\rho(r),AV(s))`$. Dropping the AV cap on incoming gives exactly $`aD_\rho(\rho(r),r)`$, and the cap has no effect at $`a\le1`$. For $`x>AV(r)`$ the linear term is $`bA`$ and the incoming cost is bounded as in Step 3.

## Step 5 [value, uses 4]

The indicator $`h_*={\mathbf{1}}_{a<1}`$ has mass $`M=\int\rho\,d\mu\in[1,1.324]`$. Both lowerings are equalities there. Thus $`J_R(h_*)=bM/2`$. For any h of mass M, linear comparison gives at least this much plus $`b\int_{a<1}(1-a)(1-h)d\nu`$. Scaling positions gives the unit optimum $`\gamma_R=b/(2M)`$. This holds also if h sees all prime flags. Bounded position support suffices for either infimum since truncation decreases the cost and scaling restores mass. For such h, $`J_R(h)\downarrow J(h)`$ by dominated convergence. Hence $`\gamma_R\downarrow\Gamma_2`$.

## Step 6 [bounded charts, uses THM_REPLICATION_CELLS]

The insertions are legal for large N since $`\lceil t_dq_d/N\rceil=t_d`$ and $`t_dq_d>N`$. Remove Q by pullback. Some original fails by spacing $`0,X,\ldots,(N-1)X`$ modulo one. On a cleared time every failure has a reduced center, since every proper divisor of its index is retained. Use length units $`P`$. At a selected d orient a failure by $`(h+z/N)/q_d`$, $`hF=-1\bmod q_d`$, $`d\le F<N`$, $`(F,q_d)=1`$. Count both signs. A single has $`\Delta=F,\ 0<z<d/F`$. A pair uses the larger depth d positively and the smaller selected depth k, $`F=q_k,\ \Delta=d-k`$, $`d/F<z<1`$. An unordered pair is counted only at its larger depth, including the reflected orientation. Both have density $`2N/q_d`$. Own clearance requires $`z>1/t_d`$, so single F is below $`t_dd`$.
Row i hits only when $`j\Delta\equiv t_i(d-i)\bmod q_d,\ |t_iq_i z-jN|\le q_d`$, by multiplying the residual congruence by F. These are sufficient too. Here $`0\le j\le t_i`$, and the congruence is equality since all numbers are $`O_{C,T}(m)`$. Use density 2, pair lower endpoint 0, and blocker $`|t_i z-j|\le1`$. Total error is $`o_{C,T}(m^2)`$, since each chart has boundedly many potential hits determined by $`(j,t)`$, and endpoint errors are $`O_{C,T}(m/N)`$. Endpoints alone do not count.

## Step 7 [sieving, uses 6]

In this word score require coprimality of $`q_d,\Delta`$ only at primes through $`R\ge\max(T,401)`$. The extra score is $`O_{C,T}(m^2/R)+o_{C,T}(m^2)`$ by summing $`2(1+Cm/p)(1+TCm/p)`$ for $`R<p\le TCm`$. The word formula itself defines the extra charts.
Use mesh $`1/D_0`$ with $`D_0=m/M`$. Thus $`x=d/D_0,\ y=i/D_0`$. A site has unit of cost $`D_0 W(r_i)`$. At fixed R and fixed source residue, sums over one other index use ordinary integrals and uniform residues modulo the primorial. All tests after the bounds below are finite piecewise continuous by positions and residues, with interval boundaries or finitely many linear cuts. Their summed errors are $`o_{R,C,T}(m^2)`$, uniformly over the choices. More explicitly, count intervals in each residue class with bounded error, integrating in z where needed or using bounded variation of the clipped widths. A bounded number of events of equality per index is harmless. No distribution hypothesis on the selected sites is made.

## Step 8 [realizing Step 4 on singles, uses 4,7]

Use $`h_d={\mathbf{1}}_{d\in H}`$, zero outside the box. In single charts count only $`1/2<z<d/F`$ for now. For odd F give that interval the following weight. Write $`w=x/(AV(r_d))`$, $`p`$ the first odd prime through R dividing F, $`B_- =\prod_{2<q<p,\ q\nmid q_d}q/(q-1)`$ over primes. Use

```math
f_p(w/B_-)=\min(1,(pB_-/w-(p-1))_+)
```

and 1 for no such p. The mean conditional on odd sieved units is $`\min(1,1/w)`$. Indeed if $`w>1`$, stop at the prime whose inclusion first takes the cumulative product across w. Earlier multiples have weight zero. Among survivors of probability $`1/B_-`$, a fraction $`1/p`$ takes the fractional weight and the rest takes 1. The crossing exists on the occupied box by taking $`\prod_{2<p\le R}p/(p-1)>1.324C`$ (Euler product, or expand to include all odd integers through R). At $`w\le1`$ all weights are 1.
Odd unit density is $`W/2`$. Integrating $`2d/F-1`$ for $`d\le F<2d`$ gives $`2bd`$. This realizes the lowered linear term before internal attacks.
For even $`F=2(d-k)`$, $`1\le k\le d/2`$, count only if k is absent and c of Step 4 is 1, with $`e=k/D_0`$. Unit eligibility is K, and twice the width is $`k/(d-k)`$. Before other attacks this dominates $`c(h_d-h_k)`$ times that edge. Include even the nonpositive linear contributions from unoccupied d through $`x\le A\max V`$. All sums thus realize the coefficient D of Step 4 by Step 7. Explicitly, the two baseline counts before internal attacks dominate $`D_0\sum_{d\in H} D(d/D_0,r_d)+o_{R,C,T}(m^2)`$, collecting the positive and negative linear terms separately. A double can hit internally only at the excluded midpoint.

## Step 9 [single reserves, uses 6–8]

At a non-double source i, $`t=t_i>2`$, add single intervals $`1/t<z<1/2`$ clipped by $`z<i/F`$. Use only odd F. For $`y\le Y=11/8`$, count the bands $`(1/3,1/2)`$ and $`(1/7,1/3)`$ with F coprime to 15 and 1155 respectively. For $`y>Y`$, count all these extra z below half down to $`1/t`$, requiring F free of all odd primes below 401. The raw gains and the direct incoming bound on this last range are in A2. The other attacks are charged to the attacking source in A4–A8.

## Step 10 [pair reserves, uses 4,7]

Let $`I=\{3,5,7,11\}`$. Write m' for the product of primes in I present at a site, and $`\beta_{m'}(Q')=\prod_{p\in I,p\mid Q',p\nmid m'}(1-1/p)`$. Define $`H_s=\min(2,1/\beta_1(s))`$, and

```math
g_s=\max\{1,((1/6)\beta_s(3)+(1/3-1/7)\beta_s(1155))/b_0\}.
```

At each non-double i use the same two bands in its own coordinate (z at the larger depth and $`1-z`$ at the smaller), above $`1/t_i`$. Now require the odd difference coprime to 3 and 1155 respectively, and sieved eligibility. Count every potential partner k of mask s with $`k/D_0< H_s(1-g_s y)_+`$. When k is occupied these intervals are valid before internal attacks and disjoint between endpoints.
If k is absent, allocate the same cost from the linear comparison surplus at k. Indeed $`H_s\le\rho(r_k)`$. All requests there have $`y<(1-k/(D_0H_s))/g_s`$. Summing even over all such i, the cost is at most $`D_0 W(r_k)b_0(1-a(k/D_0,r_k))_+`$ up to rounding, by the odd unit densities with the stated filters. This leaves at least $`D_0\epsilon(1-a)_+`$ at each missing site on main terms. The full potential payment to i is A3.

## Step 11 [ledger, uses 8–10, A1–A11]

All requested pieces are disjoint in a chart apart from endpoints, or are payments for absences. Subtract separately each internal attack on a requested piece (odd baseline with its weight). Include overlaps in full. For the far single reserve only, the cost of interference is already deducted in A2. The arithmetic lemma proves that at each non-double, raw reserves net of these charges exceed $`\epsilon`$ in site units on main terms. The proof allows all surrounding colors to be chosen adversarially. In particular nothing compares two assignments at fixed arbitrary H.

## Step 12 [bounded stability, uses 5,7,11]

Let $`H_R^*=\{d\ge1:a(d/D_0,r_d)<1\}`$ among depths through $`N-1`$. At fixed R it has $`m+O_R(1)`$ sites. Apply the linear comparison of Step 5 to the mesh by subtracting the constant b per site. The indicators of H and $`H_R^*`$ have masses differing by $`O_R(1)`$, and $`D_0\sum_{H_R^*} D=D_0^2 bM/2+o_R(m^2)`$. For each missing site the difference contributes $`D_0(b-D)`$, whereas the extra sites contribute nonnegative $`D_0(D-b)`$. Step 10 has spent at most $`b_0`$ of the missing-site coefficient. This gives

```math
\frac{P}{m^2}\ge\gamma_R+\frac{\epsilon}{Mm}
  \left(\sum_{i\in H:t_i>2}W(r_i)+\sum_{k\in H_R^*\setminus H}(1-a(k/D_0,r_k))\right)
  -O_{C,T}(1/R)-o_{R,C,T}(1).
```

Send R to infinity after m. Conversely double all sites of $`H_R^*`$ and repair the count within a bounded box by $`O_R(1)`$ changes. The sieved leading cost before repair is $`D_0^2J_R(h_*)+o_R(m^2)`$ by Steps 6–8 with full odd weight and the exact even cut. Here the odd weight is always 1 on the unmodified set by $`x<\rho\le AV`$, without a crossing requirement on C. Pairs have zero leading cost. Each repair changes this by $`O_R(m)`$. The exact gcd can only decrease the word score. Step 5 proves the asserted sharpness.


## Lineage

The finite equation arose from the separate pure doubling problem. The charging argument builds on [the terminal case, D2–7](../../replication/chair/consecutive/blueprint.md). The lower price here uses a rank comparison, fractional weights at the first odd prime dividing a difference, and payments from absent partners. [A1–11](certificate.md) record the bounds and the failed preliminary tests.
