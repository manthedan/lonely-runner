# THM_RAY_PRICES

[THM_RAY_PRICES](../claims.jsonl) · AI-assisted proof for independent review.

1. **Step 1 [uses OBJ_RAY_PRICES].** Let $`|V_N|\le N`$, $`V_N\subset\mathbb N`$, $`p_N(V_N)\to0`$ and $`\lim_{C\to\infty}\limsup_N |V_N\setminus[1,CN]|/N=0`$. For any $`T_N\to\infty`$ first discard speeds above $`N T_N`$. On the circle define, for $`qm\le N T_N`$,

```math
E_{q,m}=\{t:\exists j\in\mathbb Z,\ (j,q)=1,\quad |qt-j|<1/(Nm)\}.
```

There exist nonnegative real prices $`a_{q,m}`$ of cost

```math
\frac1N\sum_{q,m}\frac{\varphi(q)}{qm}\,a_{q,m}=o(1)
```

such that $`\sum a_{q,m}1_{E_{q,m}}\ge1`$ at **every** time without a strict hit on the remaining list. This is fractional repair by complete families of primitive intervals. For a whole speed $`v`$, the events with $`qm=v`$ partition its strict hits by reducing the center. Giving each price one costs $`1/N`$. No rounding to whole speeds is asserted.
2. **Step 2 [uses 1].** Suppose the cost is at least $`\epsilon>0`$ along a subsequence. Reserve the two endpoint strips of [Moment Repair, input §1](../../archive/legacy/moment-repair/input.md#1-controlling-individual-labels), with $`\delta=\epsilon/16`$, by buying the whole speeds. This leaves cost at least $`\epsilon/2`$. The finitely many incidence patterns on remaining missed times, including endpoints, therefore admit a probability $`\lambda_N`$ on such times with

```math
\lambda_N(E_{q,m})\le K\varphi(q)/(N q m),\qquad K=2/\epsilon.
```

Indeed if their convex hull misses this downward box, separation gives nonnegative prices contradicting the remaining cost bound. Use the compact Farey frames of input §1 with integral basis columns $`c`$, real coordinates $`(x_c,y_c)`$ and active condition $`x_c>0,\ |y_c|<1`$. Active $`mc`$ with $`c`$ primitive and $`Nx_c=q`$ corresponds precisely to $`E_{q,m}`$, since the Farey basis change is unimodular. All positive active $`x_c`$ are at least $`\delta`$.
3. **Step 3 [uses 2, INPUT_RAY_MARKS].** Use [input §§2–3](../../archive/legacy/moment-repair/input.md#2-the-marking-input) for the tight truncated lists and $`\lambda_N`$. Write $`U_c=(x_c,J_c,Z_c)`$ for the position, residue and one-variable coefficient data, $`d\sigma=dx\,dJ\,d\nu`$ and $`H_D`$ for conditional absence on a finite set $`D`$ of multiples. Put $`\Psi(J)=\prod_{p\mid J}(1-1/p)`$. In the extracted input law,

```math
\mathbb E\sum_{c\ \mathrm{primitive},\ mc,\ Dc\ \mathrm{active}}\delta_{U_c}
  \le \frac K m\,\Psi(J) H_D\,d\sigma. \tag{1}
```

Indeed test compactly in $`x_c>0`$ with continuous tests on finitely many coefficient stages. The active inequalities are open. At finite $`N`$ each $`q`$ gives at most one such primitive column and the required multiples are absent before reservations. Use Step 2 once $`T_N`$ exceeds the fixed cutoffs. Apply input (3) after majorizing $`\varphi(q)/q`$ by its product for primes through $`P`$, then let $`P`$ increase. As $`m\to\infty`$ with $`D`$ empty, (1) excludes any nonzero vector with $`y_c=0`$ almost surely. By countability every originally active primitive column therefore has a finite $`D_c=\{m\ge1:m c\ \mathrm{active}\}`$ and $`H_{D_c}(U_c)>0`$ by (1).
4. **Step 4 [uses 3, INPUT_RAY_CHANGE].** Smooth at stage $`P`$ by [Moment Repair, perturbation §§1–3](../../archive/legacy/moment-repair/perturb.md#1-profinite-change), with lower shear chosen by [Remote Repair §§2–3](../../archive/legacy/remote-repair/remote.md#2-a-choice-of-scale) so the expected selected hits from outside the original strip $`|y|<1`$ are $`\le1/P`$. This is possible by tightness, the absence of horizontal vectors and the bounded conditional densities at each fixed stage. The real change keeps $`x'_c\in[x_c/2,x_c]`$ on old active columns. On $`|y_c|<1`$ it preserves the horizontal sign by the lower bound $`\delta`$ on $`|x_c|`$. The joint changed law is absolutely continuous relative to the ordinary law and its horizontal data converge in probability to the originals as $`P\to\infty`$ on each fixed column.
5. **Step 5 [uses 3–4].** Uniformly in $`P,m`$,

```math
\mathbb E\sum_{c\ \mathrm{primitive},\ mc\ \mathrm{originally\ active}}\delta_{U'_c}
  \ll \frac K m\,\Psi(J)\,d\sigma. \tag{2}
```

The common real and coefficient comparison kernels of the perturbation proof preserve their reference measures up to absolute factors. For the real kernel use the majorant $`1/(\eta x)`$ on $`[(1-3\eta)x,x]`$, where $`\eta=1/(100P)`$. For the row perturbation the new residue of any primitive $`c`$ is uniform on the old coset modulo $`P!`$ at primes $`\le P`$. At every other prime it is the first coordinate of a Haar primitive pair, independently. Its density there is

```math
\frac{1-p^{-1}1_{p\mid J}}{1-p^{-2}}.
```

This follows by completing $`c`$ to an integral basis. Apply this common kernel to (1) for $`D=\varnothing`$. The factors of $`\Psi`$ at primes through $`P`$ are preserved. The other factors are replaced at cost at most $`\zeta(2)`$ by the displayed density. This proves (2) by finite projections.
6. **Step 6 [uses 3,5].** Put $`G=1-H_{\{1\}}`$. The conditional hit probability at multiplier $`m`$ is $`G(mx,mJ,T_m z)`$, where the substitution $`T_m`$ preserves $`\nu`$ by input (4). Thus

```math
\mathbb E\sum_{c\ \mathrm{primitive,\ active}}
\sum_{m\in D_c,\ m x_c>B}
G(m x'_c,mJ'_c,T_m Z'_c)
  \ll K\int_{t>B/2} G(t,I,z)
\sum_{m\mid I}\frac{\Psi(I/m)}m\,dt\,dI\,d\nu(z).
```

Apply (2) for each $`m`$ then change variables $`t=mx',I=mJ'`$; the real Jacobian cancels the profinite density factor $`m`$. The inner sum equals one for Haar-a.e. $`I`$. Indeed $`\sum_{p\mid I}1/p<\infty`$ and each local factor at $`e=\nu_p(I)`$ is $`(1-1/p)\sum_{i<e}p^{-i}+p^{-e}=1`$. This bound tends to zero as $`B\to\infty`$ by integrability alone, uniformly in $`P`$, and also holds before the changes by (1).
7. **Step 7 [uses 3–6].** Form

```math
Z=\prod_{c\ \mathrm{primitive,\ active}} H_{D_c}(U_c),
  \qquad Z'_P=\prod_{c\ \mathrm{primitive,\ active}} H_{D_c}(U'_c)
```

with the same original index sets. The sum of the original factor deficits is finite almost surely by Step 6 and the union bound, using compactness on bounded windows. Thus $`Z>0`$ almost surely by Step 3. Also $`\mathbb E Z'_P\to\mathbb E Z`$. In both products trim $`D_c`$ to $`mx_c\le B`$ at uniformly vanishing expected cost by Step 6. For fixed $`B`$ only finitely many columns and subsets occur by the compact frame bound and $`x_c\ge\delta`$. Approximate these finitely many $`H_D`$ by continuous functions in $`L^1(d\sigma)`$ on $`[\delta/2,B]`$. Equations (1)–(2) with $`m=1`$ bound both approximation errors and Step 4 gives convergence for continuous functions.
8. **Step 8 [uses 4,7].** Given original and changed data, sample the selections from the ordinary conditional law at the changed data alone. Absence at all indicated positions then has conditional probability $`Z'_P`$ by independence across distinct primitive lines, taking decreasing limits. Almost surely a changed active position is selected, by almost coverage, tightness and absolute continuity. If this selected point is outside the indicated positions its original vector had $`|y|\ge1`$, by sign preservation. Step 4 gives $`\mathbb E Z'_P\le1/P`$, contradicting Step 7.
