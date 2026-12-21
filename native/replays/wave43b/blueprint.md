# Wave 43B · Adversarial Cross-Audit of Wave 42D

Independent Protocol v3.0 (Zero Astra) audit of Wave 42D (`THM_W42D_FLOOR`, `THM_W42D_NET`, `THM_W42D_SHIFT`, `THM_W42D_PAIR`, `THM_W42D_BRIDGE`, `THM_W42D_INTERVAL`, `THM_W42D_PHASE`, and `OBJ_W42D_KERNEL`). All 7 theorem cards survive and are upgraded to `AUDITED`, with minor proof-exposition gaps and exact threshold remarks repaired below.

## Step 1 [uses none]: Bundle integrity and gate replay

All 5 SHA256 digests in Wave 42D `manifest.json` match the copied bundle verbatim: `blueprint.md` (`6905f5f3...`), `reproduce.sh` (`659c8249...`), `delta_objects.yaml` (`e2f744eb...`), `delta_claims.jsonl` (`26f9c9c8...`), and `verify.py` (`9dbb64e6...`). Replay under `python3 -OB`, `check_verifier_ast.py`, and `scripts/lint_math.py --check` (150 math expressions) all pass cleanly.

## Step 2 [uses THM_W42D_FLOOR]: Pigeonhole floor and non-doubling (AUDITED)

For $`M\ge1`$, real $`t`$, and $`0<\gamma\le1/2`$, the half-open arc $`[u,u+\gamma)\bmod1`$ does not self-overlap since $`\gamma<1`$. Each indexed point $`x_j=jt\bmod1`$ ($`0\le j\le M`$) lies in $`[u,u+\gamma)`$ on a set of $`u\in\mathbb T`$ of measure $`\gamma`$. Thus the integer-valued occupancy $`N(u)`$ has mean $`(M+1)\gamma`$ and takes finitely many values as $`u`$ crosses endpoints $`x_j`$ and $`x_j-\gamma`$, so its maximum is attained and satisfies $`N(u^*)\ge\lceil(M+1)\gamma\rceil`$.

Lifting each hit index $`j_0<j_1<\cdots<j_{r-1}`$ to its unique representative $`y_i\in[u^*,u^*+\gamma)`$ yields $`-\gamma<y_i-y_0<\gamma`$ strictly, even on coincidences $`y_i=y_0`$. Hence the $`r-1\ge b=\lceil(M+1)\gamma\rceil-1`$ distinct differences $`v_i=j_i-j_0\in[1,M]`$ satisfy $`\|v_it\|<\gamma`$. Monotonicity of ceiling and $`\lceil1/\gamma\rceil\ge1/\gamma`$ give $`b\ge\lceil(M+1)/\lceil1/\gamma\rceil\rceil-1`$.

Writing $`M=qd+r`$ ($`0\le r<d`$, $`d\ge2`$) gives $`\lceil(M+1)/d\rceil-1=q=\lfloor M/d\rfloor`$, matching the strict hit count at $`t=\gamma=1/d`$ exactly. Moreover, for $`d\ge3`$ and $`t=1/d`$, $`\gamma=1/d-\varepsilon`$ ($`0<\varepsilon<1/d`$), closed hits $`\|v/d\|\le\gamma`$ also reduce to $`d\mid v`$, giving $`\lfloor M/d\rfloor\le(\gamma+\varepsilon)M`$ and ruling out uniform doubling for both strict and closed hits.

## Step 3 [uses THM_W42D_FLOOR, THM_W42D_NET]: Lipschitz net and sign-split repair (AUDITED)

For $`V\subseteq[1,M]`$ ($`k\ge2`$, $`M\ge k`$), $`t\mapsto\min_{v\in V}\|vt\|`$ is continuous and $`1`$-periodic, so $`L`$ is attained at some $`t^*\in\mathbb T`$. Some $`t_j=j/T`$ ($`0\le j<T=\lceil M/(2(\delta-\gamma))\rceil`$) satisfies $`\|t^*-t_j\|\le1/(2T)`$, including wrap-around at $`0`$. Thus $`\|vt_j\|\ge L-M/(2T)\ge\gamma`$ for all $`v\in V`$, avoiding all strict hits at $`t_j`$. Union bound and Step 2 give

```math
\Pr(L\ge\delta)\le T\binom{M-b}k/\binom Mk\le T\exp(-bS),\qquad S=\sum_{i=0}^{k-1}(M-i)^{-1}.
```

If $`M-b<k`$ the middle term is $`0`$; otherwise $`1-b/(M-i)\le e^{-b/(M-i)}`$. Since $`(1-x)(1+x)\le1`$, $`(M-i)^{-1}\ge M^{-1}+iM^{-2}`$ and $`S\ge k/M+k(k-1)/(2M^2)`$.

**Repair (sign split in the corollary):** For $`M\ge2k`$ and $`1/k<\delta\le1/2`$, setting $`\gamma=\delta-1/k`$ gives $`T=\lceil Mk/2\rceil\le Mk`$ (as $`Mk\ge8`$). Wave 42D writes $`bS\ge(M\gamma-1)S\ge(M\gamma-1)k/M`$, which reverses direction when $`M\gamma-1<0`$ (e.g., $`k=10`$, $`M=20`$, $`\delta=101/1000`$, $`M\gamma-1=-49/50`$). Repair by splitting on $`k\delta`$:

- If $`k\delta\le3/2`$: $`b\ge0`$ gives $`bS\ge0\ge k\delta-3/2`$, and $`Mk e^{3/2-k\delta}\ge Mk\ge8>1\ge\Pr(L\ge\delta)`$.
- If $`k\delta>3/2`$: $`M\gamma-1=(M/k)(k\delta-1)-1>2(1/2)-1=0`$, so $`bS\ge(M\gamma-1)S\ge(M\gamma-1)k/M=k\delta-1-k/M\ge k\delta-3/2`$.

Thus $`\Pr(L\ge\delta)\le Mk\exp(3/2-k\delta)`$ holds unconditionally across the full domain, along with both lower bounds on $`M`$ for $`\Pr(L\ge\delta)\ge1/2`$ and $`\ge1/M`$.

## Step 4 [uses THM_W42D_SHIFT]: Haar orbit closure and Doob martingale (AUDITED)

Let $`U=\{v_1,\ldots,v_M\}\subset(0,\infty)`$ be distinct reals with fixed phases $`\alpha_v\in\mathbb T`$. Let $`\beta_1,\ldots,\beta_d`$ be a $`\mathbb Q`$-basis of $`\mathrm{span}_{\mathbb Q}(U)`$ and let $`D\ge1`$ clear denominators of all coordinates of $`U`$. With $`\tilde\beta_j=\beta_j/D`$, each $`v=n_v\cdot\tilde\beta`$ for a nonzero integer vector $`n_v\in\mathbb Z^d\setminus\{0\}`$, and $`\tilde\beta`$ stays $`\mathbb Q`$-linearly independent.

For every $`m\in\mathbb Z^d\setminus\{0\}`$, $`m\cdot\tilde\beta\ne0`$, so the Cesàro average of $`t\mapsto e^{2\pi i(m\cdot\tilde\beta)t}`$ on $`[0,T]`$ vanishes as $`T\to\infty`$. By Stone–Weierstrass on $`\mathbb T^d`$, the orbit $`\{t\tilde\beta\bmod1\}`$ is equidistributed for Haar probability $`\mu`$ on $`\mathbb T^d`$, pushing forward to Haar probability on the compact orbit closure $`\overline{\{tU\bmod1\}}`$. Each $`n_v\ne0`$ makes $`n_v\cdot\theta+\alpha_v\bmod1`$ uniform on $`\mathbb T`$. Because $`I_v(\theta)=\mathbf 1\{\|n_v\cdot\theta+\alpha_v\|\le q/2\}`$ is a closed hit ($`0<q<1`$), its avoidance set $`E=\{\theta:\forall v\in V,\,\|n_v\cdot\theta+\alpha_v\|>q/2\}`$ is open. Thus $`P=\mu(E)>0`$ implies $`E`$ is nonempty open, hence visited by some real $`t^*`$, giving $`L>q/2`$ strictly.

With $`A=M/(M-k+1)`$ and hit fraction $`g=M^{-1}\sum_v I_v`$, sequential avoidance satisfies $`\prod_{i=0}^{k-1}(1-Mg/(M-i))\ge(1-Ag)_+^k`$ when $`Mg\le M-k`$, and both equal $`0`$ when $`Mg\ge M-k+1`$. Convexity of $`x\mapsto(1-Ax)_+^k`$ ($`k\ge2`$) and $`\int g=q`$ give $`\mathbb E P\ge(1-Aq)_+^k`$ by Jensen.

Expose a uniform permutation $`(\pi_1,\ldots,\pi_M)`$ up to step $`k`$, with $`V=\{\pi_1,\ldots,\pi_k\}`$ and $`X_j=\mathbb E[P(V)\mid\pi_1,\ldots,\pi_j]`$. Given $`\pi_1,\ldots,\pi_{j-1}`$ and distinct remaining labels $`u,w\in R`$, coupling uniform $`(k-j)`$-subsets of $`R\setminus\{u\}`$ and $`R\setminus\{w\}`$ via the transposition $`(u\ w)`$ yields completions $`C\cup\{x\}`$ and $`C\cup\{y\}`$ with either $`x=y`$ or $`(x,y)=(u,w)`$. Then $`P(C\cup\{x\})-P(C\cup\{y\})=\int\mathbf1_{C\text{ avoided}}(I_y-I_x)\in[-q,q]`$, so the conditional increment $`\Delta_j=X_j-X_{j-1}`$ is centered with range width at most $`q`$. Hoeffding's lemma gives $`\psi''(\lambda)=\mathrm{Var}_{Q_\lambda}(\Delta_j)\le(q/2)^2`$ and hence $`\log\mathbb E[e^{\lambda\Delta_j}\mid\mathcal F_{j-1}]\le\lambda^2q^2/8`$ for all $`\lambda\in\mathbb R`$. Iterating and optimizing Markov at $`\lambda=-4s/(kq^2)<0`$ yields $`\Pr(P\le(1-Aq)_+^k-s)\le e^{-2s^2/(kq^2)}`$.

For $`M\ge2k`$, $`A\le2k/(k+1)<2`$. At $`q=\log k/(16k)\in(0,1)`$, $`Aq<\log k/(8k)\le1/(8e)<1/2`$, where $`\log(1-y)\ge-2y`$, giving $`(1-Aq)^k>k^{-1/4}`$. Setting $`s=k^{-1/4}/2`$ yields $`2s^2/(kq^2)=128\sqrt k/\log^2k`$, bounding failure of $`L>\log k/(32k)`$. The generalized $`q=(1-\varepsilon)\log k/(2Ak)`$ case follows identically since $`A\in[1,(1+\eta)/\eta)`$ for $`M\ge(1+\eta)k`$.

## Step 5 [uses THM_W42D_SHIFT, THM_W42D_PAIR]: Pairwise kernel and variance bounds (AUDITED)

If $`u/v\notin\mathbb Q`$, then $`an_u+bn_v\ne0`$ for all $`(a,b)\in\mathbb Z^2\setminus\{0\}`$, so the character test gives independent phases and $`R_{uv}=0`$. If $`u/v=a/b`$ in lowest terms with $`h=\max(a,b)`$ (including $`u=v`$, $`h=1`$), WLOG $`b=h\ge a`$. Writing $`c=u/a=v/b>0`$, $`\phi=ct\bmod1`$ is uniform on $`\mathbb T`$. Conditioning on $`b\phi+\alpha_v\equiv y\pmod1`$ puts $`\phi`$ uniformly on $`h`$ points spaced by $`1/h`$; since $`\gcd(a,h)=1`$, $`a\phi+\alpha_u\bmod1`$ runs uniformly over a rotated grid of spacing $`1/h`$. Any arc of length $`q\in(0,1)`$ contains between $`\lceil hq\rceil-1`$ and $`\lfloor hq\rfloor+1`$ grid points, so conditional arc frequency error is at most $`1/h`$. Integrating against $`I_v`$ gives $`|R_{uv}|\le q/h`$.

For independent Haar times, Fubini gives $`\iint D^2=M^{-2}\sum_{u,v}R_{uv}^2`$. Each fixed $`u`$ has at most $`2\varphi(h)\le2h`$ partners of height $`h`$. Since $`h^{-2}`$ decreases and $`\sum_h n_h\le M`$,

```math
\sum_v R_{uv}^2\le q^2\Big(\sum_{h=1}^M\frac{2h}{h^2}+\frac{M}{M^2}\Big)\le q^2(2H_M+1/M)\le3Hq^2,
```

as $`H_M\le H=1+\log M\ge1`$. Thus $`\iint D^2\le3Hq^2/M`$, and Cauchy–Schwarz on $`M^2`$ pairs gives $`\int(g-q)^2=M^{-2}\sum_{u,v}R_{uv}\le\sqrt{\iint D^2}\le q\sqrt{3H/M}`$. On $`[1,M]`$ (even with arbitrary shifts), each height $`h\in[1,M]`$ has at most $`2h`$ reduced pairs $`(a,b)`$, each admitting at most $`\lfloor M/h\rfloor\le M/h`$ multiples in $`[1,M]^2`$, so $`\int(g-q)^2\le M^{-2}\sum_{h=1}^M2M(q/h)\le2Hq/M`$.

## Step 6 [uses THM_W42D_SHIFT, THM_W42D_PAIR, THM_W42D_BRIDGE]: Second-moment bridge and resonance absorption (AUDITED)

Fix $`0<a<1`$, let $`M\ge k^{12}`$, and set $`w=M^{-a/k}\in(0,1)`$, $`q=1-w\in(0,1)`$, $`z=w^2/(kH)\in(0,w)`$. On $`G=\{|g-q|\le z\}`$, Chebyshev and Step 5 give

```math
1-m\le q\sqrt{3H/M}/z^2\le k^2H^{5/2}\sqrt3\,M^{-1/2+4a/k}\le\sqrt3\,H^{5/2}M^{-1/3+4a/k}\to0
```

uniformly over all speeds, phases, and $`M\ge k^{12}`$ (using $`k^2\le M^{1/6}`$). Drawing $`v_1,\ldots,v_k`$ i.i.d. uniformly from $`U`$ and letting $`X=\int_G\prod_{j=1}^k(1-I_{v_j})`$, Fubini yields $`\mathbb EX=\int_G(1-g)^k\ge m(w-z)^k>0`$ (for large $`k`$).

For $`\mathbb EX^2=\iint_{G\times G}f(t,s)^k`$, the exact identity $`f(t,s)=w^2-w(g(t)+g(s)-2q)+D(t,s)`$ holds identically. On $`B_{\mathrm{good}}=\{(t,s)\in G^2:|D(t,s)|\le z\}`$, $`g(t),g(s)\ge q-z`$ and $`w<1`$ give $`f(t,s)\le w^2+2wz+z\le w^2+3z`$. On the complement $`B_{\mathrm{bad}}`$ — which absorbs all diagonal, anti-diagonal ($`s=-t`$), and higher resonance pairs without special-casing — the single-marginal bound gives $`f(t,s)\le1-g(t)\le w+z`$, while Markov and Step 5 give $`(\mu\times\mu)(B_{\mathrm{bad}})\le\iint D^2/z^2\le3Hq^2/(Mz^2)`$. Thus $`\mathbb EX^2\le(w^2+3z)^k+\frac{3Hq^2}{Mz^2}(w+z)^k`$.

Coupling $`(v_1,\ldots,v_k)`$ to a uniform $`k`$-subset $`V`$ by redrawing uniformly upon collision gives exact uniformity of $`V`$ and $`\Pr(X(V)=0)\le\Pr(X=0)+\binom k2/M\le1-(\mathbb EX)^2/\mathbb EX^2+1/(2k^{10})`$ by Paley–Zygmund. Dividing by $`w^{2k}`$: $`(\mathbb EX)^2/w^{2k}\ge m^2(1-z/w)^{2k}\ge m^2(1-2/H)\to1`$; $`(1+3z/w^2)^k=(1+3/(kH))^k\le e^{3/H}\to1`$; and since $`kq=k(1-e^{-a\log M/k})\le a\log M<H`$ and $`1+z/w\le e^{1/(kH)}`$,

```math
\frac{3Hq^2}{Mz^2w^k}(1+z/w)^k=\frac{3H^3k^2q^2}{Mw^{k+4}}(1+z/w)^k\le3e^{1/H}H^5M^{a-1+4a/k}.
```

For $`k>8a/(1-a)`$, the exponent is below $`-(1-a)/2<0`$, so this vanishes uniformly for all $`M\ge k^{12}`$. Finally, $`X(V)>0`$ implies the open avoidance set has positive Haar measure, so Step 4 gives $`L>(1-M^{-a/k})/2`$.

## Step 7 [uses THM_W42D_NET, THM_W42D_PAIR, THM_W42D_BRIDGE, THM_W42D_INTERVAL]: Interval upper bounds and exponential rate (AUDITED)

On unshifted $`[1,M]`$ ($`M\ge2k`$, $`k\ge2`$), set $`N=Mk\ge8`$. For any $`1/k<\delta\le1/2`$, $`\gamma=\delta-1/k`$, $`q=2\gamma\in(0,1)`$, and $`T=\lceil Mk/2\rceil\le N`$, shift the net by a uniform rotation $`U\sim\mathrm{Unif}(\mathbb T)`$: $`t_j=U+j/T`$. Outside the finite (null) boundary set $`\bigcup_{j=0}^{T-1}\{U:\exists v\in[1,M],\,\|vt_j\|=\gamma\}`$, strict and closed hits agree identically. Taking expectation over $`U`$ and $`V`$ gives $`\Pr(L\ge\delta)\le N\int_{\mathbb T}\binom{M-Mg(t)}k/\binom Mk\,dt\le N\int(1-g)^k\,dt`$.

For $`\delta=\log N/k`$: discard $`\delta>1/2`$ (deterministically impossible, which also forces $`k\ge5`$). Since $`\log N\ge\log8>2>3/2`$, we have $`\delta>1/k`$ and $`\log N-3/2>0`$ (no sign issue in $`bk/M\ge\log N-3/2`$). On $`\{g\ge3q/4\}`$, $`N(1-3q/4)^k\le Ne^{-3kq/4}=e^{3/2}/\sqrt N\to0`$. On $`\{g<3q/4\}`$, Chebyshev and Step 5 give measure $`\le32H/(Mq)`$, and Step 3 with $`S\ge(k/M)(1+(k-1)/(2M))`$ yields

```math
\frac{32H}{Mq}\exp\!\Big(\frac32-\big(\log N-\frac32\big)\frac{k-1}{2M}\Big).
```

Check uniformity: since $`M\ge4`$ and $`k\ge2`$, $`1+\log M\le2\log M`$ and $`\log M+\log k-1\ge\frac12\log M`$, so $`32H/(Mq)\le64k/M`$. Also $`(k-1)/(2M)\ge k/(4M)`$ and $`\log N-3/2\ge\frac14\log N`$, giving at most $`64e^{3/2}xe^{-x\log N/16}`$ with $`x=k/M>0`$. Maximizing at $`x^*=16/\log N`$ yields $`1024e^{1/2}/\log N=O(1/\log N)\to0`$ uniformly.

For fixed $`0<d<1/2`$ and $`r=-\log(1-2d)`$: if $`\limsup(\log M)/k<r`$, pick $`r'`$ strictly between them and fixed $`\epsilon>0`$ with $`1-2d+\epsilon<e^{-r'}`$. Split the rotated net at $`g=q-\epsilon`$ ($`q=2d-2/k`$). The regular part $`Mk(1-2d+2/k+\epsilon)^k\to0`$ exponentially. For $`k>3/(2d)`$, Step 3 gives $`bS\ge kd-3/2`$, so the exceptional part is at most $`2Hqk e^{3/2-kd}/\epsilon^2=O(k^2e^{-kd})\to0`$ since $`H\le1+r'k=O(k)`$. Conversely, if $`\liminf(\log M)/k>r`$, take $`r''\in(r,\liminf(\log M)/k)`$ and $`a\in(r/r'',1)`$ in Step 6 (as $`M\ge e^{r''k}\ge k^{12}`$ eventually) to obtain $`L>(1-e^{-ar''})/2>d`$ w.h.p. At $`d=1/3`$, $`r=\log3`$.

## Step 8 [uses THM_W42D_SHIFT, THM_W42D_BRIDGE, THM_W42D_INTERVAL, THM_W42D_PHASE]: Full phase diagram and exact transition (AUDITED)

Uniformly over all speeds, phases, and $`M\ge2k`$:
- If $`2k\le M<k^{12}`$, then $`\log M/(384k)<\log k/(32k)`$ (since $`12\cdot32=384`$), so Step 4 gives failure $`\le e^{-128\sqrt k/\log^2k}\to0`$.
- If $`k^{12}\le M\le e^k`$, Step 6 with $`a=1/2`$ and $`1-e^{-y}\ge y/2`$ on $`[0,1]`$ gives $`L>\log M/(8k)>\log M/(384k)`$ w.h.p.
- If $`M>e^k`$, then $`M>k^{12}`$ for all $`k\ge46`$ (since $`12\log46<46<12\log45+1`$), so Step 6 with $`a=1/2`$ gives $`L>(1-e^{-1/2})/2>1/7>1/384`$ w.h.p.

Thus $`L>\min(1,\log M/k)/384`$ w.h.p. uniformly for $`M\ge2k`$. On unshifted $`[1,M]`$, $`Mk<M^2`$ and $`L\le1/2`$ give $`L<2\min(1,\log M/k)`$ w.h.p. For unshifted $`[M,2M)`$, $`t=1/(3M)`$ puts every $`vt\in[1/3,2/3)`$, giving $`L\ge1/3`$ deterministically and ruling out a universal interval-order upper bound at linear height.

If $`(\log M)/k\to c\in[0,\infty]`$, put $`L_*=(1-e^{-c})/2`$ and fix $`\varepsilon>0`$. Lower tail: $`L_*-\varepsilon<0`$ is impossible; $`L_*-\varepsilon=0`$ is ruled out by $`L>\min(1,\log M/k)/384>0`$ w.h.p.; $`0<d=L_*-\varepsilon<L_*`$ follows from Step 7 since $`-\log(1-2d)<c`$. Upper tail: $`L_*+\varepsilon>1/2`$ is impossible; if $`L_*+\varepsilon=1/2`$, replace $`\varepsilon`$ by $`\varepsilon/2`$ so $`d<1/2`$; then $`c<-\log(1-2d)`$ and Step 7 gives $`\Pr(L\ge d)\to0`$. Thus $`L\to_{\Pr}(1-e^{-c})/2`$.

Finally, if $`\log k=o(\log M)`$ and $`\log M=o(k)`$, then $`M\ge k^{12}\ge2k`$ eventually. For any fixed $`\epsilon\in(0,1)`$, taking $`a\in(1-\epsilon,1)`$ in Step 6 gives $`2kL/\log M>1-\epsilon`$ w.h.p. For any fixed $`\epsilon>0`$, take $`\delta=(1+\epsilon)\log M/(2k)`$ (eventually $`3/(2k)<\delta<1/2`$), $`q=2\delta-2/k`$, and split at $`(1-\rho)q`$ with $`0<\rho<\epsilon/(1+\epsilon)`$. Setting $`\alpha=(1-\rho)(1+\epsilon)-1>0`$, the regular part is $`Mk e^{-(1-\rho)kq}=e^{2(1-\rho)}kM^{-\alpha}\to0`$. For $`\log M\ge4`$, $`H/q\le4k`$, so the exceptional part is at most $`2Hke^{3/2-k\delta}/(\rho^2q)\le8e^{3/2}\rho^{-2}k^2M^{-(1+\epsilon)/2}=M^{-(1+\epsilon)/2+o(1)}\to0`$. Hence $`2kL/\log M\to_{\Pr}1`$.

## Step 9 [uses THM_W42D_FLOOR, THM_W42D_NET, THM_W42D_SHIFT, THM_W42D_PAIR, THM_W42D_BRIDGE, THM_W42D_INTERVAL, THM_W42D_PHASE]: Audit verdict and DAG status

All 7 claims (`THM_W42D_FLOOR` through `THM_W42D_PHASE`) and `OBJ_W42D_KERNEL` pass independent audit and are upgraded to `AUDITED` / `audited`. Zero claims falsified. Exact rational verification lives in `verify.py` (reusing `oracle.exact_L` and `oracle.dist_to_int` unmodified, AST-clean, zero binary floats, `-OB`-safe). Minor proof-exposition repairs: `THM_W42D_NET` sign split at $`k\delta=3/2`$, `THM_W42D_PHASE` explicit threshold $`k\ge46`$ for $`e^k>k^{12}`$, and $`L_*\pm\varepsilon`$ boundary-point handling ($`0`$, $`1/2`$).
