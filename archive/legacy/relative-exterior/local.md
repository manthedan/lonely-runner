# Local estimates without a lower power bound on the multiplier scale

[Main statements](README.md)

We prove the smooth, unweighted versions of [Local](../filtered-winners/filter-local.md) and [Residual](../near-linear-grid/residual.md) in the present range. We use their projection identities, graph counts and operator estimates, specifying the changes in the proof below and in [saturation](saturation.md). The support of the label sums can be arbitrarily large compared with fixed powers of $`H`$.

## 1. Notation and conclusions

Let $`H\to\infty`$ with $`\log N/\log H\to\infty`$. Use $`\lesssim`$ for a factor $`H^{o(1)}`$, and brackets $`[X]=\lim\log_H X`$ after passage to subsequences. The positive integer labels form a set $`V`$ of size $`O(N)`$ in $`(Nh/2,Nh]`$, where $`H^{-o(1)}\le h\le H^{1.001+o(1)}`$. Assume each has $`\lesssim1`$ divisors through $`H^{100}`$, as arranged in [masks §2](masks.md#2-bounded-primes-and-large-gcds). Throughout this chapter sums over indices of divisors of labels use the cutoff $`H^{100}`$, well above the indices that occur. Write

```math
\mu_k=N^{-1}\#\{v\in V:k\mid v\},\qquad
F(t)=N^{-1}\sum_{v\in V}f(v)e(vt),\qquad |f(v)|\lesssim1.
```

Thus

```math
\mu_k\ll\min(1,h/k),\qquad
\sum_{k,e}\mu_{ke}\lesssim\mu_1
```

by counting factorizations of divisors. In an ordinary role take $`h\ge1`$ and the grid exclusion of [§1 of the main statements](README.md#1-allowed-configurations) with $`P=H`$, $`0<\kappa<.01`$. Thus $`h/k\le H^\kappa`$ implies $`\mu_k<H^{-\kappa}`$.

Let $`1\le Q\ll H`$, $`M=H/Q`$ and take $`\psi`$ smooth on a fixed compact subinterval of $`(0,\infty)`$, zero elsewhere, with bounded derivatives of each fixed order. For $`1\le E\le C_1 H`$ set

```math
B_E(\theta)=H^{-1}\sum_{E\mid m,\ m\ge1}\psi(m/M)F(m\theta).
```

Here $`C_1`$ bounds the support of $`\psi`$ from above. A reversed phase is allowed. Define the common arcs by

```math
\theta=c/q+u/(NH^2),\qquad
(c,q)=1,\qquad q\max(1,|u|)\le H^{2.05}.
```

On the strip $`|u'|\le H^\eta`$, $`u'=hu/(QH)`$, within these arcs let $`Z_E`$ keep in $`B_E`$ only the labels with $`q\mid Ev`$. Else put $`Z_E=0`$. Set $`R_E=B_E-Z_E`$.

Use any measurable coefficients with $`\sum_E|\vartheta_E(\theta)|^2\lesssim 1`$ and write

```math
R=\sum_E\vartheta_E R_E,\qquad
c_\theta(m)=\sum_{E\mid m}\vartheta_E,
  \qquad \mathcal I(g)=NH^2\int_{\mathbb T} g.
```

Write $`B,Z`$ analogously. We allow all the indicated $`E`$, hence in particular any subset of them. Put $`\|R_\bullet\|_2=(\sum_E|R_E|^2)^{1/2}`$ and similarly for the other vectors.

For $`0<\zeta<.01`$ use the tests

```math
F_{k,e,\lambda}(t)=N^{-1}\sum_{ke\mid v} f(v)e(vt+\lambda v/k),
  \qquad \mu_{ke}\ge H^{-\zeta},\qquad
\operatorname{den}(\lambda)\le H^\zeta,
\tag{1}
```

with rational twists modulo one. There are at most $`H^{3\zeta+o(1)}`$ tests. Indeed even without the divisor cutoff a contributing $`ke`$ is at most $`h H^\zeta`$. An angle passes the small-value test if each of (1) has modulus $`<H^{-\zeta}`$ at every $`m\theta`$ with $`\psi(m/M)c_\theta(m)\ne0`$. Use the signed argument in the reversed case.

**Ordinary estimates.** For sufficiently small fixed $`\eta>0`$ we have

```math
\mathcal I(|R|^3)\lesssim1,\qquad
\mathcal I(\mathbf1_{\mathrm{small}}|R|^3)\ll H^{-c_0}. \tag{2}
```

The small set comprises angles passing the test. The exponent $`c_0>0`$ can be taken uniform for sufficiently small $`\eta`$. In particular the first estimate holds for the vector norm by duality, and the second holds for that norm if all multipliers in the smooth support are tested.

Suppose on a measurable set of normalized measure $`\gtrsim \delta^{-3}`$ we have $`|R|\ge\delta=H^{-p_B+o(1)}`$. Then $`0\le p_B\le1`$. At $`p_B<1`$ a centered box of rank at most two and volume $`\lesssim N`$ contains $`\gtrsim N`$ labels. If all labels are in a given centered rank-two box of volume $`\lesssim N`$, then at some angle of the set that box has [an angular witness](rows.md#3-simultaneous-witnesses) with $`B_{\mathrm{mult}}=H^{p_B}`$ and $`L_*=H^{1-p_B}`$. In particular for any fixed tolerance in the subpower factors the angles failing the witness test are negligible on an unsaved set.

**Grid estimates.** For labels $`v=an`$ with $`h/a=H^{o(1)}`$ we have

```math
\sup_{E,\theta}|R_E(\theta)|\lesssim H^{-1},\qquad
\mathcal I(\|R_\bullet\|_2^3)\lesssim H^{12\eta}.
\tag{3}
```

The second estimate in (2) holds on requiring additionally that no positive integer $`d`$ satisfies

```math
H^{1-\zeta/10}\le d\le H^{1+\zeta/10},
  \qquad \|da\theta\|\le H^{\zeta/10}/N.
\tag{4}
```

In (1) one need only use $`a\mid k`$ here.

## 2. Squares, levels and central arcs

All the inequalities of [Local (4)–(5)](../filtered-winners/filter-local.md#2-envelopes-and-the-level-to-exclude) hold with the finite cutoffs. In particular on the strip

```math
\begin{gathered}
\sum_E|Z_E|\lesssim b_q/Q,\qquad
b_q=\sum_{s\le C_1 H}\mu_{q/(q,s)}/s,\qquad
b_q\lesssim\min(1,h/q),\\
\sum_q b_q\lesssim\mu_1,\qquad
\sum_d b_{dq}\lesssim b_q,
\end{gathered}
```

where it suffices to use denominators up to $`H^{20}`$. The last two sums count divisors of $`sv`$, splitting each divisor between $`s`$ and $`v`$. For the last bound first impose $`q\mid sv`$ and count further divisors of $`sv/q`$. We obtain

```math
\mathcal I(\|B_\bullet\|_2^2)\lesssim H\mu_1/Q,\qquad
\mathcal I((\sum_E|Z_E|)^2)\lesssim H^{1+\eta}\mu_1/Q.
\tag{5}
```

For the first bound every product $`mv`$ has subpower many representations because $`m\ll H`$, and each such $`m`$ has subpower many divisors. For the second use the duration $`O(QH^{1+\eta}/h)`$ per numerator and $`\sum_q q b_q^2\lesssim h\mu_1`$.

The proof of (3)'s pointwise bound and the reduction of its other estimates to $`a=1`$ are exactly [scalar grid §2](../scalar-grid/README.md#2-scalarization-and-the-pointwise-bound) with no prime test. In detail the angle $`a\theta`$ has scalar denominator $`d=q/(q,a)`$ and offset $`au`$. The central conditions agree at $`Qd\le H^{1.02}`$ since the lifted denominators are at most $`ad\le H^{2.021+o(1)}`$ and $`d|au|\le H^{2.02+\eta+o(1)}`$. The difference at larger $`Qd`$ has summed absolute value $`\lesssim H^{-1.02}`$, square integral $`\lesssim H^{1+\eta}`$ by (5), and hence negligible cubic. At scalar height $`h/a=H^{o(1)}`$ the lattice there applies with $`s=E`$, $`L=H/(QE)`$. Its covolume and count both use $`N`$ linearly, so the comparison is unchanged. The exceptional line has primitive denominator $`\le L H^{-\delta'+o(1)}`$ at any fixed tolerance $`\delta'>0`$ used there, and all its points with nonnegligible kernel are removed by the central subtraction. This gives the entry supremum. For the cubic estimates use maximizing preimages with their assigned coefficients as there. Tests on the scalar list correspond to (1) with $`a\mid k`$.

From now on use $`h`$ also for the scalar height after that reduction. All suprema of $`B,Z,R`$ are $`\lesssim1/Q`$. Levels below $`H^{-4}`$ cost $`O(H^{-2})`$ in any cubic by (5), irrespective of the total volume of the circle in $`\mathcal I`$. Keep dyadic levels with actual amplitude $`\delta_0=H^{-p_0+o(1)}`$, comparing to

```math
\delta=H^{-\lambda}\delta_0,\qquad
p_B=p_0+\lambda,\qquad
\mathcal I(\mathbf1_{\mathrm{level}})\gtrsim\delta^{-3}.
\tag{6}
```

Here $`\lambda>0`$ is an arbitrarily small fixed slack when refuting a power excess in the ordinary cubic, and $`\lambda=0`$ otherwise. A power excess supplies such a level by dyadic selection. Once the ordinary cubic is known, a one-sided level of the size in §1 has a dyadic sublevel with that same amplitude exponent and at least its claimed measure up to subpowers. Indeed levels larger by any fixed power have negligible measure. Use $`z=[Q]`$. Then

```math
z\le p_0,\qquad p_0+3\lambda\le1+\eta-z
```

by (5). We may pass to subsequences throughout.

Use enlarged local arcs

```math
\theta=c/q+u/(NH^2),\qquad q\max(1,|u'|)\le H^{10}.
\tag{7}
```

These are disjoint for large $`H`$ by rational spacing and the growth of $`N`$. They contain every common arc. Within (7) subtract the central terms on the entire strip, even outside the common arcs. This changes the residual at any such angle by $`O(H^{-1.03})`$. Indeed $`b_q/Q\lesssim h/(Qq)`$, and $`qQ/h\le H^{1.04}`$ on the strip implies $`q\le H^{2.041+o(1)}`$ and $`q|u|\le H^{2.04+\eta}`$, inside the common arcs for $`\eta<.001`$.

This change is negligible compared with every level in (6). Outside (7) the residual is the full sum. Either region may thus be used if it contains the required measure up to subpowers.

## 3. The constant projection on the small strip

We first treat the part of (6) in (7). For each sample freeze $`\vartheta`$ before expanding the rational phase in multiplicative conductors, following [Local §§3–4](../filtered-winners/filter-local.md#3-local-restrictions-and-the-small-real-offset) with no prime and no graph restriction. On $`|u'|\le H^\eta`$ the constant projection on the numerator units is taken separately at each $`E`$. Put

```math
D_0=(q,E),\qquad E_1=E/D_0,\qquad
k=(v,q/D_0),\qquad q=kd.
```

The case $`d=D_0`$ is exactly the central term. At fixed $`D_0,k`$ and $`E_1=H^{b+o(1)}`$ dyadically the rest has bound

```math
\lesssim \mu_k H^{-b/2}/(Qd),\qquad
[Qd]\ge1-b-2\eta \tag{8}
```

or is negligible. Indeed after writing $`m=En`$ the rational phase has denominator $`d/D_0>1`$. Poisson summation at length $`H/(QE)`$ gives the threshold as in Local (7). The unit average costs $`\lesssim\mu_k/(Qd E_1)`$ at fixed $`E`$ by the Ramanujan sum and divisor expansion. Cauchy in $`E_1`$ gives (8), and the choices of $`D_0,k`$ cost only divisor factors per denominator.

Suppose these terms support the required measure and amplitude up to subpowers. Write $`j=[Qd]`$, $`t=[h/k]`$, $`v_*=-[\mu_k]`$ after dyadic selection. We have $`v_*\ge\max(0,-t)`$. Counting $`\lesssim H^{v_*}`$ choices of $`k`$, $`O(d)`$ comparable integers $`d`$, at most $`kd`$ numerators and duration $`O(QH^{1+\eta}/h)`$ at each, and using (8), gives

```math
0\le1+\eta-z-j-t-2v_*-3b/2,\qquad
z+t+2v_*+b/2\le3\eta.
```

Thus in an ordinary role $`t,v_*\le3\eta`$, impossible by its grid exclusion for $`3\eta<\kappa`$.

In the scalar case $`t\le0`$, so $`z+v_*+b/2\le3\eta`$ and $`j\ge1-8\eta`$. Since $`p_0\ge j+v_*+b/2`$ we have

```math
p_0\ge1-8\eta,\qquad 1-11\eta\le[q]=j-z-t\le p_0-z.
```

The strip then implies (4), now with $`a=1`$, for sufficiently small $`\eta`$ relative to $`\zeta`$. This proves the needed alternative for that contribution.

## 4. Other conductors

Include $`r>1`$ at every offset and $`r=1`$ only on $`|u'|>H^\eta`$. At each fixed $`E`$ the central subtraction has zero projection here. Before expanding $`c_\theta(m)`$, use [the conductor identity](../speed-energy/projection.md) on the original multiplier, at

```math
k=(v,q),\qquad q=kdr,\qquad
a\mid d,\quad(a,r)=1,\qquad
T=h/k,\qquad L=Ha/(Qd),\quad m=(d/a)n.
```

Here $`a`$ is a projection index independent of the grid step of §1.

For $`U\asymp\max(1,|u'|)`$ in fixed-sign dyadic bands away from zero and bounded bands including zero, put $`c_*=c\bar a\bmod r`$ with $`\bar a`$ the inverse of $`a`$. The projected sum is

```math
G(c_*,u')=L^{-1}\sum_n\psi(n/L)c_\theta((d/a)n)
\mathcal F(n c_*,n u'/L) \tag{9}
```

with outside coefficient $`\lesssim1/(Qd)`$ and subpower choices per $`q`$. This is [Local (8)](../filtered-winners/filter-local.md#4-the-other-projections-with-frozen-coefficients). Nonunits $`n`$ vanish. The transform $`\mathcal F`$ acts on the additive residue coordinate modulo $`r`$ and the real line, on the following density. At the unit residue of $`w=v/k`$ use mass $`f(kw)/N`$ and coordinate $`w/(NT)`$ with $`(w,dr)=1`$. Smooth in that coordinate and project on the units to exact conductor $`r`$.

Use [finite resolution §§2–3](../energy-height/finite.md#2-smoothing-within-the-band), smoothing with width $`\Delta=H^{-\epsilon}/U`$ and enough vanishing moments for error $`O(H^{-10^6})`$. For every sufficiently small fixed $`\epsilon>0`$ we have $`NT\Delta\gg H^{100}r^2`$ since all of $`k,r,U`$ are at most $`O(H^{10})`$ and $`h\ge H^{-o(1)}`$. Thus for the projected density $`g`$, putting $`m_1=\|g\|_1`$, $`\mathcal P=(r/T)\|g\|_2^2`$, we have

```math
m_1,\mathcal P\lesssim\mu_k,\qquad
\sum_{k,r}\sup_d\mathcal P\lesssim1
\tag{10}
```

in fixed dyadic ranges. These bounds use no energy hypothesis.

Indeed the large sieve factor there is $`O(NT\Delta+r^2)=O(NT\Delta)`$, and expansion of $`(w,d)=1`$ uses only $`\sum_{k,e}\mu_{ke}\lesssim1`$ through the stated cutoffs. The smoothing and projection errors occur on a family of polynomial normalized volume and suffice for all the selections below.

Assume the projected terms attain the level (6). Select one contributing projection at each original angle and use comparable scales. One obtains $`Z_0`$ triples $`(k,d,r)`$ with projected sample measure $`S`$ per triple, in counting measure on residues times $`du'`$, and with

```math
|G|\gtrsim Qd\,\delta_0,\qquad
Z_0(kQdH/h)S=\delta^{-3}H^{o(1)}.
```

At most $`kd`$ numerator lifts occur, with the real change of variables $`QH/h`$. Select one admissible lift at each sample, preserving its fixed coefficients and original angle. One may shrink the sets to obtain the displayed equality on the exponent scale. The remaining indices cost only divisor factors. Dyadic pigeonholing loses subpowers as in Local §4, since all projected indices, Jacobians and total normalized measure in (7) have polynomial bounds in $`H`$. Very small measures or first norms below a sufficiently small inverse power are negligible by these same bounds.

Use the exponents

```math
\begin{gathered}
([Z_0],[S],[T],[m_1],[a],[rU],[Qd])=(z_0,\sigma,t,-v_*,f,C,j),\\
w=\min(z_0,j),\quad \xi_0=z_0-w,\quad e=j-w,\qquad
l=1-w,\quad p=p_B-w,\quad \ell=l-e+f,\quad u_0=t-\xi_0.
\end{gathered}
```

Here $`v_*`$ now refers to the first norm, and $`w,e,f`$ in this display denote exponents.

Exactly as in Local (9),

```math
p\ge e+v_*+\lambda,\qquad
\sigma=3p+u_0-l-e,\qquad
S(Qd\delta)^2\gtrsim(T/L)H^{p+f-\xi_0}. \tag{11}
```

The first bound uses the full amplitude $`\delta_0`$. For subsequent bounds one can use $`\delta`$. At fixed $`k,r`$ there are at most $`H^{j-z+o(1)}`$ indices by counting $`d`$. In particular (10) and the weaker bound $`\lesssim H^j`$ give $`\mathcal P\lesssim H^{-\xi_0}`$ after discarding a vanishing fraction.

## 5. Selecting an operator and eliminating positive exponents

In (9) a divisor $`E`$ imposes $`B_0\mid n`$ with $`B_0=E/(E,d/a)`$. Ignore nonunit $`B_0`$ and replace $`n=B_0 n'`$. The operator at fixed $`B_0`$ is $`1/B_0`$ times a smooth normalized operator $`G_{B_0}`$ of length $`L'=L/B_0`$ with the residue variable permuted by $`B_0`$. At any given $`B_0`$ the possible $`E`$ divide $`B_0d/a`$, giving subpower multiplicity. Select a dyadic range $`B_0=H^{b+o(1)}`$ at the retained samples. Cauchy and the coefficient norm bound give

```math
p-e\ge v_*+\lambda+b/2,\qquad
(Qd\delta)^2\lesssim H^{-2b}\sum_{B_0}|G_{B_0}|^2.
```

For the first bound use the full amplitude and $`\sup |G_{B_0}|\lesssim m_1`$. Select a common range at a subpower fraction of samples per index and then a common size exponent on a subpower fraction of the indices.

Thus one operator per index satisfies

```math
\int_{\mathrm{selected}}|G_{B_0}|^2
\gtrsim H^b S(Qd\delta)^2
\gtrsim (T/L')H^{p+f-\xi_0}. \tag{12}
```

The choice of $`B_0`$ is made after the input estimates. The operator itself has fixed smooth coefficients on the entire band. By Plancherel on individual summands the left side is $`\lesssim T\mathcal P`$, as in [Local (11)–(12)](../filtered-winners/filter-local.md#5-selecting-a-shortened-operator). Hence

```math
p\le1-j-b=l-e-b.
```

We show that $`p>0`$ is impossible. Select a dyadic level contributing to (12) with sample measure exponent $`\sigma'\le\sigma`$. The two unsubtracted path counts give

```math
C\le 3l-4b-p-e-2v_*.
\tag{13}
```

This is [Local (14)](../filtered-winners/filter-local.md#6-closing-the-local-estimate), from [Signed (2)](../prime-window/signed.md#3-ordinary-simultaneous-squared-norm). Its hypotheses are the lower gain $`p+f`$ of (12), length exponent $`\ell-b`$, bound $`\mathcal P\lesssim H^{-\xi_0}`$, first norm exponent $`-v_*`$ and the upper bound on $`\sigma'`$ in (11). The counts concern only the projected coordinates, all of polynomial size, and apply at any nonnegative shortening loss $`b`$. For the other direction use the smooth two-sided [operator estimates (2)–(3)](../speed-energy/operators.md#the-estimates) and [the character bound](../prime-window/operator.md#3-a-character-estimate), in its smooth version of exponent $`1/3`$. A measure exponent $`\sigma'\le0`$ would give $`p+f\le0`$ by the angular bound at one point times that measure. Thus $`\sigma'>0`$ and these estimates give

```math
p+f\le (3\sigma'-C)/4,\qquad
p+f\le C/2-3(u_0+2v_*)/4,\qquad 3(p+f)\le C.
\tag{14}
```

Indeed take a separated subfamily at unit spacing in $`u'`$ within residues for the first bound, and the full integral for the other two. The diagonal terms are smaller by a fixed power since $`p>0`$. Exact conductor is retained, with conductor one used only at $`|u'|>H^\eta`$.

Adding the first two inequalities after using (11) gives

```math
C\ge3l-p+3e+6v_*+8f+3(\sigma-\sigma').
```

Comparison with (13) forces

```math
e=f=b=v_*=0,\quad C=3l-p,\quad \sigma'=\sigma=l+p,\quad
u_0=2(l-p),\quad 0<p\le3l/4.
```

The selected operator has length $`L'=H^{l+o(1)}`$ and reaches at least $`H^{-p-o(1)}`$ on $`H^{l+p+o(1)}`$ separated points by (12). Apply [the positive-kernel exclusion](../speed-energy/operators.md#excluding-saturation-by-a-positive-kernel) with exponent $`p/l`$ and effective normalization $`T H^{-\xi_0}`$. Indeed this normalization is $`(L')^{2-2p/l+o(1)}`$, the corresponding squared norm parameter is $`H^{\xi_0}\mathcal P\lesssim1`$, and $`rU=(L')^{3-p/l+o(1)}`$. This contradiction leaves only

```math
p=e=b=v_*=\lambda=0,\qquad j=w=p_B\le1.
\tag{15}
```

We close the calculation in [saturation](saturation.md).
