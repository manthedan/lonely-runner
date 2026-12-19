# A tensor equation at larger heights

Here and below $`H^{2+\epsilon}\le N\le H^C`$ with fixed $`\epsilon>0,C>2`$, and $`\lesssim`$ absorbs $`H^{o(1)}`$.

## 1. Three grids

For $`i=1,2,3`$ take at most $`N`$ labels each of the form

```math
v_i=a_i u_i,\qquad u_i\in (Nh_i/2,Nh_i],\qquad
h_i,h_i^{-1}\lesssim1.
```

The labels are positive integers, distinct within each list, with positive integer steps $`a_i\lesssim H`$ and integer $`u_i`$. Assume at least two $`a_i\gtrsim H`$, and $`(a_i,a_j)\lesssim1`$ whenever $`i\ne j`$. Give them arbitrary weights $`f_i(v_i)`$ of subpower size. Assume every triple on the support of these weights is primitive, so $`(v_1,v_2,v_3)=1`$.

Write $`\mathbf x=\mathbf v/(NH)`$. For smooth compactly supported functions $`\psi_i`$ on the line, with common compact support and subpower bounds at every fixed derivative order, there is $`c>0`$ with

```math
\begin{aligned}
  \frac1{N^2 H}
    \sum_{\mathbf v,\mathbf m:\mathbf v\cdot\mathbf m=0,\ m_1m_2m_3\ne0}
    \prod_i f_i(v_i)\psi_i(m_i/H)
  &=\frac1{N^3}\sum_{\mathbf v}\frac{\prod_i f_i(v_i)}{|\mathbf x|}
    \int_{\mathbf x^\perp}\prod_i\psi_i(y_i)\, d\mathcal H^2(\mathbf y)
    +O(H^{-c}).
\end{aligned} \tag{1}
```

The inner sum on the left is over integer vectors. The measures on the right are Euclidean area measures on the planes through zero.

A single common subpower factor in each test lets us assume a bounded smooth family throughout. Indeed take successively more orders in the maximum defining this factor, sufficiently slowly, and undo it after the proof.

Split the multiplier tests into smooth pieces $`\phi_i(Q_i|y_i|)`$ with specified signs $`\sigma_i=\pm1`$, $`1\le Q_i\le H`$, and a common compact support of the $`\phi_i`$ in $`(0,\infty)`$. Use dyadic scales with a last cutoff below $`1/H`$, as in [Transfer §4](../prime-window/transfer.md#4-from-multiplier-sums-to-a-continuous-plane). This loses only strips $`|y_i|\ll1/H`$ on the right, of area $`\lesssim H^{-1}`$ in the support since we can solve for a different coordinate with $`x_j\gtrsim1`$. For each piece keep only scales with the two largest values $`a_i h_i/Q_i`$ comparable within a sufficiently large fixed factor. Otherwise both terms vanish by the equation and the support.

Use

```math
\begin{aligned}
  F_i(t)&=\frac1N\sum_{v_i=a_i u_i} f_i(v_i)e(u_i t),\\
  B_i(\theta)&=\frac1H\sum_{m\ge1}\phi_i(Q_i m/H)F_i(\sigma_i m a_i\theta),\\
  \mathcal I(G)&=NH^2\int_{\mathbb R/\mathbb Z}G(\theta)\,d\theta.
\end{aligned}
```

On this piece the left side of (1) equals $`\mathcal I(B_1B_2B_3)`$.

## 2. Rational arcs and scalar estimates

Fix $`0<\eta'<\min(\epsilon/10,.01)`$ and $`0<\eta<\eta'/10`$. Use the common arcs

```math
\theta=c/q+z/(NH^2),\qquad
(c,q)=1,\qquad q\max(1,|z|)\le H^{2+\eta'}.
```

Distinct reduced fractions give disjoint arcs by the lower bound on $`N`$. In each role put

```math
T_i=\frac{Q_i H}{a_i h_i},\qquad
Z_i(\theta)=B_i(\theta)\big|_{q\mid v_i}
  \quad\text{on these arcs with }|z|\le H^\eta T_i.
```

Use zero elsewhere, and write $`R_i=B_i-Z_i`$. Suppressing $`i`$, we have

```math
\mathcal I(|B|^2)\lesssim H/Q,\qquad
\mathcal I(|Z|^2+|R|^2)\lesssim H^{1+\eta}/Q,\qquad
  \sup |R|\lesssim1/H. \tag{2}
```

For the first estimate use Parseval with multiplicity $`\lesssim1`$ for each product $`mu`$ by the divisor bound. For the second map $`c/q`$ to the reduced fraction $`b/d`$ under multiplication by $`a`$, with $`d=q/(q,a)`$. Each such fraction has at most $`a`$ preimages and $`q\mid v`$ precisely for $`d\mid u`$. Hence

```math
|Z|\lesssim1/(dQ),\qquad
\mathcal I(|Z|^2)\lesssim\sum_{d\le H^{2+\eta'}} ad\,H^\eta T(dQ)^{-2}.
```

The sum is $`\lesssim H^{1+\eta}/Q`$.

For the last estimate we include the elementary argument of [Scalar grid §2](../scalar-grid/README.md#2-scalarization-and-the-pointwise-bound). Work on $`\alpha=a\theta`$ and write $`M=H/Q`$. The multiplier sum for each label before the factor $`1/H`$ is bounded by

```math
O_B(M(1+M\|u\alpha\|)^{-B})
```

by Poisson summation. Fix $`\delta>0`$. If at most $`NH^\delta/M`$ integers in the band have $`M\|u\alpha\|\le H^{\delta/10}`$, we get $`|R|\lesssim H^{-1+\delta}`$ for any central deletion.

Otherwise the lattice points in $`|u|\le Nh,\ |u\alpha-r|\le H^{\delta/10}/M`$ are collinear by the parallelogram bound, with $`M\gtrsim H^\delta`$. Write $`(d,b)`$ for a primitive generator with $`d>0`$. Counting multiples gives $`d\le M H^{-\delta+o(1)}`$, and every contributing label has $`d\mid u`$. If $`Nh M|\alpha-b/d|\le H^\eta`$ after adjusting the lift, the corresponding fraction $`c/q`$ at $`\theta`$ has

```math
q\le ad,\qquad |z|\le H^\eta T,\qquad
q|z|\le H^{2+\eta+o(1)}.
```

Thus $`Z`$ deletes every contributing label. Otherwise all points of the line in the band have $`M|u\alpha-r|\gg H^\eta`$, so the entire retained sum is arbitrarily small in powers. This proves (2) by letting $`\delta`$ decrease.

## 3. The terms with at most one center

We prove a power saving in

```math
\mathcal I(|R_1R_2R_3|),\qquad
\mathcal I(|Z_iR_jR_k|)\quad (\{i,j,k\}=\{1,2,3\})
\tag{3}
```

for sufficiently small fixed $`\eta`$. The savings can be uniform for smaller fixed $`\eta`$, with constants allowed to depend on it. Assume the contrary. Pass to a sequence with $`\eta\to0`$ sufficiently slowly and a lower bound $`H^{-o(1)}`$ for one of the terms. Here one first chooses a fixed arbitrarily small $`\eta`$ admitting failure of an arbitrarily small fixed saving, and takes indices sufficiently large for the estimates (2) at that $`\eta`$. The estimates then hold with subpower losses on the chosen diagonal.

Dyadically select the three amplitudes carrying this lower bound, discarding terms smaller than $`H^{-C-10}`$ first. If a $`Z_i`$ occurs select also a dyadic band $`d\asymp D`$ for its scalar center. On that band

```math
\mathcal I(|Z_i|\mathbf1_{d\asymp D})\lesssim
a_i D^2 T_i/(D Q_i)\lesssim H D.
```

Here and through the rest of this section the diagonal loss $`H^\eta`$ is absorbed. By (2) we therefore need $`D\gtrsim H`$. Consequently all three selected amplitudes are $`\lesssim H^{-1}`$. By Cauchy on any two factors and (2), each $`Q_i\lesssim1`$ and all three amplitudes are $`\gtrsim1/H`$. The selected set thus has ordinary measure $`\gtrsim H/N`$.

For two positions with $`a_i\gtrsim H`$, replace an active $`R_i`$ by a corresponding large $`B_i`$ or $`Z_i`$, keeping the lower bound on measure. We now have separate scalar events $`E_i`$ in $`\alpha_i=a_i\theta`$, either

```math
\left|\sum_{m\ge1}\phi_i(m/M_i) F_i(\sigma_i m\alpha_i)\right|
\gtrsim1,\quad M_i=H/Q_i,
  \qquad\text{or}\qquad
  \left\|\alpha_i-\frac b d\right\|\lesssim\frac1{NH},
  \quad (b,d)=1,\quad 1\le d\lesssim H. \tag{4}
```

These are measurable events with fixed thresholds and ranges in the sequence. Indeed the latter event follows by the bound on $`Z_i`$ and the strip duration. Both have measure $`\lesssim H/N`$, by (2) for the first, and by counting fractions for the second.

Call the two positions $`1,2`$. Put $`d_1=a_2/(a_1,a_2)`$ and $`d_2=a_1/(a_1,a_2)`$, both $`H^{1+o(1)}`$. Given $`x=\operatorname{lcm}(a_1,a_2)\theta`$, the $`\alpha_i`$ are independent uniform lifts under $`d_i`$ by the Chinese remainder theorem. Write $`\rho_i(x)`$ for the fraction of lifts belonging to $`E_i`$. Then

```math
\int\rho_1\rho_2\gtrsim H/N,\qquad
\int\rho_i\lesssim H/N.
```

Thus $`\rho_1(x)\gtrsim1`$ for $`x`$ in a set of measure $`\gtrsim H/N`$, by discarding a suitably small subpower threshold and using the bound for $`\int\rho_2`$.

The first event of (4) contradicts [the signed estimate](signed.md) with $`M_1=H^{1+o(1)}`$ in place of $`H`$. For the second event project the fraction $`b/d`$ under $`d_1`$ to a reduced $`b'/r`$. Then $`r\lesssim H`$ and $`\|x-b'/r\|\lesssim1/N`$, so the projected fraction is unique. Every preimage denominator has form $`d=r e`$ for $`e\mid d_1`$. For fixed $`e`$ there are at most $`e`$ preimage fractions since $`d_1/e`$ is a unit modulo $`r`$, and each admits at most one lift of $`x`$ in the stated range. As $`r e\lesssim H`$, summing over divisors shows that $`\lesssim H/r`$ lifts are possible. Thus $`r\lesssim1`$ whenever $`\rho_1\gtrsim1`$. The resulting measure of $`x`$ is $`\lesssim1/N`$, again a contradiction. This proves (3).

## 4. Summing the centers

We finish (1) with a short form of [the central calculation](../prime-window/central.md#2-a-summand-at-fixed-labels-and-primes). Put

```math
T_*=\min_i T_i,\qquad \Lambda=T_*/\prod_iQ_i,\qquad
d_i=(v_j,v_k)
```

for $`\{i,j,k\}=\{1,2,3\}`$. Any two $`T_i`$ have minimum comparable to $`T_*`$ by scale selection. Also $`\Lambda\lesssim1/Q_i`$ for each $`i`$, by taking a large step different from $`i`$.

By (3) we are left with

```math
\sum_{\{i,j\}}Z_i Z_j B_k-2 Z_1Z_2Z_3
```

inside $`\mathcal I`$, summing over unordered pairs. Fix one triple of labels and leave aside the factor $`N^{-3}\prod_i f_i(v_i)`$. For each of the four integrated terms the absolute bound is $`\lesssim H^\eta\Lambda`$. Indeed the duration in $`z`$ is $`O(H^\eta T_*)`$ and each multiplier sum before its factor $`1/H`$ has $`O(H/Q_i)`$ terms. Three centers require $`q=1`$. With centers at $`i,j`$ we have $`q\mid d_k`$, with subpower many choices. The sum over all reduced numerators at a permitted offset is a Ramanujan sum with absolute value at most $`\lesssim(q,m_k)`$ by $`(d_k,v_k)=1`$. Its average over $`1\le m_k\le C_1H/Q_k`$ is subpower by expanding the gcd over divisors.

The continuum expression at the same labels and piece is, by Fourier inversion,

```math
\Xi=\frac1{\prod_i Q_i}\int_{\mathbb R}
\prod_i \left(\int_0^\infty
  \phi_i(y)e(\sigma_i z x_i y/Q_i)\,dy\right) dz.
```

It is $`O(\Lambda)`$ by rapid decay. Thus for $`\Lambda<H^{-.1}`$ all terms save a power. Otherwise every $`Q_i\lesssim H^{.1}`$ and $`T_*\lesssim H^{.1}`$.

We may discard all triples with some $`d_i>H^{.1}`$. For each $`j,k`$ and fixed $`v_j`$, the large gcd $`D\mid v_j`$ requires $`D/(D,a_k)\mid u_k`$. If this quotient exceeds $`H^{.04}`$ it gives $`\lesssim NH^{-.04}`$ possibilities per divisor. Otherwise $`(D,a_k)>H^{.06}`$, forcing a divisor $`D'`$ of $`a_k`$ larger than $`H^{.06}`$ to divide $`a_j u_j`$. Since $`(a_j,a_k)\lesssim1`$, this allows $`\lesssim NH^{-.06}`$ choices of $`u_j`$ per $`D'`$. Both lists of divisors have subpower size. The integrated bounds just proved make the resulting cost negligible.

For the remaining triples the common arc cutoff is automatic at all $`q\mid d_k`$ on the strips from $`i,j`$. Summing at each such $`z`$ over all permitted reduced numerators and denominators gives

```math
\sum_{\ell\bmod d_k} e(\sigma_k\ell m_k v_k/d_k)
  = d_k \mathbf1_{d_k\mid m_k}.
```

The multiplier average in position $`k`$ therefore uses effective length $`H/(Q_k d_k)`$, with the outside factor $`1/Q_k`$ unchanged.

For three centers we have the original lengths throughout. All lengths are $`\gtrsim H^{.8}`$, while $`|z|x_l/Q_l\ll H^\eta`$ for every position $`l`$ on each domain of integration. Poisson summation therefore replaces each normalized average with the corresponding inner integral of $`\Xi`$ to arbitrary power accuracy. Extend $`z`$ to the line by rapid decay in the position attaining $`T_*`$. Each term now gives $`\Xi`$ up to power errors. Their coefficients sum to $`3-2=1`$, proving (1) after summing over the subpower many pieces.

The saving here applies uniformly in all subpower hypotheses in the usual sense. If there were failures for every fixed saving with arbitrarily small fixed losses in those hypotheses, one could choose successively smaller losses, and sufficiently large indices, to produce a sequence contradicting this proof.
