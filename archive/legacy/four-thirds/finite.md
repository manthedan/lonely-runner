# A separation estimate for the angular operator

[Main results and proof index](README.md)

We extend the [finite estimates below four](../below-four/finite.md), abbreviated *Below*, by using different projection estimates for the two sides of the operator.

**Claim.** All three conclusions of Below hold with

```math
N\ge P^n,\qquad n=3+\xi,\qquad 0<\xi<1/10
```

and the same ranges $`0<\epsilon<\min(10^{-4},\xi/100)`$ and $`0<\eta<\min(\kappa/2000,\epsilon/20)`$. We retain the notation, weights, deletion, arc and divisor hypotheses. Throughout we now assume only $`N\ge P^{3+\xi}`$. The two alternatives (3) of Below take the same form.

We give explicit checks on all uses of $`n`$. We then remove exceptional additive frequencies on the angular side of the estimates. The cost of doing so in the integral of the absolute value is small at the selected level. This permits the use of a sharp squared norm inside the character estimate. On the physical side we keep the original input and its first norm, accepting the original loss in the squared norm. A [positive kernel argument](raw.md) will exclude the remaining range of exponents.

## 1. Low bands and mixed squares

The first conclusion needs only $`q^2U\ll YP^{-4\epsilon}`$ to ensure simultaneous separation and an adequate smoothing length, as in Below §1. In particular $`Qq/N\ll H\sqrt{Nh}/N`$ here and the one-direction bound of [the arc argument](../energy-height/README.md#3-arcs-for-unequal-heights) still applies.

In Below §2, $`P^{3+2\epsilon}/N`$ still tends to zero by a power, giving the disjointness and individual projection bounds. For $`U>1`$ at large $`X`$ replace the bound $`P^{-1.2}`$ by $`P^{-1-\xi/4}`$, which suffices against the same square bound.
For $`U=1`$ the final exponent $`11/4+(19/8)\epsilon+\eta-n`$ remains negative. This proves the first two conclusions.

## 2. The two denominator bounds

Take a sequence as in the failure of the third conclusion of Below. We use its notation for (1)–(3). Thus

```math
q^2 U\gg NhP^{-4\epsilon},\qquad qU\ll hH^2P^\epsilon,
  \qquad |B_G|\gtrsim \delta=H^{-p_B+o(1)},\qquad
0\le p_B\le 1,
```

on a set of measure $`\gtrsim\mu\delta^{-3}`$. Put $`\gamma=\lim\log_H G`$ after passage to a subsequence. For each $`q`$ there are at most a subpower number of divisors $`g\asymp G`$. Each allows at most $`O(H/(Qg))`$ multipliers in a nonempty subfamily, so

```math
p_B\ge\gamma. \tag{1}
```

Use the projection in Below §3. The central terms again have bound $`P^{-1-\xi/4}`$ by the displayed assumptions and $`U\ll H^\eta`$ there. The integral bounds on the central terms and constant projection remain unchanged. On the remaining terms we have $`D\mid m_{\mathrm{mult}}`$ with $`G\ll D`$, $`q=kdr`$, $`d=Dd_0`$ and $`L=Ha/(Qd)`$ with $`a\mid d_0`$. In particular $`T=h/k`$ and

```math
rU\ll T H^2P^\epsilon.
```

Hence the smoothing length $`W=NT/(UP^\epsilon)`$ exceeds $`r`$ by a fixed power. The individual estimates for $`m,\mathcal P`$ always hold, where $`m`$ denotes the first norm.

Make the dyadic selection of Below §4, using the lower level $`\delta`$ and individual estimates only so far. We use $`Z_0,S,m,\mathcal P,L,\delta_1`$ and the exponents

```math
\begin{gathered}
\log_H(P,Z_0,S,T,\mu,m,a,rU,Qd)\to
(\lambda,z_0,\sigma,t,-y,-y-v,f,C,j),\\
\alpha=1-p_B,\quad w=\min(z_0,j),\quad
\xi_0=z_0-w,\quad e=j-w,\quad
l=1-w,\quad p=p_B-w=l-\alpha,\quad \ell=1-j+f.
\end{gathered}
```

Here $`Z_0`$ counts the chosen triples and $`S`$ is the reduced angular measure per triple, counted with Lebesgue measure in $`u'`$. The inequalities independent of the simultaneous estimate in (8) of Below read

```math
\begin{gathered}
\sigma=3p+t-l-\xi_0-e-y,\qquad
\delta_1\gtrsim Qd\,\delta,\qquad
S\delta_1^2\gtrsim(T/L) H^{p+f-\xi_0-y},\\
Z_0 S\delta_1\gtrsim T\mu H^{1-2\alpha}.
\end{gathered} \tag{2}
```

These follow directly from $`Z_0(kQdH/h)S=\mu\delta^{-3} H^{o(1)}`$. We can shrink each selected angular set to a common measure at this step.

Suppose the second alternative in Below (3) holds, so

```math
\sum_{q\in\mathcal Q}qU/G^2\lesssim hH/Q.
```

If $`kr^2U/(Nh)`$ is at most $`P^{-2\epsilon}`$, the usual smoothing and separation estimates in [Finite §§2–4](../energy-height/finite.md#2-smoothing-within-the-band) apply, giving the contradiction there.
Otherwise, allowing bounded factors for dyadic cutoffs, $`2C\ge\lambda(n-2\epsilon)+t`$. Each denominator specifies its divisors up to subpowers. As $`q=kdr`$, the displayed alternative implies

```math
z_0+C+j\le t+1+2\gamma.
```

Since $`j\ge\gamma`$ and $`t\le1`$,

```math
z_0\le \gamma+1+\frac{1-\lambda(n-2\epsilon)}2<\gamma.
```

Thus $`\xi_0=0`$, $`e>0`$ and $`p>0`$ by (1). The individual bound $`\mathcal P\lesssim\mu_k\le\mu`$ already gives the required $`\mathcal P\lesssim H^{-\xi_0-y}`$. The [positive exponent argument](../energy-exponent/rational.md#4-two-sided-estimates-with-only-the-individual-bound-on-m) now forces $`e=0`$, a contradiction. Indeed that argument through the conclusion $`e=0`$ uses only these parameter inequalities, bounded physical support and the two-sided and path estimates for a single operator.

It remains to consider the first alternative

```math
\sum_{q\in\mathcal Q}qU\lesssim hH^{1+p_B}/Q. \tag{3}
```

Define

```math
c_*=\frac{4-\lambda(n-4\epsilon)}2<\frac12,\qquad
\omega_0=c_*-\alpha-j.
```

If $`\omega_0<0`$, both the simultaneous norm bound and the ordinary sample separation after dropping exceptional fractions hold by Below §§3–4. Thus the old contradiction applies even at $`p=0`$. We assume $`\omega_0\ge0`$ from now on. Then $`l>0`$, $`p=l-\alpha\ge1-c_*+\omega_0>1/2+\omega_0`$. The exceptional-fraction count in Below (6) and the Cauchy argument giving Below (7) are unchanged. They yield $`\mathcal P\lesssim H^{-\xi_0-y+\omega_0}`$.

We may also use the ordinary estimate (5) of [Finite §3](../energy-height/finite.md#3-projection-bounds) with its loss factor

```math
1+\frac{r^2 U P^\epsilon}{NT}
  \le 1+H^{2C-\lambda(n-\epsilon)-t+o(1)}.
```

If $`2C-\lambda(n-\epsilon)-t\le0`$, there is no power loss, so the argument of Finite §4 gives a contradiction. Here $`p>0`$, so ordinary sample separation is not needed.
The ordinary estimate also handles $`r=1`$ directly, since $`U/(NT)\ll H^2P^\epsilon/N`$. We thus take $`r>1`$ and

```math
\omega=\min(\omega_0,2C-\lambda(n-\epsilon)-t)\ge0,
  \qquad \mathcal P\lesssim H^{-\xi_0-y+\omega}. \tag{4}
```

For both norm estimates the multiplicity in the indices is absorbed by the same bound $`O(Qd)`$ per $`k,r`$ up to subpowers, or by the individual bound if $`z_0\le j`$. We keep the distinction between $`\omega`$ in (4) and $`\omega_0`$ in the exceptional-fraction count.

## 3. Removing exceptional frequencies from the character estimate

At fixed dyadic ranges as above take, for each $`k`$, all the conductors $`r`$ under consideration. Write $`\mathcal R`$ for this set. We have $`\sum_{r\in\mathcal R}rU\lesssim TH^{2-\alpha-j}`$ by (3). Mark a reduced fraction $`b/r`$ if a distinct reduced fraction from the same ranges lies within $`4V/(NT)`$ of it, where $`V=UP^{2\epsilon}`$. The number $`E`$ of marked fractions satisfies

```math
EU\lesssim T H^{2\omega_0} \tag{5}
```

as in Below (6). We keep a common marked list for all divisors and input restrictions at this $`k`$.

Work on the **full** residue space modulo $`r`$, before restricting to units or projecting. Impose $`(w',d_0)=1`$ on the label $`kw'`$ as above, and use the common smoothed real input of [Sparse §3](../sparse-paths/finite.md#3-simultaneous-projection-bounds). At every $`x`$ split its additive Fourier series in the residue into three parts, supported respectively on the unmarked reduced frequencies, the marked reduced frequencies and the remaining frequencies of proper denominator. Apply the exact multiplicative conductor-$`r`$ projector to each. It includes restriction to units and extension by zero. The third part is killed.

Here are two properties of this projector. Its range has only reduced additive frequencies, by [Finite §3](../energy-height/finite.md#3-projection-bounds), so orthogonality proves the assertion about the third part. Also, as an operator on all residues, it is a linear combination of permutations by units, with sum of absolute coefficients $`\le 2^{\nu(r)}=H^{o(1)}`$, where $`\nu`$ counts distinct primes.
Indeed for each prime $`p_0\mid r`$ take identity minus the average over the kernel of reduction from units modulo $`r`$ to units modulo $`r/p_0`$, and multiply these commuting operators. This gives the required projector on the units. At each nonunit residue some $`p_0\mid r`$ divides it, and the corresponding averaging group fixes it, so the product vanishes there.

Denote by $`g_1,g_2`$ the first two projected densities, by $`g=g_1+g_2`$ the original projected density and by $`\mathcal P_1`$ the normalized squared norm for $`g_1`$. All have the original compact support in $`x`$. The unmarked part satisfies

```math
\sum_{k,r}\sup_{d,D}\mathcal P_1\lesssim\mu.
```

In fact exact conductor projection is an $`L^2`$ contraction. The norm estimate follows from [Sparse (5)](../sparse-paths/finite.md#3-simultaneous-projection-bounds) with the sum restricted to unmarked $`b`$. The translated intervals there are disjoint, and Möbius inversion handles $`(w',d_0)=1`$. We also have $`\mathcal P_1\lesssim\mu_k`$ by contraction on the residue space and the individual bound before projection.

For $`g_i`$ denote by $`G_i`$ the angular operator of [Finite §5](../energy-height/finite.md#5-an-estimate-from-characters). We prove

```math
\sum_{\text{selected indices}}\sum_{c\in U_r}
\int_{|u'|\ll U}|G_2(c,u')|\,du'
  \lesssim T\mu H^{j+2\omega_0}. \tag{6}
```

Here $`U_r`$ denotes the unit group. For a fixed index expand $`G_2`$ in multipliers $`n'\asymp L`$ as in that chapter. We need only $`(n',r)=1`$ by exact conductor. Expand the projector into unit permutations.
For a given $`n'`$ and a fixed permutation by $`\gamma'`$, the frequency $`n'\gamma' c`$ runs bijectively through the units as $`c`$ varies. Before projection only the marked frequencies survive in this part. Every such additive coefficient, integrated against the real phase, is $`\lesssim\mu_k`$ by the first norm of the original unprojected input. Thus the absolute integral at this index is bounded up to subpowers by

```math
\mu_k\,U\cdot\#\{b\in U_r:b/r\text{ marked}\},
```

since the multiplier weights have bounded first norm. There are at most $`H^{j+o(1)}`$ choices of the remaining indices per $`k,r`$. Summing first over $`r`$ by (5), then using $`\sum_k\mu_k\lesssim\mu`$, proves (6).

By (2) this error is negligible on the chosen level, since

```math
1-2\alpha-j-2\omega_0=1-2c_*+j>0.
```

Consequently we retain at least half the selected indices with $`|G_1|\ge\delta_1/2`$ on at least half their selected measure, for all sufficiently large parameters. Here $`\delta_1`$ is a common lower bound for $`|G_1+G_2|`$. We may also take

```math
\mathcal P_1\lesssim H^{-\xi_0-y}
```

by the preceding simultaneous and individual bounds and the multiplicity per $`k,r`$. This argument needs no estimate on the first norm of $`g_1`$.

Use the character bound of [Below §4](../below-four/finite.md#4-the-projected-level) on this first part. Its hypotheses hold by exact conductor and compact support. In particular the square integral is $`\lesssim(T/L)\mathcal P_1 (rU)^{1/3}`$. Comparing with (2) gives

```math
p+f\le C/3. \tag{7}
```

## 4. Inequalities on the selected level

The angular estimate (2) of [the two-sided bounds](../speed-energy/operators.md) applied to $`G_1`$ gives

```math
\sigma>0,\qquad p+f\le(3\sigma-C)/4. \tag{8}
```

Indeed if $`\sigma\le0`$ the bound at a single point and (2) above would yield $`p+f\le0`$. Otherwise take a separated set of $`H^{\sigma+o(1)}`$ such points, with spacing at least one in $`u'`$ within each residue. The measure of the level gives enough points by taking a maximal separated subset. Divide the resulting square bound by $`(T/L)H^{-\xi_0-y}`$ and compare to (2), using $`p+f>0`$ to exclude the diagonal.

Return to the original $`g`$. As in [Below §5](../below-four/finite.md#5-closing-the-loss-with-the-number-of-denominators), equation (3) gives

```math
t-\xi_0\ge C-2+\alpha+j+w. \tag{9}
```

The physical estimate (3) of the two-sided bounds on $`g`$ uses $`m=H^{-y-v+o(1)}`$ and (4). Since $`p+f>\omega`$, its diagonal term cannot suffice. We get

```math
p+f\le C/2-3(t-\xi_0+y+2v)/4+\omega/4. \tag{10}
```

The original reduced angular levels have measure $`S`$ with $`\delta_1\gtrsim H^{-p+e}`$, and $`m\lesssim1`$ gives $`p\ge e`$.

These bounds imply $`p>\xi_0`$ by [the first exponent calculation](exponents.md#1-the-available-inequalities). We can therefore use the [factored test on the raw input](raw.md). Its path inequalities contradict [the remaining exponent calculations](exponents.md#2-the-common-divisor-in-the-factored-test), proving the third conclusion.
