# A shorter multiplier range at the original physical height

[Main results and proof index](README.md)

A prime occurring alone at an angle leads to a smooth multiplier sum of length scale $`H/D`$. The physical range can exceed this scale. We give the estimate needed here, writing $`H`$ afresh for the shorter scale. We use [Two passes](../below-four/paths.md), [the ambiguity count](../below-four/ambiguity.md), [the weighted argument](../four-thirds/families.md) and [the finite estimates](../four-thirds/finite.md), called *Two*, *Ambiguity*, *Weights* and *Finite* below.

The new point in the second pass is to select the **exact divisor** $`g=(m,q)`$ at each cell, where $`m`$ is an incident multiplier and $`q`$ is the assigned denominator. The sum over the **distinct** reduced denominators $`q/g`$ costs no power of the divisor size. This will allow large common divisors without requiring a simultaneous estimate at all lifts of a reduced denominator.

## 1. Statement

Use the single role in [Four thirds, §3](../four-thirds/README.md#3-assembly-of-the-moment), retaining its energies, subpower divisor bounds, masses and tests. In particular the labels $`v`$ are in $`(Nh/2,Nh]`$, their number is at most $`N\mu`$ with $`P^{-5}\le\mu\le1`$, their additive energy is at most $`N^3H^{-\kappa}`$, $`0<\kappa<1`$, and

```math
B(\theta)=\frac1{NH}\sum_v f(v)
\sum_{m\ge1}\psi(m/M)\,\mathrm e(\pm mv\theta),
  \qquad M=H/Q,\quad 1\le Q\le H,\quad Y=Nh.
```

We allow a constant multiple of $`H`$ as upper bound for $`Q`$ for a nonempty sum. Fix the following modified range, specified by limits after passage to a subsequence:

```math
\begin{gathered}
0<\tau\le .06,\qquad
\log_H P\longrightarrow\lambda\in[1+\tau,\infty),\qquad
\log_H N\longrightarrow\nu\in(0,\infty],\\
\nu\ge3+2.99\tau+2(\lambda-1-\tau),\qquad
H/P\le h\lesssim H^{1+\tau},\\
0<\lambda\epsilon<\tau/1000,\qquad
0<\eta<\min(\epsilon/20,\kappa/2000).
\end{gathered} \tag{1}
```

Subpower losses in $`H`$ are denoted by $`\lesssim`$ as before. At a reduced fraction $`a/q`$ put $`U=\max(1,YM\|\theta-a/q\|)`$. Use the central term $`Z`$ consisting of just the terms with $`q\mid v`$ on

```math
q\le hH P^\epsilon/Q,\qquad U\le H^\eta, \tag{2}
```

zero elsewhere. These arcs are disjoint since $`q^2U\le YP^{-4\epsilon}`$ there, by (1). Indeed the product of the largest allowed denominator squared and the largest offset divided by $`YM`$ tends to zero.

**Claim.** We have

```math
NH^2\int |B-Z|^3\ll\mu H^{-\gamma_*}
```

for some fixed $`\gamma_*>0`$. The assertion is uniform on compact parameter ranges satisfying the strict margins, by subsequence contradiction. Equivalently we will preclude a lower bound $`\gtrsim\mu`$ for the left side along any sequence as above.

## 2. Local arcs and graph parameters

Call a rational eligible if

```math
qU\le D_*:=h H^{2+\tau}P^\epsilon/Q. \tag{3}
```

We call it low as well if $`q^2 U\le YP^{-4\epsilon}`$. Every (2) is low and eligible. The cubic estimate for the local remainder at a low eligible fraction is precisely the low-band estimate of [Below four, Finite §1](../below-four/finite.md#1-low-bands), with a sum over the fractions if needed. The proof uses $`kr^2 U/Y\le q^2 U/Y`$ for $`q=kdr`$. The polynomial cutoffs and all the divisor bounds there apply since $`D_*\ll P^4`$, and the measure is $`NH^2\,d\theta=du`$. Neither the upper bound $`h\le H`$ nor a preliminary saving on the supremum of the remainder is required for the pure projected estimates. We spell out this point in §5.

Use the fraction in (2) whenever present, and otherwise any low eligible one where available. In the latter case the local central part has size $`\lesssim H^{-1}P^{-\epsilon}`$ by its denominator bound when nonzero. Its integrated square, summed over all arcs with multiplicity, is $`\lesssim\mu H^{1+\eta}`$ by [the square calculation](../sparse-paths/finite.md#1-the-low-denominators-and-the-mixed-square). This proves the claim wherever a low eligible rational exists.

Assume failure on the remaining region. Apply [Two §§2–3](../below-four/paths.md#2-paths-in-a-selected-set-of-cells), using the following parameters. Write

```math
\log_H(\delta,\mu,Q,H/h,K)\longrightarrow(-p,-y,z,\rho,k),\quad
k_0=3p-y-z-\rho,\quad k\ge k_0,\qquad y+z\le p\le1-z.
```

Here $`|B|\asymp\delta`$ on the chosen set, $`\delta^3`$ times its measure in $`du`$ is $`\gtrsim\mu`$, and it meets $`K`$ separated cells with comparable measures retained as there. The Parseval and fourth-moment sampling estimates keep the factor $`h`$ without change. We have $`-\tau\le\rho\le\lambda`$ by (1). The number of cells and the inverse lengths of the relative measures used in the selection are bounded by fixed powers of $`P`$ by [Sparse §1](../sparse-paths/paths.md#1-keeping-a-positive-share-of-the-level), since the lower bound on the sum of relative measures is $`\mu h/(QH\delta^3)`$ up to subpowers.

We use either pass of the construction with its own $`b,w,\sigma`$, where

```math
0\le b\le p-z,\qquad 0\le w\le1-z-b,\qquad
\sigma\ge0,\quad p-b+\sigma>0.
```

These are respectively the left divisor exponent, the step size exponent and the fourth-moment gain of Two. For length $`j`$ put

```math
\begin{aligned}
  E_j&=(3-j)(p-b)+b,\qquad
    S=jw-E_j+y+z+\rho+j\sigma+(j-1)(k-k_0),\\
  d&=b+2jw-S,\qquad v_*=\lim\log_H(YM)=\nu+2-\rho-z.
\end{aligned}
```

Choose $`j=2`$ if $`2w>p+\tau`$. Otherwise take $`j=3`$ if $`3w>b+\tau`$. In the remaining cases choose the least $`j\ge4`$ with $`jw>b+\tau`$, or any sufficiently large fixed $`j`$ if $`w=0`$. We always have $`S>0`$. For $`j\ge4`$ we have $`jw\le b+\tau+w\le1+\tau-z`$.

For clarity the bounds we will use are

```math
\begin{array}{c|c|c|c}
  j & E_j+jw\ \text{at most} & E_j+jw+2b\ \text{at most}
  & E_j+2jw+b\ \text{at most}\\ \hline
  2 & p+2-2b-2z & p+2-2z & 5\\
  3 & 2+\tau-2z & \min(3,\,4.5p+1.5\tau) & 4+2\tau\\
  \ge4&2+\tau-2z&3b+1+\tau &4+2\tau
\end{array} \tag{4}
```

For $`j=3`$ use $`b+w\le1-z`$ and $`w\le(p+\tau)/2`$. The other rows follow immediately from the length choices. Thus

```math
d\le b+E_j+jw-y-z-\rho\le3+\tau-3z-\rho-y,\qquad
jw+d<v_*,\qquad 2jw<v_*-b.
```

The middle comparison follows from the last column of (4) and $`\nu>3`$. For the last one use $`v_*\ge\nu+2-\lambda-z>4-z`$ with $`2jw+b+z\le4`$. Therefore the rank-three count is negligible, and triples of a common slope have subpower multiplicity exactly as in Two. Its rank-two assignments and estimates (7)–(8) hold in both passes. All these assignments satisfy (3) with room over the whole cell since $`d<\lim\log_H D_*`$. If $`w=0`$ the count of distinct slopes itself contradicts $`S>0`$.

## 3. Which assignments need to agree

Retain a common type of cells as in Two. If a cell is unambiguous for (3), the rational there is fixed. Otherwise we may assume all cells ambiguous, $`v_*<\infty`$ by rational spacing. Write $`W`$ for the path count scale of Two §3. We retain pairs of total weight $`\gtrsim KW`$ and a family of the bands $`(q,U_0)`$ at their **starting ends** with

```math
\sum_{(q,U_0)} qU_0
  \lesssim H^{(k+v_*-\tau/2)/2}. \tag{5}
```

For $`j=2`$ we include their terminal bands too. For $`j\ge3`$ we use instead the bound that at each terminal copy there are at most $`H^{.02\tau+o(1)}`$ distinct terminal rationals. The band conventions and the use of extra prescribed starting factors are as in [Ambiguity §2](../below-four/ambiguity.md#2-choices-at-one-end-for-a-fixed-opposite-copy).

For $`j=2`$ the proof of [Weights §§2–3](../four-thirds/families.md#2-the-determinant-box) applies directly by taking

```math
g_0=d+\lim\log_H D_*-v_*\le p-b-.98\tau.
```

In fact the right side before the last inequality is at most $`p+3+\tau-\rho-\nu-b+\epsilon\lambda`$, and $`g_0\ge0`$ by spacing at an ambiguous cell. The determinant bound in that proof is $`H^{g_0+o(1)}`$ in either rank and the weight per prescribed band has exactly the same estimate (F). We have

```math
k+v_*-2(d+b+g_0)\ge p+\nu-2-2g_0\ge\tau.
```

Thus the weighted collision calculation (H)–(I) there gives (5) for both ends.

For $`j\ge3`$ consider at each copy the common determinant box of Ambiguity (10), allowing also one more prescribed denominator uniformly. Put $`\chi=(2d-v_*-b)_+`$. From (4) and the length choices,

```math
\begin{aligned}
  j=3:\quad 2d-v_*-b
  &\le3b+6w-\nu-2-\rho-z
    \le1+3w-\nu+\tau<0,\\
  j\ge4:\quad 2d-v_*-b
  &\le3b+2\tau-\rho-\nu\le .01\tau.
\end{aligned}
```

At a copy of rank two in this box there are $`\lesssim H^\chi`$ determinant choices by area, hence at most this many rational assignments. Indeed each determinant gives at most one numerator since $`d<v_*`$, and the lift after division by the left divisor is unique since the error in the scaled angle tends to zero. At any fixed copy of rank one there is only one rational assignment by proportionality. This proves the terminal bound.

The following argument avoids counting all multiples of a primitive determinant pair in rank one. If $`\gtrsim K`$ starting copies have rank one, use them, prescribing their known denominators in the starting coprimality test as in Ambiguity §3. Keep all resulting retained pairs from these starts. Every start gives weight $`\gtrsim W`$ and its previously unique rational applies still. Given a terminal copy its denominator $`q_j`$ admits at most $`H^{\chi+o(1)}`$ choices. For each of them, by Two (8), $`q_0\mid A b_0 q_j`$ and $`(A,q_0)\lesssim1`$. Here $`b_0`$ is the actual starting divisor. This allows only $`\lesssim H^b`$ distinct starting denominators, since $`b_0\lesssim H^b`$.

Otherwise, after passing to a subsequence, rank-one copies are fewer than $`K`$ by a fixed power. Discard pairs incident to them, retaining the required total by the upper bound $`O_j(W)`$ at either end. At every remaining terminal copy the bound $`\lesssim H^\chi`$ on the number of determinants and $`q_0\mid b_0\Delta`$ give $`\lesssim H^{b+\chi}`$ possible starting denominators. This uses no knowledge of the starting rational in advance.

To preserve the total weight up to subpowers, apply the following selection. Use Weights (H) with masses only at the starting ends, including all starting copies of a cell. At each fixed terminal copy there are $`\lesssim H^{b+\chi}`$ possible starting bands by the counts just proved. Thus (H) holds with the right side replaced by $`H^{d+b+\chi+o(1)}`$. The bounds needed for the weighted collision argument are

```math
\begin{aligned}
  j=3:\quad k+v_*-2(d+b)&\ge
    \max(3p+\nu-4,\,\nu+2-6p-3\tau)\ge\nu-2-\tau,\\
  j\ge4:\quad k+v_*-2(d+b)&\ge\nu+3p-6b-2\tau\ge .99\tau.
\end{aligned}
```

Indeed insert the third column of (4). Thus $`k+v_*-2(d+b+\chi)>\tau/2`$, and the weighted collision and selection argument of Weights §3 gives (5).

## 4. Recording the exact divisor

Run the two applications as in [Two §4](../below-four/paths.md#4-two-applications), recording one starting assignment per cell retained from the first pass. In the multiplier restriction keep the **exact** positive integer $`g=(m,q)`$ for that cell, where $`q`$ is this prescribed denominator. More explicitly each angle has some $`g\mid q`$ with

```math
\left|\frac1H\sum_{\substack{m\asymp M\\ (m,q)=g}}
c_m F(m\theta)\right|\gtrsim\delta \tag{6}
```

by the triangle inequality and the subpower divisor count. Thus for some single such $`g`$ we can keep a subpower fraction of the relative measure at that cell. We take common dyadic bands $`U\asymp U_*`$ and $`g\asymp G`$ and choose representatives and comparable measures again as in Two. This restriction changes only the eligible edges within each starting vertex. The degrees, divisor pruning and path comparisons still use the original $`\delta`$ and the new representatives are in the same cells.

Prescribe the first denominator at every start of the second pass as in Two. The starting bands of both passes obey (5) on ambiguous cells. The union of the two families has the same bound. By [Ambiguity §1](../below-four/ambiguity.md#1-spacing) there are at most $`H^{k-\tau/2+o(1)}`$ cells meeting a collision between different rational points in this union. Discard incident pairs, at negligible cost. Thus every retained second start uses the first assignment. When the second length is two the terminal assignments also agree with the first assignments. On unambiguous cells this holds directly. When the second length is larger we allow the stated terminal multiplicity.

From now on use the graph parameters of the **second** pass. Keep starts with retained weight $`\gtrsim W`$ as in Two §5. At such a start the first multiplier $`m=b_0 c_1 x_1`$ gives

```math
(b_0,q)\mid g,\quad g\lesssim H^b,\quad
q\mid A b_0 q_j,\qquad (A,q)\lesssim1,
```

using $`(c_1 x_1,q)\lesssim1`$ and the agreed assignment. By Two (7)–(8) with $`(b_0,q)\le g`$, one terminal copy accounts for weight at most $`W H^{-L_j}g H^{2jw}/(qU_*)`$ up to subpowers. Dividing the retained weight at the start by this bound gives at least

```math
H^{L_j-2jw}(q/g)U_*=K H^{S-2jw+o(1)}(q/g)U_*
```

distinct terminal copies up to subpowers, since $`L_j=S+k`$ and $`K=H^{k+o(1)}`$. All retained $`q`$ have $`q^2U_*\gg YP^{-4\epsilon}`$ since they are eligible.

* For $`j=2`$, each terminal copy has one denominator and can occur with at most $`G H^{o(1)}`$ distinct starting denominators. Indeed $`q`$ divides $`q_j`$ times an integer $`\lesssim G`$. Summing over one start per distinct $`q`$ gives

```math
\sum_q qU_*\lesssim G^2 H^{2jw-S}
  \lesssim h H^{1+p}/Q \tag{7}
```

by the first row of (4).
* For $`j\ge3`$, use instead $`s=q/g`$. Since $`(b_0,q)\mid g`$, we have $`s\mid A q_j`$. Hence $`s`$ divides $`q_j`$ times a subpower integer. A terminal copy can occur with at most $`H^{.02\tau+o(1)}`$ distinct $`s`$, including the terminal multiplicity. Summing over one start per distinct $`s`$ gives

```math
\sum_s sU_*\lesssim H^{2jw-S+.02\tau}
  \lesssim h H^{1+1.02\tau}/Q. \tag{8}
```

In both cases keep every selected $`(q,g)`$ and the corresponding level in (6), including the starts omitted in the count of distinct denominators. The sum of the measures of these levels in $`du`$ times $`\delta^3`$ is $`\gtrsim\mu`$. The estimates hold on a single offset band, after a final subdivision by a bounded factor if needed. The change of $`U`$ by a bounded factor in a cell does not affect any comparison.

## 5. Projection with the reduced denominator sum

Run the restricted projection of [Sparse §5](../sparse-paths/finite.md#5-a-multiplier-restriction-on-high-denominators). Expand $`(m/g,q/g)=1`$ by Möbius inversion, obtaining $`D\mid m`$, $`D/g\mid q/g`$, and put

```math
k=(v,q/D),\qquad q/D=k d_0 r,\qquad d=Dd_0,\quad
T=h/k,\qquad L=Ha/(Qd),\quad a\mid d_0.
```

Here $`v`$ is the physical label, $`k,d`$ now denote projection indices, and $`r`$ is a multiplicative conductor. We have $`NT/(U P^\epsilon)\gg r`$ by (1), (3). All indices are polynomially bounded within the divisor cutoffs. The projected inputs have individual first and squared norm bounds $`\lesssim\mu_k`$ in the normalization of Finite.

The terms with $`q/D\mid v`$ on offsets $`U\le H^\eta`$ are bounded in total by

```math
\lesssim h/(Qq)\lesssim\sqrt{hH^\eta P^{4\epsilon}/N}
  \ll H^{-1-.8\tau}
```

by the high-band condition. Their square integral costs $`\lesssim\mu H^{1+\eta}`$ by Sparse §5. The constant projection remaining on these small offsets contributes $`\lesssim\mu H^{3\eta-\kappa/3}`$ in the cubic there.
 The latter two calculations use the sums over multiples $`\sum_b\mu_{kb}\lesssim\mu_k`$, $`\mu_k\le h/k`$, $`\sup_k k\mu_k^2\lesssim h H^{-\kappa/3}`$ from the [physical estimates](../speed-energy/range.md#3-cubic-bound-with-a-shorter-physical-interval). All follow here by divisor counting and the energy bound on multiples, independently of the size of $`h/H`$. At each $`q`$ allowing multiple $`g\mid q`$ costs only divisor factors.

Suppose first we have (8). Since $`kr\mid q/g`$, at each fixed $`k`$ the **distinct** conductors satisfy

```math
\sum_r r U\lesssim T H^{1+1.02\tau}.
```

Indeed $`s=q/g`$ has only subpower many divisors. With $`V=U P^{2\epsilon}`$ the number $`E`$ of exceptional reduced additive frequencies of [Sparse §§2–3](../sparse-paths/finite.md#2-few-overlapping-fractions) satisfies

```math
E V\lesssim \frac{P^{4\epsilon}}{NT}
  \left(\sum_r r U\right)^2
  \ll T H^{-.9}.
```

Thus the simultaneous norm bounds and ordinary sample separation after discarding exceptional samples hold just as in Sparse. An extra multiplicity from $`g`$ cannot occur in the operator normalization. For given $`k,d,r`$ we have $`q=kdr`$ and all divisor choices are subpower. For fixed $`k,r`$ on dyadic ranges we pay at most $`O(Qd)`$ for $`d`$ as in the previous estimates.

Use the [pure projected estimate](../energy-height/finite.md#4-pure-projected-cubes) to obtain a contradiction. To check this use and the low-band use in §2, the count of angular measure in the operator level selection has factor $`kQd H/h`$. The identity for the measure exponent in [Rational (3)](../energy-exponent/rational.md#2-level-selection-for-the-projected-cubic) holds with $`t=\lim\log_H T`$ and the same polynomial cutoffs. The zero-exponent case uses $`\gtrsim T`$ ordinary samples on one divided input, losing $`O(EU)`$ as in [Sparse §4](../sparse-paths/finite.md#4-cubic-estimate-on-a-sparse-family) when frequencies may overlap. It contradicts the sampled fourth moment $`\lesssim T H^{-\kappa}`$. The positive-exponent case uses the two square estimates and two path estimates of [Rational §4](../energy-exponent/rational.md#4-two-sided-estimates-with-only-the-individual-bound-on-m), and in the final equality case with $`p=l>0`$ the single operator bound of the pure projected estimate. None of these arguments bounds $`t`$ by one. They use compact physical support, not a preliminary supremum bound for $`B-Z`$ at the larger height. In the low-band use take $`g=D=1`$ and remove the ordinary central term directly. The same constant projection bound applies.

## 6. The first denominator sum

Suppose instead we have (7). Use [Finite §§2–4](../four-thirds/finite.md#2-the-two-denominator-bounds), from its first denominator alternative, writing $`p_B`$ for our level exponent. In particular at fixed $`k`$ the distinct conductors satisfy

```math
\sum_r rU\lesssim T H^{2-\alpha-j},\qquad
\alpha=1-p_B,\qquad j=\lim\log_H(Qd).
```

Indeed each $`q`$ specifies its divisors up to subpowers. The smoothing length, individual estimates and central removals were verified in §5. The projected level equations (2) of Finite hold with $`t\le1+\tau`$. In its simultaneous norm calculation replace $`\lambda n`$ by $`\nu`$, with

```math
c_*=(4-\nu+4\lambda\epsilon)/2<1/2.
```

When $`\nu=\infty`$ the separation estimate applies directly. When $`\omega_0=c_*-\alpha-j<0`$, the exceptional length estimate $`EU\lesssim T H^{2\omega_0}`$ gives the contradiction of §5. Otherwise $`l=1-\min(z_0,j)>1/2`$. Use the estimates (4)–(10) of Finite and the [positive kernel](../four-thirds/raw.md). The first estimate has ordinary spacing loss at most $`H^{2C-\nu+\lambda\epsilon-t}`$ in the positive-loss case, where $`C=\lim\log_H(rU)`$. The exceptional-frequency removal and its quotient version use the strict gap $`1-2c_*+j>0`$ and the counts of distinct conductors above. All occurrences of $`T`$ in the projection, character, physical and quotient estimates are explicit factors. We check the only change to [the final exponent calculation](../four-thirds/exponents.md).

Use its letters normalized by $`l`$, so $`p=1-a`$ there. Its (1) becomes

```math
\omega\le\tfrac12-a-z/2,\qquad
\omega\le2C-3-3z-u-x-(\nu-\lambda\epsilon-3)/l,\qquad
u+x\le1+z+\tau/l.
```

Thus (2)–(3) there still hold, so $`1-2a\le u\le a+1/2`$ gives $`a\ge1/6`$. Its bound on $`x`$ now reads

```math
x\le C/2-u-\omega/4+.001
```

since $`(3\tau-\nu+\lambda\epsilon+3)/(4l)<.001`$ by (1). In particular $`p-x\ge a/2-.001>0`$, justifying the positive path exponent when the kernel test is used. The common divisor estimate (6) there follows unchanged, since its comparison only needs $`x<p`$. In (7) there the lower bound on $`2p-2h`$ is now at least $`.499>s/6`$, where $`h`$ denotes the exponent of the common divisor in the quotient. Finally in (10) there the lower bounds lose at most $`.00075`$ by the change to $`x`$. The unperturbed lower bounds are at least $`d/8`$ for $`m=4`$ with $`d>8a/5`$, and $`(87d/8-4)/48`$ for $`m=3`$ with $`d>5/12`$. Both exceed $`.00075`$. The short factor choice and the contradiction therefore apply verbatim. This completes the proof of the claim.

## 7. A single prime at one angle

Restore the notation of [the prime argument](prime.md), writing $`\mathcal D\subset[D,2D]`$, $`D=H^{\gamma+o(1)}`$, $`0<\gamma\le1/20`$. Suppose $`N\ge P^{3-\Delta}`$ where $`0\le\Delta\le\gamma/200`$. Apply (1) with the new scale $`H'=H/D`$ in the role of $`H`$, $`\tau=\gamma/(1-\gamma)`$, $`\lambda=\lim\log_{H'}P`$. The numerical condition in (1) holds since $`\nu\ge(3-\Delta)\lambda`$ and $`\lambda\ge1+\tau`$. The mass, height and divisor bounds are inherited. In particular $`h\ge H'/P`$. Choose $`\epsilon,\eta`$ as in (1) at this new scale. Let $`Z_s`$ denote the term (2) with the test $`\psi(s\,\cdot)`$ at this scale. Uniformly for $`d\in\mathcal D`$ the claim applies with $`s=d/D`$, giving

```math
NH^2\int
  \left(\max_{d\in\mathcal D}
  \frac{|A_{d/D}(d\theta)-Z_{d/D}(d\theta)|}{D}\right)^3\,d\theta
  \ll \mu (H')^{-\gamma_*}.
```

Indeed a sum bounds the cube of the maximum, the circle map $`\theta\mapsto d\theta`$ preserves Haar measure, and $`H^2/D^3=(H')^2/D`$. This estimate applies even when the witnessing prime is chosen from the angle. It leaves its own central term explicit.
