# Trilinear estimates outside the main term

[Main statements](README.md)

## 1. Setup

Use the roles, phases, common arcs and notation of [local §1](local.md#1-notation-and-conclusions). We permit independent choices of signs, label bands $`h_i`$, smooth tests and scales $`Q_i`$, with common $`H`$ and $`\eta`$. Take any configuration of [the main statements §1](README.md#1-allowed-configurations) with $`P=H`$. For configuration 2 take integral containment in the two boxes. For each grid role of step $`a`$ assume $`h_i/a=H^{o(1)}`$. In configuration 4 require additionally that $`H=\max h_i`$, the two largest $`h_i/Q_i`$ are comparable, and the labels in the three supports never have a common prime divisor through $`H^3`$.

Fix $`0<\tau<.001`$, positive integers $`\beta,C_1',C_2',C_3'\lesssim1`$, and $`J=H^{1-\tau+o(1)}`$. Define

```math
D_i=D/(D,C_i'),\qquad
b_D=\sum_{\substack{e\mid D\\ e\ge\beta J}}\mu(D/e),\qquad
\mathcal T(U_1,U_2,U_3)=
  \prod_i U_{i,1}-\sum_{D\ge\beta J}b_D\prod_i U_{i,D_i}.
\tag{1}
```

Here $`\mu`$ denotes the arithmetic Möbius function. Use $`D\le C_1 H\max_i C_i'`$ with $`C_1`$ a common multiplier support constant. Extend vectors by zero at larger entries. This filter imposes $`(C_1'm_1,C_2'm_2,C_3'm_3)<\beta J`$ on nonzero multipliers of absolute value $`\le C_1H`$. Each $`D_i`$ determines $`D`$ up to subpower multiplicity.

We estimate the first two groups on the right side of the identity

```math
\mathcal T(B_1,B_2,B_3)
  =\mathcal T(R_1,R_2,R_3)
  +\sum_{\mathrm{cyc}}\mathcal T(Z_1,R_2,R_3)
  +\sum_{\mathrm{cyc}}\mathcal T(Z_1,Z_2,B_3)
  -2\mathcal T(Z_1,Z_2,Z_3).
\tag{2}
```

The last two groups are treated in [centers](centers.md). Write $`r_i=\|R_{i,\bullet}\|_2`$, $`s_i=\max_E|R_{i,E}|`$ and $`z_i=\sum_E|Z_{i,E}|`$. Hölder over $`D`$ bounds the filter by the product of vector norms with reciprocal exponents summing to one, up to subpower factors. This includes the bound by the product of three Euclidean norms by monotonicity of norms.

**Proposition.** With $`\mathcal I=NH^2\int_{\mathbb T}`$ the integrated absolute value of each of the first four terms of (2) is $`O(H^{-c})`$ for some fixed $`c>0`$ in configurations 1–3. In configuration 4 take $`\tau`$ sufficiently small after $`\rho,\kappa`$. We obtain the same bound for the two terms with ordinary centers and for the **absolute value of the integral** of $`\mathcal T(R_1,R_2,B_3)`$, with the grid in position 3. All estimates hold for sufficiently small fixed $`\eta>0`$.

## 2. Three ordinary residuals

Consider configuration 1 or 2. At any fixed sufficiently small $`\eta`$, suppose $`\mathcal I(|\mathcal T(R_1,R_2,R_3)|)\gtrsim1`$ on a sequence. By the ordinary cubics and dyadic selection as in [the common residual argument](../near-linear-grid/shorter.md#2-a-common-residual-argument), we have $`r_i=H^{-p+o(1)}`$ simultaneously on a set of normalized measure $`H^{3p+o(1)}`$, with integrand of size $`H^{-3p+o(1)}`$ and $`0\le p\le1`$. In this selection values with any $`r_i<H^{-4}`$ cost $`O(H^{-2})`$ by (5) of local and Cauchy on the other roles, regardless of the total normalized volume. On each retained triple of norm levels the measure is at most that permitted by the largest norm's cubic, so contributions much smaller than the product of the three norms can be omitted. The common value of the exponents follows from $`\sum_i p_i\le3\min_i p_i`$ at any unsaved level.

At $`p<1`$, [local §1](local.md#1-notation-and-conclusions) gives a centered box with $`\gtrsim N`$ labels and volume $`\lesssim N`$ in each role. This rules out configuration 1. In configuration 2 the given boxes are therefore occupied, and on at least half the retained set both have [angular witnesses](rows.md#3-simultaneous-witnesses) with $`B=H^p`$, $`L=H^{1-p}`$. Indeed at any fixed tolerance a positive fraction of failures in either role would contradict the witness assertion applied to that subset. Decrease the tolerance sufficiently slowly. The measure $`H^{3p+o(1)}/(NH^2)`$ gives compatibility at subpower distortion by rows §3, also impossible.

At $`p=1`$ use the common divisibility argument of [Filter §5](../filtered-winners/filter-transfer.md#5-three-residual-factors). For clarity take the gain of [peaks §1](peaks.md#1-the-scale) at exponent $`\tau/40`$ and multiplier bound $`\lceil C_1 H\rceil`$, with range exponent 3. Choose $`\zeta`$ below one twentieth of that gain and below $`\tau/1000`$. A multiplier $`1\le m\le C_1H`$ is high if a test of local (1) in any role has modulus at least $`H^{-\zeta}`$ at $`m\theta`$ or $`-m\theta`$. Outside a set of normalized measure $`O(H^{3-c'})`$ for some $`c'>0`$ every high multiplier is $`\ge H^{1-\tau/20}`$ and every two have reduced height $`\le H^{\tau/20}`$. This follows by Parseval, costing $`\lesssim H^{3-\tau/20+5\zeta}`$ for the first assertion, and peaks applied over $`\lesssim H^{6\zeta}`$ ordered pairs of tests for the second. Tests of size $`O(N)`$ rather than $`\le N`$ can be split into boundedly many sums. Thus we can omit the exception from the retained set.

At a remaining angle let $`m_0`$ be the least high multiplier. Define

```math
1_{\gcd(m,m_0)\ge H^{1-\tau/5}}=\sum_{d\mid (m,m_0)}\beta_d,\qquad
R^C_{i,E}=\sum_{d\mid m_0}\beta_d R_{i,[E,d]},\qquad R_i^L=R_i-R_i^C
```

where brackets around two arguments mean lcm. With no high multiplier take the sums empty. The map to $`R^C`$ has subpower row and column sums by the divisor bound, since $`[E,d]`$ determines both arguments up to subpower multiplicity.
The displayed indicator is one for every high multiplier. Pairing $`R_i^L`$ with its normalized conjugate $`\phi`$ therefore gives local coefficients of subpower Euclidean norm whose divisor sum at $`m`$ is $`\sum_{E\mid m}\phi_E`$ times one minus the displayed indicator. By local (2), the integrated cubic of the norm of $`R_i^L`$ saves a fixed power on this set. Hence only the all-$`C`$ term could remain by Hölder.

That term vanishes. For any three contributing $`d_i`$ we have

```math
(d_1,d_2,d_3)\ge d_1d_2d_3/m_0^2\gg H^{1-3\tau/5}>\beta J.
```

The filter then vanishes identically on vectors of the form $`U_{i,[E,d_i]}`$ for arbitrary vectors supported through $`C_1H`$. Indeed this holds on $`U_{i,E}=1_{E\mid m_i}`$, $`1\le m_i\le C_1H`$, by (1), and these span by triangularity. This proves the desired saving.

## 3. One center and an ordinary square

Write primes for a center in any role and use unprimed letters for an ordinary residual. We claim that

```math
\mathcal I\left(z'\sum_E|R_E|^2\right)\lesssim H^{O(\eta)}.
\tag{3}
```

If the center is ordinary, or is a grid of step $`a`$ with (1) of the main statements against the unprimed role, the right side may be replaced by $`O(H^{-c})`$. For a grid center, along sequences approaching zero exponent as $`\eta\downarrow0`$, we necessarily have $`Q,Q'\lesssim1,\ h'\lesssim h`$ and both lists have $`\gtrsim N`$ labels. The last assertions use the subpower notation on a sufficiently slow diagonal as in [local](local.md).
Here are the details. Use the envelope $`b'_q/Q'`$ on its strip and take the conductor projections of [local §§3–4](local.md#3-the-constant-projection-on-the-small-strip) at the common denominator. Write

```math
\begin{gathered}
q=k d r,\quad T=h/k,\quad y=kr/h',\quad \lambda=Q'h/(Qh'),\qquad
U\asymp\max(1,|u'|),\\
C=[rU],\quad t=[T],\quad d_y=[y],\quad z=[Q],\quad
z'=[Q'],\quad m_0=-[\mu_k],\quad b=-[\max b'_{kr}].
\end{gathered}
```

Take the maximum on the selected dyadic range. We have $`b\ge\max(0,d_y)`$, $`m_0\ge\max(0,-t)`$ and $`t+2m_0\ge\kappa`$ by ordinariness. Terms of negligible mass may be dropped since the arcs and all their parameters have polynomial normalized size. Sums of conductor terms cost only subpower factors by Cauchy at each $`q`$.

For the constant term at small offsets put $`r=1`$ and use local (8) with its exponent denoted by $`b_1`$. Its squared bound $`\mu_k^2 H^{-b_1}/(Qd)^2`$ includes the sum over $`E`$ there. Multiplying by $`b'_q/Q'`$, duration $`\ll QH^{1+\eta}/h`$ and at most $`kd`$ numerators gives

```math
\lesssim b'_q H^{3\eta}\mu_k^2/T,
```

since $`H/(Qd)\lesssim H^{b_1+2\eta}`$. Summing $`b'_q`$ gives a power saving.
For the others, denote the projector index in local (9) by $`a_*`$ and use $`B_0=E/(E,d/a_*)`$. The argument of [Mixed §3](../prime-window/mixed.md#3-the-other-projections) at the length $`L/B_0`$ gives the bound per index

```math
\lesssim \frac{H^\eta b'_q\min(1,\lambda/U)}{Q'a_* B_0}
\min\left\{(rU)^{1/3}\mathcal P,\quad
\mathcal P+\frac{\sqrt{rU}}{T^{3/4}}m_1^{3/2}\mathcal P^{1/4}\right\}.
\tag{4}
```

Indeed $`kd`$ numerator lifts and the real rescaling, with the outside coefficient squared, give $`kH/(Qdh B_0^2)=(L/B_0)/(T a_* B_0)`$. The two operator estimates used for local (14) apply. At $`U>1`$ we need $`U\ll H^\eta\lambda`$, and on the bounded band the restriction gain follows by the first derivative estimate in Mixed. The derivative in $`u'`$ gives bounded smooth factors on the density and multiplier. Each $`B_0`$ has subpower multiplicity over $`E`$, so their reciprocal sum costs subpowers. For the physical input use local (10) with smoothing exponent $`\eta`$ and also

```math
\mathcal P\lesssim H^\eta\mu_k^2 rU/T
```

by the squared norm of the bump and projection contractivity. The conductor-one operator is used only at $`|u'|>H^\eta`$.

Let $`E_*`$ be the upper exponent after summing on the selected ranges. Exactly as in Mixed (6) we obtain

```math
\begin{aligned}
  E_*&\le \eta-b+C/3,\\
  E_*&\le2\eta+\max\{\min(-b,d_y-z-2m_0,-m_0),\ (3d_y-b-C)/4\},\\
  E_*&\le2\eta+4C/3-t-2m_0.
\end{aligned}
```

Use $`\sum_d b'_{kdr}\lesssim b'_{kr}`$ and $`\sum_{k,r}b'_{kr}\lesssim1`$. The first and third bounds use respectively the simultaneous and individual bounds for $`\mathcal P`$. For the middle inequality use $`\min(1,\lambda/U)/Q'\le\min(1,yT/(QrU))`$, to power $`3/4`$ on the last term in (4), and $`\sum_{k,r} b'_{kr}\sup(m_1^{3/2}\mathcal P^{1/4})\lesssim H^{-b/4}`$ by Hölder and local (10).

If $`E_*>\eta`$ then $`C>3b`$ and every entry in the middle inequality is nonpositive before its $`2\eta`$ loss. This proves (3). For a nonnegative ultimate exponent as $`\eta\downarrow0`$, necessarily $`C\ge3\kappa/4`$ and $`C\ge3b`$. Thus $`(3d_y-b-C)/4\le-C/12`$ and only the $`\mathcal P`$ term of the second estimate in (4) can contribute. It requires

```math
b=d_y=z=m_0=0.
```

Also $`z'=0`$, $`\mathcal P\gtrsim1`$ and $`\min(1,\lambda/U)\gtrsim1`$ on contributing ranges by the unsummed estimate (4). The last two facts force $`C=t`$ by the individual bump bound and the identity $`\lambda/U=(Q'/Q)yT/(rU)`$. Hence $`h'\lesssim h`$.

By $`b=0`$ there is some $`j\mid kr`$ with $`j\lesssim1`$ and $`\mu'_{kr/j}\gtrsim1`$. Indeed group the envelope by $`j=(s,kr)`$, using $`\sum_{j\mid s,\ s\ll H}1/s\lesssim1/j`$. This proves the central support bound. Since $`h'/(kr/j)\lesssim1`$ it also rules out an ordinary center. The ordinary support bound follows from $`m_0=0`$.
For a grid center, counting common multiples gives $`[a,kr/j]\lesssim h'`$, so $`kr/a`$ has subpower reduced height since $`a`$ and $`kr`$ are each $`h'H^{o(1)}`$. But $`\mathcal P\gtrsim1`$ requires $`\gtrsim N`$ ordinary labels $`v=kw`$ in one residue of $`w\bmod r`$ over a real bump of width $`O(H^{-\eta}/U)`$ in $`w/(NT)`$. Indeed if the maximum bump count is $`B`$ then the squared norm before orthogonal projection is at most $`H^{\eta+o(1)}UB/N`$ by the first norm times the supremum of that density. Multiply by $`r/T`$ and use $`C=t`$. Such labels lie in a translate of $`kr[1,NH^{o(1)}]`$. Splitting by residue modulo the denominator of $`kr/a`$ gives a translate of $`a[1,NH^{o(1)}]`$ containing $`\gtrsim N`$ of them. This proves the saving under (1) of the main statements.

## 4. A pair with a translate gap

Use an ordered pair $`i,j`$ with $`i`$ a grid of step $`a`$, and $`j`$ either another grid separated as in configuration 3 or ordinary with (1) of the main statements against $`a`$. In [grid sampling](../grid-sampling/README.md#1-statement) take gap $`\rho/4`$ in both cases, with corresponding exponents $`\zeta,c`$ there. That proof applies with $`N=H^{\omega(1)}`$. Indeed the divisor bounds concern $`a`$ and nonzero integers of size $`\le H^{2+2\zeta}`$, the bin estimates use only the indicated lengths and coefficient bounds, and the two uses of the scale comparison in sampling §3 require $`\ll H^{2+2\zeta+\rho}/N=o(1)`$. Its §5 applies to every polynomially bounded step $`b`$ by taking $`h=b`$.

Put $`\alpha=\zeta/1000`$. Let $`\mathcal A_j`$ be the event that some test (1) of local at exponent $`\alpha`$ reaches modulus $`H^{-\alpha}`$ at $`\pm m\theta`$, $`1\le m\le C_1H`$, or the rational return (4) of local at that exponent holds if $`j`$ is a grid role. The normalized measure is $`\lesssim H^{3+5\alpha}`$ by Parseval and counting tests and returns. Outside this event the cubic of $`r_j`$ saves a fixed power by local (2)–(4).

There is an exception $`\mathcal E_{ij}`$ of normalized measure at most $`H^{3-\zeta/2}`$ such that

```math
\mathcal I\left(\mathbf1_{\mathcal A_j\setminus\mathcal E_{ij}}
  \sum_E|R_{i,E}|\right)\le H^{2-\zeta/10}.
\tag{5}
```

Here we use [the estimate for a different scale](../near-linear-pairs/trilinear.md#3-a-high-value-in-another-role) as follows.
Discard multipliers $`m<H^{1-\zeta}`$ as witnesses for high values, at normalized measure cost $`\lesssim H^{3-\zeta+5\alpha}`$. The left side for the $`B`$ vector is bounded by

```math
\lesssim H^{-1}\mathcal I\left(\mathbf1_{\mathcal A_j\setminus\mathcal E_{ij}}
  \sum_{1\le m\le C_1H}|P_i(ma\theta)|\right)
```

where $`P_i`$ is its normalized Fourier sum in the index of the grid. Apply grid sampling to the tests and to the return event. This gives $`\lesssim H^{2-c+3\alpha}`$ for this quantity. We include all exceptions in $`\mathcal E_{ij}`$.

On an arc $`c'/q+u/(NH^2)`$ put $`d=q/(q,a)`$. Counting indices divisible by $`d/(d,E)`$ and summing $`(d,E)/(dE)`$ gives

```math
z_i\lesssim 1/(d Q_i),\qquad
z_i>0\ \Longrightarrow\ \|da\theta\|\lesssim d Q_i H^\eta/(NH).
\tag{6}
```

Use $`\lambda=\zeta/4`$, $`\eta<\lambda/10`$. For $`dQ_i>H^{1+\lambda}`$ the integral over $`\mathcal A_j`$ of $`z_i`$ is $`\lesssim H^{2+5\alpha-\lambda}`$. For $`d\le H^{1-\lambda}`$ use (6) for each $`d`$ then sum, giving $`\lesssim H^{2+\eta-\lambda}`$. Otherwise apply sampling again with $`P_i`$ replaced by the normalized Fourier sum on $`[1,NH^{-2\lambda}]`$ with all coefficients one. At $`da\theta`$ the modulus is $`\gtrsim H^{-2\lambda}`$ by (6). Thus off the enlarged exception the normalized measure left is $`\lesssim H^{3-c+3\alpha+2\lambda}`$ and $`z_i\lesssim H^{-1+\lambda}`$. Since $`c>30\zeta`$ this proves (5) with the stated exception.

## 5. Applying the estimates

For three residuals in configuration 3 take a designated pair $`i,j`$ in §4. On a measurable set of normalized measure $`M`$ the bound $`s_i r_j r_l`$ for the integrand, with $`l`$ the remaining role, gives

```math
\lesssim H^{-1+8\eta} M^{1/3}
```

for the integral by local (2)–(3). Thus $`\mathcal E_{ij}`$ and all levels where any ordinary residual norm exceeds $`H^{-1+\alpha}`$ have power-saving cost for sufficiently small $`\eta`$. Outside $`\mathcal A_j`$ use the saving on the cubic of $`r_j`$, taking $`\eta`$ sufficiently small after this saving. On the remaining event use (5) and bound the other entries by $`\lesssim H^{-1+\alpha}`$ each. This proves the three-residual estimate.

For a center $`l`$ and two residuals recall (3), and note that for a grid residual $`i`$

```math
\mathcal I(z_l s_i^2)\le
  (\sup s_i)(\mathcal I(z_l^2)\mathcal I(r_i^2))^{1/2}
  \lesssim H^\eta.
```

By Cauchy these estimates suffice whenever there is an ordinary residual and the center either is ordinary or forms a designated pair with some ordinary residual. This proves the one-center estimates for configurations 1–2 and the two ordinary-center estimates for configuration 4.
In the remaining cases of configuration 3 the two residuals form a pair $`i,j`$ as in §4. On a dyadic level $`z_l=H^{-1+v+o(1)}`$ use the bound $`z_l s_i s_j`$ for the integrand. If $`v<-\alpha`$, Cauchy and the residual squares give $`\lesssim H^{\eta-\alpha}`$ even for the whole such range. Otherwise the normalized measure is $`\lesssim H^{3-2v+\eta}`$. The supremum of $`s_i`$ and the cubic of $`r_j`$ give $`\lesssim H^{-v/3+5\eta}`$, so $`v>\alpha`$ saves as well. In the remaining range $`|v|\le\alpha`$, the same bound improves off $`\mathcal A_j`$ using the small-value saving. To see this even at negative $`v`$, combine the improved bound $`H^{-v/3-c'+O(\eta)}`$ for some $`c'>0`$ with the square bound $`H^{v+\eta+o(1)}`$.

If $`j`$ is ordinary, levels $`r_j>H^{-1+\alpha}`$ have $`\mathcal I`$ integral of $`r_j`$ at most $`H^{2-2\alpha+o(1)}`$ there by its cubic. Use $`z_l s_i\lesssim H^{-2+\alpha}`$ on these levels. Now $`s_j\lesssim H^{-1+\alpha}`$ in every remaining case, so use the measure of $`\mathcal E_{ij}`$ and then (5) as for three residuals. This completes the proof except for configuration 4's combined estimate in [translates](translates.md).
