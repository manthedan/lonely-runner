# Frequency lines and an unrestricted containing list

[Results and proof index](README.md)

This proof uses [the one-step projection](period.md) simultaneously on many frequency lines. A larger relation box suffices for arbitrary containing-list size, without the [common-center condition](wide.md). The smoothing and character estimates in §§2–3 below also apply separately in [Slower speeds](blockers.md), without using the larger box.

## 1. Statement and Fourier box

With the [observation conventions](observations.md), let $`s`$ be the number of observation factors, $`J`$ the total number of coefficients $`c_{ij}`$, counting all horizontal columns and offsets. Use scales $`L_{ij}`$ as there, so $`\prod_j L_{ij}\asymp N`$ for each factor. Suppose for each fixed $`C`$ eventually

```math
\sum c_{ij} z_{ij}=0,\quad z_{ij}\in\mathbb Z,\quad
|z_{ij}|\le C N^{J+s+3} L_{ij}\qquad\Longrightarrow\qquad z=0.
\tag{P+}
```

Let $`A_N`$ count winners in a progression-sparse list $`W_N`$ of at most $`N`$ labels, chosen internally or with masks from any containing list. Use any one interval $`I_v\subset[-K,K]`$ for each label's error, with $`K`$ fixed. In every subsequential joint limit with mean tending to $`M`$,

```math
\boxed{\mathbb E[A\mid Z,\ \text{all colors on all factors}]=M.} \tag{1}
```

Each array may color all horizontal and layer indices of its own factor, with a compact metrizable alphabet. This includes rational multiples, full congruence levels and offsets even in horizontal dimension one. Countably many systems follow provided (P+) holds on each finite family, using that family's exponent. For instance one may take any fixed number of successively separated powers of an integer growing faster than every fixed power of $`N`$, using one power for each coefficient. The separate relation hypotheses in [Progressions](../progressions/bases.md#1-presentations) do not imply (P+).

Delete labels at cost $`o(1)`$ in winner mass as in [Observations §4](observations.md#4-the-arithmetic-inputs), leaving the original masks. This gives

```math
\#\{(v,w):H(v,w)\le LN\}=o_L(N^2). \tag{2}
```

Use the [torus approximation and rescaling](observations.md#3-tests-on-the-phase-torus) at fixed level $`m`$. Put $`t=m x`$ for uniform $`x\bmod1`$ and rename $`m v`$ as $`v`$. We need only show vanishing covariance against

```math
F(x)=\prod_{i=1}^s F_i((c_{ij}x)_j),\qquad
F_i(\theta_i)=\sum_{z_i} u_i(z_i) e(z_i\cdot\theta_i),
  \qquad |z_{ij}|\le C N L_{ij}, \tag{3}
```

where $`e(y)=\exp(2\pi i y)`$ and $`\|F_i\|_\infty\le1`$ on its entire torus. The polynomials may depend arbitrarily on $`N`$. Each frequency $`n=\sum c_{ij}z_{ij}`$ is unique by (P+). In particular the constant corresponds to $`z=0`$. There are $`O_C(N^{J+s})`$ terms and $`\sum_z|\prod_i u_i(z_i)|^2\le1`$. The approximation error is controlled by the original first moment and can be sent to zero last.

For a nonzero primitive integer vector $`u\in\mathbb Z^J`$ in the box (3), orient it by $`g_u=\sum c_{ij}u_{ij}>0`$. Let $`F_u`$ be the sum of terms of $`F`$ with $`z=j u`$, $`j\in\mathbb Z\setminus\{0\}`$. Then

```math
F_u\text{ has period }1/g_u,\qquad
\|F_u\|_\infty\le2,\qquad \sum_u\|F_u\|_2^2\le1. \tag{4}
```

Indeed the projection on a line including zero, before restriction to $`x`$, averages the product over the kernel of the torus character $`u`$. Its sup norm is at most one. Subtract the constant. Orthogonality after restriction follows from frequency uniqueness.

## 2. Restricting to the main frequency range

Write $`A_v(x)`$ for the count at a label $`v`$ and $`X_v=A_v-\mathbb E A_v`$. Choose a fixed smooth even function $`0\le\psi\le1`$ equal to one on $`[-1,1]`$ and zero outside $`[-2,2]`$. Denote by $`P_{v,h}`$ the Fourier multiplier $`\psi(n/(hNv))`$ on the time circle. We will use

```math
X_v^*=(P_{v,B}-P_{v,\epsilon})X_v,\qquad
0<\epsilon<1<B. \tag{5}
```

The following two bounds hold both against the original test and for any disjoint grouping of the labels to be tested against different $`F_u`$. We use $`\widehat f(\xi)=\int f(x)e(-\xi x)\,dx`$ on the line and normalized Fourier coefficients on compact groups.

* The total $`L^1`$ cost of $`X_v-P_{v,B}X_v`$ is $`O(1/B)`$. Indeed the action on each interval in its scaled error variable is convolution by $`B\widehat\psi(B\cdot)`$, of integral one and absolute first moment $`O(1/B)`$. Use the $`L^1`$ translation bound $`2|h|`$ for a shift by $`h`$. Each label costs at most $`1/N`$ times the error-variable norm by summing over its numerator cycle. This part still holds for signed masks with mean absolute value at most one on each cycle.
* Against $`F`$ the absolute integral of $`\sum_v P_{v,\epsilon}X_v`$ is $`O_K(\sqrt\epsilon)+o_{N\to\infty}(1)`$ in upper limit at fixed $`\epsilon`$. The same holds for the sum of integrals over any disjoint groups $`W_u`$ against the corresponding $`F_u`$.

Here are details of the second bound. In the scaled error variable the smoothed window is $`f_v=\mathbf1_{I_v}*(\epsilon\widehat\psi(\epsilon\cdot))`$, with $`\|f_v\|_1\ll_K1`$, $`\|f_v\|_\infty\ll_K\epsilon`$ and $`\|f_v\|_2^2\ll_K\epsilon`$. These identities of periodized convolutions follow directly by Fourier coefficients at $`n/(Nv)`$. At fixed $`\epsilon`$ truncate the windows to $`[-R,R]`$ at an arbitrarily small total $`L^1`$ cost in the counts, uniform in $`N`$, by Schwartz decay. Recenter after truncation. This cost against either set of tests is bounded using (4).

For the truncated centered counts, the sum over groups of the squared $`L^2`$ norms of their group sums is $`O_K(\epsilon)+o_{R,\epsilon}(1)`$ as $`N\to\infty`$. Indeed the contribution of identical centers is bounded by $`N^{-1}\sum_v\|f_v\|_2^2`$ by winner uniqueness. At different centers apply [Scale mass (6)](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers) just to pairs in the same group. The overlap kernel has support at gaps $`O_R(1/(N\min(v,w)))`$, and sup norm plus variation $`O_{K,R,\epsilon}(1/(N\max(v,w)))`$, by the bounded variation and sup norms of the truncated windows in scaled coordinates. It is admissible on either side of zero in Scale mass (6). The kernel integral is the product of the two error integrals divided by $`N^2vw`$. The main term in (6) of that paper multiplies this by $`vw`$ times the two mask means, exactly canceling the term from centering. The same-group restriction is a permissible label-pair weight. Use Cauchy–Schwarz over the groups with (4), or one group with $`F`$, then send $`R\to\infty`$. This proves the two bounds uniformly in the choice of grouping.

## 3. One frequency line per contributing speed

A Fourier coefficient of $`A_v`$ at $`n`$ is

```math
\frac1N\widehat{\mathbf1}_{I_v}(n/(Nv))\,
\mathbb E_{j\bmod v} r_v(j)e(-nj/v).
```

For $`d=v/(n,v)`$ the absolute value of the last average is at most $`2^{\omega(d)}/d`$ with $`\omega`$ the number of distinct prime factors. In fact average the character over multiplication of $`j`$ by units modulo $`v`$, preserving the mask. This gives the normalized Ramanujan sum at modulus $`d`$. Its mean absolute value over $`j`$ is the product of the prime-power values $`2(1-1/p)/p^a`$ for $`p^a\Vert d`$. For $`p^a`$ the normalized sum is one on multiples of $`p^a`$, $`-1/(p-1)`$ on the other multiples of $`p^{a-1}`$, and zero elsewhere, proving the bound.

Set $`D=N^{(J+s+1)/2}`$. Terms with $`d>D`$ in $`\sum_v\int X_v^* F`$ cost

```math
\ll_K N^{(J+s)/2}D^{-1+o(1)}=o(1) \tag{6}
```

by (3), Cauchy–Schwarz and the elementary divisor bound. This applies to any subcollection of these terms, and also when testing each label on just a subset of the frequencies of $`F`$.

For each label consider the remaining possible intersections between (3) and (5), namely

```math
n=\sum c_{ij}z_{ij},\qquad \epsilon Nv\le |n|\le 2B Nv,
  \qquad n/v=k/d\text{ reduced},\quad d\le D.
```

If $`z,z'`$ are two such vectors then $`k'd z-kd'z'`$ is a relation on the $`c_{ij}`$. Its entries are $`O_{B,C}(N^2D^2 L_{ij})`$. By (P+) it vanishes. Hence every label with any intersections has a unique contributing line $`u`$, with $`z=j u`$. Assign the label to that line. For its reduced ratio write

```math
v/g_u=a/b,\quad (a,b)=1,\quad b\mid g_u.
```

The restrictions on $`z`$ and $`n`$ give

```math
d=a/(a,j),\qquad |a u_{il}|\le (C/\epsilon)b L_{il},
  \qquad a\ll_{C,\epsilon} N b. \tag{7}
```

The last inequality uses at least one nonzero coordinate and $`\max L_{il}=O(N)`$. By (6), up to $`o(1)`$ we may ignore all unassigned labels and replace $`F`$ by $`F_u`$ on assigned labels in the sum of integrals for $`X_v^*`$.

## 4. Lines meeting more than one factor with small denominators

Say $`i`$ is active on a line if its block $`u^{(i)}`$ of $`u`$ is nonzero. Suppose at least two factors are active and $`b\le N^{1/2}`$. All these labels together contribute $`o(1)`$ against $`X_v^*`$. To see this, the nonconstant frequencies on the line have product coefficients with absolute sum at most one by Cauchy–Schwarz on two active factors. For any large fixed $`D_0`$ discard $`d>D_0`$ at cost $`O_K(D_0^{-1/2})`$ summed over all labels by the Ramanujan bound. For fixed $`d\le D_0`$ with $`d\mid a`$ the relevant $`j`$ are multiples of $`a/d`$. Define

```math
E_i(r)=\left(\sum_{l\in\mathbb Z\setminus\{0\}}|u_i(l r)|^2\right)^{1/2},
  \qquad r\ne0.
```

Cauchy–Schwarz and the sup norm bound on the other factors give a cost per label for this $`d`$ at most

```math
\frac{O_K(1)}N
\prod_{i\ \mathrm{active}} E_i((a/d)u^{(i)}).
```

For fixed $`\beta>0`$ and arbitrary $`\alpha>0`$, each factor has $`O_{\beta,\alpha}(N^\alpha)`$ integer vectors $`r\ne0`$ with $`E_i(r)>\beta`$. Indeed the squared sum over $`r`$ is bounded by $`2\sum_{z_i\ne0}\tau(\gcd z_i)|u_i(z_i)|^2`$, with $`\tau`$ the divisor function, and $`|z_i|\ll N^2`$. See [the divisor estimate](wide.md#5-several-factors).

If all active vectors are among these exceptional choices, they determine $`(a/d)u`$, hence also $`v`$ given $`b,d`$ by $`b v=\sum c_{ij}a u_{ij}`$. Since $`b\le N^{1/2}`$, this gives $`O_{D_0,\beta,\alpha}(N^{1/2+s\alpha})=o(N)`$ labels on choosing $`s\alpha<1/2`$. All others cost at most $`O_K(\beta/N)`$ per $`d`$. Send $`\beta\downarrow0`$, then $`D_0\to\infty`$. This proves the assertion.

## 5. Projecting on all remaining lines

Freeze $`B,\epsilon,C`$. Take the disjoint groups $`W_u`$ remaining after §§3–4. By §2 we may replace $`X_v^*`$ by $`X_v`$ in their integrals against $`F_u`$ at total cost $`O_K(1/B+\sqrt\epsilon)`$ in upper limit. Write $`Y_u`$ for the conditional expectation of $`\sum_{v\in W_u} A_v(x)`$ given $`g_u x\bmod1`$. It suffices to prove

```math
\sum_u \int F_u(Y_u-\mathbb E Y_u)=o(1), \tag{8}
```

where functions of the period variable are pulled back to $`x`$ when needed. We use the projection argument in [One step §1](period.md#1-the-bounded-scale-projection) simultaneously on all lines, verifying the required uniformity. We keep the original time scale $`x`$ after the initial level rescaling.

### Trimming

Use [One step (5)–(8)](period.md#1-the-bounded-scale-projection) separately with step $`g_u`$, parameters $`a,b`$ from (7), projected numerator denoted by $`j`$, and the cutoff

```math
b>B_0,\qquad (j,a)\le b^\xi,\qquad 0<\xi<1/4.
```

We claim that the total $`L^1`$ loss summed over all groups vanishes in upper limit as $`B_0\to\infty`$ with $`\xi`$ fixed. This controls the change in (8) using (4).

For lines with a single active factor and bounded $`b\le B_0`$, (7) places $`v`$ in boundedly many rank-$`O(1)`$ progressions of volume $`O(N)`$ by using the integer vector $`a u`$ in the one active block and splitting into residues modulo $`b`$. These labels cost $`o(1)`$ by sparsity. On all lines with multiple active factors $`b>N^{1/2}`$ by the preceding section.

To control the gcd trim set $`L(a)=\mathbb E_{n\bmod a}(n,a)^{1/2}`$ as in [One step §1](period.md#removing-a-small-mass). For each fixed positive integer $`r`$ we have $`\sum_{a\le X} L(a)^r\ll_r X`$, and $`L(a)\ll_\eta a^\eta`$ for each $`\eta>0`$ by that moment bound with large $`r`$. On the lines with several active factors, $`a\ll N b\le b^3`$ up to a fixed constant. Taking $`3\eta<\xi/2`$ gives a discarded fraction $`\le b^{-\xi/2}L(a)=o(1)`$ uniformly.

On lines with a single active factor, for $`D_1<b\le2D_1`$ we have

```math
\sum_{v\ \mathrm{in\ this\ block}} L(a)^r
  \ll_{B,\epsilon,C,r} N D_1^{J+1}. \tag{9}
```

Indeed the pair $`(a u,b)`$ determines $`v`$. Inside any one active block, the vector $`a u`$ belongs to a box with sides $`O(D_1 L_{ij})`$ by (7). Its coordinates have gcd exactly $`a`$. Choose a nonzero coordinate $`z`$ and use $`L(a)\le L(|z|)`$ since $`a\mid z`$ and uniform residues reduce to uniform residues. Sum its $`r`$th power along that coordinate with the moment bound, count the others trivially and use $`\prod_j L_{ij}\asymp N`$ in this factor. Sum over the at most $`O(D_1)`$ denominator choices and finitely many possible coordinates and factors. This proves (9). Hölder using at most $`N`$ labels gives discarded mass $`O(D_1^{(J+1)/r-\xi/2})`$ on this block. First choose $`r>2(J+1)/\xi`$ and then sum dyadically. This proves the claim.

### Summed variances

Write $`\widetilde Y_u`$ for the trimmed projections. The different-center part in the sum of second moments equals

```math
\sum_u (\mathbb E\widetilde Y_u)^2+o(1)
```

by [One step (9)](period.md#different-projected-centers). Indeed each ordered pair is used at most once. In that proof the parameter $`R_*=H(v,w)(b,b')/N`$ may depend on the pair's group. Its lower bound $`H(v,w)/N`$, the exceptional-prime bound by the original global pairs, and the inclusion of prime factors of $`A A'`$ in those of $`vw/(v,w)^2`$ are unchanged. The per-pair prefix errors there are uniform. In particular no factor proportional to the number of groups occurs when summing them.

For the equal-center parts, [One step (10)](period.md#equal-projected-centers) on each group uses the total charge $`\sum_{y_0,v}s_v(y_0)d_v^+`$. This is at most $`2K|W_u|/N`$ on the group. All other bounds, including the divisor-window density, are uniform in $`g_u`$. Thus the summed variances vanish in the iterated order of [One step (10)](period.md#equal-projected-centers), namely $`N\to\infty`$, $`B_0\to\infty`$, $`\xi\downarrow0`$, and then the fixed ratio cutoff there tending to infinity. Cauchy–Schwarz over groups with (4) proves (8) for the trimmed projections and the trimming estimate proves it for the original ones.

Together with §§2–4 this gives an upper limit $`O_K(1/B+\sqrt\epsilon)`$ for the absolute original covariance for each fixed polynomial approximation (3). Send $`B\to\infty`$ and $`\epsilon\downarrow0`$, then remove the test approximation. This proves (1).

## Scope

The power in (P+) is chosen for a direct uniform estimate. Formula (6) loses the square root of the number of frequencies in the entire joint box. Section 3 then clears two denominators at that cutoff. This explains why the proof uses a substantially stronger relation hypothesis than [the proof under (C)](wide.md). The question for arbitrary colors under the separate relation hypotheses of Progressions remains open here.

The useful features of the grouping are that line projections have a uniform sup bound even when there are many groups, and the truncations in §2 can be undone after the grouping without a loss for the number of lines. Individual convergence in [One step (4)](period.md#1-the-bounded-scale-projection) alone would not suffice for (8).
