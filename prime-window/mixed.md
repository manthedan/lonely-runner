# One central factor

[Main results and proof index](README.md)

Take three roles as in [the common-prime calculation](common.md), in the original range and with the weights and notation of [Decomposition](decomposition.md). In particular $`H=h_1\ge h_2\ge h_3`$ and

```math
Q_1\gg H/h_2. \tag{1}
```

Each prime through $`P^{110}`$ is absent as a divisor of labels from at least one entire support. For sufficiently small positive exponents on all active windows we claim

```math
|\mathcal I(Z_1 R_2 R_3)|\ll\mu H^{-c} \tag{2}
```

for some fixed $`c>0`$, also with the three roles permuted. The choices of exponents can be uniform in $`0<\kappa<1`$. We work with signs obeying the bounds of [Signed §2](signed.md#2-uniform-control-of-the-signs) at all roles.

The exact conductor matters. An upper bound for a single mixed square could lose a small power from a prime window, larger than the saving from the energy hypothesis. We will show that a loss forces the two noncentral roles and the center to share a divisor of positive exponent.

## 1. Joint selection

At fixed $`q,u`$ in a common arc the central factor does not depend on the reduced numerator. Both residual factors are expanded by the unit group into their exact conductor components as in Decomposition. Their product summed over numerators gives zero for distinct conductors: characters must be inverse to one another, and lifting from a quotient does not change the conductor. This applies to each projector summand in the projected-kernel formula since the input still has exact conductor, or one can first impose equality of conductors and then expand.

Suppose (2) fails for choices with all window exponents tending to zero, allowing $`\kappa`$ to vary with the choices. Take also $`\Delta,\epsilon,\eta`$ tending to zero as permitted, with $`\epsilon<\kappa/200`$. For each choice use a sequence $`H\to\infty`$ along which the lower bound $`\gtrsim\mu`$ holds. Make dyadic selections for all scales including divisor sizes, physical masses and the real bands, discarding negligible errors. The divisor refinements at a given $`q`$ have subpower multiplicity. Impose equality of conductors first, then use absolute values and Cauchy. For a retained pair of ranges, let $`E_i`$ be the limiting exponent relative to $`\mu`$ of its weighted square in a noncentral role:

```math
\mathcal I\left(\frac{b'_q}{Q'}\mathbf1_{\mathrm{strip}}
  |\text{component}|^2\right).
```

The prime denotes the central role and the strip is where its $`Z`$ is defined. Sums over the corresponding divisor indices are understood, retaining the chosen ranges and incidence conditions. The bound $`E_1+E_2\ge0`$ holds, numbering just the two noncentral roles locally. Use subsequences and a further outer limit on the choices of exponents. In that outer limit bracket notation $`[X]`$ denotes the limit of $`\log_H X`$. At every first limit one of the two exponents $`E_i`$ is nonnegative, and after extraction we can take this to be the same role throughout.

For either residual role write

```math
\begin{gathered}
q=kdr,\quad T=h/k,\quad y=kr/h',\quad
\lambda=Q'h/(Qh'),\quad b_{kr}=b'_{kr},\quad B=\max b_{kr},\\
d_y=[y],\quad b=-[B],\quad t=[T],\quad z=[Q],\quad
m_0=-[\mu_k],\quad C=[rU].
\end{gathered}
```

Here $`U\asymp\max(1,|u'|)`$ for the real offset variable of this residual role in Decomposition. Take $`B`$ on the dyadic ranges in use. We have, by counting divisors of $`P_0v`$ for the center,

```math
\sum_d b'_{kdr}\lesssim b_{kr},\qquad
\sum_{k,r} b_{kr}\lesssim\mu,\qquad
B\lesssim\min(1,1/y,(H^{-\kappa}/y)^{1/4}). \tag{3}
```

For the last bound fix $`(P_0,kr)`$ and apply [the energy bound for multiples](../speed-energy/range.md#3-cubic-bound-with-a-shorter-physical-interval) at $`kr/(P_0,kr)`$. Summing the weights $`1/P_0`$ costs at most a subpower divided by this fixed gcd. In particular $`b\ge\max(0,d_y)`$, and $`m_0\ge\max(0,-t)`$.

## 2. The small-offset constant

When $`r=1,\ |u'|\le H^\eta`$, use [Decomposition (5)](decomposition.md#2-a-local-test). Write $`\beta'`$ for the exponent of the ordinary test if still active, or zero. The square after lifting to $`q=kd`$ numerators, the real change of scale and multiplication by the central factor costs per index at most

```math
\lesssim b'_q H^{3\eta+\beta'}\,
  \frac{\min(1,\lambda)}{TQ'}\mu_k^2.
```

Indeed the gain from squaring the auxiliary sign estimate cancels the auxiliary factor allowed in $`H/(Qd)`$. Summing by (3) or using also $`\sum_k\mu_k\lesssim\mu`$ gives the outer bounds

```math
\lim E_i\le \min(d_y-z-2m_0,\,-t-2m_0).
```

Thus the limit is at most zero, and equality requires $`t=m_0=0`$, $`d_y\ge z`$. In that case (3) with $`\sum_k\mu_k\lesssim\mu`$ in addition gives $`\lim E_i\le-b`$. Hence equality also requires $`d_y=z=b=0`$, and here $`C=0`$.

## 3. The other projections

We give the details allowing both prime tests. The smoothing, lift to numerators and dyadic changes of scale are those of [the mixed square](../energy-height/finite.md#6-the-mixed-square). Smoothing is permitted since $`qU\lesssim H^{2.05}`$ and $`h\ge H/P`$. Its width $`\asymp P^{-\epsilon}/U`$ gives the following first norm and squared norm bounds. Here $`m`$ and $`\mathcal P`$ are as in [Operator](operator.md):

```math
m,\mathcal P\lesssim\mu_k,\qquad
\mathcal P\lesssim P^\epsilon\mu_k^2 rU/T,\qquad
\sum_{k,r}\sup \mathcal P\lesssim
\mu(1+X),\qquad X=\frac{kr^2U P^\epsilon}{Nh}. \tag{4}
```

Use the individual and simultaneous bounds in [Energy height §3](../energy-height/finite.md#3-projection-bounds), retaining the spacing loss $`X`$ there, taking suprema over allowed divisor data at given $`k,r`$. The middle inequality uses the squared norm of the bump, the total mass and orthogonal projection. These inequalities include the absolute upper bounds needed after differentiating once in the real variable at bounded offsets.

A square estimate over the real band gains the restriction factor $`H^\eta\min(1,\lambda/U)`$ up to constants. At $`U=1`$ this follows by the first derivative argument of [Range §4](../speed-energy/range.md#4-a-mixed-square-estimate). At larger $`U`$ the band would be empty unless $`U\ll H^\eta\lambda`$.
The real and lifting prefactor before the central weight is $`kH/(Qdh)`$ up to subpowers, hence at most $`L/T`$, where $`L=Ha'/(Qd)`$ is the projected length. If the auxiliary prime is still active, apply [Signed (1)](signed.md#2-uniform-control-of-the-signs). The sum over these primes of their inverse squares times the length change $`\pi`$ costs only a subpower. Apply [Operator (1), (5)](operator.md) with the remaining ordinary weight, if present. Thus the cost per index is bounded up to subpowers by

```math
b'_q H^\eta\frac{\min(1,\lambda/U)}{Q'}
\min\left\{
H^{\beta'}(rU)^{1/3}\mathcal P,\quad
\mathcal P+\frac{\sqrt{rU}}{T^{3/4}}m^{3/2}\mathcal P^{1/4}
  +H^{\beta'}\frac{\sqrt{rU}}T m^2
\right\}. \tag{5}
```

If $`X>1`$ sum the first bound using (3)–(4) and $`\lambda/U`$. The resulting cost relative to $`\mu`$ is

```math
\lesssim H^{\beta'+\eta}B\frac{\lambda}{Q'U}(rU)^{1/3}X
  \lesssim H^{\beta'+\eta}P^\epsilon
  \frac{r^{4/3}U^{1/3}}{QN}.
```

Since $`rU\lesssim H^{2.05}`$ and $`\nu\ge3-\Delta`$, this saves a fixed power.

For $`X\le1`$ the first bound in (5), after division by $`\mu`$, gives $`\lesssim H^{\beta'+\eta}B(rU)^{1/3}`$. The second bound similarly gives

```math
\lesssim H^\eta\left(
  \min\{B,\ P^\epsilon \mu_k^2 y/Q,\ \mu_k\}
  + B^{1/4}y^{3/4}(rU)^{-1/4}
  + \frac{H^{\beta'}\mu_k^2 y}{Q\sqrt{rU}}
\right). \tag{6}
```

Here $`\mu_k`$ denotes a representative value. For the first term use (4), either summing $`\sup\mathcal P`$ against $`B`$ or summing $`b_{kr}`$ with the individual bounds. For the second term use

```math
\sum_{k,r} b_{kr}\sup(m^{3/2}\mathcal P^{1/4})
  \lesssim \mu B^{1/4},
  \qquad
  \frac{\min(1,\lambda/U)}{Q'}\le
  \min(1,yT/(QrU)).
```

Use the second inequality to the power $`3/4`$ for this term. The last term uses $`m\lesssim\mu_k`$ and the same inequality to the first power.

The outer exponent $`e_i=\lim E_i`$ therefore satisfies

```math
\begin{split}
e_i&\le -b+C/3,\\
e_i&\le \max\left\{
\min(-b,\ d_y-z-2m_0,\ -m_0),\
(3d_y-b-C)/4,\ d_y-z-2m_0-C/2
\right\}.
\end{split} \tag{7}
```

If $`e_i\ge0`$ then $`C\ge3b`$. With $`b\ge \max(0,d_y)`$ all entries on the right of the second inequality are nonpositive and strictly negative if $`b>0`$. Thus $`e_i\le0`$ always, with equality requiring $`d_y=b=0`$.

When $`C=0`$ at equality, the first bound of (5) with the second inequality of (4), summing $`b_{kr}`$ and using either $`1`$ or $`\lambda/U`$ for the restriction factor, gives

```math
0=e_i\le\min(-t,-z)-2m_0.
```

Hence $`t=z=m_0=0`$. When $`C>0`$, only the first entry of the second inequality in (7) can attain zero. Thus again $`z=m_0=0`$. Moreover this case is impossible for a role with $`E_i\ge0`$ at every **first** limit. Indeed for sufficiently late choices the last two terms of (6) are each bounded by a fixed negative power. For the first term, if $`y\le H^{-\kappa/8}`$, use the middle bound there with $`\epsilon<\kappa/200`$, and otherwise use $`B\lesssim H^{-7\kappa/32}`$. These give a power saving at each such choice, even with $`H^\eta`$, contradicting $`E_i\ge0`$. This is the one point at which the energy gap is essential. A saving depending on $`\kappa`$ is sufficient.

## 4. Matching the two squares

Both $`e_i`$ now equal zero. At least one of the residual roles has $`C=0`$ and $`t=0`$. Since the conductors are equal, $`[r]=0`$ for both. Both have

```math
[k_i]=[h'],\qquad [\mu_{i,k_i}]=0,\qquad [Q_i]=0.
```

The height exponent of at least one residual role equals $`[h']`$. This forces $`[h']=1`$. Indeed otherwise the remaining residual role must have height $`H`$, with the second height of exponent $`[h']<1`$. Its $`Q`$ must have positive exponent by (1).

For each role there are only $`H^{o(1)}`$ choices of $`k_i`$ **in outer exponents**, by divisor summation and the displayed mass constraint. The same holds for $`r`$. We can therefore fix all three indices while retaining a contribution of outer exponent zero relative to $`\mu`$, and both weighted squares still have relative outer exponent zero. Set

```math
M=\operatorname{lcm}(k_1,k_2).
```

The central mass can be summed on this joint selection at cost $`\lesssim b'_M`$ since $`M\mid q`$. Also $`[\mu]=0`$. In the role with $`C=0`$ and $`t=0`$, the cost before this mass is at most of exponent zero: use (5) and the individual norm bounds, or §2 for the small-offset constant. Hence $`[b'_M]=0`$ and $`[M]\le[h']=1`$. Thus the common divisor $`g=(k_1,k_2)`$ has exponent one.

The residual roles contain labels divisible by $`g`$. For $`b'_M`$ to be nonzero, a central label multiplied by a product $`P_0`$ of at most two window primes must be divisible by $`M`$. But $`g/(g,P_0)`$ has exponent one, since the window exponents tend to zero. It has a prime divisor through the coprimality cutoff and that prime divides labels in all three roles. This contradiction proves (2).
