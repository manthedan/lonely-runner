# Several primes in one multiplier

[Main results and proof index](README.md)

The background is [Prime window](../prime-window/README.md). This chapter records the changes needed for up to nine **ordinary** prime tests on one multiplier. The energy exponent is fixed before choosing the primes. In particular there will be no need for any signed test or subtraction in this argument.

## 1. Single-role estimate

Use the labels, coefficients and test function of [the individual estimate](../prime-window/single.md#1-statement). We write $`P_0`$ for its height parameter. Fix $`0<\kappa<.01`$ and a finite $`C_0\ge5`$. Use scales

```math
\begin{gathered}
P_0^{.99}\le H\le P_0,\qquad H/P_0\le h\le H,\qquad
P_0^{3-\delta}\le N\le H^{C_0},\\
|V|\le N\mu,\quad P_0^{-5}\le\mu\le1,\quad
V\subset (Nh/2,Nh],\qquad E(V)\le N^3 H^{-\kappa}.
\end{gathered}
```

Write $`M=H/Q`$, $`1\le Q\le H`$, and

```math
B(\theta)=\frac1{NH}\sum_{v\in V} f(v)
\sum_{m\ge1}\psi(m/M)e(\pm mv\theta)
\prod_{j=1}^a\sum_{\pi\in\mathcal D_j,\ \pi\mid m}1,
```

where $`e(z)=\exp(2\pi i z)`$ and $`1\le a\le9`$. Use mutually disjoint lists $`\mathcal D_j`$ of primes. They may have comparable sizes and lie in the same dyadic interval. Each list consists of the primes in an interval in $`[D_j,2D_j]`$, possibly restricted to a residue class modulo a subpower integer, and omitting up to $`O(D_j H^{-c_0})`$ further primes for fixed $`c_0>0`$.

Take all exponents $`\log_H D_j`$ in a fixed compact subinterval of $`(0,\beta_*)`$. Choose $`\beta_*`$ sufficiently small given $`\kappa,C_0`$. Choose $`\delta>0`$ sufficiently small given this interval and take real and angular tolerances $`\eta,\epsilon`$ as in [Decomposition](../prime-window/decomposition.md). On reduced common arcs

```math
\theta=c/q+u/(NH^2),\qquad q\max(1,|u|)\le H^{2.05},
```

let $`Z`$ retain precisely the terms of $`B`$ with $`|u'|=|hu/(QH)|\le H^\eta`$ and

```math
q\mid v\prod_{j=1}^a\pi_j
```

when expanding into individual prime choices. Put $`Z=0`$ elsewhere.

**Claim.** For some $`c>0`$, uniformly in this setting,

```math
NH^2\int_{\mathbb R/\mathbb Z}|B-Z|^3\ll\mu H^{-c}. \tag{1}
```

We check the changes to the proof of Decomposition. In all estimates $`\lesssim`$ allows factors $`H^{o(1)}`$. Work along subsequences with limiting exponents in base $`H`$ whenever required. All polynomial bounds continue to hold since $`C_0`$ is fixed.

## 2. The projected operator

At any denominator $`q`$, separate choices of primes dividing $`q`$ in each list. These choices have subpower multiplicity. In a term where the chosen primes dividing $`q`$ have product $`D_0`$, use this product in the projection with $`k=(v,q/D_0)`$. Additional divisors of $`q`$ are handled by least common multiples exactly as in [Signed §1](../prime-window/signed.md#1-parameters-and-variants). The projection changes multipliers only by divisors of powers of $`q`$, preserving divisibility at every remaining prime.

Write $`D`$ for the product of the remaining $`D_j`$, and $`\beta=\lim\log_H D`$. In [the operator estimates](../prime-window/operator.md) replace $`\pi`$ by $`d`$, the product of one prime from each remaining list. Then $`D\le d\le512D`$, all these integers are coprime to the conductor $`r`$, and each occurs just once by disjointness. Both smooth square estimates hold with this $`D`$. Indeed in the pair of congruence lattices impose $`d\mid x`$ and $`d'\mid y`$. The area terms still cancel since $`(dd',r)=1`$. At norm $`X`$ the count of nonaxial minima remains

```math
\lesssim\min(D^2,X/\lambda+X^2/(rU)),
```

where $`\lambda`$ is the original lattice minimum, since each vector has only subpower many divisor choices. Axial minima still have norm $`\gg DrU`$. The coarse square and character bounds follow as before by dividing the individual length by $`d`$ and using $`\sum 1/d\lesssim1`$. The positive kernel construction, its constant coefficient bound, and the bounds on its factored coefficients use only this reciprocal estimate and divisor multiplicities.

When the length $`L`$ has exponent $`\ell>2\beta`$ and $`\beta>0`$, the pointwise bound of [Operator (3)](../prime-window/operator.md#2-pointwise-and-positive-bounds) still forces $`\|\theta\|\lesssim 1/L`$ at any level of subpower size. Indeed the relevant fractions with denominators $`d`$ are separated by $`\gg D^{-2}`$ when distinct. Every nonintegral one has reduced denominator containing some prime from one of the lists, so even all products giving that fraction together have reciprocal sum at most a subpower times the inverse of that prime. This is a fixed power saving. The estimate with no remaining primes is the original smooth bound.

The short-interval localization in [Projected §7](../prime-window/projected.md#7-consequences-on-a-short-interval) also holds. We need that a subpower lower bound on the normalized kernel at phase $`\theta`$ forces $`\|b\theta\|\lesssim 1/L`$ for some $`1\le b\lesssim1`$. With two or more active lists split off one prime and group the rest with the remaining multiplier. This gives a bilinear sum as in [Localization (3)](../prime-window/localization.md#1-two-elementary-sums), with both lengths of positive exponent and coefficients bounded by divisors. The proof there applies directly. For one active list the same proof works when $`\ell>\beta`$. In the last case $`\ell=\beta`$ there are subpower many co-multipliers. Fix one such $`m'`$ producing a prime sum at phase $`m'\theta`$ at subpower relative level, using partial summation as in [Localization §2](../prime-window/localization.md#2-when-ld-is-subpower). The omitted primes cost a power. Expand the residue restriction of modulus $`l_0=H^{o(1)}`$ by additive characters. One ordinary prime sum at $`m'\theta+t/l_0`$ has subpower relative size. Localization there gives

```math
\|b_0(m'\theta+t/l_0)\|\lesssim1/D,\qquad 1\le b_0\lesssim1.
```

Use $`b=b_0m'l_0`$. Removing primes dividing $`q`$ from a list has the same negligible cost as the omissions.

## 3. Ruling out the short components

Choose a fixed tolerance $`s<\kappa/1000`$. Require $`9\beta_*`$ sufficiently small given $`s`$, even after the change of scale in §4 below. The projected conclusion of [Signed §1](../prime-window/signed.md#1-parameters-and-variants) holds with no auxiliary test and with ordinary exponent at the chosen index equal to $`\beta`$ of §2. Indeed the no-loss calculation uses the estimates of §2 in [Projected §3](../prime-window/projected.md#3-where-there-is-no-loss), followed by the same short-interval localization for the zero level exponent. The proof is unchanged when no list remains, as in Signed §3. The overlap argument in Signed §4 divides by the product of all remaining primes, at exponent cost tending to zero with $`\beta_*`$. Its positive-kernel step is precisely the one covered in §2 above. All upper bounds on coefficients on the remaining paths are subpower.

For clarity the upper cutoffs $`4.1,5`$ on $`\nu=\lim\log_H N`$ in these references may be replaced by any fixed larger constant here. At $`\nu>4.1`$ the overlap alternative in [Projected §2](../prime-window/projected.md#2-simultaneous-norm-estimates) is absent since

```math
(4-\nu+4\lambda\epsilon)/2+\delta_1-\alpha-j<0
```

for the sufficiently small tolerances there. Here $`\lambda=\lim\log_H P_0`$ and $`\delta_1`$ is the slack from Signed, so $`\alpha\ge-\delta_1`$. The simultaneous separation estimates improve with increasing $`N`$. No upper cutoff on $`\nu`$ enters the no-loss inequalities. All divisor and mesh estimates require only polynomial bounds.

Consequently on every rational family in Signed §1 the noncentral contributions cannot attain a level $`\gtrsim H^{-p+o(1)}`$ on normalized measure $`\gtrsim \mu H^{3p}`$ in the selected sense of that chapter. Here as there powers may equivalently use an actual dyadic amplitude with exponent $`-p`$. In fact [Decomposition §2](../prime-window/decomposition.md#2-a-local-test) would imply

```math
\mu_k\ge H^{-4s},\qquad h/k\le H^{14s}
```

up to subpowers at some projected label divisor $`k`$. The low-offset constants there satisfy the same assertion since smooth summation after fixing the product of remaining primes gives its (5) with $`b=0`$ and $`\beta'=\beta`$. But dividing the multiples of $`k`$ by $`k`$ and applying Cauchy on sums gives

```math
\mu_k^4\ll (h/k)\,H^{-\kappa},
```

a contradiction. Thus even the short part in that chapter is absent.

## 4. The graph assignment and the shorter scale

The decomposition into common arcs, the bounds of [Decomposition (1)](../prime-window/decomposition.md#1-linear-decomposition) and the envelope argument of §3 there use only divisor bounds and reciprocal sums at the selected products. At any failure of (1) we can therefore select a level of $`B`$ off its central envelope as in that proof, with $`p\le1-\log_H Q+o(1)`$. An assignment on any family of Signed §1 is already impossible by §3 above. We explain how to obtain it.

Let $`\sigma`$ be the largest original prime exponent of this role, positive since at least one list was present. For $`1-p\ge\sigma^2`$ the two passes of [Decomposition §4](../prime-window/decomposition.md#4-rational-assignment-on-ordinary-levels) give the required rational assignment. They apply to arbitrary subpower multiplier coefficients. The path inequalities use lower bounds on $`\nu`$ only.

For $`1-p<\sigma^2`$ use the list of exponent $`\sigma`$ as the graph labels in [Decomposition §5](../prime-window/decomposition.md#5-the-many-prime-assignment). The inner sums have the remaining lists as weights since they are disjoint from this first one. They have the same right-end square and derivative estimates by divisor counting. Thus either we have the required assignment or a single prime witnesses the level at each chosen angle.

In the latter case use the shorter scale $`X=H/D_j`$, where $`j`$ is this first list. The range of [Single §1](../prime-window/single.md#1-statement) holds with $`\tau=\sigma/(1-\sigma)`$ by the same calculation as in Decomposition. Indeed the new height and size exponents are $`\lambda/(1-\sigma)`$ and $`\nu/(1-\sigma)`$, with $`\nu\ge(3-\delta)\lambda`$, and $`\delta<\sigma^3/100`$. For a nonempty term $`Q\ll X`$. If no list remains, use Single. With remaining lists use the shorter-range proof of Decomposition, namely the projected estimates, central envelope and two passes alone, with §2 and §3 above. To ensure an actual bounded-constant upper bound on $`h`$, in both shorter applications we may take $`\tau=\sigma/(1-\sigma)+a_0`$, $`a_0=\sigma/10^5`$, with height parameter $`P_0 X^{2a_0}`$. The margin in the lower bound on $`\nu/(1-\sigma)`$ in Single (1) is at least

```math
\frac{\lambda-1+.01\sigma-\delta\lambda}{1-\sigma}
  -4.99a_0>0.
```

The new height exponent belongs to $`[1+\tau,1.05]`$ and the energy bound with $`X`$ holds with the original $`\kappa`$. Use $`\epsilon,\eta`$ sufficiently small in each application.

Once again there are no short components. Summing over the single-prime witnesses costs only a bounded factor in the cubed maximum estimate by $`H^2/D_j^3=X^2/D_j`$. A shorter center lifts to a common arc as in Decomposition §5, taking the shorter strip exponent less than $`\eta/2`$. It would supply the excluded central envelope. This rules out the last alternative and proves (1).
