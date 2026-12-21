# Wave 46B · Adversarial Cross-Audit of Wave 45D

Independent zero-Astra audit of [Wave 45D](../wave45d/blueprint.md) (all 8 claims and 2 counterexamples, pinned base `827062d6`). Wave 45D passed SHA256 manifest verification, `reproduce.sh` under `python3 -OB`, `check_verifier_ast.py`, and `scripts/lint_math.py --check`. Independent exact-arithmetic checks in `verify.py` stress-test every inequality, boundary case, and Fourier step.

## Verdicts Summary

| Card ID | Audit Verdict | DAG Status | Key Audit Finding |
|---|---|---|---|
| `THM_W45D_DROP` | `AUDITED` | `AUDITED` | Equivalence, $`2/k`$ family ($`k\ge3`$), $`k=2`$ bound, and Bézout half-time exact |
| `THM_W45D_WINDOW` | `AUDITED` | `AUDITED` | Endpoint, sharp $`r=1`$ test, strict multi-outlier and quantile bounds exact |
| `THM_W45D_PHASE` | `AUDITED` | `AUDITED` | Two-sided bounds and $`2x+D>2D^2`$ exactness verified; sharp lower bound witnessed |
| `THM_W45D_ALL` | `AUDITED` | `AUDITED` | Height-independent $`m^{k-1}/h^2`$ bound exact (sharpens to $`(1-h)^2m^{k-1}/h^2`$) |
| `THM_W45D_SPARSE` | `AUDITED` | `AUDITED` | Linear $`1.44\times10^{12}k`$ bound exact; no missing $`k`$ factor (gap $`1/10000>1/12000`$) |
| `F_W45D_MONO` | `FALSIFIED` | `FALSIFIED` | Exact replay: $`L(\{1,3,20\})=10/23>1/3=L(\{2,4,21\})`$, both primitive |
| `F_W45D_ASYM` | `FALSIFIED` | `FALSIFIED` | $`V=\{1,3\}`$, even $`a`$ gives $`L=1/2`$; odd $`a\ge3`$ gives $`E=1/(2a+4)`$ |
| `OPEN_W45D_PRIMITIVE` | `OPEN` | `OPEN` | Replay confirms all 693683 primitive sets ($`2\le k\le9,\max\le22`$) strictly clear |

No claim required repair or falsification beyond Wave 45D's own `F_W45D_MONO` and `F_W45D_ASYM`. Minor clarifications (e.g. $`k=2`$ attainment of $`2/k=1`$, automatic $`b>0`$ and $`m\ge3`$, and tighter constants noted below) are recorded per section.

## 1. `THM_W45D_DROP` & `F_W45D_MONO` — `AUDITED` / `FALSIFIED`

- **Equivalence at fixed $`k\ge2`$:** LRC at size $`k`$ trivially implies closure $`L(V)\ge1/(k+1)\implies L(a+V)\ge1/(k+1)`$. Conversely, given any $`k`$-set $`S\subset\mathbb Z_{>0}`$, set $`V=2S-1\subset\mathbb Z_{>0}`$ ($`|V|=k`$, all odd, so $`L(V)=1/2\ge1/(k+1)`$) and $`a=1`$; surjectivity of $`t\mapsto2t\pmod1`$ gives $`L(1+V)=L(2S)=L(S)\ge1/(k+1)`$.
- **Infimum ratio:** Always $`L(V)\le1/2`$, so $`L(a+V)/L(V)\ge2\inf_S L(S)`$, while $`(2S-1,1)`$ attains $`2L(S)`$. Hence $`\inf_{V,a}L(a+V)/L(V)=2\inf_S L(S)`$. For $`S=[k]`$, pigeonhole on $`0,t,\ldots,kt`$ gives $`L([k])\le1/(k+1)`$, attained at $`t=1/(k+1)`$, yielding $`2/(k+1)`$ under LRC.
- **Primitive family ($`k\ge3`$):** For $`M\equiv1\pmod k`$, $`M\ge k^2`$, $`V=\{1,3,\ldots,2k-3\}\cup\{2M\}`$ and $`W=1+V=2[k-1]\cup\{2M+1\}`$ have $`|V|=|W|=k`$ ($`2M>2k-3`$) and $`\gcd(V)=\gcd(W)=1`$ (since $`1\in V`$ and $`\gcd(2,2M+1)=1`$). At $`t=1/2-1/(4M)`$, $`\|2Mt\|=1/2`$ and $`\|(2j-1)t\|=1/2-(2j-1)/(4M)\ge1/2-(2k-3)/(4M)`$ (as $`(2k-3)/(4k^2)<1/2`$). For $`W`$, $`L(W)\le L(2[k-1])=L([k-1])=1/k`$, attained at $`t=1/(2k)`$ because $`2M+1\equiv3\pmod{2k}`$ and $`3/(2k)\le1/2`$ for $`k\ge3`$. Moreover $`1/2-(2k-3)/(4k^2)>1/k`$ since $`2k^2-6k+3>0`$.
- **Primitive infimum bounds:** Union bound covers measure $`\le2kr<1`$ for $`r<1/(2k)`$, so $`L(W)\ge1/(2k)`$ and $`L(W)/L(V)\ge1/k`$ unconditionally (and $`\ge2/(k+1)`$ under LRC). Upper bound $`2/k`$ follows by $`M\to\infty`$ for $`k\ge3`$; at $`k=2`$, $`V=\{1,3\},a=2,W=\{3,5\}`$ is both-primitive with ratio $`1=2/k`$.
- **Exact half obstruction:** If $`L(V)=1/2`$, compactness gives $`t_*`$ with $`2vt_*\in2\mathbb Z+1`$ for all $`v\in V`$. Dividing by $`d=\gcd(V)`$ and applying Bézout to $`u_i=v_i/d`$ gives $`m=2dt_*\in\mathbb Z`$; then $`u_im`$ odd forces $`m`$ and every $`u_i`$ odd, so all $`v_i\equiv d\pmod2`$. Any primitive translate $`a+V`$ must therefore be all odd and keep $`L=1/2`$.
- **`EX_W45D_MONO`:** Exact evaluation gives $`L(\{1,3,20\})=10/23`$ (at $`t=11/23`$, exceeding $`17/40`$) and $`L(\{2,4,21\})=1/3`$ (at $`t=1/6`$), ratio $`23/30`$, both primitive.

## 2. `THM_W45D_WINDOW` — `AUDITED`

- **Endpoint bound:** At $`t=1/(2x+D)`$, every $`w\in[x,x+D]`$ satisfies $`x/(2x+D)\le wt\le1-x/(2x+D)`$ with $`x/(2x+D)<1/2`$, attaining $`x/(2x+D)`$ at both endpoints. Thus $`x/(2x+D)\ge1/(k+1)\iff a\ge(v_k-kv_1)/(k-1)`$, strict above. At $`W=2[k]`$ ($`V=\{1,3,\ldots,2k-1\},a=1`$), equality holds with $`L(2[k])=1/(k+1)`$.
- **Single outlier ($`r=1`$):** With $`y=a+v_{k-1}`$, $`\delta=1/(k+1)`$, on $`I=(\delta/x,(1-\delta)/y)`$ of length $`b=\delta(k-y/x)/y`$ every speed $`\le y`$ clears strictly. Each closed component of $`B_z=\{t:\|zt\|\le\delta\}`$ has length $`2\delta/z`$; if $`zb>2\delta`$, connectedness forbids covering $`I`$, giving strict success (sharp for arbitrary placement). Hypothesis $`y\le(k-2)x`$ forces $`k\ge3`$, $`b>0`$, and $`zb>yb\ge2\delta`$.
- **Multiple outliers ($`1\le r<(k+1)/2`$):** Writing $`zb=n+f`$ ($`n\in\mathbb Z_{\ge0},f\in[0,1)`$), $`\mu(I\cap B_z)\le2\delta(n+\mathbf1_{f>0})<2\delta(n+f+1)=2\delta(b+1/z)`$ strictly (since $`\delta>0`$). Since $`1-2r\delta>0`$, the condition $`(1-2r\delta)b\ge2\delta\sum_{z>y}1/z`$ forces $`b>0`$ and implies $`\mu(I\setminus\bigcup_{z>y}B_z)>0`$, hence strict success (in fact $`p_{k+1}(W)>0`$). Since each outlier has $`z>y`$, $`v_{k-r}+a\le(k-2r/(1-2r\delta))(v_1+a)`$ implies the sum test. Example $`W=\{2,3,4,100\}`$: endpoint gives $`1/51<1/5`$, single-outlier test holds ($`y=4=(4-2)\cdot2`$), and exact clearance exceeds $`1/5`$.

## 3. `THM_W45D_PHASE` & `F_W45D_ASYM` — `AUDITED` / `FALSIFIED`

Put $`d_i=v_i-v_1`$, $`g=\gcd_i d_i\ge1`$ ($`g\mid D`$), $`q=g/\gcd(g,x)`$, $`E=1/2-L(W)`$.

- **Upper bound & even $`q`$:** At $`t_j=j/g`$, all $`w_it_j\equiv xj/g\pmod1`$ sweep $`\frac1q\mathbb Z/\mathbb Z`$. Even $`q`$ hits $`1/2`$ ($`E=0`$). Odd $`q`$ hits $`1/2-1/(2q)`$; shifting by $`s=1/(q(2x+D))`$ gives endpoint errors $`\pm D/(2q(2x+D))`$ and interior errors strictly smaller, so $`E\le D/(2q(2x+D))`$.
- **Lower bound:** Cross-multiplying $`xt_*=m_1+1/2+\varepsilon_1`$, $`(x+D)t_*=m_k+1/2+\varepsilon_k`$ ($`|\varepsilon_i|\le E`$) gives $`((x+D)\varepsilon_1-x\varepsilon_k)/\gamma\equiv (D/\gamma)/2\pmod1`$ for $`\gamma=\gcd(x,D)`$. When $`D/\gamma`$ is odd, the triangle inequality yields $`E\ge\gamma/(2(2x+D))`$, attained e.g. by $`\{x,x+1\}`$.
- **Exactness for $`2x+D>2D^2`$:** For odd $`q`$, $`E\le D/(2q(2x+D))<1/(4D)`$, so $`4E<1/D\le1`$. Choosing nearest integer $`n`$ to $`Dt_*`$ gives $`|Dt_*-n|\le2E`$, hence $`\|d_in/D\|\le\|d_it_*\|+(d_i/D)|Dt_*-n|\le4E<1/D`$, forcing $`D\mid d_in`$ for all $`i`$. By Bézout $`D\mid gn`$, so $`n/D=j/g`$ and $`t_*=j/g+s`$ with $`|s|\le2E/D`$. Then $`|m_k-m_1-n|=|Ds-(\varepsilon_k-\varepsilon_1)|\le4E<1`$, so $`m_k-n=m_1`$. Eliminating $`s`$ yields $`\alpha=m_1+1/2-xj/g=(x\varepsilon_k-(x+D)\varepsilon_1)/D`$; since $`q`$ is odd, $`2q\alpha`$ is odd so $`1/(2q)\le|\alpha|\le(2x+D)E/D`$, matching the upper bound identically. Expanding $`2x+D=2a+v_1+v_k`$ gives $`E=D/(4qa)+O_V(a^{-2})`$ on odd-$`q`$ classes. Exhaustive check confirms strictness can occur when $`2x+D\le2D^2`$ (e.g. $`\{1,2,4\}`$: $`E=1/6<3/10`$).
- **`EX_W45D_ASYM`:** $`V=\{1,3\}`$ gives $`q=2`$ ($`E=0,L=1/2`$) for all even $`a\ge2`$, refuting $`1/2-D/(4a)+O(a^{-2})`$; odd $`a\ge3`$ has $`q=1`$ and $`E=1/(2a+4)>0`$.

## 4. `THM_W45D_ALL` — `AUDITED`

Hypotheses $`0<c<1/2`$, $`m\in\mathbb Z_{\ge1}`$, $`h=1/2-c-1/m>0`$ automatically imply $`m\ge3`$ and $`0<h<1/2`$.

- **Box-collision bound:** Let $`B=\{t\in\mathbb T:\|(v_i-v_1)t\|<1/m,\ 2\le i\le k\}`$. Partitioning $`\mathbb T^{k-1}`$ into $`m^{k-1}`$ half-open cubes of side $`1/m`$ and taking $`u=t-s\bmod1`$ for i.i.d. uniform $`t,s\in\mathbb T`$, Cauchy–Schwarz gives $`b=\mu(B)\ge\sum_\alpha p_\alpha^2\ge m^{1-k}`$ independently of $`v_k`$ and of any common factor in $`\{v_i-v_1\}`$.
- **Tent & Bessel:** If $`L(a+V)\le c`$, put $`x=a+v_1\ge2`$. For $`t\in B`$, $`\|xt-1/2\|\ge h`$ (else $`\|(a+v_i)t-1/2\|<1/m+h=1/2-c`$ for all $`i`$), so $`K_h(xt)=(1-\|xt-1/2\|/h)_+`$ vanishes on $`B`$. Since $`K_h(u)=h(g_h*g_h)(u-1/2)`$ with $`g_h=h^{-1}\mathbf1_{[-h/2,h/2]}`$, we have $`\widehat{K_h}(0)=h`$, $`\widehat{K_h}(n)=(-1)^nh(\sin(\pi nh)/(\pi nh))^2`$, and $`\sum_{n\ne0}|\widehat{K_h}(n)|=1-h<1`$. For any finite set $`X`$ of distinct $`x=a+v_1`$ from failed shifts, Minkowski's inequality in $`\ell^2(X)`$ and Bessel's inequality (for fixed $`n\ne0`$, frequencies $`-nx`$ are distinct integers) give

```math
hb\sqrt{|X|}
  =\Bigl(\sum_{x\in X}\Bigl|\sum_{n\ne0}\widehat{K_h}(n)\widehat{\mathbf1_B}(-nx)\Bigr|^2\Bigr)^{1/2}
  \le\sum_{n\ne0}|\widehat{K_h}(n)|\sqrt b=(1-h)\sqrt b<\sqrt b,
```

yielding $`|X|\le(1-h)^2/(h^2b)\le(1-h)^2m^{k-1}/h^2<m^{k-1}/h^2`$. Exact tests confirm $`b\ge m^{1-k}`$ even on high-contrast sets including $`V=\{1,2,10^9\}`$.

- **Half-time & converse:** For mixed parity, phases at $`t=1/2`$ are $`\{0,1/2\}`$, giving exact largest gap $`1/2>2/(k+1)`$ for $`k\ge4`$, while every integer shift hits $`0`$. Conversely, if $`L(V)\ge c+\epsilon`$, binning $`0,t_*,\ldots,At_*`$ into $`J=\lceil1/\epsilon\rceil`$ half-open intervals and taking differences from the earliest index in a fullest bin gives $`\lceil(A+1)/J\rceil-1`$ distinct shifts in $`[A]`$ with $`\|at_*\|<1/J\le\epsilon`$, hence $`L(a+V)>c`$.

## 5. `THM_W45D_SPARSE` — `AUDITED`

Line-by-line audit specifically searched for any missing $`k`$, $`H`$, or triple-count factor in $`1.44\times10^{12}k`$. None exists:

1. **Balanced/unbalanced split:** For $`c\in[-400N,400N]^3\setminus\{0\}`$, $`c_1(v_i+a)+c_2(v_j+a)+c_3(v_\ell+a)=(c_1v_i+c_2v_j+c_3v_\ell)+(c_1+c_2+c_3)a`$. Balanced vectors ($`\sum c_r=0`$) are $`a`$-independent (and balanced pair vectors $`(c_1,-c_1,0)`$ are impossible since $`v_i\ne v_j`$). Each unbalanced vector fixes at most one shift $`a`$, so only finitely many shifts carry any unbalanced relation. The count of those shifts is NOT used in the final bound—only to take $`a\to\infty`$.
2. **Wave 41B margin $`7/2000`$:** Audited [Wave 41B](../wave41b/blueprint.md) `THM_W41B_TRIPLES` yields $`60p_N(W)\ge4/3-31e-24((801/800)^3(31/30)-1)-T`$ with $`e=362/72000`$. For $`N=k`$, $`T=4/k+48/k^2`$ first beats $`60(7/2000)`$ at exact threshold $`k=64`$ ($`1210390121/345600000000>7/2000`$). For $`N=k+1,k\ge4`$, $`T=u(-20+112u-144u^2)`$ ($`u=1/N\in(0,1/5]`$) peaks on $`u>0`$ at $`7/18>1/5`$, so $`T\le-84/125<0`$.
3. **Equidistribution:** $`F(t,u)=\mathbf1\{\forall i,\|v_it+u\|>1/N\}`$ has null boundary on $`\mathbb T^2`$. For every trigonometric polynomial, $`\int_0^1 g(t,at)\,dt=\iint g`$ for large $`|a|`$. Bracketing $`F`$ by continuous functions gives $`p_N(a+V)\to P=\iint F`$, so $`P\ge7/2000`$.
4. **Smoothing:** With $`s=1/(10000k)`$ and unit-mass tent $`\psi_s(w)=s^{-1}(1-\|w\|/s)_+`$, mean displacement is $`\int_{-s}^s|w|\psi_s(w)\,dw=s/3`$. For each $`i`$, measure preservation of $`t\mapsto(a+v_i)t\pmod1`$ gives $`\mu(\{t:\|(a+v_i)t-w\|>1/N\}\triangle\{t:\|(a+v_i)t\|>1/N\})\le2\|w\|`$ identically—independent of $`v_i`$ and $`a`$. Thus $`|\int G(t,at)\,dt-p_N(a+V)|\le2ks/3=2/30000`$, and every failure ($`p_N\le1/300`$) satisfies $`P-\int G(t,at)\,dt\ge7/2000-1/300-2/30000=1/10000>1/12000`$.
5. **Cauchy–Bessel–Parseval (no hidden $`k`$ factor):** The multipliers $`b_n=\widehat{\psi_s}(n)=(\sin(\pi ns)/(\pi ns))^2\in[0,1]`$ satisfy $`b_0=1`$, $`\sum_{n\in\mathbb Z}b_n=\psi_s(0)=s^{-1}`$, and $`\sum_{n\ne0}b_n=s^{-1}-1<s^{-1}`$. Uniform convergence of $`G(t,u)=\sum b_n F_n(t)e^{2\pi inu}`$ justifies termwise integration. Pulling $`\sum_{n\ne0}`$ outside $`\sum_{a\ge1}`$ via Cauchy–Schwarz, then applying Bessel to $`F_n`$ separately for each fixed $`n\ne0`$ (frequencies $`-na`$ are distinct across $`a\ge1`$, with no cross-$`n`$ interaction), then $`b_n\le1`$ and Parseval in $`u`$ with $`|F|\le1`$, gives

```math
\sum_{a\ge1}\Bigl|\sum_{n\ne0}b_n\widehat{F_n}(-na)\Bigr|^2
  \le s^{-1}\sum_{n\ne0}b_n\int_0^1|F_n(t)|^2\,dt
  \le s^{-1}\iint|F(t,u)|^2\,du\,dt=s^{-1}P\le s^{-1}.
```

Dividing by $`12000^{-2}`$ yields at most $`10000\cdot12000^2k=1.44\times10^{12}k`$ failures (the exact gap $`1/10000`$ tightens this to $`10^{12}k`$). All non-failing shifts have $`p_N(W)>1/300>0`$, hence $`L(W)>1/N`$.

## 6. `OPEN_W45D_PRIMITIVE` — `OPEN`

The finite search covers all peaks ($`2v\le44`$) and opposite-slope intersections ($`u+v\le43<44`$) on $`[0,1/2]`$ (sufficient by $`t\mapsto1-t`$ symmetry). Independent replay confirms all $`693683`$ primitive $`k`$-subsets of $`\{2,\ldots,22\}`$ for $`2\le k\le9`$ satisfy $`L(W)>1/(k+1)`$ strictly. Global exclusion remains open.
