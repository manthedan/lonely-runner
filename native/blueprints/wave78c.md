# Wave 78C — Master Reduction Theorem & Cross-Paradigm Seam Collapse

*All constants are exact rationals. New cards are `AUDITED` (one `OPEN` summary). Cards in §§A–E have 0 external unaudited ancestors (all cited dependencies are audited or Lean-verified). Only §F (`THM_W78C_REGIME1_ATLAS_REFINEMENT`) has the external unaudited ancestor `INPUT_TWELVE_SPEEDS` via `THM_FINITE_ATLAS` and `THM_RATIONAL_DILATIONS`.*

## A. `THM_W78C_GAP_AMPLIFIER` — Unified Subpolynomial Single-Gap Seam

**Step 1 [uses THM_W27A_MEASURE_FLOOR_RATIOS, THM_W27A_GCD_SUM_ELEMENTARY].**
Let $`k\ge3`$, $`N=k+1`$, $`V=S\sqcup F\subset\mathbb Z_{>0}`$ with $`|V|=k`$, $`|S|=r`$, $`|F|=s=k-r\ge1`$ ($`F`$ nonempty), $`2r\ge k`$.
Fix real $`x>0`$ with $`x/r>1/N`$ and $`\lambda_0\in(0,1]`$ with $`p_{r/x}(S)\ge\lambda_0`$ (equal to $`\operatorname{meas}(G_{x/r}(S))`$ since $`S`$ is finite).
Put $`K_{\mathrm{gap}}(k,r,x,\lambda_0):=\frac{2rs(k+1)(1-\lambda_0)}{(x(k+1)-r)(2r-k+1)^2\lambda_0}`$.
Then $`L(V)>1/N`$ whenever $`\min(F)/\max(S)>K_{\mathrm{gap}}(k,r,x,\lambda_0)\cdot\Gamma_1(F)/s`$.
By `THM_W27A_GCD_SUM_ELEMENTARY` (and trivially $`\Gamma_1(\{f\})=1=\Theta(1)`$ at $`s=1`$), $`\Gamma_1(F)/s\le\Theta(s)=\exp(O(\sqrt{\ln s\ln\ln s}))=k^{o(1)}`$.
Write $`u=r/(k+1)\in[1/2+\delta,1)`$ for fixed $`\delta\in(0,1/2)`$; then $`s<(1-u)(k+1)`$ and $`2r-k+1>(2u-1)(k+1)`$.
If $`x(k+1)-r\ge\gamma_0(k+1)`$ ($`\gamma_0>0`$), then $`K_{\mathrm{gap}}<\frac{2u(1-u)(1-\lambda_0)}{\gamma_0(2u-1)^2\lambda_0}\le\frac{(1-4\delta^2)(1-\lambda_0)}{8\gamma_0\delta^2\lambda_0}`$ since $`(1-t^2)/(2t^2)`$ strictly decreases in $`t=2u-1\in(0,1)`$.
If $`p_{N'}(S)\ge\lambda_0`$ for integer $`N'\le(1-\gamma)(k+1)`$ ($`\gamma\in(0,1)`$), setting $`x=r/N'`$ cancels $`r`$ and gives $`N'/(k+1-N')\le(1-\gamma)/\gamma`$ and $`s<(1/2-\delta)(k+1)`$, so

```math
K_{\mathrm{gap}}(k,r,r/N',\lambda_0) < \frac{(1-\gamma)(1-2\delta)(1-\lambda_0)}{4\gamma\delta^2\lambda_0}.
```


**Step 2 [uses 1, THM_COPRIME_3Q].**
Fix $`0<\delta<1/4`$, $`0<\delta'<1/4-\delta`$, put $`x=3/4-\delta'/2\in(1/2,3/4)`$, and take $`T,\varepsilon,\lambda_0>0`$ from `THM_COPRIME_3Q` at $`c=x`$.
For any $`k\ge3`$, $`V=S\sqcup F\subset\mathbb Z_{>0}`$ ($`|V|=k`$, $`r=|S|\in[(1/2+\delta)(k+1),(3/4-\delta')(k+1)]`$), if $`B_T(S)\le\varepsilon`$ at $`D=2x/r`$ (automatic for large pairwise coprime $`S`$), then $`r\ge2`$, $`s=k-r\ge1`$, $`x(k+1)-r\ge(\delta'/2)(k+1)`$, and $`p_{r/x}(S)\ge\lambda_0`$.
Step 1 gives $`L(V)>1/(k+1)`$ for arbitrary nonempty $`F`$ (even with $`B_T(V)=\Omega(1)`$) whenever $`\min(F)/\max(S)>((1-4\delta^2)/(4\delta^2\delta'))((1-\lambda_0)/\lambda_0)\Theta(s)=k^{o(1)}`$.
The untrimmed limiting width ratio vs $`[1/2,211/400)`$ (`THM_W27A_SUBPOLY_SINGLE_GAP`) is $`(1/4)/(11/400)=100/11>9`$; with fixed interior margins the ratio is $`(1/4-\delta-\delta')/(11/400-\delta-\delta'')`$ (when $`0<\delta+\delta''<11/400`$), or $`(1/4-\delta-\delta')/(11/400)`$ against the untrimmed baseline.

**Step 3 [uses 1, THM_W76C_MULTIGRID].**
Fix $`J\ge1`$, $`0<c\le1`$, $`C\ge2`$, $`R\ge1`$, $`0<\rho<1/2`$, $`\delta,\gamma\in(0,1/2)`$. Let $`\theta(R)=809/1000`$ ($`R=2`$), $`1601/2000`$ ($`R=5/2`$), $`159/200`$ ($`R=3`$), or $`15061/20000`$ (any fixed $`R\ge1`$), and take $`\eta\in(0,1],N_0`$ from `THM_W76C_MULTIGRID` at $`(J,c,C,R,\rho)`$.
For $`k\ge3`$ with $`N':=\lfloor(1-\gamma)(k+1)\rfloor\ge\max(N_0,3)`$, take $`V=A_0\sqcup B_0\sqcup E\sqcup F\subset\mathbb Z_{>0}`$ of size $`k`$ with:
(i) $`A_0\subseteq\bigcup_{i=1}^J g_i([cN',CN']\cap\mathbb Z)`$; (ii) $`B_0\subseteq[M,RM]`$, $`M\ge CN'\max_i g_i`$, $`|B_0|\le\theta(R)N'`$ (allowing $`B_0=\emptyset`$);
(iii) $`|E|\le(\eta/4)N'`$ arbitrary; (iv) $`S=A_0\cup B_0\cup E`$ has $`r=|S|\ge(1/2+\delta)(k+1)`$ and $`s=|F|=k-r\ge1`$.
Since $`|A_0\cup B_0|=r-|E|>(1/4+\delta)(k+1)>0`$, `THM_W76C_MULTIGRID` gives $`p_{N'}(A_0\cup B_0)\ge\eta`$; for $`N'\ge3`$ the union bound gives $`p_{N'}(S)\ge\eta-2|E|/N'\ge\eta/2=:\lambda_0`$ (or $`\lambda_0=\eta`$ when $`E=\emptyset`$).
Step 1 yields $`L(V)>1/(k+1)`$ whenever $`\min(F)/\max(S)>\frac{(1-\gamma)(1-2\delta)(2-\eta)}{4\gamma\delta^2\eta}\Theta(s)`$ (factor $`\frac{(1-\gamma)(1-2\delta)(1-\eta)}{4\gamma\delta^2\eta}`$ when $`E=\emptyset`$).
At $`\gamma=\delta=1/10`$, $`R=2`$, this constant is $`180(2-\eta)/\eta`$ (or $`180(1-\eta)/\eta`$ at $`E=\emptyset`$). For `EX_W78C_MULTIGRID_PLUS_GAP` ($`|A_0|=\lfloor0.08N\rfloor`$, $`|B_0|=\lfloor0.72N\rfloor`$), $`|B_0|/N'=4/5+O(1/N')\le809/1000`$ for all $`N\ge100`$ (while failing at $`N=25`$, where $`|B_0|/N'=18/22=9/11>809/1000`$).

**Step 4 [uses 1, THM_GAIN55].**
Plugging `THM_GAIN55` ($`x=211/400`$, $`\lambda_0=10^{-14}`$) recovers `THM_W27A_SUBPOLY_SINGLE_GAP` on fixed interior subintervals of $`[1/2,211/400)`$ (endpoint blowup prevents uniform $`O(\Theta(k))`$ across the untrimmed interval).
Separately, without Parseval: take $`N\ge4`$, $`S\subset\mathbb Z_{>0}`$ ($`1\le r=|S|\le N`$, $`H=\max S`$, $`p_N(S)\ge\eta>0`$), and nonempty $`F\subset\mathbb R_{>0}`$ ($`1\le s=|F|<N/2`$).
Define $`L_{\mathbb R}(U):=\sup_{t\in\mathbb R}\min_{v\in U}\|vt\|`$ (which equals $`L(U)`$ when $`U\subset\mathbb Z_{>0}`$).
Set $`\sigma=\eta N/(4r)\le N/4\le N/2-1`$ and $`r_0=\sigma/(HN)=\eta/(4rH)`$. Dropping measure $`\le r(2\sigma/N)=\eta/2`$ leaves $`t_0\in[0,1)`$ whose arc $`I=[t_0-r_0,t_0+r_0]\subset(-1/4,5/4)`$ (length $`2r_0\le1/2<1`$) clears $`S`$ strictly at $`1/N`$.
For each $`f\in F`$, if $`m\ge1`$ closed intervals $`[(j-1/N)/f,(j+1/N)/f]`$ meet $`I`$, their centers span $`\le2r_0+2/(fN)`$, giving $`m\le2r_0f+1+2/N`$ and $`\operatorname{meas}(I\cap B_f)\le4r_0/N+2(N+2)/(fN^2)`$ (trivial for $`m=0`$).
Dividing by $`2r_0`$ and summing over $`F`$ gives $`\operatorname{meas}(I\setminus\bigcup_{f\in F}B_f)>0`$ and $`L_{\mathbb R}(S\cup F)>1/N`$ (and $`p_N(S\cup F)>0`$ on $`\mathbb R/\mathbb Z`$ when $`F\subset\mathbb Z_{>0}`$) whenever $`\min(F)/\max(S)>K_{\mathrm{Lip}}(r,s,N,\eta):=4rs(N+2)/(\eta N(N-2s))`$.

## B. `THM_W78C_NEAR_EXTREMAL_HIGH_TAIL` — High-Tail Immunity Near Extremal Charts

**Step 5 [uses THM_CASE2_ALL_HEIGHT, THM_TWO_SIDED_NEAR_UNIT_SAT, THM_W62E_TRANSFER].**
Let $`n\to\infty`$, $`V_n\subset\mathbb Z_{>0}`$, $`|V_n|=k=n-1`$, with **strict** failure $`L(V_n)<1/n`$.
Fix $`C\in[1,2+1/256]`$ and assume $`U_n\subseteq V_n\cap g_n[1,Cn]`$ ($`g_n\in\mathbb Z_{>0}`$) satisfies $`p_n(U_n)\to0`$.
Set $`\widetilde U_n:=U_n/g_n\subseteq[1,Cn]`$ ($`|\widetilde U_n|\le n-1`$, $`p_n(\widetilde U_n)\to0`$).
From any subsequence, pass to a further subsequence along which the counting measures of $`\widetilde U_n`$ have a weak limit profile (`OBJ_ACTUAL_COVER`).
Case 2 gives $`|\widetilde U_n\Delta m[1,n]|=o(n)`$ for some integer $`1\le m\le C<3`$ (`THM_CASE2_ALL_HEIGHT`); Case 1 is excluded for $`C\le2`$ (`THM_TWO_SIDED_NEAR_UNIT_SAT`) and for $`2<C\le2+1/256`$ (`THM_W62E_TRANSFER`).
Thus $`\min_{m\in\{1,2\}}|U_n\Delta(mg_n)[1,n]|=o(n)`$ along the full sequence. Choosing minimizing $`m_n\in\{1,2\}`$ and setting $`g_n'=m_ng_n`$, we get $`|U_n|=n-o(n)`$, $`U_n':=\{b\in[1,n]:g_n'b\in V_n\}`$ of size $`n-o(n)`$, and $`|V_n\setminus g_n'[1,n]|=o(n)`$.

**Step 6 [uses 5, THM_W68E_STRICT_GRIDS].**
For $`v\in V_n\setminus g_n'[1,n]`$ write $`v/g_n'=a_v/b_v`$ reduced, and split into $`E_n=\{\max(a_v,b_v)\le n^8\}`$ and $`T_n=\{\max(a_v,b_v)>n^8\}`$.
From $`\tau(a)\le2\sqrt a`$, $`\min(1/b,n/a)\le\sqrt{n/(ab)}`$, and $`M(a_v)\le|T_n|<n`$, every $`v\in T_n`$ has $`\tau(a_v)\min(1/b_v,n/a_v)\le2\min(n/\sqrt{a_v},\sqrt{n/b_v})<2n^{-3}`$, so `OBJ_W68E_LIFT_WEIGHT` obeys $`\Lambda_{g_n'}(T_n)\le(\log^2(2n)/n)\cdot n^2\cdot2n^{-3}=2\log^2(2n)/n^2\to0`$.
At $`(C_{\mathrm{sg}},\kappa)=(1,1/4)`$ let $`c,\delta>0`$ be the absolute constants of `THM_W68E_STRICT_GRIDS`. Eventually $`|U_n'|\ge3n/4`$, $`|E_n|\le cn`$, $`\Lambda_{g_n'}(T_n)\le c`$, so all but $`\le\delta n/(4\log n)`$ orders $`q`$ with $`|q/n-2|<\delta`$, $`1-\varphi(q)/q<\delta`$ divide some $`a_v<n^2`$ with $`b_v<n`$ in $`g_n'U_n'\cup E_n`$.
By PNT, $`((2+\delta/2)n,(2+\delta)n)`$ holds $`(\delta/2-o(1))n/\log n`$ primes ($`1-\varphi(p)/p=1/p<\delta`$ eventually); none divides $`[1,n]`$ ($`p>2n>n`$) and no two divide one $`a_v<n^2`$ ($`p_1p_2>4n^2>n^2`$).
Hence $`\#\{v\in V_n\setminus g_n'[1,n]:a_v<n^2,b_v<n\}\ge(\delta/4-o(1))n/\log n`$.
Corollary: any sequence of $`n-1`$ distinct positive integers retaining $`n-o(n)`$ points of some $`g_n'[1,n]`$ whose outsiders all satisfy $`\max(a_v,b_v)>n^8`$ obeys $`L(V_n)\ge1/n`$ eventually (applying `THM_W68E_STRICT_GRIDS` directly with $`E_n=\emptyset`$).

## C. `THM_W78C_CHART_VALUATION_WALL` — Tight-Chart $`p`$-Adic Escape

**Step 7 [uses THM_W76A_MAJORITY, THM_W74B_THREE_LEVELS, THM_W75B_FOUR, THM_W66C_2ADIC_REGIME_COLLAPSE].**
Let $`V_k\subset\mathbb Z_{>0}`$ be primitive of size $`k`$, with either: (a) $`L(V_k)\le c/k`$ for fixed $`c\le94/125`$ and $`k\ge4`$ ($`N_k=\lceil k/c\rceil`$; since $`(94/125)(k+1)<k`$ iff $`k\ge4`$, this gives strict $`L(V_k)<1/(k+1)`$), or (b) weak exact-LRC failure $`L(V_k)\le1/(k+1)`$ ($`c=1`$, $`N_k=k+1`$). (For $`k=3`$, `THM_W76A_MAJORITY` applies directly to $`L(V_3)\le1/4`$, not to $`c/3=94/375>1/4`$.)
Put $`R_p=\max_{v\in V_k}\nu_p(v)`$ ($`p=2,3`$). Then: (i) $`\#\{\nu_3=R_3\}\le\lfloor k/2\rfloor`$ ($`k\ge3`$); (ii) $`\#\{\nu_2\ge R_2-2\}\le\lfloor k/2\rfloor`$ ($`k\ge16`$); (iii) $`\#\{\nu_2\ge R_2-3\}\le\lceil k/2\rceil+1`$ ($`k\ge2056`$); (iv) for $`k\ge2`$, $`E_k=\{v\in V_k:2\mid v\}\ne\emptyset`$ and $`\operatorname{lcm}_{v\in E_k}(v/2)\ge2^{\lfloor k/2\rfloor-1}`$.

**Step 8 [uses 7, THM_POLYNOMIAL_HEIGHT_MAJORITY].**
If $`U_k\subseteq V_k`$ satisfies $`p_{N_k}(U_k)\to0`$, then $`\liminf|U_k|/N_k\ge51/100`$ (`THM_POLYNOMIAL_HEIGHT_MAJORITY` as $`b\to0`$).
Set $`\Delta(c):=51/100-c/2`$: $`\Delta(c)\ge67/500`$ for $`c\le94/125`$ ($`\ge67/376>1/6`$ of $`k`$), $`\Delta(3/4)=27/200`$ ($`9/50`$ of $`k`$), $`\Delta(1)=1/100`$.
As $`k\le cN_k`$, subtracting Step 7(i)–(iii) forces $`\ge(\Delta(c)-o(1))N_k`$ elements of $`U_k`$ into each of $`\{\nu_3\le R_3-1\}`$, $`\{\nu_2\le R_2-3\}`$ ($`k\ge16`$), and $`\{\nu_2\le R_2-4\}`$ ($`k\ge2056`$).
Suppose $`U_k`$ is a tight chart at step $`G_k`$ with weak profile $`f_1\in[0,1]`$ on $`\mathbb R_{>0}\times\mathbb A_f`$ ($`\int f_1=\sigma_1\in[51/100,c]`$, so $`f_1\in L^1`$ and $`\sigma_1>c/2`$).
Since $`\{y_2=0\}`$ has Haar measure zero on $`\mathbb R_{>0}\times\mathbb A_f`$, monotone/dominated convergence gives $`\int_{\{\nu_2(y)\ge m\}}f_1\uparrow\sigma_1>c/2`$ as $`m\to-\infty`$ and $`\downarrow0<c/2`$ as $`m\to+\infty`$ (with Haar mass $`2^{-m}`$ on $`K`$ for $`m\ge0`$).
Hence $`m_2^*(f_1):=\max\{m\in\mathbb Z:\int_{\{\nu_2(y)\ge m\}}f_1>c/2\}\in\mathbb Z`$ is finite.
By monotone convergence pick fixed $`C,D\ge1`$ so the compact truncation $`[1/C,C]\times((D!)^{-1}K\cap\{\nu_2(y_f)\ge m_2^*(f_1)\})`$ (clopen in $`\mathbb A_f`$, null real boundary) still has integral $`>c/2+\varepsilon`$.
Weak convergence gives $`\#\{u\in U_k:\nu_2(u)\ge\nu_2(G_k)+m_2^*(f_1)\}\ge(c/2+\varepsilon/2)N_k>\lceil k/2\rceil+1`$ eventually, forcing $`R_2\ge\nu_2(G_k)+m_2^*(f_1)+4`$ eventually ($`k\ge2056`$; $`+3`$ for $`k\ge16`$).
Similarly, for any fixed $`m\in\mathbb Z`$ with $`\int_{\{\nu_3(y)=m\}}f_1>c/2`$, compact clopen truncation on $`\{\nu_3=m\}`$ yields $`\#\{u\in U_k:\nu_3(u)=\nu_3(G_k)+m\}>k/2`$ eventually, hence $`R_3\ge\nu_3(G_k)+m+1`$ eventually.

## D. `THM_W78C_REGIME1_CHART` — Unique Tight Chart Collapse for $`c\le94/125`$

**Step 9 [uses THM_EFFECTIVE_COVER, THM_ADELIC_ATLAS, THM_POLYNOMIAL_HEIGHT_MAJORITY].**
Let $`V_k\subset\mathbb Z_{>0}`$ be primitive, $`|V_k|=k\to\infty`$, $`L(V_k)\le c/k`$ with fixed rational $`c\le94/125`$, and set $`N_k:=\lceil k/c\rceil`$.
Since $`1/N_k\le c/k<1/2`$ (for $`k\ge2`$) and $`cN_k-k<c`$, the union bound over $`V_k`$ yields

```math
p_{N_k}(V_k)\le 2k(c/k-1/N_k)=2(cN_k-k)/N_k<2c/N_k\to0.
```

Also $`\limsup 2k_{\mathrm{eff}}(V_k)/N_k\le2c\le188/125=1.504`$.
By `THM_EFFECTIVE_COVER`, for every $`T_N\to\infty`$ some nonempty $`U_k\subseteq V_k`$ has $`p_{N_k}(U_k)\to0`$ and $`\max(U_k)/\gcd(U_k)\le N_kT_{N_k}`$.
Hence for each integer $`m\ge4`$ some fixed $`L_m\ge1`$ gives $`h_k^{(m)}\in\mathbb Z_{>0}`$ with $`p_{N_k}(V_k\cap h_k^{(m)}[1,L_mN_k])\le1/m`$ eventually (else diagonalize $`k_j`$ with $`T_{N_{k_j}}=j`$).
Extract a cardinality atlas (`THM_ADELIC_ATLAS`: charts $`U_{i,k}`$ at pairwise separated $`G_{i,k}`$, masses $`\sigma_i>0`$, remainder $`W_k`$ of mass $`w`$, tail upper mass $`\delta_J\to0`$).
Choose $`J_m`$ with $`\delta_{J_m}\le1/(2m)`$ and diagonalize so $`h_k^{(m)}/G_{i,k}`$ is eventually fixed rational or diverges in reduced height for all $`m\ge4`$, $`i\le J_m`$.
At most one $`i(m)\le J_m`$ has fixed ratio to $`h_k^{(m)}`$; separated charts and $`W_k`$ each meet $`h_k^{(m)}[1,L_mN_k]`$ in $`o(N_k)`$ labels.
Absence of such $`i(m)\le J_m`$ yields $`1\le p_{N_k}(V_k\cap h_k^{(m)}[1,L_mN_k])+2\delta_{J_m}+o(1)\le2/m+o(1)\le1/2+o(1)`$, contradiction.
Thus $`\limsup p_{N_k}(U_{i(m),k})\le2/m\le1/2`$, forcing $`\sigma_{i(m)}\ge1/4`$ by union bound; since $`\sum\sigma_i\le94/125<1`$, at most 3 charts qualify.
Pigeonhole fixes $`i_*`$ with $`p_{N_k}(U_{i_*,k})\to0`$. By `THM_POLYNOMIAL_HEIGHT_MAJORITY`, $`51/100\le\sigma_{i_*}\le c\le94/125`$.
Thus complement mass $`w+\sum_{i\ne i_*}\sigma_i\le c-51/100\le121/500<1/4<51/100`$, proving uniqueness, $`r\le w\le121/500<1/2`$ ($`1-2r\ge129/250`$), and limiting ratios $`\liminf|U_{i_*,k}|/k\ge255/376>2/3`$ and $`\limsup|V_k\setminus U_{i_*,k}|/k\le121/376<1/3`$.

## E. `THM_W78C_MASTER_REDUCTION` — Two-Normalization Classification

**Step 10 [uses 1–9, THM_GAIN55, THM_COPRIME_3Q, THM_VARIABLE_PALM, THM_W39A_EFFECTIVE_COPRIME, THM_COPRIME_SHELLS, THM_W76E_MAJORITY, THM_W76E_TIGHT_CHART, THM_W32A_FIRST, THM_W37A_BURST_BRIDGE, THM_W41B_TRIPLES, THM_W66A_GRID_COMPLEXITY, THM_TWO_GRIDS, THM_REPLACEMENT_RIGIDITY, THM_MISSING_1_D].**
Two separate tests at different normalizations classify primitive sequences $`V_k`$ ($`|V_k|=k\to\infty`$):
- **Test I — Asymptotic $`c`$-failure ($`L(V_k)\le c/k`$, fixed $`c\le94/125`$, $`N_k=\lceil k/c\rceil`$):**
  - $`c\le211/400`$: **EMPTY** for all $`k\ge2`$ (`THM_GAIN55`).
  - $`211/400<c\le94/125`$: Branch IIb is **EMPTY**. After extraction: (I.1) $`B_T(V_k)>\varepsilon`$ eventually for $`c<3/4`$ (`THM_COPRIME_3Q`), $`\liminf\Xi(V_k)>0`$ at $`\ell_v=2/(N_kv)`$ for $`c=3/4`$ (`THM_VARIABLE_PALM`), non-coprime for all $`c\le94/125`$ (`THM_W39A_EFFECTIVE_COPRIME`, `THM_COPRIME_SHELLS`); (I.2) Step 9 unique tight chart $`U_{1,k}`$ ($`\sigma_1\in[51/100,c]`$, complement $`\le121/500`$, height $`\le N_kT_{N_k}`$ sublists); (I.3) For $`k\ge4`$, Test I inherits the weak and strict exclusions of Test II at $`n=k+1`$ since $`c/k<1/n`$. Separately, at $`N_k=\lceil k/c\rceil`$ the multigrid exclusion uses $`|E_k|\le(\eta/2-\varepsilon_0)N_k`$ for fixed $`\varepsilon_0>0`$, giving miss at least $`2\varepsilon_0`$ against $`p_{N_k}<2c/N_k`$. The chart transfers since $`p_{k+1}(U_k)\le p_{\lceil k/c\rceil}(U_k)`$ and $`\lceil k/c\rceil/(k+1)\to1/c`$ preserves tightness after fixed rescaling of boxes. Escape is $`\Delta(c)=51/100-c/2`$ at the ceiling scale and $`\Delta(1)=1/100`$ at the exact scale.
- **Test II — Exact-LRC failure ($`N_k=k+1`$, $`p_{N_k}(V_k)=0`$):**
  - *Weak exclusions (*w*) valid at $`L(V_k)\le1/(k+1)`$:* non-coprime; Step 7–8 valuation escape ($`\Delta(1)=1/100`$ in IIa); Step 1–3 gap prohibitions (`THM_W78C_GAP_AMPLIFIER`); `THM_W76C_MULTIGRID` (+ arbitrary $`|E_k|<(\eta/2)N_k`$); $`R_3(400(k+1))>1/30`$ (`THM_W41B_TRIPLES`); `THM_W66A_GRID_COMPLEXITY`; `THM_MISSING_1_D` applied at **$`N=k`$** (targeting $`1/(k+1)`$); `THM_TWO_GRIDS` measure part (when $`0<e\le1/2`$, $`B=2^{124}/e^{10}`$, $`N_k\ge(384B^2/e)^2`$, $`m_i\le(1-e)N_k`$).
  - *Strict exclusions (*s*) requiring $`L(V_k)<1/(k+1)`$:* Step 5–6 (`THM_W78C_NEAR_EXTREMAL_HIGH_TAIL`), `THM_W68E_STRICT_GRIDS`, `THM_TWO_GRIDS` (unrestricted $`m_i`$), `THM_REPLACEMENT_RIGIDITY` ($`n=k+1`$).
  - *Atlas split at $`L(V_k)\le1/(k+1)`$:* **Branch IIa** (unique tight chart $`U_{1,k}`$, $`\sigma_1\in[51/100,1]`$, complement $`\le49/100`$, $`r\le w\le49/100`$, $`\Delta(1)=1/100`$): existence of a sequence with strict failure $`L<1/N_k`$ and a tight covering chart is equivalent by `THM_W76E_TIGHT_CHART`+`THM_W76E_MAJORITY` to failure of universal $`F`$ / `OPEN_W74E_COMPACT_LOADS`; for bounded-height integer-normalized sublists $`U_{1,k}/g_k\subseteq[1,CN_k]`$ ($`C>2+1/256`$), Case 1 is `OPEN_CASE1_ALL_CN` while Case 2 gives near-extremal structure $`|U_{1,k}\Delta(mg_k)[1,N_k]|=o(N_k)`$ plus the outsider problem. **Branch IIb** (no covering chart, $`P>0`$): `THM_W32A_FIRST` gives $`r\ge1/2`$, $`w\ge1/2`$, $`\sum_{i\ge1}\sigma_i\le1/2`$, excluding any finite grid majority $`\ge(1/2+\kappa)N_k`$; splits into **IIb-1** ($`\sum\sigma_i=0`$, $`w=1`$: centered-grid-sparse almost cover with $`\limsup Q_{N_k}>1/8`$, and $`\limsup Q_{N_k}\ge1/3`$ non-strict if translated-sparse, by `THM_W37A_BURST_BRIDGE`; background context only: finite dilation-intensity covering processes) and **IIb-2** ($`0<\sum\sigma_i\le1/2`$, $`w\ge r\ge1/2`$: residual target `OPEN_ADELIC_JOINING`).

## F. `THM_W78C_REGIME1_ATLAS_REFINEMENT` (Conditional on `INPUT_TWELVE_SPEEDS`)

**Step 11 [uses THM_W78C_REGIME1_CHART, THM_FINITE_ATLAS, THM_RATIONAL_DILATIONS, THM_SOLENOID_REALIZATION].**
In Test I ($`211/400<c\le94/125`$), `THM_FINITE_ATLAS` supplies anchors $`g_k`$ ($`|V_k\cap g_k[CN_k]|\ge N_k/3`$, pairwise ratio height $`\le B`$, $`D_B(V_k,ag_k/d,N_k)\ge c'`$, $`\Delta_B(V_k,ag_k/d,N_k)\ge(c'-94/125)/(n_Bt_B(t_B-1))>0`$ for $`1\le a,d\le R`$ and any rational $`c'\in(94/125,c_*)`$, $`c_*=3873307/5045040`$).
Colliding with Step 9's $`|U_{1,k}|/N_k\ge51/100-o(1)`$ inside $`|V_k|\le cN_k`$ gives $`|U_{1,k}\cap g_k[CN_k]|\ge(1/3+51/100-c-o(1))N_k\ge(137/1500-o(1))N_k`$ ($`+1/100`$ over `THM_FINITE_ATLAS` Step 7's $`61/750`$), forcing $`H(g_k,G_{1,k})=O(1)`$.
The zero-miss Solenoid Realization table of $`U_{1,k}`$ has mass $`\sigma_1\le94/125<c_*`$ (gap $`1985923/126126000`$), forcing multi-prime valuation interactions at every normalization $`\rho\in\mathbb Q_{>0}`$.

## G. `BARRIER_W78C_SEAM_CEILINGS` — Narrowed Exact Obstructions

**Step 12 [uses THM_W76C_MULTIGRID, THM_W76C_DIVISION, THM_EFFECTIVE_COVER, THM_VARIABLE_PALM, THM_COPRIME_3Q, BARRIER_W76E_GATE_JOINING, BARRIER_W27A_GAMMA1_UNBOUNDED, THM_W76A_MAJORITY, THM_W74B_THREE_LEVELS].**
Five narrowed seam ceilings:
(1) *Small-index return kill (`EX_W78C_SMALL_INDEX_KILL`):* for $`A=g[1,\lfloor cN\rfloor]`$ with $`c\ge\rho`$, every $`t`$ with $`gt=(a+x/N)/j\in W_\rho`$ ($`2\le j\le\lfloor\rho N\rfloor`$) hits $`v=gj\in A`$ at $`\|vt\|=x/N<\rho/N<1/N`$. Likewise in `THM_W76C_DIVISION` Step 4's return event $`E`$ with group step $`G=g`$ and index bound $`2Q\le j\le\lfloor c_G\epsilon_G N/(2(K+1))\rfloor`$, whenever $`c>c_G\epsilon_G/(2(K+1))`$ every such $`j`$ lies in $`A/g`$, hitting at $`\|vt\|=x/N\le2\epsilon_G/N<1/(2N)<1/N`$.
(2) *Sufficient-range ladder (not exact ceilings):* proved universal/class ranges reach $`211/400`$ (`THM_GAIN55`), $`3/4`$ (`THM_COPRIME_3Q`, `THM_VARIABLE_PALM`—with `THM_VARIABLE_PALM` also giving fixed $`c>3/4`$ under $`B_T\le\varepsilon`$), $`94/125`$ (`THM_EFFECTIVE_COVER`), $`15061/20000`$ uniformly and $`159/200,1601/2000,809/1000`$ at $`R=3,5/2,2`$ (`THM_W76C_MULTIGRID`) as tail-density caps; none eliminates Branch IIb on $`(94/125,1]`$.
(3) At fixed aperture $`(c,C,D)`$ an $`o(N)`$ omission is absorbed. General tightness only makes the omitted proportion small as the aperture varies. One still needs it below $`\eta(J,c,C,R,\rho)/2`$ for that same aperture.
(4) *Subset-vs-superset & single-band baseline:* $`L(U)\ge L(V)`$ blocks applying $`p`$-adic majority theorems to $`U_{1,k}`$ alone without $`R_p(V_k)`$; Branch IIa escape drops from $`67/500`$ to $`1/100`$; for $`B\subset[M,RM]`$ alone, $`t=1/((R+1)M)`$ already yields $`L(B)\ge1/(R+1)`$ (exceeding $`1/N`$ for $`N>R+1`$), so `THM_W76C_MULTIGRID`'s non-trivial LRC content requires $`A\ne\emptyset`$. `BARRIER_W76E_GATE_JOINING` blocks 3-gate pairwise closure of `OPEN_ADELIC_JOINING`.
(5) *Gap-engine ceilings:* Step 4's $`K_{\mathrm{Lip}}=4rs(N+2)/(\eta N(N-2s))`$ scales as $`\Theta(N)`$ in the linear-block regime ($`r,s=\Theta(N)`$, $`\eta`$ bounded below, $`N-2s=\Theta(N)`$), strictly weaker than Step 1's $`k^{o(1)}`$ (and scales differently when $`s=o(N)`$ or $`N-2s=o(N)`$), while `BARRIER_W27A_GAMMA1_UNBOUNDED` blocks uniform $`O(1)`$ $`\Gamma_1(F)/s`$.

**Background comparison outside Step 12.** The rational-dilation value $`c_*=3873307/5045040`$ is a conditional coupling-score bound, distinct from the W76C tail-density caps.
