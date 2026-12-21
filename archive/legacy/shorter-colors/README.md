# Arbitrary index colors at the critical relation length

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

We extend the [conditional moment theorems for arbitrary index colors](../ray-colors/README.md) to lattices of relations whose shortest vectors can be comparable with the scale used for phase approximation. The main step is to smooth the actual phases before bounding an even moment of a sum over primes. The smoothed distribution can have a density growing as a power of the prime scale. A sufficiently high moment absorbs this power.

## 1. Statement

Use exactly the presentations, levels, index colors and observations $`\mathcal O`$ of [the setup](../ray-colors/README.md#1-setup). Let $`c=(c_1,\ldots,c_b)`$ list the integral steps and offsets of the whole finite system. Write $`L_j`$ for the corresponding side parameters, with $`L_j=1`$ at offsets. Replace condition (1) there by the existence of a **fixed** $`\delta>0`$ such that for all sufficiently large $`N`$,

```math
\sum_{j=1}^b c_j z_j=0,\quad z\in\mathbb Z^b,\quad
|z_j|\le\delta N L_j\quad(1\le j\le b)
  \quad\Longrightarrow\quad z=0. \tag{1}
```

The earlier hypothesis asks for this implication for every fixed $`\delta`$. For example, the step $`1`$, side parameter $`N`$ and offset $`N^2`$ meet (1) with $`\delta=1/2`$, and fail it with $`\delta=1`$.

Let $`W`$ have at most $`N`$ distinct positive integer speeds, with additive energy $`E_+(W)=o(N^3)`$. Use the original winner choices in $`W`$ or in a containing list. Let $`A`$ count winning hits in deterministic error intervals $`I_v\subset[-K,K]`$ at each label, using scaled error $`N(vt-n)`$ with $`n`$ integral, and let $`Y`$ count ordered pairs of distinct winning hits using intervals $`I_v,J_w\subset[-K,K]`$. Empty intervals are allowed and $`K`$ is fixed.

Write $`\mu_I=N^{-1}\sum_{v\in W}\omega_v|I_v|`$ with $`\omega_v`$ the fraction of numerators won at $`v`$, and similarly for $`\mu_J`$. Use time uniform modulo $`N!`$.

**Theorem.** In any joint limit with converging means,

```math
\mathbb E[A\mid\mathcal O]=\lim\mu_I.
```

With the [additional assumptions for pairs](../ray-colors/README.md#2-theorems),

```math
\mathbb E[Y\mid\mathcal O]=\lim\mu_I\mu_J.
```

Those additional assumptions are that $`W`$ and every fixed presentation window have polynomially bounded speeds and that

```math
\#\{(v,w)\in W^2:\max(v,w)/\gcd(v,w)<N^{\beta-\eta_N}\}
  =o(N^2)\quad\text{for some }\eta_N\downarrow0,
```

where $`\beta`$ is the [branch exponent](../branches/README.md#1-a-bound-for-weighted-triples). Both statements hold for countably many factors when the hypotheses hold on each finite subsystem, which can have its own $`\delta`$.

The proof uses the [arbitrary-color argument](../ray-colors/README.md#3-proof-map). We detail the modifications needed for (1). The absence of bounded relations in any one factor and noncomparability of different factors still follow as in [Frames §1](../ray-colors/frames.md#1-the-phase-variables). Fixed restrictions and integral changes of offset bases preserve (1) with possibly a smaller positive constant. In particular the ordinary lattice and nilmanifold laws apply.

## 2. The two phase distributions

Fix a principal level $`m`$. In the [phase description](../ray-colors/frames.md#1-the-phase-variables) write $`\theta`$ for all phases in $`(\mathbb R/m\mathbb Z)^b`$. Denote by $`\nu_N`$ the law of $`tc`$ and by $`\sigma`$ the uniform law of independent phases.

For $`\sigma`$ we have all the unweighted estimates in [Frames](../ray-colors/frames.md) and [Colors](../ray-colors/colors.md). The calculations using independent phases depend on the bases and colors and do not depend on $`c`$. In particular the ordinary frames have the joint limiting Haar law at every fixed level. One way to see this from the earlier proof is to give the steps and offsets temporary values $`1,M,M^2,\ldots`$ with $`M=\lceil N^4\rceil`$. The horizontal linear functionals exist by invertibility of the bases. These temporary values satisfy the earlier hypothesis since each $`L_j=O(N)`$. Thus the earlier phase replacement and lattice law give the assertion for independent phases. We only use this observation for the unweighted law.

**Smoothing.** For $`0<\epsilon<1`$ and $`Q\ge1`$, add to a sample from $`\nu_N`$ an independent random vector $`u`$ with smooth product density supported on

```math
|u_j|\le\frac{\epsilon}{Q N L_j}. \tag{2}
```

Use rescalings of a fixed smooth probability density supported on $`[-1,1]`$. The resulting law has density relative to $`\sigma`$ bounded by

```math
C_{\epsilon,\delta,m,b} Q^b. \tag{3}
```

Indeed the character integral on the original curve vanishes unless $`c\cdot z=0`$. The points $`(z_j/(N L_j))_j`$ of this relation lattice have mutual sup distance at least $`\delta`$ by (1). Inside a ball of radius $`R`$ there are $`O_b((1+R/\delta)^b)`$ such points by packing disjoint cubes. The Fourier coefficient of the smoothing kernel is bounded for every fixed $`D`$ by

```math
C_{D,b}\left(1+\frac{\epsilon}{mQ}
  \max_j\frac{|z_j|}{N L_j}\right)^{-D}.
```

Take $`D>b`$ and sum over dyadic ranges starting at $`mQ/\epsilon`$. This proves (3) by absolute convergence.

A basic test $`f_N`$ is a product of a fixed compactly supported continuous frame weight in a chart and finitely many bounded column colors. Extend by zero off the chart. For any fixed finite family of column forms, with uniformly bounded colors,

```math
\sup_{\theta,u}\left|f_N(p(\theta+u))-f_N(p\theta)\right|
  \le \omega(\epsilon),\qquad
1\le p\le2Q,\qquad \omega(\epsilon)\to0, \tag{4}
```

where $`u`$ satisfies (2). Indeed the perturbation is left multiplication by a vertical shear of size $`O(\epsilon)`$ by the reduced basis bounds. The horizontal indices and layers in the moving frame are unchanged. Compact support and uniform continuity of the frame weight give (4), also across chart boundaries. The modulus does not depend on the functions of the indices. At $`Q=1`$, the same bound applies to $`f_N(\theta+\gamma)`$ for any phase translation $`\gamma`$, allowed to depend on $`N`$.

## 3. Approximation and shifts

Use [the decomposition on the index box](../ray-colors/colors.md#2-approximation-on-the-box) on a subsequence, writing each color function, after combining proportional forms, as $`g_N+r_N`$. The part $`g_N`$ has bounded nilmanifold approximations $`g_{N,j}`$ of fixed complexity at each fixed $`j`$. In a basic chart test the unweighted $`L^2(\sigma)`$ error on replacing $`g_N`$ by $`g_{N,j}`$ tends to zero as $`N\to\infty`$ and then $`j\to\infty`$, by the independent-phase calculation. The same holds for $`L^2(\nu_N)`$. Indeed for the difference $`D_{N,j}`$ of the two tests, (3) and (4) at $`Q=1`$ give

```math
\|D_{N,j}\|_{L^2(\nu_N)}
  \le C_\epsilon\|D_{N,j}\|_{L^2(\sigma)}
  +2\omega(\epsilon).
```

The modulus is independent of $`j`$. Take the limits in order $`N,j,\epsilon`$ with $`\epsilon`$ last. Thus products with only $`g_N`$ are handled by the same nilmanifold theorems, truncating the count multiplier first by uniform integrability.

For pairs, the induction removing large common prime divisors in [Shifts](../ray-colors/shifts.md) uses unweighted cancellation in its §2 on a column changed by the shift. Here the conclusion of that step is the vanishing in $`L^2`$ of a shift average. At a fixed prime $`p`$, in the phase coordinates the average is

```math
D_{p,N}(\theta)=\frac1p\sum_{s=0}^{p-1}
f_N(\theta+s\gamma_{p,N}),
  \qquad\gamma_{p,N}=\frac{m c}{p^{e_p+1}}\pmod m,
```

where $`e_p=\min_j\nu_p(c_j)`$ is the minimum $`p`$-adic valuation. We may use a fixed larger multiple of $`m`$ in the numerator as in that proof. For a term with a residual $`r_N`$ on a changed column,

```math
\lim_{p\to\infty}\limsup_N
\|D_{p,N}\|_{L^2(\sigma)}=0 \tag{5}
```

on the chosen subsequences of [Shifts §1](../ray-colors/shifts.md#1-reduction-by-shifts). In fact the same comparison of two distinct translates in [§2](../ray-colors/shifts.md#2-changed-columns) works under $`\sigma`$. The shear is determined by $`p^{-e_p}c`$ modulo $`p`$ with a zero vertical entry. Independent uniform phases are invariant under these translates and give the ordinary finer-level Haar laws and cancellation of an isolated residual. Thus the collision estimate and the diagonal contribution are unchanged.

Apply (3) and (4) with $`Q=1`$ to the average itself, giving

```math
\|D_{p,N}\|_{L^2(\nu_N)}
  \le C_\epsilon\|D_{p,N}\|_{L^2(\sigma)}
  +\omega(\epsilon).
```

The modulus stays uniform in $`p`$ since the shears in the shift average are translations in these variables. This proves (5) for $`\nu_N`$. For surviving residuals the approximation just proved and [Shifts §3](../ray-colors/shifts.md#3-the-surviving-columns) work on the actual law. That step uses only the nilpotent coefficient laws and the induction hypothesis on the reduced arbitrary-color system. This verifies the shift reduction under (1).

## 4. A smoothed prime block

Let $`f_N`$ be a basic test with a residual on a distinguished column in a chosen factor, after combining all proportional columns within each factor. The needed unweighted mean $`\int f_N\,d\nu_N=o(1)`$ will also follow from the prime estimate. No cancellation at a single rational line on the actual phase curve is assumed.

At a prime $`p\equiv1\bmod m`$ use [the new-column test](../ray-colors/primes.md#1-new-columns-at-a-prime). Let $`\mathcal L`$ be the old extended lattice in the chosen factor, $`J_p`$ the map multiplying its vertical coordinate by $`p`$, and $`R\ge1`$ a fixed upper bound for the norms of the marked primitive columns in the target chart. Put

```math
\lambda_p=\min_{v\in\mathcal L\setminus\{0\}} |J_pv|,
  \qquad b_{p,N}(\theta)=\chi(\lambda_p) f_N(p\theta),
```

where $`\chi`$ is continuous, zero through $`R`$, one from $`2R`$ onwards and linear in between. The same exclusion of old columns holds wherever the term is nonzero. On the actual law this modification costs $`O_R(1/p)`$ in upper limiting unweighted expectation, since the window involves $`O_R(N)`$ label indices, each nonzero for large $`N`$ and with hit probability $`O_R(1/(pN))`$. A purely vertical point cannot witness the cutoff for large $`N`$. Against the single and pair counts at radius $`K/(pN)`$ the costs are $`O_{R,K}(p^{-2})`$ and $`O_{R,K}(p^{-3})`$, by the cited new-column estimates at $`2R`$.

In a dyadic block $`Q\le p<2Q`$ let $`M_Q`$ be the maximum of absolute initial partial sums of $`b_{p,N}`$ over the indicated primes, or any subset thereof. For any fixed integer $`a\ge2`$,

```math
\limsup_N\|M_Q\|_{L^{2a}(\sigma)}
  \ll_a Q^{1/2}. \tag{6}
```

Indeed use the [even moment calculation](../ray-colors/primes.md#2-controlling-the-sixth-moment) under independent phases. Prime operations here are the same rational changes of frames since $`\theta\mapsto p\theta`$ multiplies the actual phase coordinates by $`p`$. The finer principal laws are Haar by §2. Each isolated prime used just once in the moment expansion supplies an isolated residual, so its graph contributes zero in the limit. In all remaining graphs of $`l`$ distinct primes and $`h`$ components, $`h\le a`$, and the spanning forest gives a probability bound $`O_a(Q^{-(l-h)})`$. The continuous cutoff is a bounded ordinary lattice weight. This yields $`O_a(n^a)`$ for the $`2a`$-th moment of a sum over $`n`$ indicated primes. The maximal bound (6) follows by the same dyadic subdivision.

Smooth each term over the perturbation (2), using the same kernel within a block. Denote the resulting functions by $`\widetilde b_{p,N}`$ and their maximal sum by $`\widetilde M_Q`$. Uniformly in the block,

```math
|\widetilde b_{p,N}-b_{p,N}|\le\omega_1(\epsilon),
  \qquad \omega_1(\epsilon)\to0. \tag{7}
```

For the frame weight use (4). The cutoff satisfies the same continuity estimate because the perturbation acts on $`J_p\mathcal L`$ by a shear of size $`O(\epsilon)`$, so it changes the minimum norm by a factor $`1+O(\epsilon)`$. Jensen's inequality and (3), applied after taking the maximum inside the smoothing average, yield

```math
\limsup_N\|\widetilde M_Q\|_{L^{2a}(\nu_N)}
  \ll_{a,\epsilon} Q^{1/2+b/(2a)}. \tag{8}
```

Fix $`a>3b`$, $`a\ge3`$, so $`\xi=b/(2a)<1/6`$. In particular the $`L^6`$ norm satisfies the same estimate.

## 5. Returning to the actual counts

Write $`H_P=\sum_{p\le P}1/p`$ on the chosen primes, a divergent sum. For the unweighted mean use invariance of time under multiplication by $`p`$, giving

```math
\int f_N\,d\nu_N=\frac1{H_P}\sum_{p\le P}\frac1p
\int f_N(p\theta)\,d\nu_N.
```

Replace the test under the sum by $`\widetilde b_{p,N}`$. The original cutoff costs a summable error $`O_R(p^{-2})`$ in the numerator in upper limit, and (7) costs at most $`\omega_1(\epsilon)H_P`$. Partial summation and (8) bound the modified numerator on any dyadic block or initial part of one by $`O_\epsilon(Q^{-1/2+\xi})`$ in upper limit. Sum over blocks, first taking $`N\to\infty`$ for fixed $`P`$, then $`P\to\infty`$, then $`\epsilon\downarrow0`$. Thus $`\int f_N\,d\nu_N=o(1)`$.

For a single or pair multiplier use [the prime identities](../ray-colors/primes.md#3-applying-the-bound-at-one-hit). The pair identity uses the preceding unweighted cancellation, the shift reduction in §3 and the finite removal of rectangles at an arbitrary fixed tolerance. With identical notation for the new multipliers, the two sums to estimate before dividing by $`H_P`$ are

```math
\sum_{p\le P}\mathbb E[A_p^I f_N(ptc)],\qquad
\sum_{p\le P}p\,\mathbb E[D_p f_N(ptc)].
```

Here $`A_p^I`$ counts winning hits with intervals divided by $`p`$, and $`D_p`$ similarly counts the remaining ordered winning pairs. At each prime the means are $`O_K(1/p)`$ and $`O_K(1/p^2)`$ by the single count and the distinct-center bound. Thus replacing $`f_N(ptc)`$ by $`\widetilde b_{p,N}(tc)`$ in either numerator costs a summable $`O_{R,K}(p^{-2})`$ from the old-point cutoff in upper limit and $`O_K(\omega_1(\epsilon)/p)`$ from (7). The latter error must be summed by prime with its harmonic weight.

As in [the two block estimates](../ray-colors/primes.md#4-applying-the-bound-at-a-pair), let $`A_{Q/K}`$ count winners in centered errors of absolute value at most $`K/Q`$. At each time the absolute block sums before expectation are bounded by

```math
2 A_{Q/K}\widetilde M_Q,\qquad
6Q(A_{Q/K})_2\widetilde M_Q,
```

respectively, since the allowed primes for each hit or pair lie in an interval after intersecting with the fixed prime set. The argument applies to the smoothed tests since the same tests occur at every contributing label. Use the $`6/5`$ bounds $`O_K(Q^{-5/6})`$ and $`O_K(Q^{-5/3})`$ for $`A_{Q/K}`$ and $`(A_{Q/K})_2`$ in those estimates. For the second bound first restrict to $`A_{Q/K}\le B`$ and let $`B\to\infty`$ after $`N\to\infty`$ for fixed $`Q`$, exactly as there. The smoothed maximum is bounded by a constant times $`Q`$ for this passage.

By (8) and Hölder the upper limiting block costs are

```math
O_\epsilon(Q^{-1/3+\xi}),\qquad
O_\epsilon(Q^{-1/6+\xi}).
```

Both bounds are summable over dyadic blocks since $`\xi<1/6`$. The order of limits is $`N`$ first with every prime range fixed, then $`P\to\infty`$, then $`\epsilon\downarrow0`$, and finally the finite deletion tolerance tends to zero. This proves cancellation for the residual terms, including the required induction step for pairs. Together with §3 it proves the identities for compact chart tests. The extension to joint limits and countable systems uses the same uniform integrability and approximation as in [the original proof](../ray-colors/primes.md#4-applying-the-bound-at-a-pair).

## 6. Application to almost covers

Let $`V=S\sqcup W\subset[1,N^C]`$ satisfy the size, additive energy and pair height assumptions of [Excluding a sparse remainder](../conditional-gap/README.md#1-statement). For each fixed tolerance $`\eta>0`$, on a further subsequence of every subsequence, suppose $`S`$ can be approximated to within $`\eta N`$ labels in symmetric difference by arbitrary selections in bounded windows from a finite system as in §1. Take (1) jointly for that system, allowing its $`\delta`$ to depend on the approximation. Assume polynomial speed bounds in fixed windows as above. Then

```math
\liminf_N p_N(V)>0.
```

Indeed positive avoidance for $`S`$ itself follows from [Progressions](../progressions/README.md) as in the cited application. The theorem supplies both moment hypotheses of [the general form](../conditional-gap/README.md#3-conditional-moments). Membership, speed cutoffs and shift bins in each bounded layer are a fixed finite vector of bits at each horizontal index, as explained there. Taking a common speed prefix preserves (1) and can be implemented by these bits. The conclusion follows.

## 7. Finite checks

Run [the checks](check_smoothing.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_smoothing.py
```

They test an elementary two-dimensional finite torus version of the packing and maximal-sum inequalities, enumerate prime multiplicity profiles through moment 32 and check the exponent choice for phase dimensions through 50. The limiting estimates are proved above.
