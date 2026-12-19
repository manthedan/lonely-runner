# A centered planar progression or a positive contribution from short central equations

[Main results and proof index](README.md)

The analytic input is [the cubic estimate with large divisor restrictions](filter-local.md), together with the [prime-window argument](../prime-window/README.md) and the structural results linked there.

## 1. Statement

Fix $`0<\kappa<.01`$. There are $`\xi(\kappa),c(\kappa)>0`$ with the following property. Let $`V=V_N`$ consist of at most $`N`$ distinct positive integers of maximum at most $`N^{4/3+\xi(\kappa)}`$, and assume

```math
p_N(V)=\Pr_{t\in\mathbb R/\mathbb Z}
(\|vt\|>1/N\text{ for every }v\in V)\longrightarrow0.
```

Suppose no centered symmetric integer generalized arithmetic progression of rank at most two and volume $`\le N^{1+\kappa}`$ contains $`N^{1-\kappa}`$ labels of $`V`$. Then the following holds, for all sufficiently large $`N`$ in this sequence.

Delete the speeds at most $`N`$. At each rational center keep the interval of the slowest remaining speed with that center. Let $`X=X(t)`$ count these winning intervals containing a uniform time $`t`$, with hitting numerators $`m_v`$ defined using a common real lift. At $`X\ge3`$ give each ordered triple of different active winners the score $`\min(1,13/(2(X-2)))`$. There exists a threshold $`K_N=N^{o(1)}`$ such that the expected sum of these scores is at least $`.46`$ on triples satisfying both of the following.

* Every pair of speeds $`v_i,v_j`$ has $`\min(v_i,v_j)/(v_i,v_j)\ge N^{1+c(\kappa)}`$.
* For a primitive integral vector $`\mathbf a`$ with $`a_1a_2a_3\ne0`$ and $`\|\mathbf a\|_\infty\le K_N`$ one has

```math
\mathbf a\cdot\mathbf v=\mathbf a\cdot\mathbf m=0.
```

The first identity is an equation on the speeds. The second makes the equation central for the hits. At these heights the primitive equation of subpower height is unique up to sign. Indeed two independent such equations on the speeds would force the reduced speed vector to have height at most $`2K_N^2`$ by their cross product. We use the centered progression convention and volume of [the local estimate §1](filter-local.md#1-statement).

Throughout we may assume the structural hypothesis just along a subsequence. The same dichotomy holds after division by the common factor of all speeds, and any centered progression found on the divided list scales to one of the same volume on the original list. No hypothesis on additive energy is imposed.

## 2. The cap and the weights

Put $`P=N^{1/(3-\Delta)}`$ with $`\Delta>0`$ sufficiently small as specified below, so $`\xi(\kappa)=1/(3-\Delta)-1/3`$. Use the cutoffs

```math
L=P^{1/\sqrt{\log\log P}},\qquad
Z=P^{1/(\log\log P)^{1/3}}.
```

Every integer of size $`P^{O(1)}`$ has $`O(L)`$ divisors, and $`L^A/Z=o(1)`$ for each fixed $`A`$. The first deletion in §1 removes at most $`N^{1-\kappa}`$ speeds by the progression with step one. Its cost in the probability of a hit is $`o(1)`$. Write $`V`$ again for the retained set, and set $`\mu_e=N^{-1}\#\{v\in V:e\mid v\}`$. Then $`\sum_e\mu_e\ll L`$.

For each fixed partner $`v`$ and divisor $`e\mid v`$ there are at most $`N^{1-\kappa}`$ labels $`w`$ with $`e\mid w`$ and $`w/e\le NP^{\kappa/8}`$ by the progression with step $`e`$. Thus $`o(N^2)`$ ordered pairs violate

```math
\frac{\min(v,w)}{N(v,w)}>P^{\kappa/8}. \tag{1}
```

The marked pair hypotheses of the [one-displacement inequality](../short-relations/moments.md) hold. Indeed (1) gives the pair-height hypothesis there, and away from its exceptional pairs $`R=\max(v,w)/(N(v,w))`$ has $`\log R\gg_\kappa\log P`$. Since the labels are polynomially bounded, the prime-tail bound in [Energy exponent §4](../energy-exponent/README.md#4-contradiction-for-an-almost-cover) follows from the $`o(\log P)`$ distinct prime factors directly. Consequently with $`M=\mathbb E X`$ the expected full score is at least

```math
M^3+8/17-o(1). \tag{2}
```

At fixed labels for any pair of positions, the total score at a time costs at most $`13/2`$ times the two active-winner indicators. Distinct active winners have different centers, so its expectation is at most $`26/N^2`$ by the interval comparison in that proof. Hence we may omit triples violating (1) or with any opposite gcd $`e`$ satisfying $`\mu_e<1/Z`$. The latter pairs have relative number $`O(L/Z)`$ by summing $`\mu_e^2`$.

Use dyadic bands $`(NB_i/2,NB_i]`$ with endpoints descending from $`NP`$ to the last $`B_i\ge1`$. Put $`g=(v_1,v_2,v_3)`$, $`h_i^0=B_i/g`$ and $`H_0=\max_i h_i^0`$. The following conditions define admissibility for the upper estimate:

```math
\min_i h_i^0\ge P^{\kappa/8},\qquad
\mu_g\ge1/Z. \tag{3}
```

All remaining triples satisfy them. In particular there are $`O(LZ)`$ options for $`g`$. The labels in an ordered triple keep their original positions regardless of later rearrangements by scale.

Choose three disjoint prime intervals $`[P^{a_i^*},P^{b_i^*}]`$, one per position. Omit primes with $`\mu_\pi\ge\pi^{-1/2}`$. Their number on a band $`[D,2D]`$ is $`O(D^{1/2} L)`$. Require each full reciprocal mass $`L_i`$ of retained primes to be eventually at least $`10^{15}`$. This is possible by choosing $`\log(b_i^*/a_i^*)>10^{15}`$ and using the prime reciprocal estimate of [Cap §3](../prime-window/cap.md#3-choice-of-windows).

Here is the order of parameters, kept fixed independently of the short equation cutoff below. In [the local estimate](filter-local.md) take $`C_*=100/\kappa`$, the same $`\kappa`$ and a sufficiently small upper bound $`\gamma_*`$ on the prime exponents, decreasing it below $`\kappa/10^5`$ if necessary. Choose $`b_i^*`$ so small that $`12 b_i^*/\kappa<\gamma_*`$. The three lower endpoints can be arbitrarily small fixed positive constants ensuring the reciprocal masses above. On all modified scales $`P^{\kappa/9}\le H\le P^{1+o(1)}`$ the effective exponents of the dyadic prime bands then lie inside one compact subinterval of $`(0,\gamma_*)`$. Choose $`\Delta<.0001`$ small enough that the local estimate allows $`2\Delta`$ in its main range for this interval. Finally choose $`\epsilon,\eta`$ there sufficiently small, in particular $`\eta`$ below one hundredth of the smallest effective prime exponent and $`\epsilon,\eta<\kappa/10^5`$. Use the same $`\eta`$ at all three roles. All smallness conditions are finite and uniform on the specified compact ranges.

At a triple of different winning centers put

```math
\mathbf A^0=(\mathbf v/g)\times\mathbf m,\qquad
\Omega=\prod_{i=1}^3 \omega_i(A_i^0)/L_i,
```

where $`\omega_i`$ counts retained primes from its interval dividing the nonzero argument. For a fixed $`0<\tau<\kappa/10^4`$ use the indicator

```math
\mathcal U=\mathbf1_{(A_1^0,A_2^0,A_3^0)<J},\qquad
J=H_0^{1-\tau}. \tag{4}
```

The gcd uses absolute values. Denote the expected **unweighted capped score** on the remaining triples with $`\mathcal U=0`$ by $`S_{\mathrm{small}}`$.

The positive deficits in $`\Omega`$ cost at most $`.001+o(1)`$ on the remaining capped triples with $`\mathcal U=1`$. Indeed at an opposite pair $`v,w`$ let $`d=|v m_w-wm_v|/(v,w)`$. This is a positive integer $`\le2R`$ dividing the corresponding $`A_i^0`$. The time measure for each positive $`d`$ is at most $`4/(N^2R)`$ as in [Cap §4](../prime-window/cap.md#4-the-loss-on-winners). For a uniform integer up to $`2R`$, the first moment of $`\omega_i`$ is $`L_i+o(1)`$, since $`R>P^{\kappa/8}`$ and all upper endpoints are smaller powers. Its second falling factorial moment is at most $`L_i^2`$. Cauchy bounds the weighted pair integral of the positive deficit $`(1-\omega_i(d)/L_i)_+`$ by $`8(1/\sqrt{L_i}+o(1))/N^2`$. The deficit of a product of nonnegative factors below one is at most the sum of their individual positive deficits. The cap and the three positions give the asserted loss even allowing a fixed finite number of choices of order.

Consequently

```math
M^3+8/17-.001-S_{\mathrm{small}}-o(1)
  \le \mathbb E\sum_{\substack{\text{ordered triples of winners}\\
\text{admissible}}}\Omega\mathcal U. \tag{5}
```

The sum on the right has no cap. We will prove its upper bound $`M^3+o(1)`$ for each fixed $`\tau`$. Every triple in $`S_{\mathrm{small}}`$ gives a primitive vector after dividing $`\mathbf A^0`$ by its gcd. It satisfies the two equations and has height at most $`2H_0^\tau\le2P^\tau`$ by $`|v_i t-m_i|\le1/N`$. All such triples satisfy (1).

## 3. Winner expansions and exact changes of the filter

Use the majorant of [Transfer §1](../prime-window/transfer.md#1-a-divisibility-majorant). To recall its estimates, the winner mark $`p_v((v,m))`$ at numerator $`m`$ is closed under passing to divisors on its set of ones. With $`\mu_{\mathrm{ar}}`$ the Möbius function and $`b_v=\mu_{\mathrm{ar}}*p_v`$ by divisor convolution, the square

```math
A_v(m)=\left(\sum_{\substack{d\mid(v,m)\\d\le L^{12}}}b_v(d)\right)^2
  =\sum_{\substack{a\mid(v,m)\\a\le L^{24}}}c_v(a)
```

majorizes the mark, with equality at winners and when $`(v,m)\le L^{12}`$. In particular

```math
\sum_a|c_v(a)|\ll L^4,\qquad
\sum_a c_v(a)/a=\mathbb E_{m\bmod v}p_v((v,m))+O(L^{-7}). \tag{6}
```

Indeed $`\sum |b_v|\ll L^2`$ and exceptional gcds have probability $`O(L^{-11})`$. Use a nonnegative smooth compactly supported $`\chi`$ majorizing $`\mathbf1_{[-1,1]}`$. Bound the right side of (5) by [Transfer (3)](../prime-window/transfer.md#1-a-divisibility-majorant) with $`\mathcal U`$ inserted. The use of $`\chi`$ only enlarges a nonnegative sum.

On expanding the masks fix $`a_i`$ and write $`v_i'=v_i/a_i,\ m_i=a_i n_i`$. Put

```math
\begin{gathered}
g'=(v'_1,v'_2,v'_3),\qquad w_i=v'_i/g',\qquad
B=g/g',\qquad C_i=a_j a_k\quad(\{i,j,k\}=\{1,2,3\}),\\
h_i=B_i/(g' a_i),\qquad H=\max_i h_i,\qquad
x_i=w_i/(NH),\qquad\mathbf A=\mathbf w\times\mathbf n.
\end{gathered}
```

Then $`B`$ divides $`\operatorname{lcm}(a_1,a_2,a_3)`$ and

```math
B A_i^0=C_i A_i,\qquad
\mathcal U=\mathbf1_{(C_1 A_1,C_2 A_2,C_3 A_3)<BJ}. \tag{7}
```

Every $`B,C_i`$ is subpower, so all are units at every window prime. Thus $`\Omega`$ on the new coefficients is unchanged. The exact identity (7) permits the filter to be applied directly to arbitrary nonzero integer multipliers on the transformed plane. We retain the original $`J`$ of (4). The scales satisfy

```math
P^{\kappa/9}\le\min_i h_i\le H\le P^{1+o(1)},\quad
H/H_0=P^{o(1)},\qquad H^{3-2\Delta}\le N\le H^{C_*}.
```

The absolute values of the logarithms of $`H/H_0`$ and of its reciprocal are $`o(\log P)`$. The new labels in each role inherit the progression exclusion by multiplication by $`a_i g'`$.

There are $`P^{o(1)}`$ choices of the fixed data $`g,B_i,a_i,g'`$. Impose the exact gcd restrictions $`g`$ and $`g'`$ by the independent nonnegative bit tests of [Transfer §3](../prime-window/transfer.md#3-linear-restrictions) on the respective divided labels. At each prime use the [Speed energy §3](../speed-energy/README.md#3-separation-and-the-main-term) construction. Choose a uniform vector of three bits of even parity independently for every prime and test, multiplying a role's weight by twice its bit when the corresponding divided label is divisible by that prime. The individual bits are unbiased and pairwise independent. Three ones cannot occur. It applies at all primes through $`P^{110}`$, which exceed the labels. The expected product is the exact indicator, and every nonzero product on the new labels is primitive. Each realized weight costs $`P^{o(1)}`$ by the divisor bound. All other restrictions at fixed data are on individual labels.

For a fixed tensor and these fixed data, inclusion-exclusion on (7) gives

```math
\begin{gathered}
1-\mathcal U=\sum_{D\ge BJ} b_D\prod_i\mathbf1_{D_i\mid A_i},
  \qquad b_D=\sum_{\substack{e\mid D\\e\ge BJ}}\mu_{\mathrm{ar}}(D/e),
  \qquad D_i=D/(D,C_i).
\end{gathered} \tag{8}
```

On bounded support $`|A_i|\le C H`$ use $`D\le C H\max_i C_i`$. Every $`b_D`$ is subpower bounded, $`D_i\ge H^{1-\tau-o(1)}`$ and $`D_i\mid D`$. For a specified value $`D_i=E`$, all possible $`D`$ divide $`C_i E`$, so there are only subpower many of them.

## 4. The filtered tensor estimate

Fix separated role weights $`f_i`$ of subpower size, including sign choices and the bit weights. We claim the following approximation for any compact smooth tensor on the coefficients. For moment purposes each tensor factor $`\psi_i`$ may meet the origin. With the nonzero $`A_i`$ summed subject to $`\sum_i w_i A_i=0`$,

```math
\begin{aligned}
  \frac1{N^2H}\sum_{\mathbf w,\mathbf A}
    \Omega\mathcal U\prod_i f_i(w_i)\psi_i(A_i/H)
    =\frac1{N^3}\sum_{\mathbf w}
    \frac{\prod_i f_i(w_i)}{|\mathbf x|}
    \int_{\mathbf x^\perp}\prod_i\psi_i(y_i)\,d\mathcal H^2(\mathbf y)
    +O(H^{-c_1})
\end{aligned} \tag{9}
```

for some fixed $`c_1>0`$. Here $`\Omega`$ is the product of the three normalized prime counts on the modified nonzero coefficients. Split into signs and smooth dyadic multiplier scales $`1/Q_i`$, down to scales $`\asymp1/H`$. Each rescaled test is smooth on a fixed compact subinterval of $`(0,\infty)`$. Split each prime window into dyadic bands, retaining the normalizations for the whole windows until the end. All these choices cost at most powers of logarithms. On a piece use the support comparisons of [Central (1)](../prime-window/central.md), including $`Q_1\gg H/h_2`$ after ordering the $`h_i`$, because both planes in (9) require comparable largest two values of $`h_i/Q_i`$.

Use $`B_{i,E},Z_{i,E},R_{i,E}`$ of [the local estimate §1](filter-local.md#1-statement) for role $`i`$, with $`u=2\tau`$ there. The set $`\mathcal E`$ is common to all roles, with a sufficiently large upper cutoff for their supports. Extend the vectors by zero for larger $`E`$. For three such vectors define

```math
\mathcal T(U_1,U_2,U_3)=
  \prod_i U_{i,1}-\sum_{D\ge BJ} b_D\prod_i U_{i,D_i}. \tag{10}
```

All sums here and below in $`D`$ use the cutoff of (8). At the piece under consideration Fourier orthogonality and (8) express the discrete side of (9), apart from the window normalizations, as $`\mathcal I(\mathcal T(B_1,B_2,B_3))`$, where $`\mathcal I=NH^2\int`$. The expansion

```math
\mathcal T(B_1,B_2,B_3)=\mathcal T(R_1,R_2,R_3)
  +\sum_{\mathrm{cyc}}\mathcal T(Z_1,R_2,R_3)
  +\sum_{\mathrm{cyc}}\mathcal T(Z_1,Z_2,B_3)-2\mathcal T(Z_1,Z_2,Z_3)
\tag{11}
```

is an identity by trilinearity. The next three sections give the required estimates. Distinguish the scalar $`B=g/g'`$ from the vectors $`B_i`$ in this formula.

## 5. Three residual factors

Use the Euclidean norm on $`\mathcal E`$ in each role, denoted by $`\|\cdot\|_2`$. Hölder in $`D`$ and (8) give

```math
|\mathcal T(U_1,U_2,U_3)|
  \lesssim\prod_i\|U_i\|_2. \tag{12}
```

Here one uses $`\ell^3\le\ell^2`$ in norm and the subpower multiplicity of $`D_i`$. In [the local estimate (3)](filter-local.md#1-statement) take the normalized conjugate of the vector $`R_i`$ for its coefficients, vanishing when the vector is zero. This gives $`\mathcal I(\|R_i\|_2^3)\lesssim1`$ with a power saving on $`\|R_i\|_2\ge H^{-1+a}`$ for every fixed $`a>0`$.

Call $`m\le C H`$ high at $`\theta`$ if some test (2) of the local estimate in any of the three roles has absolute value $`\ge H^{-\zeta}`$ at $`m\theta`$ or $`-m\theta`$. Here $`C`$ is a fixed common support bound and $`\zeta>0`$ is sufficiently small, chosen next. Except on a set of ordinary circle measure $`\ll (H/N)H^{-c_3}`$ with fixed $`c_3>0`$, every high $`m`$ is at least $`H^{1-\tau/20}`$, and any two high $`m,n`$ satisfy

```math
\frac{\max(m,n)}{(m,n)}< H^{\tau/20}. \tag{13}
```

Indeed the first exclusion follows by Parseval at cost $`\lesssim H^{1-\tau/20+5\zeta}/N`$, including the list count. For the second use [Paired peaks §1](../paired-peaks/README.md#1-event-theorem) at the multiplier bound $`\lceil C H\rceil`$ with the parameter $`\tau/(100 C_*)`$ in that theorem. Its assumptions hold by the polynomial range of $`H`$ in §3. Denote its gain by $`\delta_*`$ and choose $`\zeta<\min(\delta_*/20,\tau/1000)`$. The test coefficients are subpower bounded and the lists use at most $`H^{6\zeta+o(1)}`$ ordered pairs including both signs. This proves (13) with the stated exceptional measure.

The exception costs a fixed power in $`\mathcal I(|\mathcal T(R_1,R_2,R_3)|)`$. Where any norm exceeds $`H^{-1+c_3/6}`$ use (12), Hölder and the higher-level saving. Elsewhere use (12) and multiply the exceptional normalized measure $`O(H^{3-c_3})`$ by the bound $`\lesssim H^{-3+c_3/2}`$.

At a remaining angle with high multipliers take one of them, say the least $`m_0`$. Define

```math
C_\theta(m)=\mathbf1_{\gcd(m,m_0)\ge H^{1-\tau/5}}
  =\sum_{\substack{d\mid m_0\\ d\mid m}}\beta_d,\qquad
\beta_d=\sum_{\substack{e\mid d\\e\ge H^{1-\tau/5}}}\mu_{\mathrm{ar}}(d/e).
```

This includes all high multipliers by (13). With no high multiplier use the zero function and the empty sum. Put

```math
R^C_{i,E}=\sum_{d\mid m_0}\beta_d R_{i,[E,d]},\qquad
R^L_i=R_i-R^C_i.
```

Since $`\beta_d\ne0`$ requires $`d\ge H^{1-\tau/5}`$, every index on the right belongs to $`\mathcal E`$ or lies beyond the support. This linear map has norm $`\lesssim1`$ on $`\ell^2`$. Its matrix has subpower entries and at most subpower many nonzero contributions per row and column, by counting divisors of $`m_0`$ for the row and divisor pairs of $`[E,d]`$ for the column. Thus $`\mathcal I(\|R^C_i\|_2^3)\lesssim1`$ on these angles.

Moreover $`\mathcal I(\|R^L_i\|_2^3)`$ has a fixed power saving there. To see this choose a measurable unit vector $`\phi`$ such that $`\sum_E\phi_E R^L_{i,E}=\|R^L_i\|_2`$, with zero vector allowed at zero. On expanding this sum in $`R_i`$, the resulting coefficients $`\vartheta`$ have norm $`\lesssim1`$ as just proved. At every multiplier within the support their divisor sum is exactly

```math
c_\theta(m)=(1-C_\theta(m))\sum_{E\mid m}\phi_E.
```

It vanishes at every high multiplier. Thus the small-value estimate in (3) of the local argument applies, extending the coefficients by zero off the set in use.

Finally

```math
\mathcal T(R^C_1,R^C_2,R^C_3)=0 \tag{14}
```

identically. Indeed three contributing divisors $`d_i\mid m_0`$ have

```math
(d_1,d_2,d_3)\ge \frac{d_1d_2d_3}{m_0^2}
  \gg H^{1-3\tau/5}> BJ.
```

The first inequality follows prime by prime and the last uses $`B=H^{o(1)}`$, $`J=H^{1-\tau+o(1)}`$. For any three role vectors $`U_i`$ extended by zero outside $`[1,C H]`$ we have

```math
\prod_i U_{i,d_i}=\sum_D b_D\prod_i U_{i,[D_i,d_i]}. \tag{15}
```

Check this on the basis $`U_{i,e}=\mathbf1_{e\mid m_i}`$, $`1\le m_i\le C H`$, which spans by triangularity. If all $`d_i\mid m_i`$ then the gcd of $`C_i m_i`$ is at least $`BJ`$ and (8) gives equality. Otherwise both sides vanish. The cutoff of (8) includes every possible divisor in this calculation. Taking $`U_i=R_i`$ proves (14). In particular (15) is valid even with the different central subtractions in different coordinates of each vector.

Expanding $`R_i=R^C_i+R^L_i`$ leaves only products with at least one $`R^L_i`$ by (14). Now (12) and Hölder give a power saving for the first term of (11).

## 6. One center

Use a primed role for the center, with the envelope $`b'_q/Q'`$ of [the local estimate (4)](filter-local.md#2-envelopes-and-the-level-to-exclude) and its central strip. It suffices for each of the other roles to prove

```math
\mathcal I\left(\mathbf1_{\mathrm{strip}}
  \frac{b'_q}{Q'}\sum_{E\in\mathcal E}|R_E|^2\right)\ll H^{-c_4}.
\tag{16}
```

Indeed use the common envelope for every central coefficient in (10) and Cauchy over $`D`$ and angle, using the subpower multiplicities of (8).

We detail the changes from [Mixed §§1–3](../prime-window/mixed.md). In that notation put

```math
T=h/k,\quad y=kr/h',\quad \lambda=Q'h/(Qh'),\quad
B_*=\max b'_{kr}
```

on a dyadic range of the indicated parameters. Use limiting exponents $`t=[T]`$, $`d_y=[y]`$, $`b=-[B_*]`$, $`m_0=-[\mu_k]`$, $`z=[Q]`$, $`C=[rU]`$, where $`U`$ is the offset range in the residual role. The bracket around a single argument here means its limiting logarithm to base $`H`$. We have

```math
\sum_d b'_{kdr}\lesssim b'_{kr},\quad
\sum_{k,r}b'_{kr}\lesssim1,\quad
b\ge\max(0,d_y),\quad m_0\ge\max(0,-t),\quad
d_y\ge-\kappa/8\ \Longrightarrow\ b\ge\kappa/8. \tag{17}
```

The first two and the first pointwise inequality follow from the envelope by divisor counting. For the final bound fix $`\rho=(kr,s)`$ in the defining sum over $`s\le CH`$. At $`\rho\ge H^{\kappa/8}`$ use the reciprocal cost $`\lesssim1/\rho`$. At smaller $`\rho`$, $`h'/(kr/\rho)=\rho/y\le H^{\kappa/4+o(1)}`$, so (1) of the local estimate gives $`\mu'_{kr/\rho}<N^{-\kappa}`$. There are subpower many $`\rho`$.

Expand the residual in its conductor terms as in §§3–4 of the local estimate, at the actual common denominator with no graph restriction. The remaining divisor and conductor choices per $`q`$ cost subpowers by Cauchy. There is no need to match two conductors to prove (16). First, on the small-offset constant projection, at a fixed $`D_0,k`$ and $`E_1\asymp H^{b_1+o(1)}`$ the **sum of squares** over $`E`$ costs at most

```math
\lesssim \frac{\mu_k^2}{(Qd)^2} H^{-b_1}.
```

This is the sum of the individual squared bounds before Cauchy in (7) of the local estimate. Since $`H/(Qd)\lesssim H^{b_1+\beta'+2\eta}`$ up to negligible errors, the square after including the central envelope, duration and numerator lift costs

```math
\lesssim b'_q H^{\beta'+3\eta}
  \frac{\min(1,\lambda)}{TQ'}\mu_k^2.
```

Here $`\beta'`$ is the exponent of any ordinary prime test still active, or zero. Summing by (17) gives exponent at most $`\beta'+3\eta-t-2m_0`$. This is strictly negative with a fixed margin. Otherwise $`t,m_0\le\beta'+3\eta`$ by $`m_0\ge\max(0,-t)`$, contrary to the progression bound (1) of the local estimate.

For all other projections use (8) of the local estimate. At fixed $`k,d,r,a`$ replace the multiplier $`n`$ by $`B_0 n'`$ as in its §5. Each $`B_0`$ has subpower multiplicity. The physical first norm $`m_1`$, normalized squared norm $`\mathcal P`$ and exact conductor are invariant under the unit permutation. Each branch uses the ordinary or smooth operator of length $`L/B_0`$ with outside factor $`\lesssim1/(Qd B_0)`$. The lifting and scale prefactor $`kH/(Qdh)`$ of [Mixed §3](../prime-window/mixed.md#3-the-other-projections) is at most $`L/T`$ before this additional $`B_0^{-2}`$. In either operator square estimate the change in length costs $`B_0`$. The sum $`\sum B_0^{-1}`$ is subpower, so these estimates survive the sum over $`E`$. The first derivative estimate for restricting the bounded offset band has the same length change. The active prime set can omit prime factors of $`B_0`$, since the operator bounds allow arbitrary subsets.

It follows that [Mixed (4)–(6)](../prime-window/mixed.md#3-the-other-projections) hold at bounding mass one and $`P=H`$ with (17) in place of Mixed (3). The norm estimates there precede any energy argument and concern the common input, unchanged here. On the central strip $`qU\lesssim H^{2.05}`$ since $`h\le H`$ and $`Q\ge1`$. Thus $`X=kr^2 U H^\epsilon/(Nh)>1`$ in that argument gives the same power saving, using $`r^{4/3}U^{1/3}\lesssim H^{2.05\cdot4/3}`$ and $`N\ge H^{3-2\Delta}`$. When $`X\le1`$, suppose the exponent of the contribution is nonnegative. By the two estimates just cited this forces

```math
\begin{aligned}
  C&\ge3(b-\beta'-\eta),\\
  0&\le\eta+\max\left\{
    \min(-b,\epsilon+d_y-z-2m_0,-m_0),\
    (3d_y-b-C)/4,\ \beta'+d_y-z-2m_0-C/2
    \right\}.
\end{aligned}
```

If $`d_y<-\kappa/8`$ every entry is negative by a fixed margin. Otherwise $`b\ge\kappa/8`$ by (17), and $`d_y\le b`$. Inserting the lower bound for $`C`$ bounds the entries by $`-b`$, $`-b/4+3(\beta'+\eta)/4`$ and $`-b/2+5\beta'/2+3\eta/2`$, respectively. These are again negative by a fixed margin. All estimates are uniform by compactness of the dyadic exponents. This proves (16).

## 7. Two or three centers

Consider first the large-divisor sum in (10), at any fixed label triple and any choice of ordinary primes $`\pi_i`$. Put

```math
P_i=[D_i,\pi_i],\qquad G=(P_1w_1,P_2w_2,P_3w_3).
```

The argument of [Central (7)](../prime-window/central.md#2-a-summand-at-fixed-labels-and-primes) gives a cost up to subpowers of at most

```math
H^\eta\, \Lambda\,G/\prod_i P_i,\qquad
\Lambda=\frac{\min_i(Q_i H/h_i)}{\prod_i Q_i}\ll1,
```

before the label weights with normalization $`N^{-3}`$. That bound applies to arbitrary divisor tests on the common arcs. It uses only divisor counting and the sum over reduced numerators, including a Ramanujan sum at the remaining multiplier for a pair of centers. For completeness, in the latter case $`q\mid(P_i w_i,P_j w_j)`$ and $`(q,P_k w_k)\mid G`$. The average over $`1\le n\ll A_k=H/(Q_k P_k)`$ of $`(q,nP_k w_k)`$, with normalization $`1/A_k`$, is $`\lesssim G`$ by divisor expansion. Empty sums cost zero and all durations are bounded by a constant times $`H^\eta\min_i(Q_i H/h_i)`$ by the support comparison.

By primitivity of the three labels, $`G`$ divides $`\operatorname{lcm}(P_1,P_2,P_3)`$, hence divides $`D\prod_i\pi_i`$. Each $`P_i\ge D_i\gtrsim D`$. Thus summing over $`D\ge BJ`$ and all three primes incurs at most

```math
\lesssim H^{\eta+6\gamma_*}\sum_{D\ge BJ} D^{-2}
  \lesssim H^{-1+\tau+\eta+6\gamma_*},
```

which saves a fixed power. The subpower weights and all label choices normalized by $`N^3`$ preserve the saving.

For the unrestricted part $`E=1`$ use [Central §§2–4](../prime-window/central.md#2-a-summand-at-fixed-labels-and-primes) in its all-ordinary case. Every retained prime $`\pi`$ has at most $`N\pi^{-1/2}`$ multiples in each role by the original deletion from its prime interval and the injective map to original labels. This gives the required prime mass bound there. We describe the only change to the small-pair thresholds. Put $`Y_i=\max(h_j,h_k)`$ and $`d_i=(w_j,w_k)`$. Use $`\varrho=\kappa/20`$ in place of $`.005`$ in Central (3). The triples with $`Y_i/d_i<H^\varrho`$ have relative number $`\lesssim N^{-\kappa}`$. Indeed fix $`w_j`$ and list its divisors $`d_i`$. All relevant $`w_k`$ at one such divisor lie on a centered progression of length at most $`2NH^\varrho+1\le N^{1+\kappa}`$. Count the remaining label freely. The crude estimate of Central (7), summed over prime choices as in its §3, costs $`\lesssim H^\eta`$ per label triple, so even the absolute error on these triples is power small after normalization. The same applies to their continuous contribution.

For the other triples the proof of Central through its (9) applies without change. In detail, an extra factor $`\pi_i`$ in $`G`$ requires that prime in both other labels. The summed exceptional contribution saves a power by $`\sum_\pi\mu_{j,\pi}\mu_{k,\pi}\lesssim H^{-\omega/3}`$ with $`\omega`$ the least effective prime exponent. A prime dividing any label can then be excluded at reciprocal cost $`\lesssim H^{-\omega}`$. Thus $`G=1`$ and the two-center sums have the additional divisor $`d_k`$ at the third position as in Central (8). The common-arc cutoff can be removed at the same power cost by the threshold $`H^{1.03}`$ for a pair gcd in that proof. When $`\Lambda<H^{-\varrho/4}`$ the crude estimate suffices, since $`\eta<\varrho/100`$. Otherwise $`Q_i\ll H^{1+\varrho/4}/Y_i`$ by Central (1). Even with the extra divisor at the third position, every effective multiplier length is then $`\gg H^{3\varrho/4-\gamma_*+o(1)}`$. This permits Poisson summation at offsets bounded by $`H^\eta`$ in each rescaled variable and extension by smooth decay. These comparisons use $`N\ge H^{3-2\Delta}`$ for the common arcs and only polynomial upper bounds for the divisor estimates.

Each of the resulting four unrestricted integrals equals [Central (5)](../prime-window/central.md#1-tests-and-conclusion) up to power savings. Their coefficients in (11) sum to $`3-2=1`$. Summing over prime bands cancels the normalizing factors $`L_i`$ in $`\Omega`$. Fourier inversion on the real plane and the sum over signed dyadic pieces give (9) just as in [Transfer §4](../prime-window/transfer.md#4-from-multiplier-sums-to-a-continuous-plane). For the lost strips $`|y_i|\ll1/H`$ the real plane area on fixed support is $`O(1/H)`$ for $`i\ne1`$, since $`x_1\ge1/2`$ after ordering, and $`O(1/h_2)`$ for $`i=1`$ by solving in $`y_2`$. Both are fixed power savings by the lower height bound in §3.

## 8. Returning to the winners

The [exact determinant identity](../speed-energy/README.md#2-an-exact-triple-identity) applies to the modified hits. The conditions on the centers are $`A_i\ne0`$. The old tests are constant on the numerator classes for each fixed determinant by (7). The tensor in (9) must be replaced by

```math
K(\mathbf x,\mathbf y)=\int_{\mathbb R}
\prod_i\chi\left(a_i
  \left(\frac{\mathbf x\times\mathbf y}{|\mathbf x|^2}
  +s\mathbf x\right)_i\right)\,ds.
```

Use a fixed compact cutoff equal to one on the relevant plane support. The exact prefactor is $`1/(N^2H)`$ as in (9) since $`g'`$ classes of modified numerators correspond to each $`\mathbf A`$ and the parameter rate for one class is $`N^2 g'H`$.

For precision, (9) also applies with smooth norms at each fixed order bounded by $`L^{O_j(1)}`$ and the label weights bounded by subpowers. Divide the tests by $`L^{A(P)}`$ with $`A(P)\to\infty`$ sufficiently slowly so that this is subpower in $`P`$. This makes every fixed derivative uniformly bounded. Undoing these factors preserves a fixed power saving. All dyadic rescalings above have the same property.

Use the partition of unity of [Transfer §5](../prime-window/transfer.md#5-the-geometric-kernel) in the six product coordinates. The bound $`x_1\ge1/2`$ gives a compact interval for $`s`$ and first derivatives $`O_\chi(L^{24})`$ on the fixed support. A mesh $`L^{-1100}`$ therefore gives uniform error $`O_\chi(L^{-1000})`$ using only $`L^{O(1)}`$ smooth tensors of the allowed type. The total cost for the uniform error is bounded before summing against the signed coefficients. Indeed apply (9) once to a fixed nonnegative smooth tensor majorant of one on the support, with absolute mask coefficients and the nonnegative bit weights. After averaging bits, each original triple determines the fixed data uniquely given its $`a_i`$. By (6) the sum of the absolute coefficients over their choices costs $`O(L^{12})`$. The real plane integrals are uniformly bounded on compact support, and the accumulated power errors are $`o(1)`$ since there are only $`P^{o(1)}`$ choices. Thus both discrete and continuous costs are $`O(L^{12})+o(1)`$, sufficient because $`\mathcal U\Omega`$ is nonnegative. The same reasoning applies to all choices of signs of the mask coefficients. This justifies the tensor approximation without assuming an unfiltered triple estimate.

By the change of variables in the determinant identity,

```math
\frac1{|\mathbf x|}\int_{\mathbf x^\perp}
K(\mathbf x,\mathbf y)\,d\mathcal H^2(\mathbf y)
  =\frac{(\int\chi)^3}{a_1a_2a_3}.
```

Averaging the bits and summing the signed coefficients now yields, for the right side of (5), an upper bound

```math
\frac{(\int\chi)^3}{N^3}
\sum_{\mathbf v\ {\mathrm{admissible}}}
\prod_i\left(\sum_{a\mid v_i}\frac{c_{v_i}(a)}a\right)+o(1).
```

Crucially (3) concerns only original labels, and all $`a_i`$ have been summed before admissibility is dropped. Apply (6), use nonnegativity of the true average marks, then discard (3). This bounds the last display by

```math
\left(\frac{\int\chi}N\sum_{v\in V}
  \mathbb E_{m\bmod v}p_v((v,m))\right)^3+o(1)
  =\left(\frac{\int\chi}{2}M\right)^3+o(1).
```

The identity uses the center length $`2/(Nv)`$. Fixed smooth majorants with integrals decreasing to two after the limit give the desired upper bound $`M^3+o(1)`$.

Combining with (5) gives $`S_{\mathrm{small}}\ge8/17-.001-o(1)>.46`$ eventually for each fixed $`\tau`$. Taking $`\tau`$ to zero sufficiently slowly yields $`K_N=N^{o(1)}`$ as required. The constants of the prime windows and the upper height exponent stayed fixed through this step. The lower pair condition (1) permits $`c(\kappa)=\kappa/30`$. This proves the claim in §1.
