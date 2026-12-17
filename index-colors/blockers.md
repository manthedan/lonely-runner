# Slower speeds and small denominators on several factors

[Results and proof index](README.md)

This proves the estimate used in [the joint theorem §6](quadratic.md#6-conclusion-and-order-of-choices). Use the rescaled notation of that theorem and assume (Q), with $`0<\delta\le1`$. This argument uses $`|V|\le C_V N`$. It is unnecessary for a single factor.

## Statement

Fix $`A_0\ge1`$. For $`\theta>0`$ take the selected labels in [equation (11)](quadratic.md#5-charging-the-remaining-pairs). Thus each is assigned to one direction $`u`$ meeting at least two coefficient blocks, with

```math
v/g_u=a_v/b_v\ \text{reduced},\qquad b_v\le N^\theta,\qquad
|a_v u_{ij}|\le A_0 b_v L_{ij},\qquad
a_v\ll A_0 b_v N. \tag{1}
```

Write $`X`$ for their count with the original masks. Against each product test of [the joint theorem §1](quadratic.md#1-statement),

```math
\lim_{\theta\downarrow0}\limsup_N
|\mathbb E[(X-\mathbb E X)F]|=0. \tag{2}
```

The estimates hold for any subfamily with these properties. It is enough to prove (2) for products of the form (3) of [Frequency lines §1](lines.md#1-statement-and-fourier-box), with any fixed Fourier box $`|z_{ij}|\le C N L_{ij}`$ and sup norms at most one on the full factor tori. This follows from the uniform Fejér approximation in [Observations §3](observations.md#3-tests-on-the-phase-torus) since $`\mathbb E X\le 2K`$.

## 1. Which slower labels matter?

First assign winners internally among the selected labels of each **one** direction $`u`$. Then impose all other blockers in $`V`$. A blocker at speed $`w<v`$ forbids precisely $`H(v,w)\mid m'`$ on a numerator $`m'`$ of $`v`$. Dropping all other blockers with $`H(v,w)>C_1 N`$ costs $`O_{K,C_V}(1/C_1)`$ in total $`L^1`$, since each of at most $`C_V N`$ blockers removes a fraction at most $`1/(C_1N)`$ for any given label. Keep all internal blockers of the direction regardless of height.

For fixed $`C_1`$ and $`2\theta<\delta`$, every remaining external blocker $`w`$ can interact with selected labels on only one direction. Indeed if $`w=(l/h)v=(l'/h')v'`$ with both pairs of ratio entries bounded by $`C_1 N`$, then

```math
l h' b_{v'}a_v u-l' h b_v a_{v'}u'
```

is a relation with entries $`O_{C_1,A_0}(N^{2+2\theta}L_{ij})`$. By (Q) it is zero. The primitive oriented vectors $`u,u'`$ must therefore agree. If $`w`$ were selected on a different direction, the same argument with $`v'=w`$ and $`l'=h'=1`$ rules out the interaction. All selected labels of the given direction are already included in its internal assignment.

On this direction write $`g=g_u`$ and $`w/g=c/d`$ reduced. Fix $`\eta>\theta`$ small. We may drop the remaining external blockers with $`d>N^\eta`$, with a cost tending to zero as $`\theta\downarrow0`$ for each fixed $`\eta`$, in upper limit in $`N`$. Here is the proof.

* If $`v>L_1 w`$ for fixed $`L_1>1`$, the loss for one such $`w`$ is at most $`2K/(N L_1)`$. Charge its $`w`$ centers, using at most one selected internal winner at a shared center by the unique-direction assertion. This gives total $`O_{K,C_V}(1/L_1)`$.
* On all selected labels we may ignore numerators with $`(m',a_v)>N^\theta`$ at $`o(1)`$ cost for fixed $`\theta`$, since $`a_v\mid v`$, $`a_v\ll N^{1+\theta}`$ and the function $`L(a)`$ of [One step §1](period.md#removing-a-small-mass) with exponent $`1/2`$ has $`L(a)\ll_\alpha a^\alpha`$ for every $`\alpha>0`$. This is an estimate of the deletion cost only. It imposes no extra conditions on the temporary masks.
* At any remaining coincidence $`m'/v=n'/w`$ let $`q`$ be the reduced denominator of $`g m'/v=g n'/w`$. Thus $`q=a_v/(m',a_v)=c/(n',c)`$. The divisor $`r=c/q`$ of $`n'`$ satisfies

```math
\frac{d}{L_1 N^\theta}\le r
  =\frac{d w}{b_v v}(m',a_v)\le d N^\theta.
```

For fixed $`L_1`$, $`0<\theta<\eta/2`$ and large $`N`$, this is contained in $`[Y,Y^{1+4\theta/\eta}]`$ for $`Y=d/(L_1 N^\theta)\to\infty`$. Since $`r\mid c\mid w`$, the fraction of possible $`n'\bmod w`$ is bounded by the natural density of having a divisor in this window. It vanishes as $`\theta\downarrow0`$ in upper limit by [the ordinary divisor window](divisors.md#ordinary-divisor-windows). At a given $`n'/w`$ charge at most one internal winner, and at most $`2K/(Nw)`$ length since $`v>w`$.

Sum over $`O(N)`$ blockers and let $`L_1\to\infty`$ after $`\theta\downarrow0`$. This proves the asserted cost.

## 2. A spectral bound from the divisibility tests

For each selected $`v`$ the temporary mask $`R_v(m')`$ remaining after the deletions is one unless at least one modulus $`e`$ in a finite set divides $`m'`$. Each such $`e`$ divides $`v`$ and satisfies

```math
e/(e,a_v)\le N^\eta. \tag{3}
```

Indeed $`e=H(v,w)`$ divides $`a_v d`$ for $`w/g=c/d`$ since $`v/w=a_v d/(b_v c)`$ and $`v>w`$. Internal blockers have $`d\le N^\theta`$. The others were retained only for $`d\le N^\eta`$.

On $`\mathbb Z/v\mathbb Z`$ write $`\widehat R_v(l)`$ for normalized Fourier coefficients, and $`D_l=v/(v,l)`$ for the order of a character. We claim

```math
\sum_{l\bmod v}|\widehat R_v(l)|^2
\log\frac{D_l}{(D_l,a_v)}\le\eta\log N. \tag{4}
```

To see this, for $`k>v_p(a_v)`$ with $`p^k\mid v`$ let $`\mathcal H_{p,k}`$ consist of all other prime coordinates and the residue modulo $`p^{k-1}`$ at $`p`$. Projection onto these data retains precisely the characters whose order has $`p`$-part at most $`p^{k-1}`$. Thus the total Fourier mass for which $`p^k\mid D_l`$ is exactly $`\mathbb E\operatorname{Var}(R_v\mid\mathcal H_{p,k})`$ by orthogonality. At each rejected numerator choose its first forbidding modulus $`e`$ in any fixed order. In a fixed $`\mathcal H_{p,k}`$-cell, if even one rejected numerator has a chosen $`e`$ with $`v_p(e)<k`$, the entire cell is rejected, giving conditional variance zero. Otherwise the variance is at most the conditional probability of rejection with $`p^k\mid e`$. Thus the Fourier mass is bounded by that last unconditional probability. Sum with weights $`\log p`$ over the allowed $`p,k`$. Each rejection pays at most $`\log(e/(e,a_v))`$, proving (4).

Fix $`\gamma=\delta/2`$ and assume $`0<\theta<\eta<\delta/8`$. Drop Fourier characters with $`D_l>a_v N^\gamma`$. Each dropped character has weight in (4) at least $`\gamma\log N`$, so the squared $`L^2`$ cost on each mask is at most $`\eta/\gamma`$. Therefore replacing all masks in the counts costs $`O_K(\sqrt{\eta/\gamma})`$ in $`L^1`$, using Cauchy–Schwarz on each numerator cycle and multiplying by $`|I_v|/N`$ for each speed. The temporary signed Fourier truncations have $`L^1`$ norm on each cycle at most one by the $`L^2`$ bound. Smooth each label in time by the multiplier $`\psi(n/(B N v))`$ of [Frequency lines §2](lines.md#2-restricting-to-the-main-frequency-range), at further summed $`L^1`$ cost $`O(1/B)`$. The proof there only needs the mean absolute mask bound. Take $`B`$ fixed and large. Centering changes the costs by at most a factor two.

## 3. Frequencies and products

In the centered integral we now only need $`n=\sum c_{ij}z_{ij}\ne0`$ from the test box with $`|n|\le2B Nv`$ and $`n/v=k/D`$ reduced, $`D\le a_v N^\gamma`$. From $`v/g_u=a_v/b_v`$ it follows that

```math
b_v D z-k a_v u
```

is a relation. Its coordinates are $`O_{A_0,B,C}(N^{2+2\theta+\gamma}L_{ij})`$ since $`D\le a_v N^\gamma\ll_{A_0} b_v N^{1+\gamma}`$, $`|k|\le2BN D`$ and $`|a_v u_{ij}|\le A_0 b_v L_{ij}`$. Thus (Q) forces $`z=j u`$ with $`j\in\mathbb Z\setminus\{0\}`$. In particular $`D=a_v/(a_v,j)`$.

We finish by the product estimate of [Frequency lines §4](lines.md#4-lines-meeting-more-than-one-factor-with-small-denominators). A kept Fourier coefficient of the centered count at label $`v`$ has magnitude at most

```math
\frac{O_K(1)}{N}\frac{2^{\omega(D)}}{D}
```

by the [normalized Ramanujan bound](lines.md#3-one-frequency-line-per-contributing-speed). The temporary mask was gcd-dependent before truncation and every kept character has its original coefficient. Here $`\omega(D)`$ counts distinct prime divisors. On each line the absolute sum of the product coefficients of the test is at most one by Cauchy–Schwarz on two active factors. Thus $`D>D_0`$ costs $`O_K(D_0^{-1/2})`$ in total.

For a given $`D\le D_0`$ the possible $`j`$ are multiples of $`a_v/D`$. Write $`u^{(i)}`$ for the block of the primitive vector in factor $`i`$, and $`f_i(z_i)`$ for the Fourier coefficients of the polynomial of that factor. Put

```math
E_i(r)=\left(\sum_{l\in\mathbb Z\setminus\{0\}}
  |f_i(l r)|^2\right)^{1/2}
  \qquad (r\ne0).
```

Cauchy–Schwarz on two active factors and the sup bound on the rest give a per-label cost for this $`D`$ of at most

```math
\frac{O_K(1)}N\prod_{i\ \mathrm{active}}
E_i((a_v/D)u^{(i)}).
```

For every $`\beta>0,\alpha>0`$, there are $`O_{\alpha,\beta}(N^\alpha)`$ choices of $`r`$ with $`E_i(r)>\beta`$. Indeed the sum of the squares over $`r`$ is at most $`2\sum_{z_i\ne0}\tau(\gcd z_i)|f_i(z_i)|^2`$, where $`\tau`$ counts divisors and $`|z_i|\ll N^2`$. Use the elementary divisor bound and Parseval.

The labels for which all active blocks are exceptional number $`O_{\alpha,\beta,D_0}(N^{\theta+s\alpha})`$, where $`s`$ is the number of factors. The blocks, $`D`$ and $`b_v\le N^\theta`$ determine $`v`$ by $`b_v v=\sum c_{ij}a_v u_{ij}`$. Choose $`\alpha`$ so this is $`o(N)`$. The remaining cost is $`O_K(D_0\beta)`$. Send $`\beta`$ to zero, then $`D_0`$ to infinity.

Removing the smoothing and torus approximation gives (2) by taking $`N\to\infty`$, then $`\theta\downarrow0`$ for fixed $`\eta,C_1,L_1`$, then $`C_1,L_1\to\infty`$ and $`\eta\downarrow0`$. The constants of the Fourier estimates may depend on the fixed approximation parameters, and every use of (Q) is at a fixed multiple before the $`N`$ limit.
