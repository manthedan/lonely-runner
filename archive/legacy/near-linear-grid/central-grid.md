# One center from an auxiliary grid

[Main results and proof index](README.md)

This is an estimate for the main range in [Filter](../filtered-winners/filter-transfer.md) and [Local](../filtered-winners/filter-local.md). We use [Mixed](../prime-window/mixed.md) and [Operator](../prime-window/operator.md) for the projected bounds, and refer to [the earlier mixed proof](../centered-rank-two/residual.md) for some bookkeeping.

## 1. Setup and conclusions

Take $`3\le\nu=\lim\log_H N\le C_*`$ with $`C_*`$ fixed. Use two ordinary roles $`W_1,W_2`$ under the grid exclusion of [residual](residual.md) with parameter $`0<\kappa<.01`$ and main prime windows. Use a third role U with no prime test and positive labels in $`(Nh'/2,Nh']`$, $`H^{-o(1)}\le h'\le H`$. This role may have $`O(N)`$ distinct labels. Write $`Q'`$ for its scale divisor. Use the common arcs and a central strip in this role with a separately chosen small positive exponent $`\eta_0`$. The estimates below need only subpower coefficient bounds on U. Write

```math
b'_q=\sum_{s\le C_1 H}\frac{\mu'_{q/(q,s)}}{s},\qquad
\mu'_j=N^{-1}\#\{u\in U:j\mid u\}.
```

This envelope from Local (4) bounds each $`|Z_{U,E'}|`$ by $`H^{o(1)} b'_q/Q'`$ on the strip. Here $`b'_q\lesssim\min(1,h'/q)`$, $`\sum_q b'_q\lesssim1`$ and $`\sum_d b'_{dq}\lesssim b'_q`$. Throughout $`\lesssim`$ absorbs subpowers including fixed constants, unless a different limiting convention is indicated.

For any linear combination R of one ordinary residual vector with measurable coefficients as in Local §1 define

```math
\mathcal C(R)=\mathcal I(\mathbf1_{\mathrm{strip}}(b'_q/Q')|R|^2),
  \qquad \mathcal I=NH^2\int_{\mathbb T}.
```

Use the same notation with the Euclidean norm of the vector. Fix $`0<\zeta<.01`$, $`0<\alpha<\zeta/100`$. We claim the following.

1. For every fixed $`a_0>0`$, $`\mathcal C(R)\ll H^{a_0}`$ when $`\eta_0`$ is sufficiently small. On sets where $`|R|\le H^{-1+\alpha+o(1)}`$ and R satisfies the small-value condition of Local with exponent $`\zeta`$, the restricted estimate has a fixed power saving for sufficiently small $`\eta_0`$.
2. Let

```math
\mathcal D=\{\max_{i=1,2}\|R_i\|_2\ge H^{-1+\alpha}\},
```

with the full residual vectors. The central term

```math
\mathcal I(\mathbf1_{\mathcal D}
|\mathcal T(R_1,R_2,Z_U)|) \tag{1}
```

has a power saving if one ordinary role has a fixed rank-two exclusion as in [shorter §1](shorter.md#1-conclusions). The filter is as in Filter (8)–(10), allowing the third prime to be absent as in [Transfer](../centered-rank-two/transfer.md).
3. For (1) assume additionally that U consists of multiples of an integer $`a\ge1`$ and lies in $`a[1,N^{1+o(1)}]`$. Suppose the ordinary roles are in two given centered boxes of volume $`\le N^{1+o(1)}`$. In the absence of a saving we will obtain compatibility and a rational lift of the axis $`a[1,N]`$ into each box as in [geometry §5](geometry.md#5-adding-an-axis), with an arbitrarily small fixed power tolerance.

The quantifiers for item 3 are as follows. Given $`\rho>0`$, take the upper bound on the ordinary prime exponents sufficiently small after $`\alpha,\kappa,\rho`$ and the fixed height range. Then for all sufficiently small $`\eta_0>0`$ there is a uniform power saving if compatibility fails at distortion $`N^\rho`$ or (6) of geometry fails with tolerance $`N^\rho`$ in place of its subpowers. The box volume bounds and grid length may be increased to $`N^{1+\epsilon_*}`$ for some sufficiently small $`\epsilon_*>0`$ with the same saving. In items 1 and 2 no lower bound on a rank-two gap enters the choice of ordinary prime exponents, which we always keep below $`\kappa/10^5`$.

We use limiting exponents in the following order. At fixed parameters take limits in N, passing to subsequences and dyadic scales. For bounds with $`\eta_0`$ sufficiently small, a failure of a uniform estimate gives a sequence of such limits with $`\eta_0\downarrow0`$ and exponent of the lower bound nonnegative in the limit. We may also take the auxiliary real smoothing exponent in the mixed square to zero independently. In item 3 take one further limit with the upper bound on ordinary prime exponents tending to zero, and take all allowed small volume exponents to zero. Brackets and subpower notation below use these successive limits. Each use of a purely finite lemma with subpower losses in these limits can equivalently be made on a diagonal subsequence. In particular the losses, constants and deletion errors from each fixed-parameter estimate can first be made sufficiently small in exponent. Items 1 and 2 require only the limits through the mixed square estimates.

## 2. Weighted squares at equality

Use one ordinary role, with h, Q and $`\mu_k`$ as in Local. We detail all equality conditions needed from a contribution of nonnegative exponent to its weighted square. Restrictions to measurable subsets are permitted. For any pointwise linear combination, first select a contributing projection with absolute value at least $`|R|H^{-o(1)}`$ at each angle, keeping the original R for the lower bound.

The conductor choices are as in Local §§3–5 before its operator selection, now at the common arcs without a graph restriction. In particular at $`r>1`$ or large real offset use Local (8) with its full coefficients $`c_\theta(m)`$, only then expanding into the E restrictions and applying Cauchy. There are subpower many projection choices per q, apart from these E restrictions. For the small-offset constant term use the separate expansion of Local (7) instead. The latter has a fixed power saving in the weighted square by Filter §6, using only the grid exclusion on the ordinary role. Indeed its upper exponent is $`\beta'+3\eta-t-2m_0`$ with $`t+2m_0\ge\kappa`$ as in [the earlier mixed proof §1](../centered-rank-two/residual.md#1-one-central-factor). Here $`\eta`$ is an upper bound for the original strips and $`\beta'`$ the remaining prime exponent, or zero.

For every other term write

```math
\begin{gathered}
q=k d r,\quad T=h/k,\quad y=kr/h',\quad
\lambda=Q'h/(Qh'),\quad U_0\asymp\max(1,|v'|),\quad v'=h v_0/(QH),\\
C=[rU_0],\quad t=[T],\quad d_y=[y],\quad z=[Q],\quad
z'=[Q'],\quad m_0=-[\mu_k],\quad b=-[\max b'_{kr}].
\end{gathered}
```

The maximum is on the selected range, which can be taken dyadic also for $`b'_{kr}`$. Thus $`b\ge\max(0,d_y)`$ and $`m_0\ge\max(0,-t)`$. Denote the projector divisor called a in Local by $`a_*`$ with $`f=[a_*]`$. Write $`L=Ha_* /(Qd)`$ before shortening. For the summand indexed by E use $`B_0=E/(E,d/a_*)`$ and length $`L/B_0`$.

Use Filter §6 through Mixed (4)–(6). In the square for a single E, relative to Mixed (5), one can retain the factor $`1/(a_* B_0)`$. Indeed the prefactor is

```math
\frac{kH}{Q d h B_0^2}=\frac{L/B_0}{T a_* B_0}
```

and the operator square uses the length $`L/B_0`$. The sum over E costs subpowers after using $`\sum_E 1/B_0\lesssim1`$. A variable linear combination is covered by pointwise Cauchy before the bound on each operator. The real-band restriction factor in (5) is at most

```math
H^{\eta_0}\min(1,\lambda/U_0)/Q'
```

including the central scale. Here only the **central** strip exponent is used since $`|v'|\le\lambda H^{\eta_0}`$. The smoothing width for the square may be taken $`H^{-\epsilon'}/U_0`$ with any sufficiently small fixed positive $`\epsilon'`$ independently of the ordinary strip exponent. The common arc bound $`q U_0\lesssim H^{2.05}`$ suffices exactly as in Filter §6. The operator applies on $`r=1`$ only away from the ordinary bounded strip, in which case $`|v'|>H^\eta`$ with the ordinary positive fixed exponent. The choice of $`\epsilon'`$ affects the input density estimate, and its errors are taken negligible at each fixed choice. These observations permit $`\epsilon'\downarrow0`$ in the exponent comparisons.

The spacing-loss case $`kr^2U_0 H^{\epsilon'}/(Nh)>1`$ gives a fixed saving as in Filter. Otherwise let $`E_*`$ denote the exponent of the contribution to the square on a selected range. Mixed (5)–(6) give after sending $`\eta_0,\epsilon'`$ to zero

```math
\begin{aligned}
  E_*&\le -b+C/3+\beta',\\
  E_*&\le\max\left\{\min(-b,d_y-z-2m_0,-m_0),\
    (3d_y-b-C)/4,\ \beta'+d_y-z-2m_0-C/2\right\}.
\end{aligned}
```

If $`C\le\kappa/4`$, the stronger individual estimate of the earlier mixed proof gives $`E_*\le\beta'+4C/3-t-2m_0<0`$. Thus at nonnegative exponent $`C>\kappa/4`$. Then $`C\ge3(b-\beta')`$ and $`d_y\le b`$ make the last two entries strictly negative. For instance $`(3d_y-b-C)/4\le(2\beta'-C/3)/4`$ and $`\beta'+d_y-z-2m_0-C/2\le2\beta'-C/6`$. The first entry is nonpositive. This proves the upper bound in item 1 with arbitrarily small loss. Equality is necessary and gives

```math
b=d_y=z=m_0=0.
```

Only the term with $`\mathcal P`$ from Mixed (5) can contribute. Its upper estimate before summing is

```math
\lesssim \frac{H^{\eta_0} b'_q}{Q'a_* B_0}
\min(1,\lambda/U_0)\mathcal P. \tag{2}
```

Since $`\mathcal P\lesssim\mu_k`$, $`\sum_q b'_q\lesssim1`$ and there are subpower divisor choices per q, equality implies $`z'=f=0`$, $`[\mathcal P]=0`$ and $`[\min(1,\lambda/U_0)]=0`$ on contributing ranges. The physical projected squared norm $`\mathcal P`$ can be taken as the supremum over admissible divisor choices at $`(k,r)`$ as in Mixed (4). Since

```math
\lambda/U_0=(Q'/Q)yT/(rU_0),\qquad
\mathcal P\lesssim H^{\epsilon'}\mu_k^2 rU_0/T,
```

we have $`C=t`$. In particular $`h'\lesssim h`$. Also only subpower many distinct pairs $`(k,r)`$ remain by the simultaneous estimate in Mixed (4). These conclusions apply to any dyadic selection at nonnegative exponent and persist in the final outer limit.

Equality further implies both ordinary and U supports have $`N^{1-o(1)}`$ labels, the latter by $`b'_{kr}\gtrsim1`$. There is a translated progression of length $`N^{1+o(1)}`$ containing $`N^{1-o(1)}`$ ordinary labels. Indeed the physical density estimate before orthogonal projection, as in the last part of §1 of the earlier mixed proof, counts labels $`v=kw`$ with w in one residue modulo r over a real bump of width $`H^{-\epsilon'}/U_0`$ in the coordinate $`w/(NT)`$. These form a subset of a progression of step $`kr`$ and length $`O(1+NT/(rU_0))\le N^{1+o(1)}`$. If all these progressions had at most $`N^{1-\delta}`$ labels for a fixed $`\delta>0`$, then $`\mathcal P\lesssim H^{\epsilon'}N^{-\delta}rU_0/T`$ by the supremum bound on that density times its first norm, a contradiction. Adding the translation as one axis gives a centered box. By Cauchy as in Filter §6, failure of a power saving for (1) forces equality for both ordinary roles, so item 2 follows.

## 3. The small-value square

Suppose the restricted conclusion of item 1 fails. Use the angle-by-angle projection choice of §2 so that the original weighted square on the selected angles has nonnegative exponent. Write $`c=[d]`$. The nonempty operator has $`c\le1`$ since $`f=z=0`$. There are at most $`H^{c+o(1)}`$ denominators q, by the subpower count of $`(k,r)`$. On the strip at each q the normalized measure weighted by $`b'_q/Q'`$ is at most

```math
O(q H^{1+\eta_0} b'_q/h')\lesssim H^{1+\eta_0}.
```

Thus the bound $`|R|\le H^{-1+\alpha+o(1)}`$ forces $`c\ge1-2\alpha`$. Also on some selected angle $`|R|\gtrsim H^{-1}`$, since $`c\le1`$.

Return to the full projected operator Local (8) at this angle, retaining the actual $`c_\theta(m)`$ and before shortening. Its magnitude is $`\gtrsim H^{-2\alpha}`$ because the prefactor is $`\lesssim 1/(Qd)`$. Hence one actual multiplier has projected Fourier value $`\gtrsim H^{-2\alpha}`$. As in [projected rows §3](../filtered-winners/projected-rows.md#3-the-short-actual-angle-witness) the exact conductor identity gives a removed divisor of size at most $`H^{2\alpha+o(1)}`$, since the weight $`1/\varphi`$ must reach $`H^{-2\alpha-o(1)}`$. The rational correction in the actual-angle test has denominator at most this divisor times $`a_*=H^{o(1)}`$. The test itself and its label mass are both $`\gtrsim H^{-2\alpha}`$. This contradicts the small-value condition, proving item 1.

## 4. A center on one grid

Now assume failure of the stated saving in item 3, taking the successive limits of §1. The mass bound in §2 gives $`h'/a=H^{o(1)}`$ by distinctness, the dyadic band and the assumed length of the grid. All arguments will use this ratio only in these limits.

In (1) use the triangle inequality in the filter index D, including $`D=1`$. More explicitly the terms have signed weights of subpower size and indices

```math
E_i=D/(D,C_i),\qquad E'=D/(D,C_3)
```

with $`C_i=H^{o(1)}`$ fixed in the tensor and $`E_i,E'`$ within their respective supports. Each of these indices determines D to subpower many choices. Expand the two ordinary residuals into their conductor terms as in §2, now at the individual $`E_i`$. Group all indices dyadically, retaining an absolute sum of nonnegative exponent. Cauchy with the weight $`|Z_{U,E'}|`$ on both squares, majorized by $`H^{o(1)} b'_q/Q'`$, gives precisely the restrictions of §2 for each ordinary role. All selected powers and bounds below refer to this joint selection.

For each role $`k_i r_i/a`$ has reduced height $`H^{o(1)}`$. Indeed $`b'_{k_i r_i}\gtrsim1`$ permits a divisor $`j\mid k_i r_i`$ with $`j\le H^{o(1)}`$ and $`\mu'_{k_i r_i/j}\gtrsim1`$, grouping the envelope by $`j=(s,k_i r_i)`$. Counting multiples in the grid gives

```math
[a,k_i r_i/j]\lesssim h'
```

where brackets on two integers denote least common multiple. Since $`k_i r_i=h'H^{o(1)}`$ and $`a=h'H^{o(1)}`$, the height claim follows. Set

```math
d_*=q/(q,a),\qquad c=[d_*].
```

Both $`d_i=q/(k_i r_i)`$ have subpower reduced ratios to $`d_*`$, since $`(q,a)`$ lies between $`(k_i r_i,a)`$ and a in size. Thus $`[d_i]=c\le1`$ and there are at most $`H^{c+o(1)}`$ possible q.

We may keep only $`E'/(E',d_*)=H^{o(1)}`$. To see this, count U multiples in the center test $`q\mid E' u`$ to get

```math
|Z_{U,E'}|\lesssim\frac{(E',d_*)}{Q'E'd_*}.
```

On terms where $`E'/(E',d_*)`$ has positive exponent, replace $`b'_q`$ by the common bound $`H^{-c-\delta}`$ for some $`\delta>0`$ in the selected weighted squares. Their selected $`(k_i,r_i)`$ are subpower in number, and the bounds (2) sum to a negative exponent since there are only $`H^{c+o(1)}`$ denominators. The other contributions of Mixed (5) have strict savings already at each selected index by $`C=t>\kappa/4`$, $`z=z'=0`$, $`[\mathcal P]\le0`$. The $`1/B_0`$ sum costs subpowers as before.

Consequently at each q there are only subpower many D, by counting the divisors of $`d_*`$ and the remaining subpower factors. In both ordinary operators the shortening $`B_0=E_i/(E_i,d_i/a_*)`$ is subpower as well, since $`a_*`$ and the reduced heights of $`d_i/d_*`$ and $`E_i/E'`$ are subpower. Thus each shortened length $`L_i'`$ satisfies

```math
L_i'=H^{1-c+o(1)}.
```

Each central coefficient costs at most $`H^{-c+o(1)}`$, and so does each projected component by its first norm and the prefactor $`1/(Q_i d_i B_0)`$. Common arcs are disjoint and at each angle the remaining terms number at most a subpower. Since $`\mathcal D`$ has normalized measure at most $`H^{3-3\alpha+o(1)}`$ by [the ordinary cubic bound](residual.md#1-conclusion), we have

```math
c\le 1-\alpha. \tag{3}
```

This leaves a polynomially long multiplier row.

## 5. A projected first norm

Suppress role indices. For the selected shortened operator G we have

```math
\sum_{c_0\in U_r}\int_{|v'|\asymp U_0}|G(c_0,v')|\,dv'
  \lesssim r U_0 D_\pi/L' \tag{4}
```

where $`U_r`$ is the group of units, $`D_\pi`$ the remaining prime scale or one if absent, and the bounded band includes zero at $`U_0\asymp1`$. Use only the actual range on which this conductor occurs.

Indeed before taking absolute values the operator kernels use physical coordinates a unit w modulo r and x in a fixed compact subinterval of $`(0,\infty)`$, against an input of first norm at most subpower. The test after shortening is smooth and may include one ordinary prime test with primes coprime to r. The unit multiplier restriction can be dropped **before** taking the physical kernels because the transform of the input vanishes at nonunits. At a prime $`\pi`$ (or at $`\pi=1`$ without the test) the kernel bound of Operator (3) is $`\lesssim1/\pi`$, with negligible error outside

```math
|L' j+r\pi v' x|\le r\pi H^{o(1)},\qquad
j\equiv \pi c_0w\pmod r.
```

One may use any fixed small positive exponent in the cutoff first and then let it decrease, by smooth decay. Here $`j\ne0`$ since $`r>1`$ gives a unit and $`r=1`$ gives the large offset $`|v'|>H^\eta`$. The number of j is at most $`r\pi U_0 H^{o(1)}/L'`$. Each gives at most one residue $`c_0`$ and an interval for $`v'`$ of length at most $`H^{o(1)}`$. Multiplying by the kernel bound and summing proves (4).

Restoring the numerator and real-coordinate lifting factor $`k d Q H/h`$ and the operator prefactor $`1/(QdB_0)`$, (4) bounds the normalized integral of each absolute projected component at each q by

```math
\lesssim \frac{H}{T B_0}\frac{rU_0 D_\pi}{L'}
  = H^{c+o(1)}.
```

Here $`C=t`$, and this is where we use the final limit $`[D_\pi]\to0`$ in item 3. Across q and the subpower many terms per q this costs at most $`H^{2c+o(1)}`$. Since the central coefficient costs at most $`H^{-c+o(1)}`$, a contribution where either ordinary component is smaller than $`H^{-c}`$ by a fixed power is negligible, applying the last integral to the opposite component.

We therefore have a set of normalized measure at least $`H^{3c-o(1)}`$ on which both actual shortened operators have magnitude $`\gtrsim1`$ at the same angle $`\theta`$, with the compatible divisor data of §4. Indeed one may discard the smaller terms by a slowly decreasing exponent, and the pointwise bound for the retained sum is $`H^{-3c+o(1)}`$.

## 6. Simultaneous witnesses

Set $`L_*=H^{1-c}`$, polynomially large by (3). At each retained angle write $`\theta=c_1/q+\omega`$ in lowest terms for the rational part, so that

```math
|\omega|\lesssim 1/(Nh'H)\lesssim1/(NaH).
```

Since $`d_*=q/(q,a)`$, we have $`\|d_* a\theta\|\lesssim1/(N L_*)`$.

For each ordinary role use its high shortened operator and the calculation of [residual §3](residual.md#3-the-projected-exponent-zero) starting at the definition of $`s_0`$. It needs the exact transform on units, $`a_*,B_0`$ subpower and a normalized operator of size $`\gtrsim1`$, all available here.

For clarity, after the exact conductor identity on units and the divisor expansion, a contributing removed divisor is subpower. For the centered kernel implication in these successive limits one can expand the condition $`(n,r)=1`$ by divisors, and at an active prime use just one prime with its length divided by that prime. The primes have subpower size in the final limit, as does any divisor forced by a term at this threshold. Thus partial summation at length $`L_* H^{o(1)}`$ supplies the subpower multiplier of the kernel argument, with no uniformity issue in prime equidistribution. The smoothing Fourier factor has bounded variation as in projected rows §4. After filling on the assigned box we get a positive integer $`b_i`$ with $`b_i/d_i`$ of subpower reduced height and $`b_i=H^{c+o(1)}`$, satisfying

```math
\|b_i\theta u_j\|\lesssim 1/(L_* M_j)
```

on both axes j of that box. We may use any common multiple increasing these $`b_i`$ by subpower factors. In particular take $`b=\operatorname{lcm}(b_1,b_2,d_*)=H^{c+o(1)}`$ by §4.

The determinant is nonzero in each box. If it vanishes in the box of an ordinary role with height h and step gcd g, then

```math
b\theta=j/g+O(H^{o(1)}/(Nh L_*))\pmod1.
```

But $`b c_1/q`$ has reduced denominator $`q/(b,q)=h'H^{o(1)}`$. Indeed $`q/(b,q)\le(q,a)`$ since $`d_*\mid b`$, and $`q/b=h'H^{o(1)}`$. This rational must equal $`j/g`$ modulo one. Their distance is at most

```math
H^{o(1)}\left(1/(Nh L_*)+1/(Nh' L_*)\right),
```

smaller than the reciprocal product of the denominators by $`h,h'\le H`$, $`N\ge H^{3-o(1)}`$, $`g\le h`$ and $`h'\ge H^{-o(1)}`$.

Hence $`|\omega|\lesssim1/(NhH)`$, since the original arc makes $`b|\omega|=o(1)`$. Thus $`U_0=H^{o(1)}`$. By $`C=t`$ and $`d_y=0`$ this gives $`h=h'H^{o(1)}`$, whereas $`g\ge q/(b,q)=h'H^{o(1)}`$ contradicts the grid consequence $`g<h N^{-\kappa}`$ in geometry (1).

The ordinary circle measure of these simultaneous witnesses is at least $`H^{3c-o(1)}/(NH^2)`$, exactly the bound in geometry §5 with $`B=H^c`$, $`L=L_*`$. Both boxes are occupied by §2 and $`a\le h H^{o(1)}`$ for either height. The last paragraph of that section now gives compatibility and the required lift of $`a[1,N]`$. This contradicts the fixed tolerance failure and proves item 3.
