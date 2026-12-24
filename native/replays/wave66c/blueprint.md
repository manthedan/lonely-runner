# Wave 66C · 2-Adic Valuation-Adapted Bochner Certificates & Affine-Core Coset Transport

## Definitions (`OBJ_W66C_ANISOTROPIC_BOCHNER`, `OBJ_W66C_2ADIC_CHARACTER`)

Step 1 [setup]. Let $`V=(v_1,\dots,v_k)\in\mathbb{Z}_{>0}^k`$ be distinct positive integer speeds with $`\gcd(V)=1`$, $`k\ge 2`$, and $`0<\delta<1/2`$.
For any phase vector $`\alpha\in\mathbb{T}^k`$, define $`L(V;\alpha)=\max_{t\in\mathbb{T}}\min_{1\le i\le k}\|v_it+\alpha_i\|_{\mathbb{T}}`$ and $`L(V)=L(V;0)`$.
Partition the index set $`[k]=I_O\sqcup I_E`$ with $`I_O=\{i:2\nmid v_i\}\neq\emptyset`$, $`I_E=\{i:2\mid v_i\}`$, and speed sets $`O=\{v_i:i\in I_O\}`$, $`E=\{v_i:i\in I_E\}`$ (so $`V=O\sqcup E`$ as a set).
Let $`R=\max_{1\le i\le k}\nu_2(v_i)`$, top stratum index set $`I_R=\{i:\nu_2(v_i)=R\}`$, top stratum speed set $`V_R=\{v_i:i\in I_R\}`$, top stratum speed gcd $`g_R=\gcd(V_R)=\gcd\{v_i:i\in I_R\}`$,
and when $`R\ge 1`$ let $`R_-=\max\{\nu_2(v_i):i\notin I_R\}`$ be the next lower valuation. Put $`D(V)=\gcd\{v_j-v_i:1\le i<j\le k\}`$ and
$`m_*(E)=\min\{m\in 2\mathbb{Z}_{>0}:m\nmid v_e\ \forall v_e\in E\}`$ ($`2`$ if $`E=\emptyset`$).
Write $`\Lambda_v=v^\perp\cap\mathbb{Z}^k`$, $`\Sigma(m)=\sum_{i=1}^k m_i`$, $`\Lambda_v^{(r)}=\{m\in\Lambda_v:\Sigma(m)=r\}`$, $`\Lambda_v^0=\Lambda_v^{(0)}`$,
$`\Lambda_v^{\mathrm{even}}=\{m\in\Lambda_v:\Sigma(m)\text{ even}\}`$, $`\Lambda_v^{\mathrm{odd}}=\Lambda_v\setminus\Lambda_v^{\mathrm{even}}`$, and
$`g_{E,p}(V)=\min\{\|m_{I_E}\|_p^p:m\in\Lambda_v^{\mathrm{odd}}\}`$ for $`p\in\{1,2\}`$, with $`g_{E,p}(V)=\infty`$ when $`E=\emptyset`$.

Step 2 [anisotropic Bochner functional]. For each $`i\in[k]`$, let $`h_i\in L^2(\mathbb{T})`$ be nonnegative with $`\int_{\mathbb{T}}h_i=1`$, supported on an interval
of length $`r_i\in(0,1/2-\delta]`$. Its autocorrelation $`\phi_i=h_i*\tilde{h}_i`$ is continuous, even, nonnegative, vanishes for $`\|x\|_{\mathbb{T}}\ge r_i`$
(nonzero set contained in $`(-r_i,r_i)\subseteq(-(1/2-\delta),1/2-\delta)`$, total width $`2r_i\le 1-2\delta`$), and has absolutely summable Fourier weights
$`w_{i,n}=|\widehat{h}_i(n)|^2\ge 0`$ with $`w_{i,0}=1`$. Put $`w_m=\prod_{i=1}^k w_{i,m_i}`$. For any phase $`\alpha\in\mathbb{T}^k`$, term-by-term integration gives

```math
\Delta_h(V,\delta;\alpha):=\int_0^1\prod_{i=1}^k\phi_i(v_it+\alpha_i-\tfrac12)\,dt
  =\sum_{m\in\Lambda_v}(-1)^{\Sigma(m)}\cos(2\pi m\cdot\alpha)\,w_m.
```

Write $`\Delta_h(V,\delta)=\Delta_h(V,\delta;0)=E_w(h)-O_w(h)`$ with $`E_w=\sum_{\Lambda_v^{\mathrm{even}}}w_m`$ and $`O_w=\sum_{\Lambda_v^{\mathrm{odd}}}w_m`$.
Since $`\prod_i\phi_i\ge 0`$ vanishes outside $`\{\min_i\|v_it+\alpha_i\|_{\mathbb{T}}>\delta\}`$, $`\Delta_h(V,\delta;\alpha)>0\implies L(V;\alpha)>\delta`$,
with equivalence when every $`\phi_i>0`$ on $`(-(1/2-\delta),1/2-\delta)`$.

## THM_W66C_AFFINE_POLARIZATION · Exact 2-adic reduction & uniqueness of $`\alpha=0`$ on $`\Lambda_v^0`$

Step 3 [1–2, 2-adic factorization]. For every $`m\in\Lambda_v`$, reducing $`\sum_i m_iv_i=0`$ mod $`2`$ gives $`\sum_{i\in I_O}m_i\equiv 0\pmod 2`$, so
$`\chi_0(m):=(-1)^{\Sigma(m)}=(-1)^{\sum_{i\in I_E}m_i}`$. Substituting $`u=t+1/2`$ maps $`v_it-1/2\equiv v_iu`$ for $`i\in I_O`$ and $`v_it-1/2\equiv v_iu-1/2`$ for $`i\in I_E`$.
Putting $`\Phi_O(u)=\prod_{i\in I_O}\phi_i(v_iu)\ge 0`$ and $`P_O(s)=\int_0^1\Phi_O(u)\cos(2\pi su)\,du=\sum_{m_{I_O}\cdot v_{I_O}=s}\prod_{i\in I_O}w_{i,m_i}`$, we obtain
$`0\le P_O(s)\le P_O(0)=\sum_{m_{I_O}\in\Lambda_{v_{I_O}}}w_{I_O}(m_{I_O})`$ for all $`s\in\mathbb{Z}`$, and

```math
\Delta_h(V,\delta)=\int_0^1\Phi_O(u)\prod_{i\in I_E}\phi_i(v_iu-\tfrac12)\,du
  =\sum_{m_{I_E}\in\mathbb{Z}^{I_E}}(-1)^{\sum_{i\in I_E}m_i}w_{I_E}(m_{I_E})\,P_O(m_{I_E}\cdot v_{I_E}).
```

Step 4 [1–2, affine-coset grading]. Write $`v_i=v_1+c_iD(V)`$. For $`m\in\Lambda_v`$, $`0=v_1\Sigma(m)+D(V)\sum_i m_ic_i`$; since $`\gcd(v_1,D(V))=\gcd(V)=1`$,
$`D(V)\mid\Sigma(m)`$. Conversely $`v_je_i-v_ie_j\in\Lambda_v`$ has coordinate sum $`v_j-v_i`$, so $`\Sigma(\Lambda_v)=D(V)\mathbb{Z}`$. This gives a split short exact sequence
$`0\to\Lambda_v^0\to\Lambda_v\xrightarrow{\Sigma/D(V)}\mathbb{Z}\to 0`$. Define $`F_h(\theta)=\int_0^1\prod_{i=1}^k\phi_i(v_it+\theta)\,dt\ge 0`$ and
$`W_r(h)=\sum_{m\in\Lambda_v^{(r)}}w_m=\int_0^1 F_h(\theta)\cos(2\pi r\theta)\,d\theta`$. Then $`W_r(h)=0`$ for $`D(V)\nmid r`$, $`0\le W_r(h)\le W_0(h)`$ (strict for $`r\neq 0`$
since $`F_h>0`$ near $`0`$), $`F_h(0)=E_w+O_w`$, and $`\Delta_h(V,\delta)=F_h(1/2)=W_0(h)+2\sum_{q\ge 1}(-1)^{qD(V)}W_{qD(V)}(h)`$.

Step 5 [4, character uniqueness on $`\Lambda_v^0`$]. Because $`\gcd(V)=1`$, $`\Lambda_v`$ is saturated of rank $`k-1`$ with mod-$`2`$ annihilator $`\mathbb{F}_2(v\bmod 2)=\mathbb{F}_2\mathbf{1}_{I_O}`$.
Thus assigning $`B\subseteq[k]`$ (half-shift $`\alpha_B=\frac12\mathbf{1}_B`$) to $`\chi_B(m)=(-1)^{\sum_{i\notin B}m_i}`$ surjects onto $`\operatorname{Hom}(\Lambda_v,\{\pm 1\})`$ with fibers $`\{B,B\triangle I_O\}`$ (the $`t\mapsto t+1/2`$ gauge),
giving $`2^{k-1}`$ half-integer classes. Applying $`\operatorname{Hom}(-,\{\pm 1\})`$ to the split exact sequence of Step 4 yields exactness of
$`1\to\operatorname{Hom}(\mathbb{Z},\{\pm 1\})\to\operatorname{Hom}(\Lambda_v,\{\pm 1\})\xrightarrow{\mathrm{res}}\operatorname{Hom}(\Lambda_v^0,\{\pm 1\})\to 1`$.
Hence $`|\ker(\mathrm{res})|=2`$, consisting of the trivial class $`\mathbf{1}`$ ($`B\in\{[k],I_E\}`$, $`L=1/2`$) and $`\chi_*(m)=(-1)^{\Sigma(m)/D(V)}`$.
When $`D(V)`$ is odd ($`E\neq\emptyset`$), $`\chi_*=\chi_0`$ ($`B\in\{\emptyset,I_O\}`$) is the unique nontrivial half-integer gauge class keeping all of $`\Lambda_v^0`$ positive;
every other nontrivial half-integer class (all $`2^{k-1}-2`$ of them, including `EX_W31A_HALF_K6` and `EX_W31A_HALF_K8`) surjects $`\Lambda_v^0\twoheadrightarrow\{\pm 1\}`$.

Step 6 [4–5, uses THM_W62A_AFFINE_CORE]. By `THM_W62A_AFFINE_CORE`, for every fixed $`0<\xi<1/2`$ and large $`k`$, any miss $`L(V)\le 1/(k+1)`$ produces
$`\ge(1/2-\xi)k`$ linearly independent bounded-support sublinear-$`\ell_1`$ relations in $`\Lambda_v^0`$. By Steps 3–5 every integer combination $`m`$ of these rows has
$`\chi_0(m)=+1`$, contributes to $`W_0(h)`$ at $`\alpha=0`$ with positive sign and nonnegative weight $`w_m\ge 0`$, and satisfies $`\sum_{i\in I_E}m_i\equiv 0\pmod 2`$.

Step 7 [4, difference-gcd collapse]. If $`D(V)`$ is even then $`E=\emptyset`$, $`\Lambda_v^{\mathrm{odd}}=\emptyset`$, $`\Delta_h(V,\delta)\ge 1`$ for all $`\delta<1/2`$, and $`L(V)=1/2`$.
If $`D(V)\ge 3`$ is odd, Step 4 makes $`F_h`$ $`1/D(V)`$-periodic, so $`F_h(1/2)=F_h(1/(2D(V)))`$. For any $`\delta<(D(V)-1)/(2D(V))`$, $`1/(2D(V))<1/2-\delta`$;
whenever every $`\phi_i`$ is positive on the full allowed interval $`(-(1/2-\delta),1/2-\delta)`$ (e.g. full-radius tents), $`\prod_i\phi_i(v_it+1/(2D(V)))>0`$ near $`t=0`$,
whence $`\Delta_h(V,\delta)>0`$ and $`L(V)\ge(D(V)-1)/(2D(V))\ge 1/3`$.

## THM_W66C_2ADIC_REGIME_COLLAPSE · Qualitative zero-phase collapses

Step 8 [1–3, top 2-adic stratum Bochner limit]. If $`R=0`$, then $`E=\emptyset`$ and $`L(V)=1/2`$. Assume now $`R\ge 1`$ (so $`I_R\subsetneq[k]`$). Write $`v_i=c_ig_R`$ ($`i\in I_R`$, all $`c_i`$ odd, $`\gcd(c_i)=1`$),
with Bézout integers $`\sum_{i\in I_R}a_ic_i=1`$ (necessarily $`\sum a_i`$ odd). For $`t\in\mathbb{T}`$, $`v_it\equiv 1/2\pmod 1\ \forall i\in I_R\iff g_Rt=\sum a_iv_it\equiv 1/2\pmod 1\iff t=t_j:=(2j+1)/(2g_R)`$ ($`0\le j<g_R`$).
Let $`\mu_R=\frac{1}{g_R}\sum_{j=0}^{g_R-1}\delta_{t_j}`$ be the uniform probability measure on $`\{t_j\}`$. Take anisotropic tents $`\phi_i^{(\varepsilon)}(x)=\frac1\varepsilon(1-\|x\|/\varepsilon)_+`$ on $`i\in I_R`$
and fixed continuous $`\phi_i>0`$ on $`(-(1/2-\delta),1/2-\delta)`$ for $`i\notin I_R`$. For $`\varepsilon<\min(1/(4\sum|a_i|),1/(2\max V))`$, $`\|v_it-1/2\|<\varepsilon\ \forall i\in I_R`$ forces $`\|g_Rt-1/2\|<1/4`$,
decomposing into $`g_R`$ disjoint intervals $`t_j+s`$ carrying identical peak profiles $`\Psi_\varepsilon(s)=\prod_{i\in I_R}\phi_i^{(\varepsilon)}(v_is)`$ of integral $`Z_\varepsilon>0`$. By uniform continuity,

```math
\lim_{\varepsilon\to 0^+}\frac{\Delta_{h(\varepsilon)}(V,\delta)}{g_RZ_\varepsilon}
  =\int_{\mathbb{T}}\prod_{i\notin I_R}\phi_i(v_it-\tfrac12)\,d\mu_R(t)
  =\frac{1}{g_R}\sum_{j=0}^{g_R-1}\prod_{i\notin I_R}\phi_i\!\left(v_i\frac{2j+1}{2g_R}-\frac12\right).
```

Step 9 [8, stratum union bound & sharpness]. Continue with $`R\ge 1`$. For each $`i\notin I_R`$, put $`d_i=\gcd(v_i,g_R)`$, $`a_i=v_i/d_i`$, $`q_i=g_R/d_i`$. Since $`\nu_2(v_i)<R=\nu_2(g_R)`$,
$`q_i`$ is even and $`a_i`$ is odd with $`\gcd(a_i,2q_i)=1`$. As $`j`$ ranges over $`\mathbb{Z}/g_R\mathbb{Z}`$, $`v_it_j=a_i(2j+1)/(2q_i)\bmod 1`$ is uniform over the $`q_i`$ odd fractions $`(2s+1)/(2q_i)`$.
Because $`2q_i\delta<q_i`$, the bad count $`\|u/(2q_i)\|\le\delta`$ on odd $`u\in[1,2q_i-1]`$ is $`2\lfloor q_i\delta+1/2\rfloor`$, giving failure fraction
$`p_i(\delta)=2\lfloor q_i\delta+1/2\rfloor/q_i`$. Notice $`p_i(\delta)=0`$ when $`q_i<1/(2\delta)`$; for any positive integer $`M\ge 1`$ and $`x=q_i\delta\in[n-1/2,n+1/2)`$ ($`n\ge M`$),
$`2n/x\le 4n/(2n-1)\le 4M/(2M-1)\le 4`$. Thus $`\sum_{i\notin I_R}p_i(\delta)<1`$ implies a positive limit in Step 8, hence $`\Delta_{h(\varepsilon)}(V,\delta)>0`$ for small $`\varepsilon>0`$ and $`L(V)>\delta`$.
In particular, for every $`R\ge 1`$ and all heights, $`L(V)\ge 1/(4|V\setminus V_R|)`$ (closing strict LRC whenever $`|V_R|>(3k-1)/4`$, and whenever $`|V_R|>(1-\frac{2M-1}{4M})k`$ for a positive integer $`M`$ under a 2-adic gap
$`2^{R-R_-}\ge(M-1/2)(k+1)`$). On `EX_W66C_STRATUM_SHARP` ($`V_{b,k}=\{1,3,\dots,2m-1\}\sqcup\{2m(2j+1):0\le j<k-m\}`$, $`m=2^b`$, $`g_R=2m`$), the $`m`$ lower odd speeds form one representative from each of the $`m`$ antipodal odd pairs
$`\{\pm a\}\bmod 4m`$; for every peak $`t_j=(2j+1)/(4m)`$, multiplying by the odd unit $`2j+1\in(\mathbb{Z}/4m\mathbb{Z})^\times`$ permutes those pairs, so one lower speed hits $`\{\pm 1\}\bmod 4m`$ and gives
$`\min_{v\in V_{b,k}}\|vt_j\|=1/(4m)=1/(4|V\setminus V_R|)`$, showing exact sharpness of $`\mu_R`$.

Step 10 [1–3, bounded/low-lcm even-sector collapse]. Let $`E\subset 2\mathbb{Z}_{>0}`$ be finite nonempty and $`m=m_*(E)`$ (even). At $`t_*=1/m`$, every odd $`v\in O`$ has $`m\nmid v`$, so
$`\|vt_*\|\ge 1/m`$, and every $`v_e\in E`$ has $`m\nmid v_e`$, so $`\|v_et_*\|\ge 2/m>1/m`$. This time witnesses the uniform lower bound $`L(O\sqcup E)\ge 1/m_*(E)`$ for every finite odd set $`O`$, and for every $`\delta<1/m_*(E)`$,
$`\Delta_h(O\sqcup E,\delta)>0`$ whenever every $`\phi_i`$ is positive throughout $`(-(1/2-\delta),1/2-\delta)`$ (e.g. full-radius tents). Conversely on $`V_N=\{1,3,\dots,2N-1\}\sqcup E`$, any limit point $`t_*`$
of maximizers $`t_N`$ satisfies $`\inf_{v\text{ odd}}\|vt_*\|>0`$, forcing $`t_*=a/q`$ rational ($`\gcd(a,q)=1`$) with $`q`$ even (else $`v=q`$ kills $`t_*`$) and $`q\nmid v_e\ \forall v_e\in E`$, so $`q\ge m_*(E)`$;
since the clearances decrease with inclusion, choosing odd $`v\equiv a^{-1}\pmod q`$ gives $`\limsup_N L(V_N)\le 1/q\le 1/m_*(E)`$ by continuity along the convergent subsequence. Thus $`L(V_N)\to 1/m_*(E)`$, giving the matching upper bound on the infimum over finite odd sets. Put $`r=m_*(E)/2-1\ge 1`$. Every $`j\in\{1,\dots,r\}`$ divides $`v_e/2`$ for some $`v_e\in E`$, so $`d_r:=\operatorname{lcm}(1,\dots,r)\mid\operatorname{lcm}_{v\in E}(v/2)`$.
For Nair's bound: $`d_{2n+1}\int_0^1 x^n(1-x)^n\,dx\ge 1`$ and $`\int_0^1 x^n(1-x)^n\,dx\le 4^{-n}`$ give $`d_{2n+1}\ge 2^{2n}`$ for all $`n\ge 0`$ (covering $`r=1`$), while $`d_{2n}\int_0^1 x^{n-1}(1-x)^n\,dx\ge 1`$ and
$`\int_0^1 x^{n-1}(1-x)^n\,dx\le 2^{-(2n-1)}`$ give $`d_{2n}\ge 2^{2n-1}`$ for all $`n\ge 1`$; thus $`d_r\ge 2^{r-1}`$ for all $`r\ge 1`$. Hence $`m_*(E)\le 4+2\lfloor\log_2\operatorname{lcm}_{v\in E}(v/2)\rfloor`$,
and any zero-phase miss $`L(V)\le 1/(k+1)`$ forces $`m_*(E)\ge k+1`$, $`r\ge\lfloor k/2\rfloor`$, and $`\operatorname{lcm}_{v\in E}(v/2)\ge 2^{\lfloor k/2\rfloor-1}`$.
In contrast, for $`E=\{8\}`$ and half-shift $`\alpha_B`$ ($`(\alpha_B)_v=1/2`$ on $`B=\{v\in O:v\equiv 3\pmod 4\}`$, $`0`$ outside) on $`V_N=\{1,3,\dots,2N-1\}\cup\{8\}`$, $`t=1/12`$ gives $`L(V_N;\alpha_B)\ge 1/12`$ for all $`N`$.
By compactness of $`\mathbb{T}`$ and monotonicity of $`L(V_N;\alpha_B)`$, any limit point $`t_*`$ of maximizers satisfies $`\inf_v\|vt_*+(\alpha_B)_v\|\ge\lim_{N\to\infty}L(V_N;\alpha_B)\ge 1/12`$; the zero-phase subsequence $`v=4n+1\notin B`$ rules out irrational $`t_*`$ (since $`\{(4n+1)t_*\bmod 1\}`$ is dense), so $`t_*=a/q`$ ($`\gcd(a,q)=1`$).
Odd $`q`$ is killed by $`q`$ or $`3q\equiv 1\pmod 4`$ ($`\notin B`$), $`q=2s`$ ($`s`$ odd) is killed by $`s`$ or $`3s\equiv 3\pmod 4`$ ($`\in B`$), and $`q\in\{4,8\}`$ is killed by $`8\notin B`$; hence $`4\mid q`$ and $`q\ge 12`$ (so $`\gcd(4,q)=4\in\{2,4\}`$).
Because $`a^{-1}\bmod q`$ is odd, one sign in $`av\equiv\pm 1\pmod q`$ is compatible with $`v\equiv 1\pmod 4`$ ($`\notin B`$), giving $`\inf_v\|vt_*+(\alpha_B)_v\|\le 1/q\le 1/12`$; thus $`\lim_{N\to\infty}L(V_N;\alpha_B)=1/12<1/6=1/m_*(\{8\})`$.

Step 11 [1–3, anisotropic even-projected odd girth]. Let $`E\neq\emptyset`$, $`L(V)\le\delta<1/2`$, $`h=1/2-\delta`$, $`a=1/(4h^2)=1/(1-2\delta)^2`$.
Take $`h_i(x)=\frac{\pi}{2h}\cos(\frac{\pi x}{h})\mathbf{1}_{|x|\le h/2}`$, $`\phi_i=h_i*\tilde{h}_i`$, and $`p_i=(a+\frac{1}{4\pi^2}\partial_x^2)\phi_i=\frac{1}{8h^2}(h_i(x+h/2)+h_i(x-h/2))`$.
Then $`p_i`$ is continuous, vanishes for $`|x|\ge h`$ and at $`0`$, is $`>0`$ on $`0<|x|<h`$, and has $`\widehat{p}_i(m)=(a-m^2)w_{i,m}=O((1+|m|)^{-2})`$.
For each $`e\in I_E`$, $`\int_0^1 p_e(v_et-1/2)\prod_{j\neq e}\phi_j(v_jt-1/2)\,dt=0`$ while $`\int_0^1 p_e(v_et)\prod_{j\neq e}\phi_j(v_jt)\,dt>0`$ (integrand $`>0`$ on $`(0,h/\max V)`$).
Subtracting gives $`2\sum_{m\in\Lambda_v^{\mathrm{odd}}}(a-m_e^2)w_m>0`$. Summing over $`e\in I_E`$ yields $`\sum_{\Lambda_v^{\mathrm{odd}}}w_m(|E|a-\|m_{I_E}\|_2^2)>0`$, with
$`\sum_{\Lambda_v^{\mathrm{odd}}}w_m=F_h(0)/2>0`$. Thus some $`m\in\Lambda_v^{\mathrm{odd}}`$ satisfies $`\|m_{I_E}\|_2^2<|E|/(1-2\delta)^2`$ and $`\|m_{I_E}\|_1<|E|/(1-2\delta)`$.
Taking $`\delta=L(V)<1/2`$ yields $`L(V)>1/2-|E|/(2g_{E,1}(V))`$ and $`L(V)>1/2-\frac12\sqrt{|E|/g_{E,2}(V)}`$, independent of $`|O|`$.

## BARRIER_W66C_COSET_TRANSPORT · Sharp obstructions to affine-only and shift-invariant transport

Step 12 [4, affine-core domination barrier]. From Step 4, $`W_0(h)-O_w(h)=\Delta_h(V,\delta)-2\sum_{q\ge 1}W_{2q}(h)`$. Whenever $`L(V)\le\delta`$ (every tight set),
$`\Delta_h(V,\delta)=0`$ so $`W_0(h)\le O_w(h)`$ for every anisotropic $`h`$, strictly whenever any $`W_{2q}(h)>0`$. For an $`L^2`$-continuous family of windows $`h(\delta)`$ satisfying strict inequality
$`W_{2q}(h(L(V)))>0`$ for some $`q\ge 1`$ at $`\delta=L(V)`$, continuity implies $`W_0(h(\delta))<O_w(h(\delta))`$ on an open subcritical interval $`(L(V)-\varepsilon,L(V)]`$.
Even on non-tight `{1,2,3,4,6,9}` ($`L=1/5>1/7`$), exact degree-$`7`$ Lagrange quadrature in `verify.py` gives $`W_0(h)=\frac{1347390583233985831}{465117187500000000}<5.366<O_w(h)`$.

Step 13 [2–4, shift-invariant coset-transport impossibility]. Let $`\mu\in\mathcal{P}(\Lambda_v^{\mathrm{odd}})`$ be ANY probability measure (finite or infinite support) with
$`D(m):=\sum_{u\in\Lambda_v^{\mathrm{odd}}}\mu(u)w_{m+u}-w_m\ge 0`$ for all $`m\in\Lambda_v^{\mathrm{odd}}`$. Since $`m\mapsto m+u`$ bijects $`\Lambda_v^{\mathrm{odd}}\to\Lambda_v^{\mathrm{even}}`$,
Tonelli gives $`\sum_{\Lambda_v^{\mathrm{odd}}}D(m)=E_w-O_w=\Delta_h(V,\delta)<\infty`$. Put $`G_h(x)=\sum_{\Lambda_v}w_me(m\cdot x)=\int_0^1\prod_i\phi_i(v_it+x_i)\,dt=\Delta_h(V,\delta;x+\frac12\mathbf{1})`$,
$`G_{\mathrm{even}}(x)=\frac12(G_h(x)+G_h(x+\frac12\mathbf{1}))`$, $`G_{\mathrm{odd}}(x)=\frac12(G_h(x)-G_h(x+\frac12\mathbf{1}))`$, $`\widehat{\mu}(x)=\sum_u\mu(u)e(u\cdot x)`$.
For every $`x\in\mathbb{T}^k`$, Fubini and the triangle inequality yield $`|\overline{\widehat{\mu}(x)}G_{\mathrm{even}}(x)-G_{\mathrm{odd}}(x)|=|\sum_{\Lambda_v^{\mathrm{odd}}}D(m)e(m\cdot x)|\le\Delta_h(V,\delta)`$.
If $`L(V;x)\le\delta`$, then $`G_h(x+\frac12\mathbf{1})=\Delta_h(V,\delta;x)=0`$, so $`\frac12|1-\widehat{\mu}(x)|G_h(x)\le\Delta_h(V,\delta)`$ (for failing half-shift $`\alpha_B`$: $`\mu(\{u:\sum_{i\in B} u_i\text{ odd}\})G_h(\alpha_B)\le\Delta_h(V,\delta)`$).

Step 14 [13, uniform ball average]. Suppose $`L(V;x_0)<\delta`$ and $`0<\rho\le\min(1/5,\delta-L(V;x_0))`$. Every $`x\in x_0+[-\rho,\rho]^k`$ has $`L(V;x)\le L(V;x_0)+\rho\le\delta`$.
Let $`t_1=2\pi\rho\in(0,3/2)`$ (as $`\pi<22/7`$). For any nonzero $`n\in\mathbb{Z}`$: if $`t_1|n|\le\pi/2`$, $`|\sin(t_1n)/(t_1n)|\le\sin(t_1)/t_1\le 1-t_1^2(1/6-t_1^2/120)\le 1-\frac{71}{480}t_1^2<1-5\rho^2`$
(as $`4\pi^2>36`$ and $`36\cdot 71/480>5`$); if $`t_1|n|>\pi/2`$, $`|\sin(t_1n)/(t_1n)|<2/\pi<2/3<4/5\le 1-5\rho^2`$.
Since every $`u\in\Lambda_v^{\mathrm{odd}}`$ is nonzero, averaging $`\frac12 G_{\min}\operatorname{Re}(1-\widehat{\mu}(x))\le\Delta_h(V,\delta)`$ over $`x_0+[-\rho,\rho]^k`$ gives
$`\frac52\rho^2\inf_{x\in x_0+[-\rho,\rho]^k}G_h(x)\le\Delta_h(V,\delta)`$ uniformly over ALL $`\mu\in\mathcal{P}(\Lambda_v^{\mathrm{odd}})`$.
For tents of radius $`r>\rho`$, $`\phi_r(y+\eta)\ge(1-\rho/r)^2\phi_{r-\rho}(y)`$ ($`|\eta|\le\rho`$), giving exact rational bound $`\frac52\rho^2(1-\rho/r)^{2k}G_{r-\rho}(x_0)>\Delta_h(V,\delta)`$
on `[5]` at $`1/6-1/600`$ (ratio $`>15.6`$), `[6]` at $`1/7-1/700`$ (ratio $`>13.4`$), and non-tight `{1,3,4,5,6,9}` at $`\delta=1/7`$ (ratio $`>1.95`$).

Step 15 [2, 9, non-convexity & finite-support zero obstruction]. For any autocorrelation $`\phi_i=h_i*\tilde{h}_i`$ vanishing for $`\|x\|_{\mathbb{T}}\ge 1/2-\delta`$ ($`\delta>0`$, $`w_{i,0}=1`$),
$`0=\phi_i(1/2)=\sum_{n\ge 0}(w_{i,2n}-2w_{i,2n+1}+w_{i,2n+2})`$. If $`w_{i,2n+1}\le\frac12(w_{i,2n}+w_{i,2n+2})`$ for all $`n\ge 0`$, every term vanishes, forcing
$`\phi_i(x)=(1+\cos 2\pi x)\psi_i(x)`$ with $`\psi_i(x)=\sum_{n\in\mathbb{Z}}w_{i,2n}e(2nx)`$ continuous and $`1/2`$-periodic. Vanishing of $`\phi_i`$ on $`(1/2-\delta,1/2)`$ forces
$`\psi_i=0`$ on $`(-\delta,0)`$ and $`\psi_i(0)=0`$, contradicting $`\psi_i(0)\ge w_{i,0}=1`$. On `{1,2}` with boxcars at $`r=1/4`$, $`w_{(4q,-2q)}=0`$ for all $`q\neq 0`$ while $`w_{(4q+2,-2q-1)}>0`$,
killing every finite-support transport directly. By Step 9, the top-stratum limit $`\mu_R`$ also stops sharply at $`1/(4|V\setminus V_R|)`$ on `EX_W66C_STRATUM_SHARP`.

Step 16 [OPEN_W66C_NONCONVOLUTIONAL_TRANSPORT & exact replay]. In the residual regime ($`D(V)=1`$, $`R\ge 1`$, $`|V_R|\le(3k-1)/4`$, $`\operatorname{lcm}_{v\in E}(v/2)\ge 2^{\lfloor k/2\rfloor-1}`$,
$`g_{E,1}(V)<\frac{k+1}{k-1}|E|`$), a proposed route to bypass `BARRIER_W66C_COSET_TRANSPORT` is a non-convolutional (position-dependent, multi-coset) transport or a multi-stratum 2-adic anisotropic Bochner
certificate coupling $`\Lambda_v^0`$ with $`\Lambda_v^{(2q)}`$ ($`q\ge 1`$). `verify.py` certifies all algebraic, cyclic-Parseval, exact continuous Bochner (isotropic & anisotropic 2-adic on `EX_W31A_HALF_K6`,
`EX_W31A_HALF_K8`, tight sets, and Paper 3 champions $`k\le 12`$), and barrier checks.
