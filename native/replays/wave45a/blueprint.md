# Wave 45A · Independent Cross-Audit of Wave 44C

Independent ruthless audit of Wave 44C (`THM_W44C_PEAK`, `THM_W44C_LAPS`, `THM_W44C_BOHR`, `THM_W44C_ONE`, `THM_W44C_SAMPLE`, `THM_W44C_TRIPLE`, and `OBJ_W44C_COUNT`) against pinned `origin/main` commit `827062d6bb99073b388c0fcd572a280de9407eff`.

## Bundle Integrity & Gate Replay

All five SHA256 digests in `wave44c/manifest.json` match the target bundle. Under `python3 -OB`, `wave44c/reproduce.sh` passes in 1.46s, `native/check_verifier_ast.py` exits 0, and `scripts/lint_math.py --check` verifies 109 math expressions with exit 0. No falsifications were found; all six theorems are promoted to `AUDITED` with minor precision clarifications and substantially expanded exact verification covering the three claims (`BOHR`, `ONE`, `SAMPLE`) that Wave 44C's verifier left untested and the omitted relation-error term in `TRIPLE`.

## 1. PEAK · `THM_W44C_PEAK` (`AUDITED`)

Step 1 [tight isolation]: For a tight integer tuple $`a=(a_1,\dots,a_k)`$ ($`k\ge 2`$, $`d=1/(k+1)\le 1/3`$), every feasible $`t\in(0,1)`$ has at least one contact $`\|a_i t\|=d`$. Since $`d<1/2`$, rising ($`d`$) and falling ($`1-d`$) contacts have nonzero slopes $`\pm a_i`$. If $`F=\emptyset`$ (resp. $`R=\emptyset`$), shifting $`t+\varepsilon`$ (resp. $`t-\varepsilon`$) gives strict feasibility $`>d`$, contradicting tightness. Hence peaks are isolated and finite in number.

Step 2 [local criterion]: For $`v_i=qa_i+e_i`$, $`x_i=e_i/a_i`$, $`s=qt`$, and $`q>\max_i|x_i|`$, near a lifted peak $`u>0`$ the exact constraints $`a_i s(1+x_i/q)\ge a_i u`$ ($`i\in R`$) and $`a_j s(1+x_j/q)\le a_j u`$ ($`j\in F`$) reduce to

```math
\frac{u}{1+(\min_R x)/q} \le s \le \frac{u}{1+(\max_F x)/q}.
```

Thus the peak neighborhood is empty iff $`\max_F x > \min_R x`$. Note the audit clarification: failure here means weak infeasibility $`\max_t\min_i\|v_i t\|<d`$; ties $`\max_F x = \min_R x`$ survive weakly with equality $`=d`$. On any bounded lap window $`[0,N]`$, compactness yields a uniform deficit off peak neighborhoods, and reflection $`u\mapsto 1-u`$ swaps $`R`$ and $`F`$, so any single simple peak protects at least one peak in $`(0,1)`$. Strict inequalities survive tie-breaking to distinct rationals scaled to integers.

Step 3 [replay]: Independent verification reproduces the tight counts (6, 6, 5, 3, 4, 2, 2, 1, 1, 1) for $`3\le k\le 12`$ in $`[1,18]`$ with zero non-simple tight tuples, and independently merges exact open forbidden intervals for the exceptional tuple $`(1,4,5,6,7,11,13)`$, yielding peaks $`1/8,7/8`$ (simple: $`\{1\},\{7\}`$) and $`3/8,5/8`$ (non-simple: $`\{11\},\{5,13\}`$).

## 2. LAPS · `THM_W44C_LAPS` (`AUDITED`)

Step 1 [uses `THM_W44C_PEAK`]: For $`a=(1,\dots,k)`$ and $`D=k+1\ge 3`$, pairwise separation $`\|(j-i)t\|\ge 1/D`$ forces $`0,t,\dots,kt`$ to form a regular $`D`$-gon, so the peaks in $`(0,1)`$ are $`r/D`$ for units $`r\in(\mathbb{Z}/D\mathbb{Z})^\times`$ with unique contacts $`R=\{r^{-1}\}`$, $`F=\{-r^{-1}\}`$ mod $`D`$. Distinct mirror pairs $`\{r,D-r\}`$ have disjoint contact sets. Setting $`e_j=1`$ for fallers at lower-half peaks ($`2r<D`$) and $`e_i=0`$ elsewhere kills every lower-half peak ($`x_j=1/j>0=x_i`$) while leaving every upper-half peak strictly feasible ($`x_j=0<1/i=x_i`$). Hence $`v_1 t_q\to h/D`$ as $`q\to\infty`$. The verifier explicitly checks this perturbation for all $`2\le k\le 10`$.

Step 2 [small dimensions and $`k=5`$ witness]: Combined with [Rifford, Theorem 1](https://arxiv.org/pdf/2111.13688) (1 lap suffices for $`k=2,3,4`$, giving $`v_1 t\le 1-d`$), the sharp bounds for $`k=1,2,3`$ are $`1/2,2/3,3/4`$. Independent exact `Fraction` open-interval merging certifies (without reusing Wave 44C's `scan`) that the $`k=2,3,4`$ extrema on $`[1,35]`$ are $`68/105,99/136,77/120`$ at $`(17,35),(11,24,34),(7,19,24,29)`$, and for $`k=5`$, $`V=(10285,26740,35319,46187,61005)`$ has:

```math
\bigcup_{v\in V}\{t:\|vt\|<1/6\} \supseteq \left[0,\frac{19}{160440}\right), \qquad t^*=\frac{19}{160440},\qquad v_1 t^*=\frac{39083}{32088}>1.
```

At $`t^*`$, the five norms are $`6995/32088, 1/6, 9767/53480, 75353/160440, 343/1528`$ (unique riser $`26740`$, no fallers), and the open interval $`(19/160440, 35/277122)`$ achieves strict clearance $`>1/6`$.

## 3. BOHR · `THM_W44C_BOHR` (`AUDITED`)

Step 1 [Fourier constants]: For $`0<b\le 1/2`$, $`\Phi(x)=(1-\|x\|/b)_+`$ satisfies $`0\le\Phi(x)\le\mathbf{1}_{\|x\|\le b}`$. Writing $`\Phi`$ as $`b^{-1}(\mathbf{1}_{[-b/2,b/2]}*\mathbf{1}_{[-b/2,b/2]})`$ on $`\mathbb{R}/\mathbb{Z}`$ (no wrap-around since $`b\le 1/2`$) gives $`\hat{\Phi}(m)=b\,\mathrm{sinc}^2(bm)\ge 0`$ with $`\sum_{m\in\mathbb{Z}}\hat{\Phi}(m)=\Phi(0)=1`$. Similarly $`K(t)=(1-|t|/W)_+`$ ($`W>0`$) has transform $`\int_{-W}^W K(t)e^{2\pi i\xi t}\,dt = W\,\mathrm{sinc}^2(W\xi)\ge 0`$.

Step 2 [Fubini and clipping]: Absolute summability $`\sum_{m\in\mathbb{Z}^k}\prod_i\hat{\Phi}(m_i)=1`$ justifies termwise integration for arbitrary real frequencies $`v\in\mathbb{R}^k`$ (including zero entries), yielding

```math
|E\cap[-W,W]| \ge \int_{-W}^W K(t)\prod_{i=1}^k \Phi(v_i t)\,dt = Wb^k\sum_{m\in\mathbb{Z}^k}\mathrm{sinc}^2(Wm\cdot v)\prod_{i=1}^k \mathrm{sinc}^2(bm_i) \ge Wb^k.
```

Dividing by $`2W`$ gives full-window density $`\ge b^k/2`$; evenness $`E=-E`$ gives $`|E\cap[0,W]|/W = |E\cap[-W,0]|/W \ge b^k/2`$. For $`0<W\le 1`$, $`[-W,W]\cap[0,1)=[0,W)`$, so $`|E\cap[-W,W]\cap[0,1)|/(2W) = |E\cap[0,W)|/(2W) \ge b^k/4`$. For $`W>1`$, relative to the clipped window width $`\min(W,1)=1`$ the half-window bound still yields $`\ge b^k/2`$, whereas dividing by $`2W`$ fails as $`W\to\infty`$ (e.g., $`W=1/v_1`$ as $`v_1\to 0^+`$).

Step 3 [verifier repair]: Wave 44C omitted any numerical/symbolic check for `BOHR`. `verify.py` now performs exact piecewise-polynomial `Fraction` integration of $`K(t)\prod_i\Phi(v_i t)`$ over all breakpoints for integer, non-integer rational, and zero-speed cases, verifying both $`\ge Wb^k`$ and the clipped density bounds.

## 4. ONE · `THM_W44C_ONE` (`AUDITED`)

Normalize $`1=v_1<v_2<\dots<v_k`$ ($`k\ge 2`$) and set $`b=1/(2k)\le 1/4`$. On $`[b,1-b]`$, the $`m=0`$ bad arc $`[-b/v,b/v]`$ of any faster speed $`v>1`$ misses $`[b,1-b]`$ since $`b/v<b`$. Any positive index $`m\ge 1`$ meeting $`[b,1-b]`$ satisfies $`(m-b)/v\le 1-b`$, hence $`m\le\lfloor v(1-b)+b\rfloor = \lfloor v-b(v-1)\rfloor < v`$. Thus each faster speed covers measure at most $`m_{\max}\cdot(2b/v)<2b`$, and all $`k-1`$ faster speeds cover strictly less than $`2b(k-1)=(k-1)/k=1-2b`$. Therefore $`(b,1-b)`$ contains a point with strict clearance $`>1/(2k)`$. Wave 44C had no verifier check for `ONE`; `verify.py` checks exact `Fraction` bad-arc coverage across tight, $`1+\varepsilon`$, non-integer, and high-speed cases for $`2\le k\le 8`$.

## 5. SAMPLE · `THM_W44C_SAMPLE` (`AUDITED`)

Step 1 [deterministic conditioning]: For a uniform $`k`$-subset $`V`$ of $`M\ge 2k`$ distinct positive reals $`u_1<\dots<u_M`$ with fixed arbitrary phases $`\alpha`$, setting $`r_0=\lceil M/4\rceil`$ gives $`\Pr(\operatorname{rank}(\min V)>r_0)=\binom{M-r_0}{k}/\binom{M}{k}\le(3/4)^k`$. Conditioning on a fixed minimum $`\min(V)=u_r`$ ($`r\le r_0`$) **fixes the lap length $`W=1/u_r`$ deterministically** before exposing the remaining $`n=k-1`$ draws $`V_1,\dots,V_n`$ from the fixed pool $`S_r=\{u_{r+1},\dots,u_M\}`$ of size $`P=M-r\ge\lfloor 3M/4\rfloor\ge\lfloor 3k/2\rfloor\ge(3k-1)/2`$. Hence the Doob martingale has no random-window leakage.

Step 2 [non-integer lap excess and ratio bound]: Normalize by $`u_r`$, set $`b=\log(k)/(32k)`$ and $`q=4b`$. For any $`v>1`$ and any phase $`\alpha_v`$, partitioning $`[0,1]`$ into $`\lfloor v\rfloor`$ full periods of length $`1/v`$ (each contributing exactly $`2b/v`$) plus one remainder of length $`<1/v`$ (injecting into one period, hence contributing at most $`2b/v`$) gives

```math
|B_v| \le \frac{\lfloor v\rfloor+1}{v}\cdot 2b < \frac{v+1}{v}\cdot 2b < 4b = q.
```

For $`v=1`$, $`|B_1|=2b<q`$, so $`|G_0|=1-2b>1-q`$. For all $`k\ge 2`$ and $`M\ge 2k`$, $`3(P-k+2)-P = 2P-3k+6\ge 5>0`$, so $`P/(P-n+1)<3`$. Sequential sampling and convexity of $`x\mapsto(1-cx)_+^n`$ yield $`\mathbb{E}Y\ge|G_0|(1-3q/|G_0|)_+^n\ge A=(1-q)(1-3q/(1-q))_+^n = k^{-3/8+o(1)}`$, since $`w\mapsto w(1-3q/w)^n`$ is increasing for $`w>3q`$ and $`q\le\log(3)/24<1/20`$.

Step 3 [coupling and martingale]: Given $`V_1,\dots,V_{j-1}`$ and two candidate draws $`x,y`$, the transposition $`\tau_{x,y}`$ couples the remaining $`n-j`$ draws so the two full sets are either identical (difference $`0`$) or differ by replacing $`x`$ with $`y`$. Writing $`C`$ for the uncovered region of the common elements, $`Y(W_1)-Y(W_2)=|C\cap B_y|-|C\cap B_x|\in[-q,q]`$, so each conditional martingale increment has range at most $`q`$ (not $`2q`$). Iterated Hoeffding gives $`\Pr(Y=0)\le\exp(-2A^2/(nq^2))`$, with total failure probability $`\le(3/4)^k+\exp(-2A^2/(nq^2))=o(1)`$ as $`k\to\infty`$ (clarification: strictly $`<0.5625`$ for all $`k\ge 2`$; the exponent achieves its global minimum $`\approx 14.73`$ near $`k=2765`$). Closedness of $`B_v`$ converts $`Y>0`$ to strict clearance $`>b`$. Wave 44C omitted any check for `SAMPLE`; `verify.py` verifies exact rational lower bounds on $`A`$, the exponent, and the ratio $`P/(P-n+1)<3`$ with zero floats.

## 6. TRIPLE · `THM_W44C_TRIPLE` (`AUDITED`)

For $`k\ge 8`$ normalized to $`v_1=1`$, let $`H=k^{18}`$, $`r=k^{-9}`$, $`m=100\lceil\log_2 k\rceil`$, $`p=2/k`$, and $`T=U_1+\dots+U_m`$ ($`U_i\stackrel{\mathrm{i.i.d.}}{\sim}\mathrm{Unif}[0,1]`$). Every step holds exactly:

- Characteristic function: $`|\mathbb{E}e^{2\pi i\xi T}|=|\mathrm{sinc}(\xi)|^m\le(\pi|\xi|)^{-m}\le 2^{-m}`$ for $`|\xi|\ge 1`$.
- Fejér tail: $`F_H(x)=H^{-1}(\sin(\pi Hx)/\sin(\pi x))^2`$ has Fourier support $`|n|<H`$; by Jordan's inequality $`\sin(\pi x)\ge 2x`$ on $`[0,1/2]`$, $`\int_{\|x\|>r}F_H(x)\,dx\le\frac{2}{H}\int_r^{1/2}(2x)^{-2}\,dx<\frac{1}{2Hr}=\frac{r}{2}`$.
- Density and smoothing: conditioning on $`U_2,\dots,U_m`$, $`vT+\alpha\bmod 1`$ has density at most $`\lceil v\rceil/v\le 2`$ for $`v\ge 1`$. The boundary region $`|\|x\|-1/k|\le r`$ has measure $`\le 4r`$, giving single-factor error $`\le 8r+1/(2Hr)=8.5r<9r`$ and 3-factor telescoping error $`\le 27r`$.
- Fourier truncation: $`|\widehat{\tilde{h}}(n)|\le p`$ for all $`n`$, so each subset $`S`$ of size $`j\le 3`$ has expectation within $`(2H+1)^3 2^{-m}+p^j R(S)`$ of $`p^j`$, and $`27r+(2H+1)^3 2^{-m}\le 2/k^7`$.
- Relation averages: singles have $`R(\{i\})=0`$ since $`v_i\ge 1`$; pairs extend injectively by a zero coordinate into $`k-2`$ triples, so $`\bar{R}_2\le\bar{R}_3\le 1/(1000k)`$ (`OBJ_W44C_COUNT`, which allows zero coordinates and counts both signs).
- Bonferroni minorant: $`P(X)=(1-X)(3-X)(4-X)/12=1-X+\frac{5}{12}(X)_2-\frac{1}{12}(X)_3\le\mathbf{1}_{X=0}`$ on $`\mathbb{Z}_{\ge 0}`$. Main term $`(k-4)/(3k^2)\ge 1/(6k)`$.

Verifier gap repaired: Wave 44C's `verify.py` omitted the relation-error term $`28/(12000k)`$ from its final error inequality. Wave 45A checks the complete bound:

```math
\left(k+\frac{5}{12}k(k-1)+\frac{1}{12}k(k-1)(k-2)\right)\frac{2}{k^7} + \frac{5\cdot 4+8}{12000k} \le \frac{3k^3}{k^7}+\frac{28}{12000k} < \frac{1}{6k} \qquad (k\ge 8).
```

Also verified: for powers $`v_i=B^{i-1}`$ with integer $`B>H`$, reduction modulo $`B`$ gives zero relations on every triple.
