# Wave 77B · Conditional Poisson transference for G ⊔ R

Fix an integer $`N\ge3`$, put $`w=2/N`$ and let $`\|x\|`$ be the distance to $`\mathbb Z`$. Let $`H_r=\{t\in\mathbb R/\mathbb Z:\|rt\|<1/N\}`$, so $`\mu(H_r)=w`$.
For finite $`V\subset\mathbb Z_{>0}`$ put $`\Omega_N(V)=\{t:\|vt\|\ge1/N\ \text{for all}\ v\in V\}`$ and $`p_N(V)=\mu(\Omega_N(V))`$.
Throughout G and R are disjoint finite sets of positive integers, $`n=|R|\ge1`$, $`\Omega=\Omega_N(G)`$ and $`p_G=\mu(\Omega)>0`$.
Let $`I(\Omega)`$ be the number of closed components with disjoint interiors of $`\Omega`$, zero for the whole circle. The complement of $`\Omega_N(V)`$ is a union of $`\sum_{v\in V}v`$ open arcs, so $`I(\Omega_N(V))\le\sum_{v\in V}v`$.
Naive conditional Poisson transference asserts $`p_N(G\sqcup R)\ge p_G(1-w)^n`$ whenever the relative energy of R vanishes. We identify the right relative energy, prove transference sharp in the abstract moment LP at Poisson data, find its exact ceiling and give the true conditional law beyond pairs.

## THM_W77B_PEELING

**Step 1 [OBJ_W77B_RELATIVE_ENERGY].** With $`V=G\sqcup R`$ the arithmetic relative energy is $`B_T(R|G)=|V|^{-2}\#\{(u,v):u\ne v\in V,\ \{u,v\}\cap R\ne\emptyset,\ \max(u,v)/\gcd(u,v)\le T\}`$.
Thus $`|V|^2B_T(V)=|G|^2B_T(G)+|V|^2B_T(R|G)`$ for the reduced-ratio energy of `oracle.exact_B_T`, taking the grid contribution as zero for empty G.
For t uniform on $`\Omega`$ let $`X(t)=\sum_{r\in R}1_{H_r}(t)`$ and $`S_j=\mathbb E_\Omega\binom Xj`$. The analytic relative energies are

```math
\kappa_1=S_1-nw=\sum_{r\in R}\Bigl(\frac{\mu(\Omega\cap H_r)}{p_G}-w\Bigr),\qquad \kappa_2=S_2-\binom n2w^2=\sum_{\{r,r'\}\subset R}\Bigl(\frac{\mu(\Omega\cap H_r\cap H_{r'})}{p_G}-w^2\Bigr)
```

and $`Δ_N(R|G)=\kappa_1-(2/n)\kappa_2`$. All three vanish at Poisson data.
For the pair profile $`f_N(u)=\mu\{\theta:\|\theta\|\ge1/N,\ \|\theta+u\|\ge1/N\}=1-2w+\mu(H_1\cap(H_1-u))`$ for nonzero integer d define the kernel $`K_N(d|G)=p_G^{-1}\int_\Omega f_N(dt)\,dt-(1-w)^2`$.

**Step 2 [uses 1].** The function $`\varphi(y)=\int_0^y(1_{H_1}(u)-w)\,du`$ is 1-periodic. With z the fractional part of y it equals $`\min(z,1/N)+\max(0,z-1+1/N)-wz`$.
Since $`\int_a^b1_{H_1}(rt)\,dt=w(b-a)+(\varphi(rb)-\varphi(ra))/r`$, every finite union of closed arcs with disjoint interiors $`\Omega=\bigcup_i[a_i,b_i]\subset[0,1]`$ satisfies the peeling identity

```math
\mu(\Omega\setminus H_r)=(1-w)\mu(\Omega)-\beta_r(\Omega),\qquad \beta_r(\Omega)=\frac1r\sum_i\bigl(\varphi(rb_i)-\varphi(ra_i)\bigr)
```

In particular $`\kappa_1=p_G^{-1}\sum_{r\in R}\beta_r(\Omega)`$ exactly.

**Step 3 [uses 2].** $`\varphi`$ has maximum $`(1-w)/N`$ at $`z=1/N`$ and minimum $`-(1-w)/N`$ at $`z=1-1/N`$. Hence $`|\beta_r(\Omega)|\le I(\Omega)\,\omega_r`$ with $`\omega_r=2(1-w)/(Nr)`$, and $`\beta_r=0`$ on the whole circle.
The bound is attained. For $`G=\{1\}`$, $`\Omega=[1/N,1-1/N]`$ and $`r\equiv-1\bmod N`$ we get $`rb\equiv1/N`$ and $`ra\equiv1-1/N`$. So $`p_N(\{1,r\})=(1-w)^2-\omega_r`$, while $`r\equiv1\bmod N`$ gives $`(1-w)^2+\omega_r`$.

**Step 4 [uses 2–3].** Order $`R=(r_1,\ldots,r_k)`$ and put $`\Omega_j=\Omega_N(G\cup\{r_1,\ldots,r_j\})`$. Iterating Step 2 gives $`p_N(G\sqcup R)=(1-w)^kp_G-\sum_{j=1}^k(1-w)^{k-j}\beta_{r_j}(\Omega_{j-1})`$.
Lacunary corollary (max ∅ = 0). Fix $`0<\epsilon<1`$, $`P_0=p_G`$ and $`P_j=(1-\epsilon)(1-w)P_{j-1}`$. Choose $`r_j>\max(G\cup\{r_i:i<j\})`$ with $`r_j\ge2(\sum G+\sum_{i<j}r_i)/(\epsilon NP_{j-1})`$.
By induction $`|\beta_{r_j}(\Omega_{j-1})|\le\epsilon(1-w)P_{j-1}`$ and $`\mu(\Omega_j)\ge P_j`$. So any G with $`p_G>0`$ takes any number k of extra speeds with $`p_N(G\sqcup R)\ge p_G((1-\epsilon)(1-w))^k`$.
Finite benchmark for THM_QUADRATIC_ISOLATION: for $`n=12`$ and $`V=[1,11]\setminus\{5,7\}`$ we have $`p_{12}(V)=1633/11880`$. The chain 131, 1077, 17628, 633250 at $`\epsilon=1/2`$ gives 13 speeds with $`p_{12}>0`$.

## THM_W77B_FIBER

**Step 5 [OBJ_W77B_FIBER].** A block is a list of distinct shapes $`(s_i,d_i)`$ with integers $`s_i\ge1`$ and $`d_i`$. At positive integer scale M with positive realized speeds it gives $`R_M=\{s_iM+d_i\}`$. Put $`D=\sum_i|d_i|`$ and define the fiber density
$`\rho(t)=\mu\{\theta:\|s_i\theta+d_it\|\ge1/N\ \text{for all}\ i\}`$. Moving t by $`\delta`$ shifts the $`s_i`$ arcs of the i-th hit set by $`|d_i\delta|/s_i`$. So $`\rho`$ is $`2D`$-Lipschitz.

**Step 6 [uses 5].** Let $`\Omega`$ be a finite union of arcs, $`\omega:\mathbb R/\mathbb Z\to[0,1]`$ be $`\Lambda`$-Lipschitz and M be a positive integer with every $`s_iM+d_i>0`$. Then

```math
\Bigl|\int_\Omega\omega(t)\,1\bigl[\|(s_iM+d_i)t\|\ge1/N\ \forall i\bigr]\,dt-\int_\Omega\omega\rho\Bigr|\le\frac{5D+\Lambda+2I(\Omega)}{M}
```

On the window $`[j/M,(j+1)/M)`$ write $`t=(j+\theta)/M`$. Then $`(s_iM+d_i)t\equiv s_i\theta+d_it`$ because $`s_ij\in\mathbb Z`$.
Inside the window $`d_it`$ moves by at most $`|d_i|/M`$. So the indicator differs from its value at $`t_j=j/M`$ only on a $`\theta`$-set of measure at most $`4|d_i|/M`$. Thus the window integral lies within $`4D/M^2`$ of $`\rho(t_j)/M`$.
Also $`\int\rho`$ over the window lies within $`D/M^2`$ of $`\rho(t_j)/M`$, and freezing $`\omega`$ at $`t_j`$ costs at most $`\Lambda/(2M^2)`$. At most $`2I(\Omega)`$ windows meet the boundary, each costing at most $`1/M`$. Sum over the M windows.

**Step 7 [uses 6].** Take blocks $`b=1,\ldots,B`$ at scales $`M_b`$ with data $`D_b,\rho_b,R^b`$. Put $`\Omega_b=\Omega_N(G\cup R^1\cup\cdots\cup R^b)`$ and $`I_b=\sum G+\sum_{c\le b}\sum R^c\ge I(\Omega_b)`$. Then

```math
\Bigl|p_N\Bigl(G\cup\bigcup_bR^b\Bigr)-\int_\Omega\prod_b\rho_b\Bigr|\le\sum_b\frac{5D_b+2\sum_{c>b}D_c+2I_{b-1}}{M_b}
```

Telescope from $`b=B`$ down. Compare $`\int_{\Omega_b}\prod_{c>b}\rho_c`$ with $`\int_{\Omega_{b-1}}\rho_b\prod_{c>b}\rho_c`$ by Step 6. There $`\omega=\prod_{c>b}\rho_c`$ is $`2\sum_{c>b}D_c`$-Lipschitz.
This is the true conditional law: as the scales separate, the clearance measure tends to $`\int_\Omega\prod_b\rho_b`$ and not to $`p_G(1-w)^n`$.

**Step 8 [uses 6–7].** (a) Singleton blocks $`(1,0)`$ give $`\rho\equiv1-w`$, so lacunary speeds are Poisson with error $`\sum_b2I_{b-1}/M_b`$.
(b) If all $`d_i=0`$ then $`\rho\equiv p_N(S)`$ with $`S=\{s_i\}`$. Endpoints of $`\Omega`$ are $`(cN\pm1)/(gN)`$ with $`g\in G`$. So if $`N\operatorname{lcm}(G)`$ divides M, then $`\Omega`$ is a union of whole periods of $`Mt`$ and $`p_N(G\cup MS)=p_Gp_N(S)`$ exactly.
(c) For $`(s_i,d_i)=(1,iL)`$ with $`0\le i<k`$ we get $`\rho(t)=\rho_k(Lt)`$. Here $`\rho_k(u)`$ is the uncovered measure of the k arcs of length w centred at $`0,-u,\ldots,-(k-1)u`$.

**Step 9 [uses 6].** Let f be integrable and 1-periodic with mean m, and let F be the 1-periodic primitive of $`f-m`$ with $`F(0)=0`$. For every integer $`d\ne0`$, $`\int_a^bf(dt)\,dt-(b-a)m=(F(db)-F(da))/d`$.
(a) If f is even then F is odd, so it vanishes on $`\tfrac12\mathbb Z`$. If $`G=\emptyset`$ or $`N\operatorname{lcm}(G)\mid2d`$, every endpoint times d lies in $`\tfrac12\mathbb Z`$, so $`\int_\Omega f(dt)\,dt=p_Gm`$ exactly.
(b) If $`0\le f\le1`$ then F oscillates by at most $`2m(1-m)\le1/2`$, so the error is at most $`I(\Omega)/(2|d|)`$.
(c) For $`f=f_N`$ the part $`\mu(H_1\cap(H_1-u))\ge0`$ has mean $`w^2`$, so F oscillates by at most $`w^2`$. Hence $`|K_N(d|G)|\le4I(\Omega)/(N^2|d|p_G)`$, and $`K_N(d|G)=0`$ when $`N\operatorname{lcm}(G)\mid2d`$.
In a translated block the pair $`(i,i')`$ has the limit $`p_G((1-w)^2+K_N(d_{i'}-d_i|G))`$ by Step 6 with two shapes.

## THM_W77B_TRANSFERENCE

**Step 10 [uses 1–2].** For integers $`0\le x\le n`$ we have $`1[x=0]\ge(1-x)(1-x/n)=1-x+x(x-1)/n`$. Averaging over $`\Omega`$ gives $`\Pr_\Omega(X=0)\ge1-S_1+(2/n)S_2`$. Substitute Step 1:

```math
p_N(G\sqcup R)\ge p_G\bigl(\Phi_N(n)-Δ_N(R|G)\bigr),\qquad \Phi_N(n)=\frac{(N-2)(N+2-2n)}{N^2}=(1-w)\Bigl(1+w-\frac{2n}N\Bigr)
```

This is the conditional transference $`p_N(G\sqcup R)\ge p_G\Phi(n/N)-\mathrm{Err}`$ with $`\mathrm{Err}=p_GΔ_N(R|G)`$. Here $`|\kappa_1|\le2(1-w)I(\Omega)\sum_{r\in R}r^{-1}/(Np_G)`$ by Step 3.

**Step 11 [uses 10].** Sharpness concerns the abstract moment LP at Poisson data. Over all laws of X on $`\{0,\ldots,n\}`$ with $`\mathbb EX=nw`$ and $`\mathbb EX(X-1)=n(n-1)w^2`$, the minimum of $`\Pr(X=0)`$ is $`\Phi_N(n)`$ whenever $`2n<N+2`$.
The minimum is attained by the law $`p_n=w^2`$, $`p_1=nw(1-w)`$ and $`p_0=\Phi_N(n)`$ (for $`n=1`$, $`p_1=w`$). The inequality of Step 10 is the matching dual certificate, $`y=(1,0,0,1,1/n,0)`$ in the row order of `verify.py`.

**Step 12 [uses 3, 7, 9, 10].** Under the separation of Step 7, $`\kappa_1\to0`$, and pairs from different blocks contribute zero to $`\kappa_2`$ because single shapes have $`\rho\equiv1-w`$.
A pair inside block b contributes $`p_G^{-1}\int_\Omega\rho^b_{ii'}-(1-w)^2`$, with $`\rho^b_{ii'}`$ the two-shape fiber density. For translated blocks this is $`K_N(d_{i'}-d_i|G)`$.
In general Δ_N tends to −2/n times the sum of these normalized deviations over all within-block pairs. Only for translated blocks do we use the limit $`Δ_N(R|G)=-(2/n)\sum_b\sum_{i<i'}K_N(d^b_{i'}-d^b_i|G)`$, which is at most $`(8I(\Omega)/(nN^2p_G))\sum_b\sum_{i<i'}|d^b_{i'}-d^b_i|^{-1}`$ in absolute value.

## BARRIER_W77B_NAIVE_POISSON · AP3 deficit in the Poisson pair limit

**Step 13 [uses 3–4].** Single speeds. By Step 3 every $`r\equiv-1\bmod N`$ over $`G=\{1\}`$ violates the naive bound by $`\omega_r`$, although $`B_T(\{r\}|G)=0`$ for $`T<r`$.
Exact screen: for $`6\le N\le30`$, $`G=[1,m]`$ with $`1\le m<\lfloor N/2\rfloor`$ and r in $`[N^2,N^2+12)`$ coprime to $`\operatorname{lcm}(G)`$, 231 of 896 cases violate. The worst is $`N=6`$, $`G=\{1,2\}`$, $`r=41`$, where $`p=40/123<41/123`$.
Prefixes of length 1≤k≤N−m−2 of the primes above $`N^2`$ over G=[1,m], 1≤m<⌊N/2⌋, for $`N\in\{8,10,12,14\}`$ violate in 103 of 120 cases. The worst is $`N=10`$, $`G=[1,4]`$, four primes, with ratio $`42568021875/54355924672<4/5`$. These primes are not lacunary. They form one translated block near $`N^2`$, where the pair kernel of Step 9 and the block laws of Steps 14–15 take over.

**Step 14 [uses 6, 9].** Pair level. Take $`N\ge4`$, $`G=\{1\}`$ and $`R=\{M,M+1\}`$. Then $`B_T(R|G)=0`$ for all $`T<M`$, but on $`\Omega`$ we have $`\mu(H_1\cap(H_1-t))=(w-\|t\|)_+`$ with integral $`1/N^2`$. So

```math
\lim_{M\to\infty}p_N(\{1,M,M+1\})=p_G(1-w)^2-\frac{3N-8}{N^3},\qquad \text{error}\le\frac7M
```

Naive Poisson fails for $`M>7N^3/(3N-8)`$, for example $`M=113,225,2305`$ at $`N=4,8,30`$.
Here $`K_N(1|\{1\})=1/(N^2p_G)-w^2<0`$, so $`Δ_N(R|G)>0`$ detects the defect. $`B_T`$ sees only the multiplicative height of ratios, while conditional pair interaction is governed by the additive difference d.

**Step 15 [uses 8–9].** Triple level at vanishing pair defects in the limit. Fix a positive integer L. Let $`N\ge6`$, so $`w\le1/3`$. The three arcs centred at $`0,-u,-2u`$ have pairwise overlaps $`(w-\|u\|)_+`$, $`(w-\|u\|)_+`$ and $`(w-\|2u\|)_+`$, each of mean $`w^2`$.
A triple point needs $`2\|u\|<w`$, and then the triple overlap is $`(w-2\|u\|)_+`$ with mean $`w^2/2`$. By inclusion–exclusion,

```math
\mathbb E\rho_3=1-\frac6N+\frac{10}{N^2},\qquad (1-w)^3-\mathbb E\rho_3=\frac2{N^2}\Bigl(1-\frac4N\Bigr)>0,\qquad \mathbb E\rho_2=(1-w)^2
```

and $`\Phi_N(3)=(N-2)(N-4)/N^2<\mathbb E\rho_3`$. Take $`R=\{M,M+L,M+2L\}`$, so $`B_T(R|G)=0`$ for $`T<M/\max(2L,\max G)`$, with $`\max\emptyset=0`$.
If $`G=\emptyset`$ or $`N\operatorname{lcm}(G)\mid2L`$, then Step 9(a) with $`d=L`$ gives the limit $`p_G\,\mathbb E\rho_3`$ and all three pair limits $`p_G(1-w)^2`$. Thus each conditional single and pair hit moment tends to w and w² respectively. So $`\kappa_1,\kappa_2,Δ_N(R|G)\to0`$ while naive Poisson fails by $`p_G(2/N^2)(1-4/N)`$.
For arbitrary G the deficit survives once $`L>I(\Omega)N^2/(4p_G(1-4/N))`$ by Step 9(b). Some smaller L lie above Poisson: over $`G=\{1,2\}`$ at $`N=8`$ the limits are $`171/640`$ and $`239/896`$ at $`L=5,7`$, against $`135/512`$.

**Step 16 [uses 6, 15].** Explicit height: $`N=8`$, $`G=\{1,2\}`$, $`L=8`$, $`D=24`$. The fiber error $`(15L+2\sum G)/M=126/M`$ is below the gap $`5/512`$ once $`M\ge12903`$.
At $`M=12903`$ we have $`B_T(R|G)=0`$ for $`T\le6450`$ and $`p=1092822764723/4304368775454<135/512=p_G(1-w)^3`$. The analytic defect here is nonzero. Each pair is within $`86/M`$ of $`9p_G/16`$ after re-basing at its smaller speed.
Long progressions: at $`N=30`$, $`\mathbb E\rho_{15}=136673/450450<(6/7)(14/15)^{15}`$.

## BARRIER_W77B_PAIR_CEILING

**Step 17 [uses 10–11].** Let $`2n\ge N+2`$, $`\lambda=nw\ge1+w`$, $`a=\lfloor\lambda\rfloor`$ and $`f=\lambda-a`$. Let $`\mu_2=n(n-1)w^2=\lambda^2-\lambda w`$.
The law on $`\{a,a+1\}`$ with mean $`\lambda`$ has $`\mathbb EX(X-1)=a(2\lambda-a-1)`$, and $`\mu_2`$ exceeds this by $`f^2-fw+a(1-w)>0`$.
The law on $`\{1,n\}`$ with mean $`\lambda`$ has $`\mathbb EX(X-1)=n(\lambda-1)`$, and this exceeds $`\mu_2`$ by $`n(1-w)(nw-1-w)\ge0`$. Both supports lie in $`[1,n]`$ since $`n(1-w)\ge1`$. A mixture of the two laws matches both moments with no mass at zero.
Realize it exchangeably: draw X, then a uniform X-subset of n labels. The n events have probability w each and pairwise intersections $`w^2`$, yet they cover the space.
So no transference whose input is only the first two conditional moments, such as $`Δ_N(R|G)`$ or $`(\kappa_1,\kappa_2)`$, can force positivity once $`2n\ge N+2`$, even at $`\kappa_1=\kappa_2=0`$. With Step 11 the exact ceiling is $`n\le\lfloor(N+1)/2\rfloor`$.

**Step 18 [uses 17].** The first moment alone forces positivity iff $`n<N/2`$. So pairs buy exactly one more speed, $`n=N/2`$ or $`(N+1)/2`$.
Degree three with Poisson triple data stays positive for $`n\le3N/4`$. Indeed $`1-nw+\binom n2w^2-\binom n3w^3=P_3(\lambda)+\lambda^2(\lambda-1)/(2n)-\lambda^3/(3n^2)`$ with $`P_3(\lambda)=\sum_{j\le3}(-\lambda)^j/j!`$ decreasing and $`P_3(3/2)=1/16`$.
The case $`n=1`$ is $`1-w`$. For $`\lambda\le1`$ and $`n\ge2`$ use $`P_3\ge1/3`$ and remainder at least $`-2/(27n)-1/(3n^2)`$. For $`1<\lambda\le3/2`$ the remainder exceeds $`-9/(8n^2)>-1/16`$ once $`n\ge5`$, and $`n\le4`$ forces $`N<8`$, which is checked exactly.
Step 15 shows that triple data of structured blocks are not Poisson. For every listed upper cap θ of THM_W76C_MULTIGRID, N≥6 gives (2θ−1)N≥3 and hence ⌊θN⌋>⌊(N+1)/2⌋. That theorem permits tails beyond the pair ceiling, so it cannot follow from the first two conditional moments of the tail hit count at their Poisson values.

## Replay

**Step 19 [uses 1–18].** `verify.py` uses exact `Fraction` arcs. It checks 782 peeling identities with the bound of Step 3 for $`3\le N\le30`$, the equality family against `oracle.exact_p_N`, the k-step identity, and the lacunary and isolation chains.
It also checks the screens of Step 13 and the 340 kernel bounds of Step 9(c). It checks the fiber error bounds at concrete heights for progressions, dilated, mixed and two-scale blocks, where the two-scale limit is 43/256. For N=8, G={1}, shapes (1,0),(2,1), the integral is 13/32 and its conditional value is 13/24.
Finally it checks the AP3 laws of Steps 15–16, the relative Kwerel bound with Bonferroni 2 and 3 on hit distributions, the LP primal laws and dual certificates for $`N\le30`$ and $`n\le2N`$, the zero-clearance laws, the ladder and the comparison with THM_W76C_MULTIGRID.
