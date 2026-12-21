# Wave 39A: Tower Collapse for `THM_EFFECTIVE_COPRIME`

[THM_EFFECTIVE_COPRIME](../../blueprints/THM_EFFECTIVE_COPRIME.md) · Pinned base: `2f5b80e11d036dc9e946b8d60220c715ace3fde2` · Helium PROTOCOL v3.0.

## Executive Comparison & Tower Anatomy

We collapse `THM_EFFECTIVE_COPRIME`'s cutoff $`n_0`$ by a **full exponential story** — from **double-exponential in $`J`$** (triple-exponential in $`\log J`$) down to **single-exponential in $`J`$** (double-exponential in $`\log J`$) — by eliminating the denominator multiplier $`L=\prod_{v\in S}q_v`$ from Step 8 via an exact modular Fourier expansion on $`\mathbb Z^k`$.

| Story | Original `THM_EFFECTIVE_COPRIME` | Root Cause in Original Proof | Wave 39A (`THM_W39A_EFFECTIVE_COPRIME`) |
| --- | --- | --- | --- |
| Inner constant $`\gamma,J=1/\gamma`$ | $`\gamma=10^{-100000},\ J=10^{100000}`$ | Overshoot above Step 15's $`p^3\ge 10^{-3000}`$ (`THM_VOLUME_ANCHOR` + `THM_PRESENTATION_BUDGET`) | $`\gamma=10^{-10000},\ J=10^{10000}`$ (or $`J=10^{100000}`$ apples-to-apples) |
| Denominator bound $`d_v`$ | $`e^{A_jl^2}`$ with $`A_j=(10^6J)^{j+1}`$ | Step 9 put $`L=\prod_{v\in S}q_v`$ into Step 8's $`j_1`$, multiplying $`A_j`$ geometrically per stage (plus crude $`10^6J`$ cushion for Step 3) | **Flat** $`d_v\le e^{4Jl^2}`$ (independent of $`j`$) via `OBJ_W39A_MODULAR_FOURIER_FACTOR` |
| Pivot count $`r_j`$ | $`r_j\le(10^6J)^{j+1}l`$ | Same geometric $`A_j`$ bound | **Linear** $`A_j=1+2Jj`$, $`r_j\le(1+2J^2)l`$ (`OBJ_W39A_LINEAR_PIVOT_BUDGET`) |
| Log-height budget $`B_j`$ | $`n^{0.8}l^{3j}`$, needs $`l^{20(J+10)}\le n^{0.001}`$ | Step 4 gap $`T=e^{100iB_j}`$ forces $`B_{j+1}\ge 100(r_j+2)B_j`$ | $`B_j=n^{4/5}(400J^2l)^j`$, needs $`l\ge 100J\log(400J^2l)`$ |
| **Cutoff $`n_0`$** | $`2^{A_{J+1}^{12}}\approx 2^{10^{1.2\times10^{100006}}}`$ | $`\log_2 n_0\approx\exp(\Theta(J\log J))`$ | **$`\lceil e^{10^{10007}}\rceil<2^{2\times10^{10007}}`$** ($`\lceil e^{10^{100008}}\rceil`$ at $`J=10^{100000}`$) |
| **Digits of $`\log_2 n_0`$** | $`\approx 1.2\times 10^{100006}`$ | Geometric tower $`A_{J+1}^{12}`$ | **$`10{,}008`$** ($`100{,}009`$ at $`J=10^{100000}`$) |

Note: at the original $`J=10^{100000}`$, the structural collapse alone drops $`\log_{10}\log_2 n_0`$ from $`\approx 1.2\times 10^{100006}`$ to $`\approx 100007.6`$ (one full exponential story). Tightening the oversized $`\gamma`$ from $`10^{-100000}`$ to $`10^{-10000}`$ further brings $`n_0`$ to $`\lceil e^{10^{10007}}\rceil`$.

## Part I: `THM_W39A_EFFECTIVE_COPRIME` (Single-Exponential-in-$`J`$ Cutoff)

**Step 1 [OBJ_W39A_LINEAR_PIVOT_BUDGET].** Set

```math
\gamma=10^{-10000},\qquad J=1/\gamma=10^{10000},\qquad l=\log n,\qquad l_0=10^7 J=10^{10007},\qquad n_0=\lceil e^{l_0}\rceil.
```

Then $`n_0<2^{2\times 10^{10007}}`$. For every $`n\ge n_0`$ and every set $`V`$ of $`n`$ distinct pairwise coprime positive integers, uniform $`t\bmod 1`$ satisfies

```math
\Pr\!\left(\min_{v\in V}\|vt\|>\tfrac1n+e^{-n/100}\right)\ge e^{-200n}.
```

Write $`A_j=1+2Jj`$, $`B_j=n^{4/5}(400J^2l)^j`$ for $`0\le j\le J`$. Since $`e^3>10`$, at $`l=l_0`$ we have $`e^{l_0/(100J)}=e^{10^5}>10^{33333}>4\cdot 10^9 J^3=400J^2l_0`$. As $`e^{l/(100J)}/(400J^2l)`$ increases strictly for $`l>100J`$, every $`n\ge n_0`$ satisfies $`(400J^2l)^J\le n^{1/100}`$, hence $`B_J\le n^{81/100}`$. Moreover $`n^{-1/1000}\le e^{-10^4 J}\ll\gamma^{100}`$ and $`4Jl^2<n^{1/10}`$. (At the original $`J=10^{100000}`$, $`l_0=10^8J=10^{100008}`$ satisfies $`e^{10^6}>10^{333333}>4\cdot 10^{10}J^3=400J^2l_0`$.)

**Step 2 [1].** For $`0\le j\le J`$, maximize the size of a sublist $`R_j\subseteq V`$ containing all speeds $`\le n^{100}`$ admitting a common integral pivot vector $`g\in\mathbb Z^r`$ (with first pivot $`1`$) and representations

```math
D d_v v=a_v\cdot g,\quad r\le A_jl,\quad 1\le D\le e^{B_j},\quad 1\le d_v\le e^{4Jl^2},\quad \|a_v\|_1\le e^{B_j}.
```

Required small speeds use $`a_v=(Dv,0,\dots,0)`$, $`d_v=1`$. By summation, pick $`j<J`$ with $`|R_{j+1}|-|R_j|\le\gamma n`$. Drop subscript $`j`$ on $`R,r,D,g,B`$; then $`r\le(1+2J^2)l`$ and $`B_{j+1}=400J^2l\cdot B>100(r+3)B`$.

**Step 3 [2].** Any nonnegatively weighted family of unordered triples of distinct speeds in $`V\setminus R`$ with nonzero-coefficient integral relations of sup height $`\le n`$ and pair loads $`\le 1`$ has total weight $`<16\gamma n^2`$. Otherwise peel vertices of weighted degree $`<8\gamma n`$ to a nonempty core, capture one vertex as a new pivot ($`d=1`$, norm $`1`$), and repeat: while $`|S|\le 2\gamma n`$, each $`x\in S`$ sees weight $`\ge 6\gamma n`$ with both partners outside $`S`$, so some fresh $`y`$ yields $`>6\gamma|S|`$ fresh $`z`$ with a triple $`\{x,y,z\}`$ ($`x\in S`$). Adjoin $`y`$ and capture those $`z`$; each round multiplies $`d_z`$ and numerator norm by at most $`2n`$ starting from $`1`$. Since $`\log(1+6\gamma)\ge 3\gamma`$, after at most $`T_{\mathrm{rnd}}\le\lceil Jl/3\rceil\le Jl`$ rounds $`|S|>2\gamma n`$. The final rows satisfy $`r_{\mathrm{new}}\le r+Jl+1\le A_{j+1}l`$, $`d_z\le(2n)^{Jl}\le e^{2Jl^2}\le e^{4Jl^2}`$, and $`\|Da_z\|_1\le e^{B+2Jl^2}\le e^{B_{j+1}}`$, keeping all old rows in $`R`$ and contradicting Step 2.

**Step 4 [2].** Choose $`T=e^{100iB}`$, $`1\le i\le r+1`$, so the real span $`E^\perp`$ of all $`h\in\mathbb Z^r`$ with $`h\cdot g=0`$, $`\|h\|_\infty\le T`$ stays unchanged through $`Te^{100B}`$. Let $`C\in\mathbb Z^{r\times k}`$ be a column basis of $`E\cap\mathbb Z^r`$ ($`g=Cg'`$) with $`\|C\|_\infty\le r\,r!\,T^r\le e^{n^{0.85}}`$ (since $`100r(r+1)B\le 100(2J^2l)^2n^{0.81}\ll n^{0.85}`$).

**Step 5 [4].** Let $`M_v\le d_v\le e^{4Jl^2}`$ be the reduced denominator of $`a_vC/d_v`$. Let $`P`$ be the lcm of all prime powers dividing these denominators at primes $`\le n^{0.1}`$ and all prime powers dividing $`\ge n^{0.4}`$ denominators. Then $`\log P\le(n^{0.1}+n^{0.6})\cdot 4Jl^2\le 8Jl^2n^{0.6}<n^{0.8}\le B`$. Reduce $`Pa_vC/d_v=b_v/q_v`$, so $`DPv=b_v\cdot g'/q_v`$. Set $`I=\{v\in R:q_v=1\}`$ and $`Y=R\setminus I`$. Every $`v\in Y`$ has $`v>n^{100}`$ and $`n^{0.1}<q_v\le e^{4Jl^2}`$. Join $`v_1,v_2\in Y`$ in $`E_{YY}`$ if $`\gcd(q_{v_1},q_{v_2})>1`$; each $`v\in Y`$ has at most $`4Jl^2/(0.1l)=40Jl`$ primes $`>n^{0.1}`$, so $`\deg_{E_{YY}}(v)\le 40Jl\cdot n^{0.4}<n^{0.5}`$.

**Step 6 [5, THM_PRESENTATION_BUDGET, THM_VOLUME_ANCHOR, THM_GAIN55, THM_COPRIME_COMPLETION].** If $`|I|\ge(1-10^{-300})n`$, `THM_PRESENTATION_BUDGET` applies to the integral rows $`b_v`$ ($`v\in I`$): their log cost is at most $`r\log(n(1+rPe^B\|C\|_\infty))\le 3J^2l\cdot 4n^{0.85}\ll 10^{-300}n`$. If $`0.51n`$ speeds are $`\le e^{0.11n}`$, `THM_COPRIME_COMPLETION` Step 6 finishes directly. Otherwise, as in `THM_EFFECTIVE_COPRIME` Step 6 (audited Wave 36A), every primitive direction has $`<0.51n`$ rows in $`I`$, disjoint maximal closed arcs of total width $`\le 1-10^{-14}`$ (`THM_GAIN55`), and every subspace of dimension $`\ge 2`$ has total width $`\le 2(1-10^{-300})`$. By `THM_VOLUME_ANCHOR` with $`\rho=1-10^{-300}`$, integral avoidance on $`\mathbb T^k`$ has probability $`\ge(1-\rho)^2=10^{-600}>10^{-900}`$.

**Step 7 [5–6].** For $`v\in Y`$, put $`\mu_v(\theta)=q_v^{-1}\sum_{a\bmod q_v}\mathbf1_{\|(b_v\cdot\theta+a)/q_v\|\le 1/n}`$, $`\Lambda=\sum_{v\in Y}\mu_v`$, $`\lambda=2|Y|/n`$. Each mean is $`2/n`$, range $`\le 1/q_v<n^{-0.1}`$, so $`\operatorname{Var}\Lambda\le 3n^{-0.1}`$. Let $`F`$ be integral avoidance (Step 6) together with $`|\Lambda-\lambda|\le n^{-0.02}`$. By Chebyshev, $`p=\Pr_\theta(F)\ge 10^{-1000}`$ and $`p\ge 1-2|I|/n-\gamma`$. Also, for any two distinct coprime speeds $`u,w>n^{100}`$, actual probability of both hitting radius $`1/n`$ is $`4/n^2\pm 4/n^{101}`$. Sample $`t`$ uniformly on an integer interval $`[0,Q]`$ with $`DP\operatorname{lcm}_{v\in Y}q_v\mid Q`$, and put $`\theta(t)=g't/(DP)\bmod 1`$.

**Step 8 [2,4–5].** Discard from $`V\setminus R`$ any $`w`$ with $`DPj_1w=h\cdot g`$, $`0<|j_1|\le n^{20}`$, $`\|h\|_\infty\le Te^{100B}`$ (**no $`L`$ factor!**). Call the remaining set $`X`$. Setting $`D_{\mathrm{new}}=DP\le e^{2B}<e^{B_{j+1}}`$ gives $`d_w=|j_1|\le n^{20}\le e^{4Jl^2}`$ and $`\|h\|_1\le rTe^{100B}<e^{B_{j+1}}`$, so at most $`\gamma n`$ speeds are discarded (else contradicting Step 2). Form a symmetric graph $`G`$ on $`X\cup Y`$ with edge set $`E_G=E_{YY}\cup E_{G_3}\cup E_{XX}\cup E_{XY}`$:
- $`E_{G_3}`$: pack unordered triples in $`V\setminus R`$ of shortest primitive relation height $`H\le n`$ with weight $`1/H`$, capping pair loads at $`1`$, and join every pair reaching load $`1`$. By Step 3, $`|E_{G_3}|<48\gamma n^2`$ and $`\sum_{G_3\text{-free},\,H\le n}1/H<16\gamma n^2`$.
- $`E_{XX}`$: join distinct $`w,w'\in X`$ if $`DP(j_1w+j_2w')=h\cdot g`$, $`0<|j_1|,|j_2|\le n^{20}`$, $`\|h\|_\infty\le Te^{100B}`$. Adjoining $`w'`$ as $`1`$ new pivot gives $`d_w=|j_1|\le n^{20}`$ and $`\|a_w\|_1<e^{B_{j+1}}`$, so $`\deg_{E_{XX}}(w')\le\gamma n`$.
- $`E_{XY}`$: join $`w\in X,v\in Y`$ if $`DP(j_1w+c_1v)=h\cdot g`$, $`0<|j_1|\le n^{20}`$, $`0<c_1<q_v`$, $`\|h\|_\infty\le Te^{100B}`$. Adjoining $`v`$ as $`1`$ new pivot gives $`d_w=|j_1|\le n^{20}`$ (**zero $`q_v`$ in $`d_w`$!**) and $`\|a_w\|_1\le rTe^{100B}+DPq_v\le rTe^{100B}+e^{2B+4Jl^2}<e^{B_{j+1}}`$, so $`\deg_{E_{XY}}(v)\le\gamma n`$.

Thus $`|E_G|<n^{1.5}+48\gamma n^2+0.5\gamma n^2+\gamma n^2<51\gamma n^2`$. Further call a separated triple $`(w,v_1,v_2)\in X\times Y^2`$ **bad ($`XYY`$)** if $`DP(j_1w+c_1v_1+c_2v_2)=h\cdot g`$ ($`0<|j_1|\le n^{20}`$, $`0<c_i<q_{v_i}`$, $`\|h\|_\infty\le Te^{100B}`$), and call a separated triple $`(w_1,w_2,v)\in X^2\times Y`$ **bad ($`XXY`$)** if $`DP(j_1w_1+j_2w_2+c_1v)=h\cdot g`$ ($`0<|j_1|,|j_2|\le n^{20}`$, $`0<c_1<q_v`$, $`\|h\|_\infty\le Te^{100B}`$). Adjoining $`\{v_1,v_2\}`$ or $`\{w_1,v\}`$ as $`2`$ new pivots keeps $`d_w\le n^{20}\le e^{4Jl^2}`$ and $`\|a_w\|_1<e^{B_{j+1}}`$, so each pair yields $`\le\gamma n`$ bad thirds, giving $`\le\gamma n^3`$ bad triples of each type.

**Step 9 [4–8, OBJ_W39A_MODULAR_FOURIER_FACTOR].** Call a tuple in $`X\cup Y`$ separated if its entries are distinct and $`G`$-independent. For any separated $`a`$-tuple $`A\subseteq X`$ and separated $`b`$-tuple $`S\subseteq Y`$, write $`I(A,S)=\mathbb E_t[\mathbf1_F(\theta(t))\prod_{w\in A}\mathbf1_{\|wt\|\le 1/n}\prod_{v\in S}\mathbf1_{\|vt\|\le 1/n}]`$.
- **Case $`a=0,0\le b\le 3`$ (or $`b=0,1\le a\le 2`$):** Put $`L=\prod_{v\in S}q_v\le e^{12Jl^2}`$ ($`L=1`$ when $`b=0`$). Compare $`(gt/(DPL),(wt)_{w\in A})\bmod 1`$ to $`(C\phi,z)`$ on Fejér frequencies $`M_1=\lfloor Te^{50B}\rfloor`$, $`M_2=n^{20}`$. When $`a=0`$, $`h\cdot g=0`$ agrees by Step 4 (no $`L`$ needed); when $`b=0`$, $`L=1`$ so Step 8 forbids any nonzero external frequency. Coupling with $`\eta=e^{-10B}/T`$ as in `THM_EFFECTIVE_COPRIME` Step 10 gives $`I(A,S)=(2/n)^a\int_F\prod_{v\in S}\mu_v(\theta)\,d\theta\pm n^{-8}`$.
- **Case $`a\ge 1,b\ge 1,a+b\le 3`$ (non-bad):** Note $`b\le 2`$, so $`L=\prod_{v\in S}q_v\le e^{8Jl^2}`$. Set $`M_2=n^{20}`$, $`\delta=n^{-9}/4`$, and define degree-$`M_2`$ trigonometric polynomials $`W_+(\cdot)=(\mathbf1_{\|z\|\le 1/n+\delta}*K_{M_2})/(1-\frac1{2M_2\delta})\ge\mathbf1_{\|z\|\le 1/n}`$ (nonnegative, $`\le 2`$, mean $`\le 2/n+n^{-9}`$) and $`W_-(\cdot)=\mathbf1_{\|z\|\le 1/n-\delta}*K_{M_2}-\frac1{2M_2\delta}\le\mathbf1_{\|z\|\le 1/n}`$ ($`|W_-|\le 2`$, mean $`\ge 2/n-n^{-9}`$). Replace $`\prod_{w\in A}\mathbf1_{\|wt\|\le 1/n}`$ **first** (before any $`c`$-expansion!) by $`\prod_{w\in A}W_+`$ for the upper bound, and by $`W_-`$ when $`(a,b)=(1,1)`$ for the lower bound. Next, writing $`g't/(DP)=m(t)+\theta(t)`$ ($`m\in\mathbb Z^k,\theta\in[0,1)^k`$) and using $`b_v\cdot m=q_vvt-b_v\cdot\theta`$, expand each $`v\in S`$ identically as

```math
\mathbf1_{\|vt\|\le 1/n}=\sum_{c_v=0}^{q_v-1}g_{v,c_v}(\theta(t))\,e(c_vvt),\qquad
g_{v,c_v}(\theta)=\frac{1}{q_v}\sum_{a_v=0}^{q_v-1}\mathbf1_{\|(b_v\cdot\theta+a_v)/q_v\|\le 1/n}\,e\!\left(-\frac{c_v(b_v\cdot\theta+a_v)}{q_v}\right).
```

Each $`g_{v,c_v}`$ is **$`\mathbb Z^k`$-periodic**, satisfies $`|g_{v,c_v}|\le 1`$, and $`g_{v,0}=\mu_v`$.

**Step 10 [9].** Put $`G_c(\theta)=\mathbf1_F(\theta)\prod_{v\in S}g_{v,c_v}(\theta)`$ for $`c\in\prod_{v\in S}\{0,\dots,q_v-1\}`$. On $`U_\eta=\{u\in\mathbb T^r:d_\infty(u,E+\mathbb Z^r)\le\eta\}`$ ($`\eta=e^{-10B}/T`$), let $`\phi^*(u)\in[0,1)^k`$ be the lexicographically least minimizer of $`d_\infty(u,C\phi)`$ (Borel measurable). Set $`\overline G_c(u)=G_c(\phi^*(u))`$ on $`U_\eta`$ and $`0`$ outside; since $`E\cap\mathbb Z^r=C\mathbb Z^k`$, $`\overline G_c(C\phi)=G_c(\phi)`$ identically, and for $`\|\xi\|_\infty\le\eta`$, $`d_\infty(C\phi,C\phi^*(C\phi-\xi))\le 2\eta`$, so $`\|C\Delta\|_\infty\le 2\eta`$ for a lifted difference $`\Delta`$. Form the sup-degree-$`M_1`$ ($`M_1=\lfloor Te^{50B}\rfloor`$) polynomial $`\widetilde G_c=\overline G_c*K_{M_1}^{(r)}`$. For every $`v\in I\cup Y`$, $`|b_v\cdot\Delta/q_v|=|(Pa_v/d_v)\cdot(C\Delta)|\le 2Pe^B\eta`$, and the phase $`e(-c_v(b_v\cdot\theta+a_v)/q_v)`$ shifts by $`\le 4\pi q_vPe^B\eta`$. Let $`B_c\subset\mathbb T^k`$ be the $`2Pe^B\eta`$-boundary of all distance tests in $`I\cup Y`$, and let $`B_c^+,B_c^{++}`$ use margins $`4Pe^B\eta,6Pe^B\eta`$. Setting $`\overline B_c=\mathbf1_{B_c^+}(\phi^*(u))\mathbf1_{U_\eta}`$ gives $`\mathbf1_{B_c}(\theta(t))\le(\overline B_c*K_{M_1}^{(r)})(C\theta(t))/(1-rTe^{-30B})`$. Taking $`\mathbb E_t`$ matches Haar $`C\phi`$ exactly by Step 4 (since $`M_1\le Te^{100B}`$), yielding $`\Pr_t(\theta(t)\in B_c)\le 2(\Pr_\phi(B_c^{++})+rTe^{-30B})\le 4e^{-7B}`$, as $`\Pr_\phi(B_c^{++})\le 24nq_{\max}Pe^B\eta\le e^{-7B}`$. Summing over all $`L\le e^{8Jl^2}`$ tuples $`c`$ (with $`|W_\pm|\le 2`$) gives total smoothing error

```math
2^a\cdot L\cdot\bigl(2rTe^{-30B}+8\pi q_{\max}Pe^B\eta+8e^{-7B}\bigr)\le 4e^{8Jl^2}\cdot 10e^{-7B}\le e^{-6B}.
```

In the exact integral $`\mathbb E_t[\widetilde G_c(gt/(DP))\prod_{w\in A}W_\pm(wt)e(\sum_{v\in S}c_vvt)]`$, since $`DP\mid Q`$, only frequencies with $`h\cdot g+DP(\sum_{w\in A}j_ww+\sum_{v\in S}c_vv)=0`$ ($`\|h\|_\infty\le M_1,|j_w|\le M_2`$) survive.
- Terms with $`j=0`$ factor out $`\widehat{W_\pm}(0)^a`$, and summing over all $`c`$ recovers $`\widehat{W_\pm}(0)^a I(\varnothing,S)\pm e^{-6B}`$.
- Terms with $`j\ne 0`$ vanish **identically**: since $`(A,S)`$ is $`G`$-independent and non-bad, any nonzero $`j`$ with $`c=0`$ violates Step 8 (discarded single or $`E_{XX}`$), and any nonzero $`j`$ with $`c\ne 0`$ violates either $`E_{XY}`$ or the bad $`XYY/XXY`$ exclusion.

Hence for every non-bad separated $`(A,S)`$ with $`a\ge 1,b\ge 1,a+b\le 3`$:

```math
I(A,S)\le(2/n+n^{-9})^a\int_F\prod_{v\in S}\mu_v(\theta)\,d\theta+n^{-8},
```

and for $`(a,b)=(1,1)`$ the matching lower bound $`I(\{w\},\{v\})\ge(2/n-n^{-9})\int_F\mu_v(\theta)\,d\theta-n^{-8}`$ holds identically.

**Step 11 [3,8].** For any $`G_3`$-free distinct ordered triple $`(u,v,w)`$ in $`V\setminus R`$, let $`H`$ be the sup height of its shortest nonzero primitive relation. As in `THM_EFFECTIVE_COPRIME` Step 11, if $`H\le n^6`$ it is unique up to sign and has no zero coordinate (since speeds are pairwise coprime and $`>n^{100}`$). Fejér majorization gives $`\Pr(u,v,w\text{ all hit})\le(2/n+4/n^2)^3\le 8/n^3+64/n^4`$ if $`H>n^6`$, and $`\le(8/n)^3(1+2n/H)`$ if $`H\le n^6`$. Fixing two speeds as pivots shows at most $`\gamma n^3`$ ordered triples in $`V\setminus R`$ have $`n<H\le n^6`$ (using $`d_w=H\le n^6\le e^{4Jl^2}`$). Combining with Step 8's $`\sum_{G_3\text{-free},\,H\le n}1/H<16\gamma n^2`$, any set $`\mathcal B`$ of $`\le\gamma n^3`$ $`G_3`$-free ordered triples in $`V\setminus R`$ satisfies

```math
\sum_{(u,v,w)\in\mathcal B}\Pr(\|ut\|,\|vt\|,\|wt\|\le 1/n)\le 9\gamma+1536\gamma+147456\gamma<2\cdot 10^5\gamma.
```

**Step 12 [7–11].** Put $`m=2|X|/n`$, $`u=m+\lambda\le 2`$. Sum Steps 9–11 over separated tuples. For $`a+b\le 2`$, every $`E_{XY}\cup E_{G_3}\cup E_{XX}`$ edge costs $`\le 4/n^2+4/n^{101}`$ on the actual side (Step 7) and $`\le(2/n)\int_F\mu_v\le 4/n^2`$ on the ideal side (since $`\int_F\mu_v\le\int\mu_v=2/n`$), so $`\mathbb E[\mathbf1_F(X)_a(Y)_b]=pm^a\lambda^b\pm 10^4\gamma`$. For $`a+b=3`$, separated $`X`$-triples globally give $`\le m^3+2\cdot 10^5\gamma`$, and mixed separated triples ($`b\ge 1`$) on $`F`$ give $`\le p(u^3-m^3)+6\cdot 10^5\gamma`$ (bounding bad $`XYY`$ and $`XXY`$ triples by Step 11).

**Step 13 [11–12].** Suppose the conclusion fails; then total avoidance at radius $`1/n`$ is $`<\gamma`$. On $`F`$ count $`S=X+Y`$, on $`F^c`$ count $`X`$, zeroing the count if any edge of $`G`$ is active ($`D_*\ge 1`$) or the count exceeds $`K=10^{3333}\le\gamma^{-1/3}`$. Since $`\mathbb ED_*\le 51\gamma n^2(4/n^2+4/n^{101})\le 205\gamma`$ and the separated ordered triple count $`T_*`$ has $`\mathbb ET_*<20`$, the exact identity $`N^2\mathbf1_{N>K}\le 20D_*+3T_*/K`$ plus $`K^2D_*`$ below $`K`$ changes all moments of degree $`\le 2`$ by at most $`300\gamma^{1/3}`$.

**Step 14 [13, THM_DISPLACEMENT].** Put $`e=1000\gamma^{1/3}=10^{-3330}`$ (exact integer bound $`K=10^{3333}`$ gives $`300\cdot 10^{-3333}<e`$). All moment equalities/upper bounds of `THM_EFFECTIVE_COPRIME` Step 14 hold with error $`e`$, plus $`\Pr(F,S=0)\le 230\gamma\le e`$ and $`p\ge u-1-3\gamma`$. Since $`p\ge 10^{-1000}`$, we get $`u\ge 1-2e/p\ge 0.99`$. Cauchy gives $`(pu^2-e)^2\le(p(u-1)+2e)(t_*+2pu^2+2e)\le 17(p(u-1)+2e)`$, so $`u-1\ge p/100\ge 10^{-1002}`$. The falling-basis cubic identities $`(S-1)((u-1)S-u^2)^2`$ (sum of $`|c_i|\le 39<100`$, negative only at $`S=0`$ with value $`-u^4\ge -16`$) and $`X(X-2)(X-3)=2(X)_1-2(X)_2+(X)_3\ge 0`$ yield

```math
p u(u-1)(2-u)^2\le\frac{116e}{u-1}+9e\le\frac{12500e}{p}.
```

Hence $`(2-u)^2\le 1.3\cdot 10^6\,e/p^3\le 1.3\cdot 10^{-324}<10^{-323}`$, so $`2-u<10^{-161}`$ and $`1-p<2\cdot 10^{-161}`$. From $`(S-1)(S-4)^2=-16+16(S)_1-6(S)_2+(S)_3`$ (whose value at $`u^i`$ is $`(u-2)(u^2-4u+8)\le 0`$ for $`u\in[1,2]`$), we get $`\Pr(F,S\notin\{1,4\})\le 4(1-p)+60e<10^{-160}`$. Restoring $`F^c`$, truncation, and discarded speeds gives $`\Pr(\text{raw count}\notin\{1,4\})<10^{-159}`$. Deleting center $`0`$ shifts both $`2-\mathbb EZ`$ and $`\Pr(Z\notin\{1,4\})`$ by $`\le(2/n)(1+\log n)\ll 10^{-100}`$, contradicting `THM_DISPLACEMENT` ($`>10^{-12}`$). This proves Step 1.

**Step 15 [14, THM_COPRIME_PROFILE].** (`THM_W39A_COPRIME_FINITE_REDUCTION`) For $`2\le n<n_0=\lceil e^{10^{10007}}\rceil`$, `THM_COPRIME_PROFILE` Steps 2–8 at $`G=1,\lambda=1/(n+1)`$ decide the exact $`1/(n+1)`$ pairwise coprime conjecture (and strict clearance $`>1/n`$) in finitely many tests.

## Part II: `BARRIER_W39A_SINGLE_EXP_PIGEONHOLE` (Sharpness Within This Architecture)

**Step 16 [1,14, THM_COPRIME_COMPLETION, THM_VOLUME_ANCHOR, THM_DISPLACEMENT].** Any proof retaining (i) Step 2's $`J`$-stage maximization with additive $`\gamma n`$ stopping rule (since $`|R_0|`$ can be $`\pi(n^{100})=o(n)`$ and Step 6 exits only at $`|I|\ge(1-\varepsilon)n`$), (ii) Step 4's gap scale $`T\in\{e^{100iB_j}:1\le i\le r_j+1\}`$ forcing $`B_{j+1}\ge 100(r_j+2)B_j\ge 200B_j`$, and (iii) Step 13's $`K=\gamma^{-1/3}`$ truncation feeding Step 15's $`p^3`$-division against `THM_DISPLACEMENT` ($`10^{-12}`$) necessarily satisfies:

```math
B_J\ge 200^J B_0\implies n_0\ge e^{\Omega(J)},\qquad\text{and}\qquad \gamma^{1/3}\ll p^3\cdot 10^{-24}\le\varepsilon^6\cdot 10^{-24}\implies J=\Omega(\varepsilon^{-18}\cdot 10^{72}).
```

Even optimizing $`\varepsilon`$ from `THM_PRESENTATION_BUDGET`'s $`10^{-300}`$ to `THM_COPRIME_COMPLETION`'s $`d=2`$ ceiling $`c^2=(2\cdot 10^6)^{-10}\approx 10^{-63}`$ leaves $`J\ge 10^{1206}`$ and $`n_0\ge 2^{\Omega(10^{1206})}`$. Hence $`n_0=e^{\Theta(J)}`$ is sharp for this architecture; collapsing past single-exponential-in-$`J`$ requires replacing the $`J`$-stage additive-$`\gamma n`$ pigeonhole with a genuinely non-iterative argument.

## Verification

- `verify.py` (stdlib-only, exact `int`/`Fraction`, 0 `assert`s, 0 floats) checks: (1) tower-anatomy ratios & monotonicity of $`e^{l/(100J)}/(400J^2l)`$ at both $`J=10^{10000}`$ and $`J=10^{100000}`$; (2) Step 3, 4, 5, 6, 8, 9, 10 exact exponent/budget inequalities including $`L\le e^{8Jl^2}`$ and $`W_\pm`$ Fejér bounds; (3) Step 11 triple-weight & majorant constants; (4) Step 12–14 exact falling-factorial identities and $`\gamma=10^{-10000}`$ moment/cubic/displacement inequalities; (5) Step 16 barrier lower bound $`200^J`$ and $`\varepsilon=c^2`$ ceiling.
