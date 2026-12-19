# A cubic estimate with large divisor restrictions

[Main results and proof index](README.md)

The companion [filtered triple calculation](filter-transfer.md) applies this estimate. The argument uses the [prime-window chapters](../prime-window/README.md), [projected rows](projected-rows.md), the [row inverse](../spectral-rows/README.md), [ordinary rows](ordinary-rows.md), and the [centering argument for smooth kernels](../spectral-rows/kernel.md). Throughout this note $`\lesssim`$ allows $`H^{o(1)}`$, and $`\gtrsim`$ has the analogous meaning. All real and integer scales used in the proof are bounded by fixed powers of $`H`$.

## 1. Statement

Fix $`0<\kappa<.01`$. Use one role $`V`$ of at most $`N`$ distinct positive integers in $`(Nh/2,Nh]`$. Suppose that no centered symmetric integer generalized arithmetic progression of rank at most two and volume $`\le N^{1+\kappa}`$ contains $`N^{1-\kappa}`$ of these labels. We use the convention that the volume of $`\{\sum_{i=1}^r n_i u_i: |n_i|\le M_i\}`$ is $`\prod(2M_i+1)`$, with integer steps and nonnegative integer bounds. No properness is required. Write

```math
\mu_k=N^{-1}\#\{v\in V:k\mid v\},\qquad
F(t)=N^{-1}\sum_{v\in V} f(v)\mathrm e(vt),\qquad
\mathrm e(t)=\exp(2\pi i t).
```

The coefficients have absolute value at most subpower. In particular

```math
\sum_{k,e}\mu_{ke}\lesssim1,\qquad
\mu_k\le\min(1,h/k),\qquad
h/k\le N^{\kappa/2}\ \Longrightarrow\ \mu_k<N^{-\kappa}. \tag{1}
```

The last claim uses the progression with step $`k`$.

In the main range take $`1\le h\le H`$, $`H^{3-\Delta}\le N\le H^{C_*}`$ for a fixed $`C_*>4`$. Take $`1\le Q\lesssim H`$, $`M=H/Q`$, and a smooth test $`\psi`$ supported on a fixed compact subinterval of $`(0,\infty)`$ with uniformly bounded derivatives to every fixed order. Use a prime interval in $`[D,2D]`$ with $`\log_H D\to\gamma`$ in a fixed compact subinterval of $`(0,\gamma_*)`$, omitting $`O(D^{1-c})`$ primes for some fixed $`c>0`$. Write

```math
W(m)=\sum_{\pi\ \mathrm{retained}}\mathbf1_{\pi\mid m}.
```

We take $`\gamma_*`$ sufficiently small after $`\kappa`$, and $`\Delta>0`$ sufficiently small after the range of $`\gamma`$. The auxiliary real smoothing exponent $`\epsilon`$ and strip exponent $`\eta`$ are sufficiently small after these choices, as in [Decomposition](../prime-window/decomposition.md), with $`\eta<\epsilon/20`$. We also use a shorter range, with its own $`\epsilon,\eta`$, in which $`W=1`$. Precisely, for a fixed sufficiently small $`0<\tau_0<.001`$ in a compact range inside this interval take

```math
1\le h\lesssim H^{1+\tau_0},\qquad
3+2.99\tau_0\le \lim\log_H N\le 2C_*.
```

Use [Single (1)](../prime-window/single.md#1-statement) with auxiliary height parameter $`P=H^{1+\tau_0}`$. The main range uses $`P=H`$. We use $`P`$ only in the local estimates here. The auxiliary height parameter in the transfer theorem can be larger.

Let $`0<u<\kappa/2000`$ in the main range and $`0<u<\kappa/1000`$ in the shorter range, and take $`C_1`$ large enough for the support. Put

```math
\mathcal E=\{1\}\cup\{E\in\mathbb Z:H^{1-u}\le E\le C_1 H\}.
```

For positive integers $`E`$ write

```math
B_E(\theta)=H^{-1}\sum_{m\ge1}\psi(m/M)W(m)\mathbf1_{E\mid m}F(m\theta).
```

All arguments allow simultaneous reversal of the phase. Use the disjoint common arcs of [Decomposition §1](../prime-window/decomposition.md#1-linear-decomposition) at

```math
\theta=c/q+\frac{v_0}{NH^2},\qquad
q\max(1,|v_0|)\le H^{2.05},\qquad
v'=\frac{h v_0}{QH}.
```

Here $`c/q`$ is reduced. Within $`|v'|\le H^\eta`$ define $`Z_E`$ by keeping, in a summand of $`B_E`$ corresponding to $`\pi`$, just the labels with $`q\mid [E,\pi]v`$, where $`[E,\pi]`$ denotes least common multiple. Use $`\pi=1`$ when $`W=1`$. Put $`Z_E=0`$ elsewhere and $`R_E=B_E-Z_E`$.

Let $`\vartheta_E=\vartheta_E(\theta)`$ be arbitrary measurable complex coefficients satisfying

```math
\sum_{E\in\mathcal E}|\vartheta_E|^2\le H^{o(1)},\qquad
c_\theta(m)=\sum_{\substack{E\in\mathcal E\\E\mid m}}\vartheta_E.
```

Set $`B=\sum_E\vartheta_E B_E`$, and define $`Z,R`$ analogously. Use $`\mathcal I=NH^2\int_{\mathbb R/\mathbb Z}`$. Fix any $`\zeta>0`$. Define the following list of tests, with $`\lambda`$ rational modulo one:

```math
F_{k,e,\lambda}(t)=N^{-1}\sum_{\substack{v\in V\\ke\mid v}}
f(v)\mathrm e(vt+\lambda v/k),\qquad
\mu_{ke}\ge H^{-\zeta},\quad \mathrm{den}(\lambda)\le H^\zeta. \tag{2}
```

The number of tests is at most $`H^{3\zeta+o(1)}`$ by (1). A measurable set $`\mathcal A`$ satisfies the small-value condition if at every $`\theta\in\mathcal A`$ and every $`m`$ in the support of $`\psi(m/M)`$ with $`c_\theta(m)\ne0`$ and $`W(m)\ne0`$, every test (2) has value $`<H^{-\zeta}`$ in absolute value at $`m\theta`$. In using a reversed phase take the reversed argument.

**Cubic estimate.** Uniformly for the data above,

```math
\mathcal I(|R|^3)\lesssim1,\qquad
\mathcal I(\mathbf1_{\mathcal A}|R|^3)\ll H^{-c_2} \tag{3}
```

for some $`c_2>0`$ at fixed parameters. For each fixed $`a>0`$ the latter saving also holds on the set $`|R|\ge H^{-1+a}`$ without the small-value condition, with a possibly different constant. The choices of $`\gamma_*`$ and $`\Delta`$ are independent of $`u,\zeta,a`$ in these ranges. Constants in the estimate may depend on them.

## 2. Envelopes and the level to exclude

The total contribution of all central summands is bounded by $`\lesssim b_q/Q`$, where

```math
b_q=\sum_{s\le C_1 H}\frac{\mu_{q/(q,s)}}s,\qquad
b_q\lesssim\min(1,h/q),\qquad
\sum_q b_q\lesssim1,\qquad \sum_{d}b_{dq}\lesssim b_q. \tag{4}
```

Indeed, $`s=[E,\pi]`$ has only subpower many presentations, and only $`\ll M/s`$ multipliers in its support. We may use every $`s\le C_1 H`$ in the bound. At fixed $`d=(q,s)`$ the reciprocal sum costs $`\lesssim1/d`$, giving the first inequality. For the last two inequalities count divisors of $`sv`$. The same envelope works if one imposes a further divisor $`A\mid m`$, $`A\mid q`$, using $`s=[A,E,\pi]`$ instead. The natural central condition for this modified sum is $`q\mid sv`$. Each choice of $`A`$ costs only subpower multiplicity.

By Parseval on the nonzero products $`mv`$ and Cauchy over $`E`$,

```math
\mathcal I(|B|^2)\lesssim\mathcal I\big(\sum_E |B_E|^2\big)
  \lesssim H/Q,\qquad
\mathcal I(|Z|^2)\lesssim H^{1+\eta}/Q. \tag{5}
```

Each product has subpower many representations including $`E,\pi`$. For the latter estimate use (4), duration $`O(H^{1+\eta}Q/h)`$ per numerator, and $`\sum_q q b_q^2\lesssim h`$. All sums have supremum $`\lesssim 1/Q`$.

We prove the following level assertion. If $`|R|\ge\delta`$ on a set $`\mathcal B`$ with

```math
\mathcal I(\mathbf1_{\mathcal B})\delta^3\gtrsim1,
  \qquad \delta=H^{-p_B+o(1)}, \tag{6}
```

then $`p_B=1`$, and the set cannot be contained in $`\mathcal A`$. By (5) we need only $`z\le p_B\le1+\eta-z`$ for $`z=\lim\log_H Q`$. The assertion suffices for (3). Indeed only polynomially many orders of magnitude need be retained by the polynomial volume of the circle and the supremum bound. If a fixed saving in either stated range fails then a dyadic level along a sequence has (6). If the first bound in (3) fails, a dyadic level satisfies (6) with a fixed positive power to spare. The assertion gives $`p_B=1`$, but decreasing $`\delta`$ by a sufficiently small fixed power preserves (6), contradicting that same assertion. This uses the one-sided level in (6).

## 3. Local restrictions and the small real offset

For a rational family use $`U\asymp\max(1,|v'|)`$ on a common dyadic band and $`qU\lesssim hH^{2+\delta_0}/Q`$ with sufficiently small fixed $`\delta_0>0`$. Allow a small number of comparable bands. Take one of the following conditions from [Signed §1](../prime-window/signed.md#1-parameters-and-variants).

1. $`q^2 U\le NhP^{-4\epsilon}`$.
2. The sum over distinct $`s=q/g`$ of $`sU`$ is $`\lesssim hH^{1.1}`$, where a multiplier restriction $`(m,q)=g`$ is imposed on this sample.
3. The sum over distinct $`q`$ of $`qU`$ is $`\lesssim hH^{1+p_B+\delta_0}/Q`$.

Allow the multiplier restriction in every case, or the full sum in cases 1 and 3. At each sample fix the coefficients $`\vartheta_E`$ before applying the conductor identities. Expand the optional exact restriction into conditions $`A\mid m`$ with $`g\mid A\mid q`$. Separate primes dividing $`q`$ from the ordinary weight, including each specified prime in $`A`$ by least common multiple. The remaining prime weight, when present, is the interval with the prime divisors of $`q`$ also omitted. All choices so far are subpower per denominator. Each term of this expansion has the local central subtraction of §2 on $`|v'|\le H^\eta`$ when required. Without a restriction it is exactly the original subtraction if the assigned fraction lies on a common arc.

We claim that if the sum after these subtractions has magnitude $`\gtrsim\delta`$ on samples of total measure $`\gtrsim\delta^{-3}`$ summed over numerators and denominators in $`dv_0`$, with $`0\le p_B\le1+\eta`$, then $`p_B=1`$ and some original sample fails the small-value condition. In testing this claim the family may have overlaps. All choices of coefficients can depend on the sample. The use of projection will always be a pointwise linear identity at frozen coefficients. Orthogonality of the varying coefficients over the numerator is never needed.

First treat the constant conductor on $`|v'|\le H^\eta`$. For each $`E`$ let

```math
D_0=(q,[A,E]),\qquad E_1=[A,E]/D_0,\qquad
k=(v,q/D_0),\qquad q=kd.
```

Then $`(E_1,q/D_0)=1`$. The case $`d=D_0`$ is precisely the central subtraction, including when an ordinary prime outside $`q`$ remains. In every other case that prime, if present, may be a divisor of $`E_1`$ and so contribute a scalar of subpower size. The remaining choices are fresh primes coprime to $`q`$ and $`E_1`$. Denote their exponent by $`\beta'`$ and put $`\beta'=0`$ for the smooth term.

At fixed $`D_0,k`$ group $`E_1`$ dyadically with exponent $`b`$. The constant projection on such a group has bound

```math
\lesssim\frac{\mu_k}{Qd}H^{-b/2},\qquad
Qd\gtrsim H^{1-b-\beta'-2\eta} \tag{7}
```

with negligible size if the second inequality fails. Indeed the rational denominator after the multiplier change is exactly $`d/D_0>1`$ at each of these labels. At fixed $`E_1`$ and optional fresh prime $`\pi`$, the smooth length is $`H/(Q D_0 E_1\pi)`$. The rational phase is separated from integers by at least $`D_0/d`$ while the scaled real shift is $`\ll H^\eta`$. Poisson summation gives the threshold above. The average over units gives absolute size $`\lesssim\mu_k/(Qd E_1\pi)`$ as in [Decomposition (5)](../prime-window/decomposition.md#2-a-local-test), by summing Ramanujan sums using divisors. Nonempty tests have length at least a constant, and the same estimate follows by summing the divisors up to a constant times that length. Sum the fresh primes by reciprocal weight. With $`D_0,A`$ fixed each $`E_1`$ arises from subpower many $`E`$, since $`E\mid D_0E_1`$. Cauchy against $`\vartheta`$ proves (7).

If this term reaches the level on the required measure, take comparable $`\mu_k,k,d`$ and let $`j,t,-v_*`$ be the limiting exponents of $`Qd,h/k,\mu_k`$. As in [Decomposition (6)](../prime-window/decomposition.md#2-a-local-test), the cubic bound using $`\sum_k\mu_k\lesssim1`$, $`O(d)`$ choices for the cofactor and at most $`kd`$ numerators gives

```math
0\le1+\eta-z-j-t-2v_*-3b/2,\qquad
z+t+2v_*\le3\eta+\beta'-b/2.
```

Since $`v_*\ge\max(0,-t)`$, both $`t`$ and $`v_*`$ are bounded above by $`3\eta+\beta'`$. This contradicts (1) for sufficiently small parameters given $`\kappa`$.

## 4. The other projections with frozen coefficients

Take $`r>1`$ at all offsets and $`r=1`$ only on $`|v'|>H^\eta`$. The local central subtraction has zero projection here for every fixed $`E`$. Use the projection at $`A`$ alone, keeping $`c_\theta(m)`$ literally on the multiplier. This choice is useful when several restrictions cancel. In the notation of [Projected §1](../prime-window/projected.md#1-families-and-levels) we now have

```math
k=(v,q/A),\qquad q=kdr,\quad A\mid d,\quad
a\mid d/A,\ (a,r)=1,\qquad
L=\frac{Ha}{Qd},\quad T=\frac hk,\quad m=\frac da n.
```

The residue variable is $`c_*=c\bar a\bmod r`$, with $`\bar a`$ an inverse modulo $`r`$. In the notation of [projected rows §1](projected-rows.md#1-setup-and-alternatives), the normalized projected sum is

```math
G=\frac1L\sum_{n\asymp L}
\psi(n/L)\,W'(n)\, c_\theta((d/a)n)
\mathcal F(nc_*,nv'/L), \tag{8}
```

where $`W'=1`$ if no active ordinary test remains and otherwise counts the remaining prime divisors of $`n`$. All such primes are outside $`q`$. The scalar outside $`G`$ is $`\lesssim 1/(Qd)`$. The measuring variable is $`dv'`$ on each residue. The input has moment statistics $`m_1=\|g_{\mathrm{in}}\|_1`$ and $`\mathcal P=(r/T)\|g_{\mathrm{in}}\|_2^2`$ of Projected, with $`m_1,\mathcal P\lesssim\mu_k`$. In particular the smoothing with width $`P^{-\epsilon}/U`$ works since $`rU\lesssim T H^{2+\delta_0}`$, and all real moment cutoffs may be taken large enough for any fixed polynomial range. The coefficients in (8) are bounded by subpowers. Nonunit $`n`$ vanish by exact conductor.

Here are the level formulas we use. Select a contributing term by the subpower divisor count and choose comparable scales as in Projected. One may select a single remaining divisor choice per $`(k,d,r)`$, retaining $`Z_0`$ such triples, each with a projected sample set of comparable measure $`S`$ and $`|G|\gtrsim\delta_{\mathrm{op}}=Qd\delta`$ up to subpowers. When a point has several lifts choose one giving the lower bound, with its actual coefficients and its actual angle remembered. Indeed there are at most $`kd`$ lifts on the numerator and the real change of scale costs $`QH/h`$. The same lower total measure $`Z_0(kQdH/h)S\gtrsim\delta^{-3}`$ follows, and one can reduce the selected measure to equality in the exponent. All selections use polynomial cutoff ranges, so dyadic choices and losses per denominator are subpower. In particular values of $`E`$ have not been selected separately.

For the rest of this section use the notation of Projected with the bounding mass $`\mu=1`$ and limiting exponents to base $`H`$ after subsequences:

```math
\begin{gathered}
\log_H(Z_0,S,T,m_1,a,rU,Qd)\to(z_0,\sigma,t,-v_*,f,C,j),\\
w=\min(z_0,j),\quad \xi_0=z_0-w,\quad e=j-w,\quad
l=1-w,\quad p=p_B-w,\quad \ell=l-e+f,\quad u_0=t-\xi_0.
\end{gathered}
```

Here $`f`$ denotes an exponent independent of the label function of §1. The first norm bound and [Projected (2)](../prime-window/projected.md#1-families-and-levels) give

```math
p\ge e+v_*,\qquad
\sigma=3p+u_0-l-e,\qquad
S\delta_{\mathrm{op}}^2\gtrsim (T/L)H^{p+f-\xi_0}. \tag{9}
```

After discarding a vanishing fraction of indices one has

```math
\mathcal P\lesssim H^{-\xi_0+\omega}
```

with $`\omega=0`$ and ordinary sample spacing, except possibly in case 3 of §3. There the potential overlap parameter is

```math
\omega_0=(4-\nu+4\lambda\epsilon)/2+\delta_0-(1-p_B)-j,\qquad
\lambda=\lim\log_H P,\quad \nu=\lim\log_H N.
```

If $`\omega_0\ge0`$, use $`0\le\omega\le\omega_0`$ and $`p-\omega\ge.49`$. These are [Projected §2](../prime-window/projected.md#2-simultaneous-norm-estimates) with the slack of [Signed §1](../prime-window/signed.md#1-parameters-and-variants). In fact $`p-\omega_0=1+e-(4-\nu+4\lambda\epsilon)/2-\delta_0`$. No sign or angle choices enter these statements about the input. The distinct reduced denominator sum in case 2 is applicable because $`g\mid A\mid d`$.

## 5. Selecting a shortened operator

For a summand indexed by $`E`$ in (8) put

```math
B_0=\frac{E}{(E,d/a)}.
```

The multiplier $`n`$ must be divisible by $`B_0`$. A nonunit $`B_0\bmod r`$ gives zero. Otherwise substitute $`n=B_0 n'`$ to get $`1/B_0`$ times a normalized operator $`G_{B_0}`$ of length $`L/B_0`$ with the unit coordinate permuted by $`B_0`$. Among the active prime choices, those dividing $`B_0`$ are automatic and give a scalar bounded by subpowers. All others give the ordinary interval with at most subpower additional omissions. We can treat the two choices separately by the triangle inequality.

For fixed $`B_0`$ the possible $`E`$ divide $`B_0d/a`$, giving subpower multiplicity. Thus on a dyadic range $`B_0\asymp H^{b+o(1)}`$,

```math
\left|\sum_{E\ {\mathrm{in\ range}}}
\vartheta_E\,G_{B_0}/B_0\right|^2
  \lesssim H^{-2b}\sum_{B_0\ {\mathrm{in\ range}}} |G_{B_0}|^2. \tag{10}
```

Scalar factors of subpower size are allowed on the left. In the right side one may sum both operator types. First separate $`E=1`$ as its own range. At the retained samples choose a contributing range, preserving the measure exponents. The first norm gives

```math
p-e\ge v_*+b/2.
```

Integrating (10) gives a choice of one operator per index with

```math
\int_{\mathrm{selected}}|G_{B_0}|^2
\gtrsim H^b S\delta_{\mathrm{op}}^2
\gtrsim \frac{T}{L/B_0}H^{p+f-\xi_0}. \tag{11}
```

The integral is a sum over residues and an integral in $`dv'`$. This selects $`B_0`$ only **after** the input estimates. A comparable level of this operator contributing to (11) has measure exponent $`\sigma'\le\sigma`$. The operator itself has fixed coefficients on its entire domain, as required for sampling and for the two path counts. The changes of measure or number of indices in each of the finite dyadic refinements may be made on the selected family of (9), losing only subpowers. For example choose a range and type per index accounting for at least an inverse logarithmic fraction of its samples, then a common range and type on a subpower fraction of indices.

A basic bound on the left side of (11) is $`\lesssim T\mathcal P`$. Indeed average squares of individual terms by Cauchy, use the unit permutation $`c_*\mapsto n' B_0 c_*`$, change $`v'`$ by the bounded factor $`n'/(L/B_0)`$, then apply full additive and real Plancherel. This gives $`r\|g_{\mathrm{in}}\|_2^2=T\mathcal P`$ up to subpowers. Hence

```math
p+f-\omega\le\ell-b,\qquad
p-\omega\le 1-j-b. \tag{12}
```

If $`E>1`$ contributed, $`E\mid B_0 d/a`$ gives $`b+j-f-z\ge1-u`$. Thus $`\omega_0\ge0`$ is impossible for this range by $`p-\omega\ge.49`$ in that branch. With $`\omega=0`$ we obtain

```math
p+f+z\le u,\qquad b\le2u,\qquad j\ge1-3u,\qquad l\le4u. \tag{13}
```

For $`E=1`$ the operator has $`B_0=1`$ and is unmodified. In this case the possible overlap with $`\omega>0`$ is excluded exactly by [Projected §§4–6](../prime-window/projected.md#4-a-preliminary-restriction-when-the-samples-overlap) in the parameter range of [Signed §4](../prime-window/signed.md#4-overlap). These sections concern $`p>0`$ and use no fourth moment of the labels. The proof at the original conductor and at the positive quotient uses only (9), the input squared norm bounds, and the unchanged smooth or ordinary-prime operator. All estimates on the sums of marked additive frequencies still concern just one original input per index. A scalar of subpower size multiplying the $`E=1`$ term can be discarded from the level lower bound. If $`\omega_0\ge0`$ but the calculated loss is zero, use the no-loss proof for $`p>0`$ below. In particular the full ordinary spacing needed at $`p=0`$ is always available.

The upper bound on $`\nu`$ has been enlarged in this note. This changes no estimate. Overlap requires $`\omega_0\ge0`$ and thus $`\nu\le4+4\lambda\epsilon+2\delta_0+2\eta<4.1`$ for our choices. In all other branches $`\nu`$ enters the simultaneous estimates only through the comparisons with $`N`$ in [Projected §2](../prime-window/projected.md#2-simultaneous-norm-estimates), which improve as $`\nu`$ increases. All counts of indices remain polynomial, with fixed cutoff exponents enlarged if necessary. The same observation applies in the graph arguments below, whose rank and separation inequalities use lower bounds on $`\nu`$.

## 6. Closing the local estimate

Take a small $`s<\kappa/100`$ with $`s>\kappa/200`$ and choose $`\gamma_*`$ sufficiently small after $`s`$. First let $`p>0`$. In the case $`E=1`$ the no-loss argument in [Projected §3](../prime-window/projected.md#3-where-there-is-no-loss) excludes $`l\ge s`$. In particular (12) gives $`p\le1-j\le l`$ even if the original level allowed $`p_B>1`$. The sharpened bounds of that section imply equality in the two path estimates, then the character bound gives $`p\le3(l+\beta')/4`$. Thus the same positive-kernel exclusion applies. When $`\beta'=0`$ the identical argument uses the smooth character bound $`3(p+f)\le C`$. This excludes the possible $`p=l`$ equality without using any moment of the label energy. Equivalently use the smooth case of [Signed §3](../prime-window/signed.md#3-ordinary-simultaneous-squared-norm). In the case $`E>1`$, (13) already gives $`l<s`$.

For either case, the two unsubtracted path bounds at the index in (11) give

```math
C<3(l-b),\qquad C\le 3l-4b-p-e-2v_*. \tag{14}
```

These are precisely [Signed (2)](../prime-window/signed.md#3-ordinary-simultaneous-squared-norm), using the shortened length exponent $`\ell-b`$, the lower gain $`p+f`$ of (11), and $`\sigma'\le\sigma`$. The first count inequality in that result also follows from (12). Here the use of the shortened length is valid for any nonnegative $`b`$. The inequalities (14) precede every comparison there of $`b`$ with the prime exponent. They require only exact conductor, subpower coefficient size, and the individual first norm and simultaneous squared norm bounds. For a nonpositive measure exponent use one angular point with the factor equal to the measure, as in [Projected §7](../prime-window/projected.md#7-consequences-on-a-short-interval). In detail the point exponent rises from $`\sigma'`$ to zero while the lower gain rises by $`-\sigma'`$. In the summed pair of path lower bounds this increases the right side by $`-2\sigma'`$, which absorbs the increase on the left.

There are at most $`H^{v_*+o(1)}`$ choices for $`k`$ since $`\mu_k\gtrsim H^{-v_*}`$ and (1) holds, at most $`H^{C+o(1)}`$ for $`r`$, and at most $`H^{j+o(1)}`$ for $`d`$. Thus $`\xi_0\le C+v_*+e`$. From (9), $`\sigma\le C`$ and $`v_*+e\le p\le l<s`$, we have $`t\le 2C+v_*+2e+l\le9s`$. But $`\mu_k\gtrsim H^{-s}`$, contradicting (1). This excludes $`p>0`$.

Now let $`p=0`$. We have $`e=v_*=b=0`$. On the retained level in (11) the operator has magnitude at least $`H^{-o(1)}`$ and measure exponent $`\sigma`$, by its first norm bound. Its length $`L/B_0`$ has exponent $`\ell`$. When $`\ell>0`$ use [projected rows §§1–2 and 4](projected-rows.md#4-centered-version). The sample counts in that proof use the lower measure at each index and have the same exponents by (9)–(11). For a remaining ordinary test we have the interval with power-saving omissions, since removing prime factors of $`B_0`$ costs only subpowers. If $`C=0`$ and $`0<\ell\le\beta'`$, the first norm is $`\gtrsim1`$ and $`t\le\beta'`$, already contrary to (1). In all other cases with $`\ell>0`$ the centered progression conclusion contradicts the structural hypothesis.

When $`\ell=0`$ use the same sampling count or the $`C=0`$ calculation in [projected rows §2](projected-rows.md#2-counting-rows) to get $`f=l=0`$. Here one may directly use the original large samples in (8) since only subpower many $`n`$ occur. It follows that $`p_B=w=1`$. At such a sample return to the **full sum (8)**, prior to the separation into $`E`$ ranges. By [projected rows §3](projected-rows.md#3-the-short-actual-angle-witness), some contributing actual multiplier $`m=(d/a)n`$ has

```math
|F_{k,e',\lambda}(m\theta)|\ge H^{-o(1)},\qquad
\mu_{ke'}\ge H^{-o(1)},\qquad \mathrm{den}(\lambda)\le H^{o(1)}.
```

Indeed expansion of the conductor on the physical unit coordinate gives the exact Ramanujan identity there. A contributing term has removed squarefree divisor of subpower size, hence a rational twist of subpower denominator since $`a=H^{o(1)}`$. The multiplier has $`c_\theta(m)\ne0`$ by (8), lies in the smooth support, and meets the original prime condition, including when a prime dividing $`q`$ was specified in $`A`$. We do not infer the original exact gcd from an inclusion-exclusion summand. The small-value condition was imposed on all such available multipliers before any graph restrictions. This proves the local claim of §3.

## 7. Centered conclusion in an ordinary incidence graph

We check the extra angle dependence against [ordinary rows §5](ordinary-rows.md#5-returning-to-complete-multiplier-sums). At a representative $`\theta`$ the sum used in a graph before the inner dyadic choice is our $`B(\theta)`$, possibly restricted to $`(m,q)=g`$ for assigned $`g\mid q`$. Its coefficients are subpower by divisor counting, so the degree, path and ambiguity calculations use the same bounds. The number of left cells is polynomial directly by $`NhM\le H^{O(1)}`$. In selecting comparable measures within the cells, dyadic pigeonholing therefore costs subpowers even though the functions with variable $`\vartheta`$ are not trigonometric polynomials. On the right use the actual levels of $`|F(m\theta)|`$ from [ordinary rows §1](ordinary-rows.md#1-using-actual-values). This costs no fourth moment of $`F`$.

The only new issue for a centered conclusion when $`p_B<1`$ is an entire large sum restricted to $`b_0/(b_0,m)\le H^{o(1)}`$, where $`b_0`$ is the left divisor in that chapter. In its saturation case $`b_0=H^{p_B+o(1)}`$, $`Q=H^{o(1)}`$ and $`L\asymp M/b_0`$ has positive exponent. Suppose such a restricted sum has magnitude at least $`L H^{-o(1)}`$ **before** division by $`H`$. Expand the restriction by Möbius inversion on $`b_0`$ as in [centered kernel §4](../spectral-rows/kernel.md#4-centered-progression-conclusion). One term with $`A\mid m`$, $`A\mid b_0`$, $`b_0/A\le H^{o(1)}`$ gives this lower bound up to subpowers. Put $`m=An`$. The sum on labels is a weighted average with normalization $`1/N`$ and subpower weights. Each individual label kernel has size at most $`L H^{o(1)}`$, so $`N^{1-o(1)}`$ labels have kernel at least $`L H^{-o(1)}`$.

At such a label retain the smooth test, the optional ordinary prime test and optional gcd restriction, and expand the large divisor test by $`\vartheta_E`$. Put $`J=E/(E,A)`$, giving $`J\mid n`$. Each fixed $`J`$ arises from subpower many $`E`$ since $`E\mid AJ`$. At $`J\asymp J_0`$ each individual kernel is at most $`(L/J_0)H^{o(1)}`$. Cauchy therefore bounds the entire group by $`L J_0^{-1/2}H^{o(1)}`$. A contributing dyadic group has $`J_0=H^{o(1)}`$, and some individual kernel still has size $`\gtrsim L`$. Apply [centered kernel §3](../spectral-rows/kernel.md#3-the-smooth-kernel-with-optional-prime-tests) on the variable $`n/J`$ with scale $`M/(AJ)`$, coefficient parameter $`AJ`$ and phase $`AJv\theta`$. We get a subpower positive integer $`q_1`$ with $`\|q_1AJv\theta\|\lesssim 1/L`$. Multiplying by $`b_0/A`$ gives

```math
\|q_1J b_0v\theta\|\lesssim 1/L.
```

This is exactly the input for the final pigeonholing and application of centered row inverse in centered kernel §4. The choices $`A,J,q_1`$ can vary since $`q_1J`$ is subpower. All other steps of ordinary rows §5 are unchanged. In particular if the restricted part is insufficient, the second incidence graph on complementary multipliers is used only to get assignments. Two saturated graphs would force a translated progression of rank one by [row alignment §2](../spectral-rows/alignment.md#2-two-simultaneous-rows), hence a centered progression of rank two by including the translation as one more step. The contradictions to the assumed structural gap follow since $`H`$ and $`N`$ are polynomial powers of one another.

Consequently when $`p_B<1`$ either pass gives the original rational assignments. When $`p_B=1`$ and the small-value condition holds, the actual inner exponent is at least $`\zeta`$ by (2) with $`(k,e,\lambda)=(1,1,0)`$, or by the trivial bound if $`\mu_1<H^{-\zeta}`$. Thus the exceptional endpoint $`b=p_B,w=0`$ of ordinary rows is excluded in this case as well. Every pruning of the available multipliers respects the small-value condition.

## 8. The level assertion outside the many-prime case

Assume (6) for a selection violating the asserted conclusion. First suppose on common arcs with $`|v'|\le H^\eta`$ the envelope $`b_q/Q\gtrsim\delta`$ occurs on the required measure up to subpowers. By (4), $`q\lesssim hH^{p_B}/Q`$, the number of such $`q`$ is at most $`\lesssim H^{p_B}/Q`$, and $`U\lesssim H^\eta`$. Since $`p_B\le1+\eta`$, case 3 of §3 applies with slack $`2\eta`$ or larger. Here the local subtraction is the exact one. The local claim is a contradiction.

Thus we may assume $`|B|\ge\delta/2`$ on a subset of the required measure, with the actual central envelope negligible relative to $`\delta`$. Indeed either one can pass to a subsequence with a subpower lower bound as in the preceding paragraph or the subset above a sufficiently small fixed power fraction of $`\delta`$ costs a vanishing fraction of the measure. Using (5) gives $`p_B\le1-z`$, already excluding $`p_B>1`$. We may take a dyadic choice $`|B|\asymp\delta'`$ with $`\delta'\gg\delta`$ retaining (6) up to subpowers, with the new limiting exponent no larger than $`p_B`$. Relabel $`\delta',p_B`$ as $`\delta,p_B`$. This still violates the asserted conclusion. On any locally assigned family in §3 with no extra multiplier restriction, the central terms at the assigned fractions cannot reach this level up to subpowers. Indeed their envelope would require $`q\lesssim hH^{p_B}/Q`$ and $`q|v_0|\lesssim H^{1+p_B+\eta}`$. This would be a common arc with the excluded envelope.

We first work in the shorter range, or in the main range with $`\alpha=1-p_B\ge\gamma^2`$. Use the low assignment of [Decomposition §4](../prime-window/decomposition.md#4-rational-assignment-on-ordinary-levels) on the set where there is a reduced fraction with

```math
qU\le hH^{2+\tau}P^\epsilon/Q,\qquad q^2 U\le NhP^{-4\epsilon},
```

with $`\tau=\tau_0`$ in the shorter range and zero otherwise. This is case 1, giving a contradiction on any subset of the required size. On the complement run the two passes of that chapter. We detail the dependencies here.

* [Single §§2–4](../prime-window/single.md#2-local-arcs-and-graph-parameters) and the changes of Decomposition §4 use the actual multiplier sum $`B`$, and in the second pass one exact gcd chosen per cell by triangle inequality and dyadic selection. At every cell all possible choices of the divisor cost only subpowers, independently of the angle dependence of $`\vartheta`$. The left representatives in the second pass can be chosen anew. Their original levels and the selected exact gcd remain available on the retained portions.
* Put the fourth moment gain of the two-pass graph equal to zero. By [ordinary rows §4](ordinary-rows.md#4-where-this-changes-the-original-paths) all strict rank and collision comparisons are still available at the same path lengths unless a graph has the exceptional endpoint. Section 7 above treats that endpoint at each pass. The parameter $`\tau`$ here is the height excess of the shorter range and bears no relation to the divisor cutoff $`u`$.
* Thus [Single (7) or (8)](../prime-window/single.md#4-recording-the-exact-divisor) applies, giving respectively case 3 or 2 of §3. In particular the denominator sum is over distinct quotients in the latter. As in Single, the length estimates allow the constant fraction assigned on each cell and a common offset band. In the main range the comparison for the determinant and ambiguous-cell gaps uses $`\Delta,\epsilon\ll\gamma^3`$ as in Decomposition.

The changed central subtractions when an exact gcd is imposed have size at most

```math
\lesssim \frac h{Qq}
  \lesssim\sqrt{\frac{hP^{4\epsilon}H^\eta}{N}}
```

by (4) and the exclusion of the low case where the multiplier restriction is needed, provided $`qU\le hH^{2+\tau}P^\epsilon/Q`$. Above this eligibility cutoff the same envelope is directly $`\lesssim H^{-2-\tau+\eta}`$ since a changed subtraction requires $`U\lesssim H^\eta`$. In the shorter range this is $`\ll H^{-1-.8\tau_0}`$ after choosing the small parameters of Single. In the main range with $`\alpha\ge\gamma^2`$ it is again negligible relative to the current level. The local claim now yields the contradiction. This proves the level assertion, and hence (3), throughout the shorter range.

## 9. Many primes and the single-prime alternative

It remains to consider the main range $`0\le\alpha<\gamma^2`$. As in [Prime (1)](../prime-window/prime.md) write $`X=H/D`$ and

```math
A_{J,s}(t)=X^{-1}\sum_{J\mid n}\psi(s n Q/X)F(nt),\qquad
\vartheta^{(\pi)}_J(\theta)=
  \sum_{E:\ E/(E,\pi)=J}\vartheta_E(\theta).
```

Then

```math
B(\theta)=\frac1D\sum_{\pi\ {\mathrm{retained}}}
\sum_J\vartheta^{(\pi)}_J(\theta)A_{J,\pi/D}(\pi\theta).
```

At most two $`E`$ correspond to a fixed $`J`$ here, so the squared coefficient sum is still subpower. Each nontrivial $`J`$ has $`J\ge H^{1-u}/(2D)`$ and hence $`J\ge X^{1-u'}`$ for some fixed $`u'<\kappa/1000`$ since $`u<\kappa/2000`$. Empty sums can be dropped.

All the path estimates of [Prime §§2–6](../prime-window/prime.md#2-the-shorter-multiplier-sums) apply to these inner sums. The right-bin estimate there requires a check. At a witness $`t,s`$ in a bin use Cauchy in $`J`$ and then the fundamental theorem of calculus. The square at the witness is at most a subpower times

```math
\sum_J\int_1^2 (|A_{J,v}(t)|^2+|\partial_v A_{J,v}(t)|^2)\,dv.
```

This bound has no dependence on the choice of $`\pi`$ or $`\vartheta`$. For each $`v`$ the trigonometric degrees are $`O(NhM/D)`$. Parseval with the divisor estimate including $`J\mid n`$ gives summed integrals in $`t`$ of order $`\lesssim D/(NHQ)`$, also for the derivative. Thus separated sampling gives exactly Prime (6), with mass upper bound one. The left-cell count is polynomial as in §7 and the full sum square is (5). The remainder of the graph depends only on the incidences, with at most one edge for each prime at a left vertex.

In the case of [Prime (4)](../prime-window/prime.md#1-extraction-at-the-small-amplitude-end), the denominator sum is $`\lesssim h H^{1+p_B+3\gamma}/Q`$ by [Decomposition §5](../prime-window/decomposition.md#5-the-many-prime-assignment). This is case 3 of §3 with sufficiently small slack. There is no new multiplier restriction, so §8 rules out this assignment.

Otherwise at every retained point one prime has an inner sum of magnitude $`\gtrsim D\delta`$. At that prime use the shorter estimate with scale $`X`$, the same physical height $`h`$, and smooth test $`\psi((\pi/D)\,\cdot)`$. Take $`\tau_0=\gamma/(1-\gamma)`$ and $`\Delta<\gamma/200`$, as in [Single §7](../prime-window/single.md#7-a-single-prime-at-one-angle). This gives the required lower bound on $`\lim\log_X N`$ and changes the upper bound to at most $`2C_*`$. Choose the shorter strip exponent $`\eta'<\eta/2`$. A shorter central term at denominator $`q'`$ lifts to $`q=q'`$ or $`q=\pi q'`$ with original offset $`D^2/\pi`$ times the shorter offset. Thus

```math
q\max(1,|v_0|)\ll D^2 X^{2.05}=o(H^{2.05}).
```

The two scaled real variables differ by the factor $`D/\pi`$. The shorter condition $`q'\mid Jv`$ implies $`q\mid\pi Jv=[E,\pi]v`$. Therefore even the sum of absolute lifted center contributions divided by $`D`$ is bounded by the excluded original envelope up to subpower factors. Indeed $`1/(DJ)\ll1/[E,\pi]`$. A shorter residual of size $`\gtrsim D\delta`$ is necessary.

For a fixed prime and $`t=\pi\theta`$, the shorter coefficients may differ across the $`\pi`$ preimages. Choose measurably a preimage maximizing the absolute residual among the available preimages, using zero coefficients if there is none. In checking a small-value condition take preimages only from the original selected set. For a shorter multiplier $`n`$ the coefficient is $`c_\theta(\pi n)`$ and the ordinary prime test is then supported automatically. The small-value condition on the selected preimages therefore implies the shorter condition on the resulting data. Indeed $`n t=\pi n\theta`$ and the tests (2) at scale $`X`$ form a subset of those at scale $`H`$, with the weaker bound $`X^{-\zeta}`$. If $`p_B<1`$ then the smaller residual required here has limiting exponent $`(p_B-\gamma)/(1-\gamma)<1`$, so it belongs instead to a fixed higher-amplitude range of (3).

In either case sum the cubes of the shorter residuals on their qualifying sets. The integral over preimages is bounded by the integral of the selected maximum by invariance of Haar measure. Thus after restoring the factor $`1/D`$ the total normalized integral is

```math
\ll\sum_{\pi}\frac{H^2}{D^3 X^2}X^{-c_2}
  \ll X^{-c_2}.
```

This contradicts (6) and proves the level assertion in the main range.

All statements about fixed savings are by subsequence contradiction. Choose the structural gap and the compact height bound first, then $`s`$ and the sufficiently small upper bound on the prime exponents, then their positive lower bound, $`\Delta`$ and the real smoothing and strip exponents. In the projected overlap proof the limits with shrinking upper bound on the prime exponents are those of Signed §4. Nontrivial divisor terms were excluded from that case directly by (12). No requirement on the prime windows depends on a lower bound for $`u`$ or for $`\zeta`$. This concludes (3).
