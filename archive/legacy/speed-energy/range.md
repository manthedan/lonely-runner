# Removing the comparability hypothesis

[Main results and proof index](README.md)

The three speeds of a hit can lie on different scales. We use the determinant identity with a common frequency variable and **three** physical normalization factors. The exponent calculation in [Rational arcs](rational.md) survives these changes. The term with one central factor requires a bound on an integral over a potentially very short real interval. With two central factors, the key is that the determinant multiplying the largest speed is formed from the other two speeds.

## 1. Result

**Theorem.** For every $`\kappa>0`$ there are $`c>0`$ and $`P_0`$ such that for $`P_0\le P\le N^c`$ and any set $`V\subset[1,NP]`$ of at most $`N`$ distinct integers,

```math
p_N(V)<c\quad\Longrightarrow\quad E(V)>N^3P^{-\kappa}. \tag{1}
```

In particular the height in the bound may be measured **after** any exact common integer factor has been removed. The exponent and constants in the size restriction are qualitative.

We prove the same [moment statement (2)](README.md) with height bound $`NP`$ and energy at most $`N^3P^{-\kappa}`$ when $`0<\kappa<1`$ and $`P\to\infty`$ with $`N=P^{\omega(1)}`$. As before it applies after discarding $`o(N)`$ labels, and to any further sublist. The reduction to (1) is in §7.

## 2. Ordering the speeds

Apply the divisor deletion of [the main proof §1](README.md#1-a-harmless-deletion) with parameter $`P`$. We can discard all labels at most $`N`$ as well. Indeed by Cauchy they number $`O(NP^{-\kappa/4})`$. Group the remaining labels in dyadic intervals $`(NB_i/2,NB_i]`$ descending from $`NP`$. Fix three such ranges and order them with $`B_1\ge B_2\ge B_3`$. For a speed triple with gcd $`g`$ use

```math
h_i=B_i/g,\qquad H=h_1,\qquad w_i=v_i/g,\qquad
x_i=w_i/(NH)\in(h_i/(2H),h_i/H].
```

Thus $`1/2\le x_1\le1`$, while $`x_2,x_3`$ can tend to zero. We sum over the original ordered roles, using permutation just to analyze each ordered choice of ranges.

The determinant formula (3) in the main proof holds with $`h_0=H`$ here, since the parameter rate before counting the $`g`$ lifts is $`N^2B_1`$. It has coefficient constraints $`0<|A_i|\le 2H`$. Moreover

```math
0<|A_1|\le 2h_2. \tag{2}
```

Indeed $`A_1`$ is the determinant of the two smaller speeds after division by $`g`$ with their two numerators. The kernel is uniformly bounded since $`x_1\ge1/2`$.

Small $`H`$ can be discarded. Write $`n_g,E_g`$ as in [the main proof §2](README.md#2-an-exact-triple-identity), using the whole pruned list regardless of dyadic part. For $`H<P^{\kappa/8}`$ and $`g\le 2P`$, the sum of the discrete contributions over $`g`$ in any choice of ranges is

```math
\ll P^{\kappa/4} N^{-2}\sum_{g\le 2P}\sqrt{n_g E_g}
  \le P^{-\kappa/4+o(1)}.
```

Here one uses $`O(H^3)`$ coefficient vectors with nonzero entries, zero when $`H<1/2`$. For $`g>2P`$ the discrete contribution vanishes. The number of triples with $`H<P^{\kappa/8}`$ is $`o(N^3)`$ in aggregate. For fixed $`v_1`$, a possible $`g\le P^3`$ divides $`v_1`$, and $`v_2/g`$ is in $`[1,NP^{\kappa/8}]`$. The number of such $`v_2`$ for a fixed $`g`$ is $`O(NP^{-7\kappa/32})`$ by the energy bound and Cauchy on the sumset after division. Use the divisor deletion, and above $`P^3`$ the mean tail estimate of the main proof. Any logarithmic factors for choices of ranges are harmless.

Henceforth $`P^{\kappa/8}\le H\le P`$, so $`H^{-8/\kappa}\le h_i\le H`$ and $`N=H^{\omega(1)}`$. The list in each role after division by $`g`$ has energy at most $`N^3H^{-\kappa}`$. Use the common mass bound $`\mu=n_g/N`$. As before discard $`n_g<NP^{-5}`$ by the trivial relation count $`n_g^2`$ per coefficient vector and divisor sparsity. For the rest $`\mu\ge H^{-40/\kappa}`$. All losses $`H^{o(1)}`$ are uniformly $`P^{o(1)}`$, and conversely.

Use the separated nonnegative coprimality weights of [the main proof §3](README.md#3-separation-and-the-main-term) through $`P^{B_0}`$ with $`B_0`$ larger than the fixed arc exponent below and at least ten. The same bound $`O(P^{5-B_0})`$ per choice of ranges disposes of the error from a common prime beyond the cutoff, using $`H\le P`$ and at most $`NP/p`$ labels per role divisible by $`p`$. In the continuum sum there is at most one occurrence of each speed triple under the relaxed test, since the small-prime part of its gcd fixes $`g`$.

## 3. Cubic bound with a shorter physical interval

Consider an individual sum with physical height $`h=h_i`$, label scale $`Y_h=Nh`$, multiplier range $`X=H/Q`$ and $`1\le Q\le H`$. Use

```math
B_Q(\theta)=\frac1{NH}\sum_w f(w)\sum_{a\ge1}
\psi(Qa/H)e(aw\theta),\qquad w\in(Y_h/2,Y_h].
```

The same conventions on weights, divisor bounds and smooth support as in [Rational arcs](rational.md) apply, including sign changes. Throughout use the common angular multiplier $`NH^2`$ for integration. The physical variable in [Projection](projection.md) is now $`w/Y_h`$, while $`x_i=w/(NH)`$ remains the coordinate in the determinant kernel.

Choose $`j>40/\kappa`$ as in [Minor arcs](minor.md) and $`A>3j+10+8/\kappa`$. Take the same major arcs $`q,|u|\le H^A`$, $`\theta=b/q+u/(NH^2)`$ for all three sums. Use

```math
u'=\frac{h u}{QH},\qquad T=h/k,\qquad d_*=Qd,\qquad L=Hl/d_*.
```

The latter symbols are as in [Rational arcs §2](rational.md#2-selecting-the-projected-component). On $`|u'|\le H^\eta`$, $`\eta=\kappa/1000`$, take the central terms $`q\mid w`$ as before, zero elsewhere. Write $`Z_q`$ for this central contribution and $`R=B_Q-Z_q`$. We detail why

```math
NH^2\int_{\mathrm{minor}}|B_Q|^3+
  \sum_{q\le H^A}\int_{|u|\le H^A}\sum_{b\in U_q}|R|^3\,du
  \ll\mu H^{-\gamma} \tag{3}
```

for a fixed $`\gamma>0`$.

**Minor arcs.** Use $`Y_h`$ in the incidence argument, so the two separations are $`1/(Y_hX)`$ and $`1/Y_h`$. Unequal ratios in that argument give a nonzero multiplier of size $`O_j(X^{2j})`$ taking the initial angle within $`O_j(X^{2j-1}/Y_h)`$ of an integer. The choice of $`A`$ covers this also at $`h=H^{-8/\kappa}`$. Now mass at level $`\delta`$ is bounded by a constant times $`(QH/h)K\delta^3`$ with $`K`$ separated samples. The two moment estimates for $`L_1`$ sampled values of the inner normalized label sum above $`\lambda`$ are

```math
L_1\lambda^2\lesssim\mu h,\qquad
L_1\lambda^4\lesssim h\min(H^{-\kappa},\mu^3).
```

Thus the same incidence inequality gives

```math
\frac{QH}{h}K\delta^3\lesssim K^{1/j}\lambda^3 L_1/(Qh)
  \lesssim H^{13/j}\mu H^{-\kappa/3}.
```

Indeed the cutoff $`H^{-4}`$ and the cap $`K\le H^{13}`$ still suffice, as $`NH^2\int |B_Q|^2\lesssim\mu H^2`$ and $`QH/h\ge1`$.

**Physical estimates.** Denote by $`\mu_k`$ the mass of labels divisible by $`k`$ in this role, normalized by $`N`$. Formulae (2)–(3) of [Rational arcs](rational.md) now give

```math
\mu_k\ll\min\{\mu,h/k,(h H^{-\kappa}/k)^{1/4}\},\qquad
  \sup_k k\mu_k^2\ll h H^{-\kappa/3},\qquad
\sum_d\mu_{kd}\lesssim\mu_k. \tag{4}
```

The uniform supremum bound (4) of that chapter on $`R`$ remains valid. In the case of two independent rows the doubled window now has $`O(N h QH^{-1+\eta/2})`$ lattice points, which only improves the estimate. In the one-direction case $`NH^{-1}`$ labels still force a denominator $`O(H^2)`$, and the displacement bound becomes $`|u'|\ll H^{\eta/2}`$ as required.

The simultaneous bounds (3) of [Projection](projection.md) hold with $`T=h/k`$ since this is the new normalized number of divided labels per unit of physical coordinate before the set restriction. We still have $`T\le H`$ and all fixed moments use only polynomial periods. The projected kernel has outer factor $`O(H^{o(1)})/d_*`$ as before, with real variable $`u'=Ut`$. The conductor formula counts the same multipliers.

**Projected cubic.** Run the proof of (5) of [Rational arcs](rational.md) on the same retained components. Since $`du=(QH/h)du'`$, the first inequality of (6) there changes to

```math
\mu F^3\lesssim Zk d_*(H/h) S.
```

Here $`Z`$ counts selected triples of arithmetic indices. The other inequalities of (6) are unchanged. Using $`t_0=\lim\log_H(h/k)`$ in place of $`1-b`$ gives **exactly** (7) of that chapter, including $`\sigma=3p+t_0-l_0-\xi-e-y`$ after shrinking the selected level. Likewise

```math
S\delta^2\gtrsim \frac{\mu F d_* h}{Z k H}
  =(T/L)H^{p+f-\xi-y+o(1)}.
```

All exponents are bounded as before. In particular $`H/h\le H^{1+8/\kappa}`$, so the selection of polynomial cutoffs in that proof is valid, increasing $`K`$ if necessary. The sampled fourth moment in the witness argument costs $`(Y_h/k)N^{-4}E(V)`$ up to subpowers, at most $`TH^{-\kappa+o(1)}`$. Its real coordinates use $`u'`$ throughout. Thus (11)–(13), the two path counts and the rounding implications are unchanged. These calculations do not require $`t_0\ge0`$ in advance. In the equality case $`m\lesssim\mu_k`$ and (4) here force $`t_0\ge\kappa`$, giving the same contradiction from the positive kernel.

**Constant projection.** For the remaining projection $`R_0`$, on $`|u'|\le H^\eta`$, the pointwise bound of [Combining scales §1](scales.md#1-the-constant-projection) is unchanged. The duration acquires the factor $`H/h`$. Thus the cubic contribution is at most

```math
H^{3\eta+o(1)}\frac{H}{h Q^2 X}\sum_k k\mu_k^3
  \lesssim\mu H^{3\eta-\kappa/3}
```

using (4) and $`QX=H`$. This finishes (3).

## 4. A mixed square estimate

Let a central factor $`Z'_q`$ have height $`h'`$ and multiplier parameter $`Q'`$. We show

```math
\sum_q\int\sum_{b\in U_q}|Z'_q|\,|R|^2\,du
  \ll\mu H^{-\gamma} \tag{5}
```

with no ordering restriction on $`h,h'`$. All arc integrals in this chapter retain the cutoffs above. The mixed square for $`R_0`$ on the small offsets of $`R`$ is at most

```math
H^{3\eta+o(1)}\frac{H}{h Q X}\sum_k k\mu_k^2\mu'_k
  \lesssim\mu H^{3\eta-\kappa/3}
```

by the same duration correction and (4) on the unprimed factor.

In this section $`P_{\mathrm{sq}}`$ denotes the normalized squared norm called $`P`$ in [Two-sided estimates](operators.md). For other projections the central weight $`\lesssim\mu'_q/Q'`$ restricts

```math
|u'|\le H^\eta \lambda,\qquad
\lambda=\frac{Q'h}{Qh'}.
```

Use dyadic bands of $`u'`$ with scale $`1\le U\ll\max(1,H^\eta\lambda)`$, taking $`U=1`$ near zero. The square bounds used in [Combining scales §2](scales.md#2-the-other-projections) on each band can be multiplied by

```math
O(\min(1,H^\eta\lambda/U)).
```

This is immediate if that factor is bounded below. On the short interval at $`U=1`$ we need only $`r>1`$, the constant projection near zero having been treated separately. To justify the gain, bound the squared sum at a fixed $`t`$ in the bounded band by the integral over a slightly larger bounded interval of the squared sums of $`G`$ and its first derivative in $`t`$, times an absolute constant, by the one-dimensional Sobolev inequality. At $`U=1`$ the derivative inserts bounded smooth factors $`2\pi i h_{\mathrm{mult}}/L`$ in the multiplier test and $`x`$ in the physical density in (1) of [Two-sided estimates](operators.md). Thus both the square bound and the bound from the first norm times the supremum hold with the original upper bounds on $`m,P_{\mathrm{sq}}`$. This gives the desired short-interval factor.

The lifting and measure prefactor on this square is now $`kH/(Qdh)`$. Since $`L\ge H/(Qd)`$, after including the central weight and the short-interval factor the cost is bounded up to subpowers by

```math
H^\eta\mu'_q (m^2+P_{\mathrm{sq}})\frac{\min(1,\lambda/U)}{Q'}
\min\left(\frac{krU}{h},\
  1+\sqrt{rU}\,(k/h)^{3/4}\right).
```

Here we used $`\min(1,H^\eta\lambda/U)\le H^\eta\min(1,\lambda/U)`$. With $`y=kr/h'`$ the product of $`\min(1,\lambda/U)/Q'`$ and the first entry of the second minimum is at most $`y/Q`$. The constant in the second entry costs at most one. For the square-root term,

```math
\frac{\min(1,\lambda/U)}{Q'}\sqrt{rU}\,(k/h)^{3/4}
  = \sqrt y\,(k/h')^{1/4}\,
  \frac{\min(\sqrt U,\lambda/\sqrt U)}{Q'}(h'/h)^{3/4}
  \le \sqrt y\,(k/h')^{1/4}.
```

Indeed for $`h\le h'`$ use $`\lambda/\sqrt U`$, giving the extra factor $`(h/h')^{1/4}/(Q\sqrt U)\le1`$. For $`h>h'`$ use $`\sqrt\lambda`$, giving $`(h'/h)^{1/4}/\sqrt{QQ'}\le1`$.

Consequently we have the same bound as (1) of [Combining scales](scales.md), after inserting the central weight, with $`y=kr/h'`$ and $`k/H`$ replaced by $`k/h'`$. Take the supremum of $`m^2+P_{\mathrm{sq}}`$ over $`d`$ and sum $`\mu'_{dkr}`$ over $`d`$, at cost $`\lesssim\mu'_{kr}`$. When $`y\le H^{-\kappa/8}`$ the first option saves a power. For $`H^{-\kappa/8}<y<H^{\kappa/8}`$ use $`\mu'_{kr}\ll H^{-7\kappa/32}`$ and the same option. For larger $`y`$ use $`\mu'_{kr}\ll1/y`$, $`k/h'\le y`$, and the second option. These gains absorb $`H^\eta`$ and the total of the physical statistics is $`\lesssim\mu`$. This proves (5).

## 5. The two central factors

Use three sums as in §3 centered at their respective physical heights, with no prime through $`H^A`$ dividing a label in each support. Impose

```math
Q_1\gg H/h_2. \tag{6}
```

This is the dyadic form of (2), with the justification for general test functions in §6. We claim the normalized integral of the product outside

```math
q=1,\qquad |u|\le H^\eta T_*,\qquad
T_*=\min_i(Q_i H/h_i) \tag{7}
```

is $`O(\mu H^{-\gamma})`$. This is an estimate **after** integration. By (3), (5), Hölder and Cauchy we need only consider terms with two central factors. Three coexist only on (7).

Call the central heights $`K\ge J`$ and their parameters $`Q_K,Q_J`$. Write $`Q`$ for the remaining parameter, $`h`$ for the remaining height. In all orderings $`Q\gg H/K`$, by (6) if the fastest label is noncentral and by $`K=H`$ otherwise. Thus with $`T=\min(Q_K H/K,Q_J H/J)`$,

```math
\Lambda=\frac{T}{Q Q_K Q_J}\ll \frac1{Q_J},\qquad
\Lambda\le\frac{H}{K Q Q_J}.
```

For $`q>1`$ the third support consists of units modulo $`q`$ whenever both central factors can be nonzero. Its average over unit residues has absolute value $`\lesssim1/(Qq)`$ uniformly in $`u`$, by (4) of [Projection](projection.md) with conductor one and the same multiplier count as for $`R_0`$. The average is of the full sum for this role since it has no central terms. Hence the normalized cost is at most

```math
H^{\eta+o(1)}\Lambda\sum_q\mu_{K,q}\mu_{J,q}
```

where the two masses refer to multiples of $`q`$ in their respective supports before weighting. The analogous bound holds at $`q=1`$ on the part where the third factor is noncentral by the trivial bound $`1/Q`$ up to subpowers.

Put $`\tau=\kappa/16`$. For $`\Lambda\le H^{-\tau}`$ this suffices since the sum of either sequence of masses is $`\lesssim\mu`$. Otherwise $`Q_J\ll H^\tau`$ and $`Q\ll H^{1+\tau}/K`$. If $`q\ge JH^{-\tau-2\eta}`$ then

```math
\mu_{J,q}\ll H^{(-\kappa+\tau+2\eta)/4}
```

by (4), so summing $`\mu_{K,q}`$ suffices. For smaller $`q>1`$ we have on the two central supports

```math
|u|\le H^\eta T,\qquad
  \frac{|u|w}{NH^2}\le H^\eta Q_J/J\ll H^{\eta+\tau}/J
```

for a remaining label $`w`$. This is $`o(1/q)`$. Also $`H/Q\gg K H^{-\tau}\ge JH^{-\tau}`$, so the phase of this label stays at distance $`\gg H^{2\eta}/(H/Q)`$ from an integer. Smooth decay makes the cost negligible. For $`q=1<JH^{-\tau-2\eta}`$ the same displacement bound is $`o(1)`$, and the third factor is noncentral only at $`|u|>QH^{1+\eta}/h`$. Its displacement is then at least $`H^\eta/(2(H/Q))`$, so again smooth decay suffices. This proves the claim.

## 6. Continuum approximation with vanishing coordinates

A direct uniform continuity argument for the sharp cube in the main proof would be insufficient when $`x_2,x_3`$ tend to zero. Instead fix smooth nonnegative compactly supported majorants and minorants $`\Phi^\pm`$ of the cube indicator $`\mathbf 1_{[-1,1]^3}`$, with integrals $`8+O(\epsilon)`$ for arbitrarily small fixed $`\epsilon>0`$. Form $`K^\pm_{\mathbf x}`$ as in the main proof, replacing the indicator by these functions. Multiply by a fixed compact cutoff in $`\mathbf a`$ equal to one on a neighborhood of all relevant cross products. On the orthogonal plane this leaves the kernels unchanged. They are now continuous on the full compact parameter range $`1/2\le x_1\le1,\ 0\le x_2,x_3\le1`$ because the integration parameter stays bounded on compact sets. Use finite tensor approximations from above and below with fixed support and uniform error $`O(\epsilon)`$ as in [the main proof §5](README.md#5-conclusion). The Jacobian calculation (4) there gives $`8+O(\epsilon)`$ for the plane integral divided by $`|\mathbf x|`$, including the tensor approximation error, uniformly in $`\mathbf x`$.

For a tensor with $`\prod_i\psi_i(A_i/H)`$ on the coefficient variables, take dyadic pieces on each sign through $`Q_i\asymp H`$, with $`|A_i|\asymp H/Q_i`$ on each. Normalize $`1\le Q_i\le H`$ by absorbing fixed endpoint constants in the smooth tests. For any contribution the relation itself gives

```math
|A_1|\le(|A_2|w_2+|A_3|w_3)/w_1\ll h_2.
```

Thus pieces violating (6) with a sufficiently small implied constant vanish in the full integral by orthogonality. They also vanish on the continuous plane by the same argument. This justifies imposing (6) even after replacing the cube by tensor tests.

As in (5) of the main proof, the normalized discrete expression is $`NH^2`$ times the integral of the product. It remains to replace the sums on (7) by integrals and use Fourier inversion. For $`i`$ with multiplier parameter $`Q_i`$ the rescaled mesh is $`Q_i/H`$ and the real frequency is $`u x_i/Q_i`$, of absolute value at most $`H^\eta`$ on (7). The product of the discrete factors or of their continuum counterparts, integrated over (7) in $`du`$, costs at most

```math
H^{\eta+o(1)}\mu_1\mu_2\mu_3\frac{T_*}{Q_1 Q_2 Q_3}, \tag{8}
```

where $`\mu_i`$ is the normalized label count in role $`i`$ before weighting. Since $`T_*\le Q_1`$, the ratio is bounded. The continuous tails outside (7) cost an arbitrary power saving by rapid decay from the factor attaining $`T_*`$, since $`x_i\ge h_i/(2H)`$ in its role.

If $`Q_i\le H^{1-\tau}`$ for every $`i`$, Poisson summation gives an arbitrary power saving for the replacements, since $`\eta<\tau`$. If $`Q_2`$ or $`Q_3`$ exceeds this cutoff use (8) with $`T_*\le Q_1`$. If $`Q_1>H^{1-\tau}`$, use also $`T_*\le Q_2 H/h_2`$ to get

```math
T_*/(Q_1 Q_2 Q_3)\le\min(1,H^\tau/h_2).
```

For $`h_2\ge H^{2\tau}`$ this saves $`H^{-\tau}`$. Otherwise $`\mu_2\ll H^{(-\kappa+2\tau)/4}`$ by (4). In all cases the cost of the replacement is $`O(\mu H^{-\gamma})`$ with some fixed $`\gamma>0`$.

The missing portions of the continuous tensor after dyadic summation have $`|a_i|\ll1/H`$ for some $`i`$. For $`i=2,3`$ the plane area there in fixed support is $`O(1/H)`$ by solving for $`a_1`$. For $`i=1`$ it is $`O(\min(1,1/h_2))`$ by solving for $`a_2`$ and using $`x_2\ge h_2/(2H)`$. Again use $`\mu_2`$ when $`h_2<H^{2\tau}`$. Thus these costs have the same relative power saving after summing over labels. We may restore the full continuous plane.

## 7. Summation and conclusion

The dyadic choices contribute only logarithmic losses. For the retained $`g`$, $`H^{-\gamma}\le P^{-\kappa\gamma/8}`$ and $`\sum_{g\le 2P}n_g/N\le P^{o(1)}`$. Hence the errors sum to $`o(1)`$, uniformly over the coprimality bit choices. After averaging over the bits the continuum expression gives $`(8+O(\epsilon))/N^3`$ per speed triple with at most one occurrence, missing $`o(N^3)`$ of them. Taking $`\epsilon\downarrow0`$ last proves the moment assertion.

Finally, on the pruned list, the number of pairs $`v,w`$ with $`\max(v,w)/(v,w)\le LN`$ is $`o_L(N^2)`$ for each fixed $`L`$. Indeed for each $`v`$ and divisor $`g\le P^3`$ of $`v`$, the number of $`w`$ divisible by $`g`$ with $`w/g\le LN`$ is $`O_L(NP^{-\kappa/4})`$ by Cauchy against the energy. Use the divisor bound on the list and the mean tail above $`P^3`$ as before. If (1) failed for a fixed $`\kappa>0`$, take $`P\to\infty`$, $`N=P^{\omega(1)}`$ with $`p_N\to0`$, decreasing $`\kappa`$ to below one if needed. The deletion preserves $`p_N\to0`$. The [two-displacement lower bound (5)](../short-relations/moments.md#4-two-displacements), using its general disparate-length pair estimate, now contradicts the moment conclusion. This gives (1).
