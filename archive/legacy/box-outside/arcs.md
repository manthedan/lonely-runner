# Rational vectors and physical times

[Theorem](README.md) · [Exceptional set](cells.md) · [Nonzero offsets](offsets.md)

Use the full expression (12) of [Transfer §4](transfer.md#4-two-forms-of-the-sum) at $`M=h/d`$ on the exceptional set of (13). We have $`1\ll M\le H`$. Constants in a subpower comparison may depend on the fixed tensor. Fix a small constant $`\tau>0`$, to be chosen in [the remaining integral](remainder.md). Use the following arcs with the least positive denominator of the displayed rational vector:

```math
s u=\frac{a}{q}+\frac{\Delta}{M L}\pmod{\mathbb Z^2},\qquad
(a_1,a_2,q)=1,\qquad q(1+|\Delta|)\le M H^{-\tau}. \tag{17}
```

The vector $`a`$ here is local to the arcs. Divisions by $`L`$ are coordinatewise. Different reduced rational vectors give disjoint arcs by spacing. Indeed a difference in one coordinate would have size at least $`1/(q q')`$ against a bound $`O(H^{-\tau}(1/q+1/q')/L_{\min})`$ with $`q,q'\le H`$.

## 1. An envelope for any third selection

For $`q\asymp Q,\ 1+|\Delta|\asymp R`$ put $`A=M/(QR)`$. We have

```math
|G_3(u;M)|\lesssim A\quad\text{on (17)},\qquad
|G_3(u;M)|\ll H^{2\tau}\quad\text{elsewhere}. \tag{18}
```

To see this, apply Poisson summation to the smooth harmonic test at each label. Up to a subpower factor and arbitrarily small tails the absolute value is bounded by the sum over the labels of

```math
\frac M N \sum_{n\in\mathbb Z}
(1+M^2(w_3 u-n)^2)^{-J}
```

for any fixed large $`J`$, with $`w_3=e_3 s\cdot j_z`$. Enlarge the sum to all integer indices in a box of side lengths $`H^{o(1)} L_i`$ containing the distinct $`e_3 j_z`$. Use a nonnegative smooth majorant of the horizontal box with those scales. Expand the periodization in the last display, then use Poisson on the horizontal indices. This gives an upper bound, for each fixed large $`J'`$, of

```math
\lesssim \sum_{m\in\mathbb Z}
(1+|m|/M)^{-J'}(1+\|L(msu)\|)^{-J'}
```

where the norm in this count is the minimum of the weighted max norm over integer translates. Both transforms satisfy these decay estimates by integration by parts.

For any fixed $`0<\beta<\min(\tau/5,\epsilon/5)`$ it suffices to count $`|m|\le M H^\beta`$ with $`\|L(msu)\|\le H^\beta`$, choosing $`J'`$ large enough. On (17) these require $`q\mid m`$ by $`qR\ll M H^{-\tau}`$ and $`L_{\min}\ge H^{1+\epsilon}`$. The error term $`m\Delta/(ML)`$ is less than half a period in each coordinate, so also $`|m|\ll M H^\beta/R`$. This gives $`O(1+A H^\beta)`$ possibilities. Letting $`\beta`$ decrease gives the first bound.

Anywhere on the circle all nonzero contacts in this count reduce to the same rational vector. Indeed, for two indices the difference of their rational vectors, multiplied by both indices, has size $`O(M H^{2\beta}/L_{\min})=o(1)`$ modulo the corresponding integer lifts, and is integral. If there are $`J_0`$ nonzero contacts, their largest absolute index is $`\gg qJ_0`$ for the resulting denominator $`q`$. Using it to define $`\Delta`$ gives $`q(1+|\Delta|)\ll M H^\beta/J_0`$. Thus off (17) the number is $`O(1+H^{\tau+\beta})`$, proving (18).

## 2. The offset and its zero value

Write

```math
K=(s_2,-s_1),\qquad \sigma_i=K_i/(H L_i),\qquad
k=\frac{qH}{M}\sigma\cdot\Delta\in\mathbb Z.
```

Indeed $`k\equiv-K\cdot a\bmod q`$ by applying $`K`$ in (17). We have $`|\sigma|\asymp1`$. When $`k=0`$, the perturbation is parallel to $`s`$, so by primitivity (17) comes from

```math
u=\frac{b_0}q+\frac v{NH M},\qquad
(b_0,q)=1,\qquad 1+|v|\asymp1+|\Delta|.
```

Conversely all such rational times with $`q(1+|v|)`$ sufficiently small compared with $`M H^{-\tau}`$ lie in (17) with zero offset. For these statements the comparison constants depend only on the fixed constants of the winding.

Compute this contribution at a fixed label triple satisfying (10), before any sign expansion. Write $`\phi_i(t)=\psi_i(B_i e_i t)`$, and use the Fourier transform with negative sign in the exponent. By Poisson summation,

```math
\sum_j\phi_i(j/M)e(j w_i u)
  =1_{\{q\mid w_i\}} M\,
\widehat\phi_i\left(-v\frac{w_i}{NH}\right)+O_J(H^{-J}) \tag{19}
```

for every fixed $`J`$. Indeed a nonzero distance from the rational phase to an integer is at least $`1/q`$, while the perturbation has size $`\lesssim |v|/M\ll H^{-\tau+o(1)}/q`$. The transform has arbitrary rapid decay up to subpowers, and $`M/q\gg H^\tau`$. The main term divided by $`M`$ decays rapidly in $`v`$ up to subpowers since $`w_i\asymp_*NH`$. Thus only $`q`$ dividing all three $`w_i`$ matter. Their common gcd is subpower, since $`(w_1,w_2)\mid q_3 e_1 e_2 D'`$.

For the integral normalized by $`N/M`$ in (12), before the outside coefficient $`\alpha_\ell/d`$, (19) gives cost $`\lesssim M/H`$. Indeed the factor from the real integral including the three sums is $`(N/M)M^3/(NH M)=M/H`$. There are only $`\sum_{q\mid (w_1,w_2,w_3)}\varphi(q)=(w_1,w_2,w_3)`$ fractions in use, and $`0\le E_d\le1`$. The normalization of the label sums costs at most a subpower. Hence the terms $`\ell>1`$ contribute a power error, by summing $`\lesssim1/d^2`$ over $`d\ge H^{1/10-o(1)}`$ for subpower many $`a`$ from the divisor expansion.

For $`\ell=1`$ we have $`e_i=d=1,\ M=h`$ and $`(w_1,w_2,w_3)=q_3g'`$. At every one of these fractions, the entire range $`|v|\le H^{\lambda/2}`$ is in both (17) and the first part of (14) when $`\tau<1/4`$. Thus $`E_1=1`$ there. Extend the main term to the full real integral at arbitrary power accuracy. At fixed labels, before the label weights and the normalization $`N^{-3}`$, this gives

```math
q_3\int_{\mathbb R}\prod_i
\widehat\phi_i(-v w_i/(NH))\,dv, \tag{20}
```

since $`q_3g' h/H=q_3`$. We evaluate (20) in [Completion](finish.md).

All the [nonzero offsets](offsets.md) together give a power error by the first-label exclusion.
