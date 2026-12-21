# Rational arcs with a fixed fourth moment across conductors

[Main results and proof index](README.md)

This chapter modifies [rational arcs](../speed-energy/rational.md), [simultaneous projections](../speed-energy/projection.md) and [range §§3–4](../speed-energy/range.md). We prove the projected parts of estimates (3) and (5) of the last chapter for the absolute height exponent.

The point of the change is that the simultaneous second moment of the **first norms** need not be sharp. A much weaker bound from a fourth moment suffices. The critical case where a projected Fourier average has no power saving is handled by going back to a common, unprojected input across many conductors.

## 1. Finite parameters

Use $`0<\kappa<1`$, $`P\to\infty`$, $`N\ge P^{10^6}`$ and the cutoffs

```math
P^{\kappa/8}\le H\le P,\quad P^{-1}\le h\le H,\quad
P^{-5}\le\mu\le1,\quad Y=Nh,\quad q,|u|\le P^{100}.
```

Here $`P`$ is the original height factor, $`h`$ the height in one role after division by the common gcd, and $`H`$ the largest such height. Write $`\mathcal P`$ for the normalized squared norm denoted by $`P`$ in the projection and operator chapters. As usual $`\lesssim`$ allows losses $`H^{o(1)}`$, equivalently $`P^{o(1)}`$ for fixed $`\kappa`$.

Keep the [conductor decomposition](../speed-energy/projection.md) without change. For $`v=kw`$ in the given role place mass $`f(v)/N`$ on its mesh interval at residue $`w\bmod r`$, retaining $`(w,r)=1`$. Write $`g`$ for the density projected to exact conductor $`r`$, $`T=h/k`$, $`m=\|g\|_1`$ and $`\mathcal P=(r/T)\|g\|_2^2`$, using counting measure on the units and Lebesgue measure on the real coordinate. Write subscripts $`r,e`$ when imposing $`e\mid w`$ before projection and $`r,d`$ with a star when imposing $`(w,d)=1`$ instead. All conductor sums have $`kdr\le P^{100}`$. For auxiliary divisor sums on the labels we allow $`k,e\le P^{100}`$ separately. The [divisor deletion](README.md#1-deletion-and-pair-estimates) therefore gives

```math
\sum_{k,e\le P^{100}}\mu_{ke}\lesssim\mu,\qquad
\sum_{e\le P^{100}}\mu_{ke}\lesssim\mu_k.
```

The bounds we need are

```math
\begin{aligned}
  m,\mathcal P&\lesssim\mu_k,\\
  \sum_{k,r}\sup_d \mathcal P_{r,d}^*&\lesssim\mu,\qquad
    \sum_{k,r}\sup_d (m_{r,d}^*)^2\lesssim T^{1/2}\mu^{3/2}.
\end{aligned}\tag{1}
```

The first bound applies with or without the extra restrictions. The second sums over all $`k`$. The last is on a dyadic range of $`T`$ and uses the argument for [projection (3)](../speed-energy/projection.md) with $`\ell=2`$, keeping the dependence on $`T`$. Indeed for each fixed $`k,e`$ the fourth moment of the sum of $`Z`$ projected sign functions gives

```math
\sum_{r\text{ tested}} m_{r,e}
  \lesssim \mu_{ke}^{3/4} T^{1/4}\sqrt Z.
```

Dyadic decomposition implies $`\sum_r m_{r,e}^2\lesssim\mu_{ke}^{3/2} T^{1/2}`$ down to any needed fixed negative-power cutoff in $`P`$. To avoid endpoint conventions, this bound may include an error $`P^{-50000}`$ per $`(k,e)`$ after truncating the norms below $`P^{-30000}`$. We suppress such errors in (1) and below. Möbius expansion for $`(w,d)=1`$, Cauchy over the divisors, and $`\sum_{k,e\le P^{100}}\mu_{ke}\lesssim\mu`$ give (1).

Use mesh size $`P^{-100000}`$ for $`x=v/Y`$ throughout. Take full cells meeting $`[1/2,1]`$, using zero density on unoccupied cells. Each contains $`\gg P^{10^6-100101}`$ consecutive integers in the variable $`w=v/k`$. All full-period replacements in (1) use at most four moduli $`\le P^{100}`$, hence periods $`\le P^{400}`$. The sign tests are subpower bounded, so even the fourth moments expanded over all tuples incur an error $`O(P^{800+o(1)}/P^{899899})`$ in a cell average. For the square estimate the period error relative to the sum of diagonal mean squares is $`o(1)`$ by the Cauchy estimate in the projection chapter. The mesh itself introduces $`O(P^{-99000})`$ errors per smooth phase evaluation for the angular ranges here. In particular no moment order depends on $`\kappa`$.

## 2. Level selection for the projected cubic

Use [rational arcs §§1–2](../speed-energy/rational.md) with the physical changes in [range §3](../speed-energy/range.md). We record the data needed for the proof. On the arcs $`\theta=b/q+u/(NH^2)`$ take $`u'=hu/(QH)`$ and $`\eta=\kappa/1000`$. Keep nonconstant conductors at all offsets and conductor one only on $`|u'|>H^\eta`$. Consider projected sums with $`k=(v,q)`$, $`q=kdr`$, conductor $`r`$, and term indexed by $`a\mid d`$ in the projection formula (the letter $`l`$ there). For $`|u'|\asymp U`$, or a bounded band $`U=1`$, the projected term has factor $`\lesssim 1/d_*`$ times the operator $`G`$ of [two-sided estimates](../speed-energy/operators.md), with

```math
d_*=Qd,\quad L=Ha/d_*,\quad D=rU,\quad T=h/k.
```

We use $`L\gg1`$. Throughout a band away from zero take a common sign of $`u'`$.

Suppose the projected cubic fails to save any fixed power relative to $`\mu`$, along a sequence. Use the same dyadic selections as in rational arcs. There are $`Z`$ index triples $`(k,d,r)`$ of comparable sizes with a common projected level $`1/F`$, a term of comparable $`a`$ for each, comparable $`m,\mathcal P`$, and a set of reduced angular samples of measure $`\ge S`$ for each triple in counting measure on $`U_r`$ times $`du'`$ with $`|G|\ge\delta\gtrsim d_*/F`$. We may shrink $`S`$ to obtain equality up to subpowers in the first of the following estimates.

```math
\mu F^3\lesssim Z k d_* (H/h)S,\qquad
Z\mathcal P\lesssim \mu\min(Z,d_*),\qquad m\lesssim\mu_k. \tag{2}
```

In fact the measure change is $`du=(QH/h)du'`$ and the number of lifts is $`\le kd`$. For a fixed $`k,r`$ there are $`O(d_*)`$ choices of $`d`$. Thus the last two estimates follow from (1). We have made no use of the simultaneous estimate on $`m^2`$ in (2).

For concrete cutoffs, the total measure with all indices is $`\le P^{300+o(1)}`$. Discard levels below $`P^{-2000}`$. Then $`m\gtrsim P^{-2000}`$ and $`\mathcal P\gtrsim P^{-4001}`$ by Cauchy and $`T\le P`$. One can discard reduced measures below $`P^{-3000}`$ before the last thinning, using $`Z\le P^{100+o(1)}`$, $`kd\le P^{100}`$ and $`QH/h\le P^3`$. The selected $`S`$ stays above $`P^{-3000}`$ up to subpowers by (2). All scales are bounded powers of $`H`$ for each fixed $`\kappa`$.

The area terms under the zero-residue subtraction in the [smooth kernel estimate](../speed-energy/hybrid.md) cancel exactly. We retain its lattice discrepancy throughout. For terms controlled by rapid decay take tolerance $`LH^{1/j}`$ for each fixed integer $`j\ge1`$. A prescribed error such as $`O(P^{-50000})`$ is available by choosing the derivative order in terms of $`j,\kappa`$ and the requested saving, uniformly over the dyadic tests, as in [two-sided estimates (5)](../speed-energy/operators.md). Then let $`j`$ grow sufficiently slowly. This gives tolerances $`LH^{o(1)}`$ and likewise the witness windows $`H^{o(1)}/L`$ below, without changing the mesh or the period estimates.

Take a subsequence on which the logarithms to base $`H`$ have limits

```math
\log_H(k,d_*,Z,D,S,F,a,T,\mu,m)\to
(b,j,z,C,\sigma,\rho,f,t,-y,-y-v).
```

Write

```math
w=\min(z,j),\quad \xi=z-w,\quad e=j-w,\quad
l=1-w,\quad p=\rho-w,\quad \ell=l-e+f,\quad
u_0=\xi+e+y,\quad \Delta=\xi-y-2v.
```

Here $`l`$ denotes $`l_0`$ of the rational arcs chapter and $`t`$ denotes its $`t_0`$. We have $`f,v,y,\xi,e\ge0`$. From (2), $`|G|\ll m`$ and the definition of the scales we obtain

```math
\begin{aligned}
  &\sigma=3p+t-l-u_0,\qquad \mathcal P\lesssim H^{-\xi-y},
    \qquad p\ge e+y+v,\qquad L=H^{\ell+o(1)},\\
  &S\delta^2\gtrsim (T/L) H^{p+f-\xi-y}.
\end{aligned}\tag{3}
```

In particular $`p\ge0`$. The new difficulty is $`p=0`$.

## 3. When the projected average is large

Assume $`p=0`$. Then $`e=y=v=0`$, $`\delta,m\gtrsim1`$ in the subpower convention, and

```math
\sigma+\ell=t-\xi+f. \tag{4}
```

We have at least $`H^{\xi-o(1)}`$ distinct pairs $`(k,r)`$ by the multiplicity in (2). Since $`m\lesssim\mu_k`$ and $`\sum_{k\le P^{100}}\mu_k\lesssim1`$, we can fix a single $`k`$ and still have $`H^{\xi-o(1)}`$ distinct $`r`$, keeping one triple and its chosen operator for each. The mass of each such input is at least $`H^{-o(1)}`$ in the normalization by $`N`$.

We claim that each of these $`r`$ supplies $`\gtrsim H^{\sigma+\ell}`$ ordinary Fourier samples of size $`\gtrsim1`$ at the expense of a further divisor choice with only $`H^{o(1)}`$ possibilities. We give the details, including separation across conductors.

For fixed $`r`$, choose $`M=H^{\max(0,\sigma)+o(1)}`$ angular samples $`(c_i,u'_i)`$ with $`|G|\gtrsim1`$, separated in $`u'`$ by a fixed constant within each residue. Thin a maximal separated family as needed. The physical witness of [rational arcs §3](../speed-energy/rational.md) supplies a fixed unit $`w_*\bmod r`$, a fixed $`x_*\asymp1`$, and a subfamily of size $`\gtrsim M`$ for which

```math
n_i\equiv w_*c_i\pmod r,\qquad
|n_i+r u'_i x_*/L|\le r H^{o(1)}/L
```

with nonzero integers $`n_i`$. Indeed rapid decay localizes each sample to mass $`\gtrsim1`$ of $`|g|`$ on the corresponding phase window, and averaging gives one common point. For $`r=1`$ use $`|u'_i|>H^\eta`$ for nonvanishing. Each $`n_i`$ occurs at most $`H^{o(1)}`$ times.

Write $`\mathcal F`$ for the Fourier transform of the projected density,

```math
\mathcal F(b',y')=\sum_{a'\in U_r}\int
g(a',x)\exp(2\pi i(b'a'/r+y'x))\,dx.
```

On each selected sample there are $`\gtrsim L`$ integers $`n\asymp L`$ such that

```math
|\mathcal F(n c_i,n u'_i/L)|\gtrsim1,\qquad
(n,r)=1. \tag{5}
```

The count follows from the average $`|G|\gtrsim1`$ and the trivial upper bound $`|\mathcal F|\lesssim1`$. For each $`x`$ the projected density $`g(\cdot,x)`$ is orthogonal to every function lifted from a proper divisor of $`r`$. If $`d_0=(n,r)>1`$, the function $`a'\mapsto\exp(2\pi i n c_i a'/r)`$ and its conjugate on $`U_r`$ both factor through $`U_{r/d_0}`$. Thus $`\mathcal F(n c_i,y')=0`$ for every $`y'`$. Each selected $`n`$ must be a unit modulo $`r`$, including the trivial case $`r=1`$.

On binning the arguments $`(b',y')`$ by residue and unit real intervals, a bin determines $`n n_i\bmod r`$ and confines $`n n_i`$ to a real interval of length $`rH^{o(1)}`$. Thus a bin has multiplicity $`H^{o(1)}`$ by the nonzero product and the divisor bound. Split the real bins into three colors and retain one sample per chosen bin. This gives $`\gtrsim ML`$ samples separated by at least one in the real coordinate for fixed residue. Each rational coordinate $`b'/r`$ has reduced denominator exactly $`r`$.

We now put these samples on the same input. For $`V_0`$ the label set in this role and $`f_0`$ its weights before projection, put

```math
\Phi_{k,e'}(\theta)=
  \frac1N\sum_{\substack{kw'\in V_0\\e'\mid w'}} f_0(kw')
\exp(2\pi i w'\theta).
```

Write the conductor projection as a signed sum of averages of multiplication by units, by expanding its prime averaging differences. Denote the coefficients of the unit translates by $`c_\gamma`$, renaming inverse units if needed. Then $`\sum_\gamma|c_\gamma|\le 2^{\omega(r)}`$. Expanding the restriction $`(w',dr)=1`$ by Möbius inversion gives

```math
\begin{aligned}
  \mathcal F(b',y')={}&\sum_{\gamma\in U_r}c_\gamma
    \sum_{e'\mid dr}\mu_{\mathrm{Mob}}(e')\,
    \Phi_{k,e'}\!\left(\frac{\gamma b'}r+\frac{y'}{Y/k}\right)\\
  &+O(P^{-99000}).
\end{aligned}\tag{6}
```

Here $`\mu_{\mathrm{Mob}}`$ denotes the Möbius function and the error comes from the real mesh. The coefficients have total absolute sum $`H^{o(1)}`$ and are independent of $`(b',y')`$. Summing absolute values over the separated family **before** choosing a summand, the triangle inequality gives a common $`(\gamma,e')`$ for this $`r`$ with sum of absolute values $`\gtrsim ML`$. Since $`|\Phi_{k,e'}|\lesssim\mu_{ke'}\le1`$, this gives values $`\gtrsim1`$ on $`\gtrsim ML`$ of the samples. In particular $`\mu_{ke'}\gtrsim1`$, so only $`H^{o(1)}`$ values of $`e'`$ occur by $`\sum_{e'\le P^{100}}\mu_{ke'}\lesssim\mu_k`$. Keep one $`e'`$ with the required number of conductors up to subpowers.

The chosen $`\gamma`$ may vary with $`r`$. It permutes residues at this $`r`$ and preserves the reduced denominator, which is exactly $`r`$. Identical rational coordinates therefore occur only within a single conductor and already have real spacing at least one. Different rational coordinates are at distance $`\ge P^{-200}`$ on the circle, whereas $`|y'|\ll P^{100}`$ and $`Y/k\ge NP^{-101}`$. Hence all samples in (6) now have separation $`\gg1/(Y/k)`$.

By (4) we have obtained $`\gtrsim H^{\xi+\sigma+\ell}=T H^{f+o(1)}`$ samples on one $`\Phi_{k,e'}`$ of size $`\gtrsim1`$. The sampled fourth moment on this input is

```math
\sum|\Phi_{k,e'}|^4
  \lesssim (Y/k) E(V)/N^4\le T H^{-\kappa}.
```

Here divided subsets keep the energy upper bound, and the sampling estimate for a degree $`O(Y/k)`$ polynomial applies to its square. This is impossible since $`f\ge0`$. This argument excludes $`p=0`$ even when $`\ell=0`$ or $`\sigma<0`$.

## 4. Two-sided estimates with only the individual bound on $`m`$

Now $`p>0`$. Use (2)–(3) of [two-sided estimates](../speed-energy/operators.md) on (3), taking a separated sample of size comparable to $`S`$ when $`S\ge1`$ and one point with a factor $`S`$ when $`S<1`$. Since $`p+f>0`$ the diagonal term cannot suffice. Thus

```math
p+f\le(3\sigma-C)/4,\qquad
p+f\le C/2-3t/4+3\Delta/4. \tag{7}
```

In the second inequality the exponent of $`m^{3/2}\mathcal P^{1/4}`$ is at most $`-\xi-y+3\Delta/4`$. The first forces $`\sigma>0`$. Combining

```math
2p+2f+3(t-\Delta)/2\le C\le5p-4f+3t-3l-3u_0
```

gives

```math
C\ge3l-p+3(u_0-\Delta)+8f. \tag{8}
```

For the unsubtracted estimates (5) of the same chapter, use the angular and physical path counts as in [rational arcs §4](../speed-energy/rational.md). The angular count has size exponent $`\sigma`$ for the point set and lower exponent $`p+f`$ for $`J/(LS)`$. For the physical count, bin the weights in each residue at real length $`1/U`$. Their squared sum is at most $`\mathcal P T/D`$. Restrict to a contributing comparable-mass level of size $`M'`$ and squared mass $`B'=(T/D) H^{-\xi-y-\beta+o(1)}`$ with $`\beta\ge0`$. Such a level exists by the neighboring-bin and Cauchy argument of rational arcs §4. Explicitly its bound on the weighted count is $`\lesssim(B'/M') J_{\mathrm{phys}}`$, and a contributing level gives at least $`(L^2/D) S\delta^2`$ up to subpowers. We may discard individual masses below $`P^{-30000}`$, since there are $`O(P^{200})`$ bins, $`L\ll P`$ and the lower bound is $`\gtrsim P^{-4200}`$ by $`\sigma>0`$. As $`M' B'\ll m^2`$, the two exponents for the physical count satisfy

```math
\lim\log_H M'\le C-t+\Delta+\beta,\qquad
J_{\mathrm{phys}}/(LM')\gtrsim H^{p+f+\beta}. \tag{9}
```

The angular [path bound](../speed-energy/paths.md) first gives $`p+f\le\ell`$, so $`l\ge p+e>0`$. Write $`p'=p,p+\beta`$ in the two applications. When $`C\ge3l`$, each point-set exponent is at least $`C/2-l/2+2p'`$ by (2) there. Adding and using (3), (9) yields

```math
3p-(u_0-\Delta)+\beta\ge4p+2\beta,
```

impossible since $`u_0-\Delta=e+2y+2v\ge0`$.

For $`C<3l`$ each point-set exponent is at least $`C-2l+2p'`$ as in rational arcs §4. This uses (1) of the path bound, replacing its $`r`$ by $`\min(r,l)`$ at cost at most $`nf`$ in the inequality for length $`n`$. Round $`C/(2\min(r,l))`$ to the nearest integer, using length two when the rounded value is below two. Adding the two bounds gives

```math
C\le3l-p-(u_0-\Delta)-\beta.
```

Comparison with (8) forces $`e=y=v=f=\beta=0`$ and equality in both inequalities of (7). Consequently

```math
t=2(l-p)+\xi,\qquad C=3l-p,\qquad \sigma=l+p,\qquad \ell=l.
```

If $`p=l`$, then $`t=\xi`$. Since $`m=H^{o(1)}`$ at every selected index, there are at least $`H^{\xi-o(1)}`$ pairs $`(k,r)`$ with such first norm. The **fourth moment** in (1) gives $`\xi\le t/2`$, hence $`t=0`$. But $`m\lesssim\mu_k\ll(T H^{-\kappa})^{1/4}`$ by the sumset bound on multiples of $`k`$, a contradiction.

For $`0<p<l`$ use the positive-kernel exclusion of [two-sided estimates](../speed-energy/operators.md) with

```math
T_{\mathrm{eff}}=T H^{-\xi},\qquad
\mathcal P_{\mathrm{eff}}=H^\xi\mathcal P.
```

This is just a normalization of the same density, since $`\mathcal P_{\mathrm{eff}} T_{\mathrm{eff}}=r\|g\|_2^2`$. It gives $`m,\mathcal P_{\mathrm{eff}}\lesssim1`$, $`T_{\mathrm{eff}}=L^{2-2p/l+o(1)}`$, $`D=L^{3-p/l+o(1)}`$, and $`S=L^{1+p/l+o(1)}`$ separated samples with $`|G|\ge L^{-p/l-o(1)}`$. The exclusion applies. All paths in that exclusion are on the residue and real product space, with no period replacement in the underlying labels. This proves the pure projected cubic saving.

## 5. The mixed square

Take a central factor of physical height $`h'`$ and parameter $`Q'`$, and a projected square of height $`h`$ and parameter $`Q`$. The near-zero constant projection is already covered in [range §4](../speed-energy/range.md). For other projections keep the term $`m^{3/2}\mathcal P^{1/4}`$ in the operator square estimate. Write

```math
\lambda=Q'h/(Qh'),\qquad y_*=kr/h',\qquad T=h/k.
```

The short-interval factor of range §4 applies to the two separate bounds, also when $`U=1`$ by the derivative argument there. In particular before the central mass $`\mu'_{dkr}`$ and $`H^\eta`$ losses, the square costs at most a subpower multiple of each of

```math
y_* m^2,\qquad
\mathcal P+\sqrt{y_*}\,T^{-1/4}m^{3/2}\mathcal P^{1/4}. \tag{10}
```

Indeed the two original bounds are

```math
\frac{\min(1,\lambda/U)}{Q'}\frac{krU}{h}\,m^2,\qquad
  \frac{\min(1,\lambda/U)}{Q'}
  \left(\mathcal P+\sqrt{rU}\,T^{-3/4}m^{3/2}\mathcal P^{1/4}\right).
```

Use $`\min(1,\lambda/U)\sqrt U\le\sqrt\lambda`$ in the last term and discard a factor $`1/\sqrt{QQ'}\le1`$. The normalization with the first norm and the derivative in the short-interval estimate is unchanged.

Take dyadic $`T,y_*`$, sum over $`d`$ with $`\sum_{d:\,dkr\le P^{100}}\mu'_{dkr}\lesssim\mu'_{kr}`$ and use the suprema over $`d`$ for the two physical statistics. In the following let $`b_{kr}=\mu'_{kr}`$ and $`B=\max b_{kr}`$ within the dyadic group. We have $`\sum b_{kr}\lesssim\mu`$ by divisor counting. For $`y_*\le H^{-\kappa/8}`$ the first bound of (10) suffices by $`m\lesssim1`$. Otherwise the $`\mathcal P`$ term costs $`\lesssim B\mu`$ by (1). For the remaining term the trivial bound and the fourth-moment bound give, respectively,

```math
\begin{aligned}
  \sum_{k,r} b_{kr} m^{3/2}\mathcal P^{1/4}
  &\lesssim\mu,\\
  &\le B\left(\sum_{k,r}m^2\right)^{3/4}
    \left(\sum_{k,r}\mathcal P\right)^{1/4}
    \lesssim B T^{3/8}\mu^{11/8}.
\end{aligned}
```

Interpolation with weights $`1/3,2/3`$ shows that this term after including $`\sqrt{y_*}T^{-1/4}`$ costs $`\lesssim\mu^{5/4}\sqrt{y_*} B^{2/3}\le\mu\sqrt{y_*} B^{2/3}`$. For $`H^{-\kappa/8}< y_*<H^{\kappa/8}`$ use $`B\ll H^{-7\kappa/32}`$, which gives a saving $`H^{-\kappa/12}`$. For $`y_*\ge H^{\kappa/8}`$ use $`B\ll1/y_*`$, saving $`H^{-\kappa/48}`$. These gains absorb $`H^\eta`$ and the dyadic summations. This proves the required relative mixed square bound using only (1).
