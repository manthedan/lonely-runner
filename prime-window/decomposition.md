# Extracting the short pieces

[Main results and proof index](README.md)

Keep the two kinds of prime weights in [Signed](signed.md). Write $`s`$ for its tolerance, and impose $`\beta,\eta,\epsilon\ll s^2`$ with the ordinary exponent $`\beta`$ sufficiently small given $`s`$. The auxiliary exponent $`\gamma`$ can be much larger than $`s`$. If an auxiliary test and an ordinary test coexist we take $`\beta\le\gamma/1000`$, $`s<\gamma/1000`$ and use the shorter-scale argument below with $`\beta`$ sufficiently small even after division of its exponent by $`1-\gamma`$. Use the standard subpower label and divisor bounds, energies $`\le N^3H^{-\kappa}`$ and $`P^{-5}\le\mu\le1`$ of the earlier chapters.

We use either of two ranges, with $`\lambda=\lim\log_H P`$ and $`\nu=\lim\log_H N`$ along subsequences.

* Original range. Here $`P^{.99}\le H\le P,\ N\ge P^{3-\Delta},\ H/P\le h\le H`$ and $`3-\Delta\le\nu\le 4.1`$. A window of exponent $`\sigma>0`$ is present, the largest one. We require $`\Delta,\epsilon,\eta`$ sufficiently small, in particular less than $`\sigma^3/100`$, and $`\epsilon<\kappa/200,\ \eta<\min(\kappa/2000,\epsilon/20)`$. Use $`\epsilon`$ small enough for any uses of [Single](single.md) below.
* Shorter range. Write $`0<\tau_0<.001`$, $`1+\tau_0\le\lambda\le1.05`$, and take the parameters in [Single (1)](single.md#1-statement) with $`\tau=\tau_0`$, $`\nu\le5`$. There is just an ordinary test.

All constants can be chosen uniformly over compact exponent ranges with the indicated strict margins. We use the smallness requirements in [Signed](signed.md), in particular taking the large window exponents and $`\tau_0`$ sufficiently small absolutely.

## 1. Linear decomposition

Use the common disjoint arcs $`q\max(1,|u|)\le H^{2.05}`$ at $`\theta=a/q+u/(NH^2)`$. Disjointness follows from $`2H^{4.1}<NH^2`$ eventually. As before $`u'=hu/(QH)`$ and $`U\asymp\max(1,|u'|)`$. Use $`1\le Q\lesssim H`$. In the weighted multiplier sum $`B`$, write $`P_0`$ for the product of the one or two primes selected in a summand. On the common arcs put

```math
Z=\text{terms with } q\mid P_0 v
  \quad\text{on } |u'|\le H^\eta.
```

Use zero elsewhere. Put $`R=B-Z`$. We will split $`R=G+L_0`$. All these operations are linear on the individual prime summands, including their signs. No choices depend on the amplitudes of the sums.

Let $`\mu_d`$ count the labels divisible by $`d`$ in this role divided by $`N`$. The standard pointwise and square bounds, with $`\mathcal I`$ denoting integration against $`NH^2\,d\theta`$, are

```math
\begin{gathered}
|Z|\lesssim b_q/Q,\qquad
b_q=\sum_{P_0}\frac{\mu_{q/(q,P_0)}}{P_0},\qquad
\sum_q b_q\lesssim\mu,\qquad b_q\lesssim\min(\mu,h/q),\\
\mathcal I(|B|^2+|Z|^2)\lesssim\mu H^{1+\eta}/Q.
\end{gathered} \tag{1}
```

Indeed the duration at fixed numerator is $`O(H^{1+\eta}Q/h)`$, and $`\sum q b_q^2\lesssim h\mu`$. For the divisor sum on $`b_q`$ first fix $`P_0`$ and count divisors of $`P_0 v`$, then use $`\sum_{P_0}1/P_0\lesssim1`$. For its pointwise bound by $`h/q`$ first fix the subpower many choices of $`(q,P_0)`$. The square of $`B`$ uses only divisor counting for the nonzero products and Parseval.

On a common arc separate out divisor primes as in Signed. At the actual decomposition without any extra multiplier restrictions take $`D_0=(q,P_0)`$, the product of the specified primes. For each such choice split $`R`$ by

```math
k=(v,q/D_0),\qquad q=kdr,\quad D_0\mid d,
```

where $`r`$ is exact conductor on the unit numerator, including now $`r=1`$ at every offset. Keep or discard the **entire** component on a given $`k,r,D_0`$ including all projector divisors. Until the end of this chapter the bounds on smooth real cutoffs or level exponents never enter the definition.

Take $`L_0`$ to consist of the following components. If an auxiliary prime test is used, keep only the terms where its prime divides $`q`$. Impose

```math
\begin{gathered}
Q\le H^{3s},\qquad \mu_k\ge H^{-4s},\qquad
H^{-4s}\le h/k\le H^{14s},\\
r\max(1,|u'|)\le H^{5s},\qquad
H^{1-4s}\le Qd\le H^{1+4s}.
\end{gathered} \tag{2}
```

Set $`L_0=0`$ off the common arcs. Each component has absolute value $`\lesssim\mu_k/(Qd)`$, by the multiplier count in [the conductor formula](../speed-energy/projection.md#2-a-projected-kernel), also for $`r=1`$. On the central strip the subtraction removes exactly a whole component when $`q/D_0=k`$. There are at most subpower many components at any point. Therefore

```math
\begin{gathered}
|L_0|\lesssim H^{-1+4s},\\
\operatorname{supp}(L_0)\subseteq
  \left\{q\asymp hH\,H^{O(s)},\quad |u|\le (H/h)H^{8s},
  \quad k\mid q\text{ for some }k\text{ satisfying (2)}\right\}.
\end{gathered} \tag{3}
```

Here and below the comparison to $`hH`$ in (3) allows a factor $`H^{30s}`$ either way. There are $`\lesssim H^{4s}`$ choices of $`k`$, so the total normalized measure there is at most $`H^{3+100s+o(1)}`$. Indeed $`q/k=dr\le H^{1+9s}`$ and we sum over at most $`q`$ numerators for each denominator. Also $`\mu\ge H^{-4s}`$ on any such nonempty selection.

**Conclusion.** The remainder $`G`$ satisfies

```math
\mathcal I(|G|^3)\ll \mu H^{-c} \tag{4}
```

for some fixed $`c>0`$, off a set of sign choices of probability smaller than every fixed inverse power. The exceptional sets can always be unioned over polynomially many choices of lists and smooth tests by increasing the precision in Signed §2.

## 2. A local test

On any family in Signed §1, consider the noncentral projections of the same problem. This means that for every specified $`D_0`$ we remove $`q/D_0\mid v`$ on $`|u'|\le H^\eta`$. When extra multiplier restrictions are used for a graph, inclusion-exclusion can increase $`D_0`$, always keeping $`D_0\mid q`$. At a sample of level $`\gtrsim\delta=H^{-p_B+o(1)}`$ on total measure $`\gtrsim\mu\delta^{-3}`$ as in Signed, any tested projected term giving this lower bound must satisfy (2) provided $`Q\le H^{3s}`$, and must have its auxiliary prime specified if present. Indeed by Signed it has $`j>1-s`$, $`C\le3s`$, $`[h/k]\in[-s,11s]`$ and first norm $`\gtrsim H^{-s}`$, where brackets denote limiting exponents. Also $`[a']\le2s`$ for the projector divisor $`a'`$, so $`L=Ha'/(Qd)\gg1`$ gives $`j\le1+2s`$. Consequently it is at a common arc by (3), taking $`s`$ sufficiently small. This statement includes the increased $`D_0`$ from the graph, where (2) is only a numerical consequence and need not identify an actual component in the earlier decomposition.

There is one remaining term to check, the constant projection when $`|u'|\le H^\eta`$. Let $`r=1`$ and $`d=D_0 d_0`$ here. The case $`d_0=1`$ has already been removed. Write $`\beta'`$ for the exponent of the ordinary test if still active and zero otherwise, and $`b`$ analogously for the auxiliary one. By the smooth decay and divisor estimates in [the constant projection](../speed-energy/scales.md#1-the-constant-projection) we have

```math
|R_0|\lesssim\frac{\mu_k}{Qd}H^{-b/2},\qquad
Qd\gtrsim H^{1-\beta'-b-2\eta} \tag{5}
```

up to negligible error in the first inequality, or negligible size if the second fails. Indeed for fixed remaining primes of product $`P_1`$ the rational phase at the changed multiplier has denominator exactly $`d_0`$, since the remaining primes are coprime to $`q`$. The smooth length is $`H/(Q D_0 P_1)`$ and the scaled shift is at most $`H^\eta`$. The average over units preserves the unchanged weight for the Ramanujan sum after the unit permutation by $`P_1`$. Divisor counting gives $`\lesssim\mu_k/(Qd P_1)`$ per choice. Summing the ordinary primes and using (1) of Signed for the auxiliary one gives (5).

Suppose this term reaches the required level. With $`z=[Q]`$, $`j=[Qd]`$, $`t=[h/k]`$, $`v_0=-[\mu_k]`$, we have $`v_0\ge\max(0,-t)`$. On dyadic ranges the cubic upper bound from (5), the $`kd`$ choices of numerator, the duration $`O(H^{1+\eta}Q/h)`$ and $`\sum_k\mu_k\lesssim\mu`$ gives

```math
0\le1+\eta-z-j-t-2v_0-3b/2,\qquad
z+t+2v_0\le3\eta+\beta'-b/2. \tag{6}
```

In particular the auxiliary test cannot remain active, taking $`\eta`$ sufficiently small compared with any positive $`\gamma`$. As $`\eta,\beta'\ll s^2`$, (6) gives all numerical conditions of (2), in particular $`z<s`$.

## 3. An unsaved level of $`R`$

Suppose $`|R|\asymp\delta`$ on a set $`E`$ of normalized measure $`\gtrsim\mu\delta^{-3}`$. Only fixed polynomial scales need be tested, since the total normalized measure is polynomial and $`\mu\ge P^{-5}`$. By (1) we have $`0\le p_B\le 1-z+\eta`$. We show that, after retaining a subset of the same lower size up to subpowers,

```math
p_B\ge1-2s,\qquad
\theta\ \text{lies in the sector (3) with } Q\le H^{3s}. \tag{7}
```

First suppose we are on a common arc with $`|u'|\le H^\eta`$ and $`b_q/Q\gtrsim\delta`$ on such a subset. Use the actual common fraction. We have $`q\lesssim hH^{p_B}/Q`$, $`U\lesssim H^\eta`$, and at most $`H^{p_B+o(1)}/Q`$ choices for $`q`$ by (1). Thus case 3 of Signed holds with slack $`O(\eta)`$, since $`p_B\le1+\eta`$. On this family $`R`$ is exactly the collection of noncentral projections in §2 with the original $`D_0`$ values. A contributing component exists by divisor counting. The local test gives $`j>1-s`$ for a nonconstant or high-offset component, and similarly by (6) for the other component. Since the term is $`\lesssim1/(Qd)`$, this gives $`p_B\ge1-s`$. Thus $`z\le s+\eta`$, so all conditions in (2) and the assertion (7) follow.

We may now work on $`E`$ where $`|B|\asymp\delta`$, the central envelope being negligible relative to $`\delta`$. This uses a partition at a subpower fraction of $`\delta`$, keeping a subset of comparable size. The global square bound for $`B`$ gives $`p_B\le1-z`$ without $`\eta`$.

For any assigned fraction from a family in Signed §1, with no extra restriction on the multiplier, its local central contribution cannot reach the selected level. Indeed that would imply $`q\lesssim hH^{p_B}/Q`$ and $`q|u|\lesssim H^{1+p_B+\eta}`$ by (1), so it is a common arc and its contribution is exactly the one just excluded. Thus §2 gives (7) on every such family, by the same calculation as above.

## 4. Rational assignment on ordinary levels

We recall the graph argument in sufficient detail to specify its range here. In the shorter range it is [Single §§2–4](single.md#2-local-arcs-and-graph-parameters). In the original range we first treat

```math
\alpha=1-p_B\ge \sigma^2.
```

Use the same argument with $`\tau=0`$ in place of $`\tau_0`$, and $`\nu\ge 3-\Delta`$. In both ranges use the symbols $`p,b,w,j,\rho,z,k,S,d,v_*`$ of Single only in this section. In particular here $`p=p_B`$, $`j`$ is the path length, and $`b`$ is the exponent of the left divisor. These arguments allow arbitrary subpower coefficients on the multipliers: the graph sees the ordinary label Fourier sum $`F`$ before multiplying by the coefficients, with the selected multipliers at full density in exponent up to the costs explicitly included in its dyadic selection. The degree and inner level estimates of [Two passes](../below-four/paths.md) use just upper bounds on the coefficients through the triangle inequality. In both passes $`p`$ is the original level exponent.

Use the low assignment first, with

```math
q U\le hH^{2+\tau}P^\epsilon/Q,\qquad
q^2 U\le NhP^{-4\epsilon}.
```

Here and below $`\tau`$ denotes $`\tau_0`$ or zero as applicable. The low conclusion was proved at the end of §3. On the complement use the two graphs with the same lengths as in Single.

We detail the changes for $`\tau=0`$. The first row of Single (4) has last entry at most $`4+p`$ because $`w\le1-z-b`$. All other entries there give $`jw+d<v_*`$ directly, since $`\nu\ge3-\Delta`$, $`\Delta<\alpha`$. This is precisely $`S>3jw-v_*+b`$, enough to discard rank three. The recovery needs $`X/Z=o(1)`$ in [Sparse §2](../sparse-paths/paths.md#2-endpoint-counts), where $`X`$ has exponent $`jw`$ and $`Z`$ has exponent $`v_*-b`$. That comparison follows from $`jw\le2`$, $`\rho\le1.05`$ and $`b+z\le1`$.

One modification to [the slope count](../sparse-paths/paths.md#3-the-rank-and-the-length) is important, because $`X^2/Z=o(1)`$ need not hold. For a fixed slope $`A/V`$, the fractions $`n/V`$ in a retained triple are confined to an interval of length $`O_j(1/Z)`$ and have denominators $`O_j(X)`$. Thus at most $`O_j(1+X^2/Z)`$ different values occur, each with subpower multiplicity by the bound on $`(A,V,n)`$. This is negligible at the retained triple threshold $`H^{S-o(1)}`$ because $`S>0`$ and $`S>3jw-v_*+b`$. Hence any retained terminal has at least two slopes. In rank two the points $`(A/V,n/V)`$ are collinear, so now each slope determines $`n/V`$ uniquely. This gives the original subpower multiplicity, without losing a power in the determinant estimate.

In [Single §3](single.md#3-which-assignments-need-to-agree), for $`j=2`$ use

```math
g_0\le p-b+\Delta+\lambda\epsilon,\qquad
k+v_*-2(d+b+g_0)\ge\alpha-3\Delta-2\lambda\epsilon>0.
```

For $`j=3`$ the determinant loss $`\chi`$ vanishes as before. For $`j\ge4`$ use $`3b-\nu\le3p-\nu<0`$ so again $`\chi=0`$. The weighted collision gaps are positive since the last one for $`j\ge4`$ is at least $`\nu-3p`$. These strict gaps suffice for the two passes, replacing $`\tau/2`$ in Single (5) by any sufficiently small common positive margin. All whole-cell bounds have the same room from $`P^\epsilon`$. Thus the exact-divisor selection there yields either its (7) or (8), which meet respectively cases 3 and 2 of Signed. In the shorter range use those equations directly.

When the selected multiplier has extra divisibility restrictions, the near-zero terms with $`q/D_0\mid v`$ can now differ from the original central contribution. Their bound is

```math
\lesssim h/(Qq)
  \lesssim\sqrt{h P^{4\epsilon} H^\eta/N}
```

by exclusion of the low case. This is negligible compared with $`\delta`$, since $`\alpha\ge \sigma^2`$ and $`\eta,\epsilon,\Delta`$ are sufficiently small in the original range, or by Single §5 in the shorter one. Thus the numerical conclusion of §2 applies to the retained level and gives (7). In particular the fraction assigned by either graph at a point of this final selection is a common center.

## 5. The many-prime assignment

It remains to establish the analog of (7) in the original range when $`0\le\alpha<\sigma^2`$. In this case we allow $`p_B\ge1-5s`$ in (7). The large window has exponent $`\sigma`$, with $`D=H^{\sigma+o(1)}`$. Apply [the prime graph](prime.md). Its proof is unchanged with the additional sign on that window and an optional smaller ordinary window in the inner sums $`A_{d/D}`$: the latter weight is independent of $`d`$ since the windows are disjoint. All its coefficients are subpower, so the two right-end square estimates including the derivative still hold. If we obtain (4) of that proof, its first exponent gives

```math
\sum_q qU\lesssim hH^{1+p_B+3\sigma}/Q,
```

since the path length is $`\lceil7/(4\sigma)\rceil`$. This is the family of case 3 of Signed. Use §3 at the assigned fractions, with no extra restriction on the multiplier.

In the other case there is at each point of the retained set a single prime $`\pi`$ contributing at least $`\delta`$ up to subpowers. Put $`X=H/D`$. The corresponding sum before multiplication by $`1/D`$ has scale $`X`$ and test $`\psi((\pi/D)\,\cdot)`$ at angle $`\pi\theta`$. The shorter range applies with $`\tau_0=\sigma/(1-\sigma)`$ as in [Single §7](single.md#7-a-single-prime-at-one-angle). Here choose $`\epsilon,\eta`$ sufficiently small for all uses and $`\sigma`$ small enough for $`\tau_0<.001`$. Use the already established shorter conclusion (4) below with its own short part of tolerance $`s`$ if the smaller window is present. Otherwise use Single §7, without any short part. In either case the cubed maximum of the good remainders divided by $`D`$ costs $`\ll\mu H^{-c}`$: sum their cubes using Haar invariance and $`H^2/D^3=X^2/D`$.
A shorter central term lifts from a denominator $`q'`$ at $`\pi\theta`$ to $`q=q'`$ or $`q=\pi q'`$ at $`\theta`$. In the shorter common arcs, the original offset $`u`$ is $`D^2/\pi`$ times the shorter one. Thus

```math
q\max(1,|u|)\ll D^2 X^{2.05}=o(H^{2.05}).
```

For the smooth shorter central term use instead $`q'\le hX P^\epsilon/Q`$, so $`q\le 2hH P^\epsilon/Q`$ and $`q|u|\le 2H^2P^\epsilon X^{\eta'}`$ where $`\eta'`$ is the shorter cutoff. Take $`\eta'<\eta/2`$ in both cases. The divisor condition always implies $`q\mid P_0v`$ on the original central strip. Thus the positive envelope of §3 applies if any such term reaches $`\delta`$ up to subpowers after division by $`D`$.

It remains to consider the shorter part of type $`L_0`$ when both windows are present. Here $`\sigma=\gamma`$ and we require $`s<\gamma/1000`$. For the lift $`q=\pi q'`$ we have the sector (3) and $`Q\le H^{3s}`$ directly. Indeed $`q/(hH)=(\pi/D)q'/(hX)`$, $`k`$ does not change, and $`|u|\le (H/h)X^{8s}`$. The pointwise bound gives $`p_B\ge 1-4s`$ in limiting exponents.
For the other lift $`q=q'`$ one must have $`\pi\nmid q'`$. At most one of the $`\pi`$ preimages of a given angle near the shorter fraction has this reduced denominator. Thus in integrating the cube of the maximum by summing cubes, each such preimage costs the additional factor $`1/\pi`$. By (3) and the measure bound there the total cost is at most

```math
H^{112s+o(1)}/D=o(\mu H^{-\gamma/2})
```

since the shorter part occurs only for $`\mu\ge X^{-4s}`$. This completes (7) with the indicated relaxation.

## 6. The good remainder

First use the following argument in the shorter range, where §§3–4 suffice. Then use §5 and repeat it in the original range.

Suppose $`|G|\asymp\delta`$ on a set of normalized measure $`\gtrsim\mu\delta^{-3}`$. If $`|L_0|\le\delta/4`$ after adjusting the dyadic lower endpoint to $`\delta`$, the conclusion (7) on $`R`$ places the level on (3) with $`Q\le H^{3s}`$ and $`p_B\ge1-5s`$, after selection. If $`|L_0|>\delta/4`$ use (2)–(3) directly, with the same result. In both cases the measure bound and $`\mu\ge H^{-4s}`$ give $`p_B\le1+40s`$. The whole sector (3) meets case 3 of Signed with slack $`300s`$. Indeed $`qU\lesssim hH^{1+38s}`$ and there are $`\lesssim H^{1+48s}`$ possible denominators by counting $`k`$ and $`q/k`$.

Now some component of $`G`$ reaches this level up to subpowers over a subset with the required measure, since all these points lie on common arcs. By the local test of §2 it belongs to $`L_0`$. This contradicts the definition of $`G`$ and proves (4). The selection argument gives a fixed power by contradiction along a sequence with loss tending to zero in the exponent. All estimates used for signs hold simultaneously as in Signed §2, with the lists of primes and of labels fixed before drawing the signs.
