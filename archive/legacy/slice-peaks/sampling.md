# Sampling at the step of the progression

[Main results](README.md#2-results) · [Square estimate](square.md)

Assume (1). The central term already satisfies (2) on its own. Indeed put $`\mu_q=N^{-1}\#\{v\in V:q\mid v\}`$. When $`\mu_q>0`$, $`(g,q)\mid b`$ and the solutions of $`q\mid b+g x`$ lie in a class modulo $`q/(g,q)`$. Thus for the denominators in use

```math
q\mu_q\lesssim (g,b)+q/N
  \lesssim h(H^{-\kappa}+M H^\eta/N).
```

The right side saves a fixed power against $`h`$. Since $`\sum_q\mu_q\lesssim1`$ by divisors, the [central square estimate](../conditional-peaks/deletion.md#2-from-one-large-residual-to-assignments) gives

```math
\int |Z_V|^2\lesssim \frac{M^2}{Y M}\sum_q q\mu_q^2
  \ll H^{-c}M/N
```

for some fixed $`c>0`$.

Write $`F=F_V`$ and

```math
F_0(s)=\frac1N\sum_{b+g x\in V}c_{b+g x} e(x s).
```

The indices $`x`$ have magnitude $`\lesssim N`$. With $`s=g t\bmod1`$,

```math
F(mt)= e(b m t) F_0(ms),\qquad
L_{V,\xi}(t)=\sum_m\psi(m/M)e(b m t)T_\xi(F_0(ms)). \tag{6}
```

## 1. A projected assignment

Suppose along a sequence with $`\xi`$ bounded below by a fixed positive constant that

```math
|L_{V,\xi}(t)|\gtrsim1
  \quad\text{on a set of measure }\gtrsim M/N. \tag{7}
```

Pass to a measurable subset $`E`$ of measure $`\asymp_*M/N`$ and let

```math
f(s)=\frac1g\sum_{j\bmod g}\mathbf 1_E((s+j)/g).
```

Thus $`0\le f\le1`$ and $`\int f=|E|`$.

We claim that on a subset of $`E`$ of measure $`\gtrsim M/N`$ there is a choice of one representation per projected point $`s`$,

```math
s=a/q+u/(NM)\bmod1,\quad (a,q)=1,\quad
q\in\mathcal D\subset[Q,2Q],\quad |u|\asymp_* U, \tag{8}
```

where at $`U\asymp_*1`$ allow all $`|u|\lesssim1`$, and

```math
U\ge1,\qquad (\#\mathcal D) Q U\asymp_*M^2. \tag{9}
```

Restrictions at projected points are counted with density $`f`$.

To see this, choose a subpower $`h_0\ge1`$ so $`F_0`$ has frequencies in $`[-Nh_0,Nh_0]`$. Use $`X_0=Nh_0 M,\ K_0=h_0 M^2`$. Consider [the continuous assignment ratio](../assigned-peaks/README.md#2-large-fourier-values) at $`X_0,K_0`$, replacing set measure in the numerator by the integral of $`f`$ on the union of arcs. If it saves a fixed power, it still does so after restricting the support of $`f`$. We show this is impossible.

For each $`s`$ with $`f(s)>0`$ some branch witnesses (7). Thus

```math
\sum_{m\ \mathrm{in\ support}} |T_\xi(F_0(ms))|\gtrsim1.
```

Choose a sign and a dyadic band $`|T_\xi(F_0(ms))|\asymp1/\ell`$ contributing $`\gtrsim1`$ on a subset of $`f`$-mass $`\gtrsim M/N`$, since values below $`H^{-3}`$ can be ignored. We obtain $`H^\xi\lesssim\ell\lesssim M`$, and $`\gtrsim\ell`$ distinct multipliers of the chosen sign per row with $`|F_0(ms)|\gtrsim1/\ell`$.

Apply [the sampling lemma](../assigned-peaks/sampling.md) to this restricted density. Its proof needs just $`0\le f\le1`$ and the mass lower bound. Sample using the normalized density in place of uniform measure on a set. Every cell has the same upper bound for expected count as there, and each arc union has the required expected count by the assignment ratio. Thus we get $`\asymp_* K_0`$ rows with the spacing and assignment bound needed in [Active Lifts Theorem 1](../active-lifts/README.md#1-results). The bins of width comparable to $`1/(N h_0)`$ in which $`|F_0|`$ reaches the required magnitude number $`\lesssim h_0\ell^2`$ by Parseval on the sum and its derivative, as in [Conditional Peaks §3](../conditional-peaks/deletion.md#3-conditional-deletion-in-any-role). Reflect rows if the sign was negative. The graph theorem forces $`\ell\lesssim1`$, a contradiction.

Passing to a subsequence, the assignment ratio is therefore $`\gtrsim1`$. Since $`\int f\asymp_* K_0/X_0`$, the witnessing union has cost $`\lesssim K_0`$ in that ratio and meets $`f`$ in mass $`\gtrsim M/N`$. Reduce the fractions, with at most subpower cost by the divisor bound, and choose one assignment per covered $`s`$. Pass to dyadic bands in denominators and actual absolute offsets, grouping offsets at most $`1/(NM)`$ together. All ranges cost at most logarithms since the original radii were at least $`1/X_0`$ and each cost was polynomially bounded.
The upper bound in (9) follows since changing from $`X_0`$ to $`NM`$ loses at most a subpower factor. The lower bound follows from the retained mass and $`f\le1`$. This proves the claim.

## 2. An upper bound on the denominators times the width

Fix $`\zeta=1/10`$. To prove (2) for all sufficiently small fixed $`\xi>0`$, it suffices to consider (7)–(9) with

```math
Q U\le M H^\zeta. \tag{10}
```

Here is the precise order of the limits. If the claim of Theorem 1 fails for arbitrarily small fixed exponents or arbitrarily small closed ranges bounded away from zero individually, take a sequence of such exponents or ranges tending to zero. For each one obtain (7)–(9) along its own sequence, by §1, with $`\xi`$ still bounded below by a fixed positive constant on that sequence. If (10) holds infinitely often on any one of them we use the [square estimate](square.md) there. Otherwise select a diagonal sequence with $`\xi\to0`$ and $`Q U>M H^\zeta`$, taking the instances sufficiently large to preserve all subpower comparisons. We derive a contradiction on this diagonal using only (7)–(9), without another use of the graph theorem.

Suppose that at $`\gtrsim M/N`$ measure of the assigned points in $`E`$ some multiplier from the support has $`|F_0(ms)|>H^{-\xi}/2`$. The corresponding set of projected $`s`$ also has measure $`\gtrsim M/N`$. Use bins of width comparable to $`1/(Nh_0)`$ in the image. There are $`\lesssim h_0`$ possible bins by Parseval and the derivative bound since $`H^{-\xi}\asymp_*1`$ on this diagonal. Now (8) has offsets bounded by $`\lesssim U h_0/X_0`$ and the cost for this width is $`\lesssim K_0`$. By [Assigned Peaks Lemma 1](../assigned-peaks/README.md#1-pullback-of-a-family-of-arcs) this implies $`Q U h_0\lesssim h_0 M`$, a contradiction.

We can thus retain $`\gtrsim M/N`$ measure with $`G_V=L_{V,\xi}`$ since the taper retains all individual terms there. By the square bound for $`Z_V`$ at the start of this chapter we may assume

```math
|G_V-Z_V|\gtrsim1
```

throughout. We can require $`|u|\asymp_* U`$ even at subpower $`U`$ by discarding offsets below a sufficiently small subpower times $`U`$. They cost at most that factor times $`O((\#\mathcal D)Q U/(NM))`$, by $`f\le1`$.

Return to the lifts $`t=(s+j)/g`$. With $`s`$ represented as in (8), treating that expression as a real lift, the new denominator before reduction is $`gq`$ and the numerator is $`a+qj`$. The reducing factor

```math
c=(a+qj,gq)=(a+qj,g)
```

is coprime to $`q`$. At fixed $`a,q,u`$ and each possible $`c\mid g`$ with $`(c,q)=1`$, at most $`g/c`$ branches have this factor. Thus by (9) and the divisor bound we may keep $`\gtrsim M/N`$ measure with $`c\lesssim1`$, discarding larger factors. This count uses all branches for the upper bound, regardless of their membership in $`E`$.

The reduced denominators now have size $`\asymp_*g Q`$ and there are $`\lesssim\#\mathcal D`$ of them. The new offset scale at resolution $`X=Y M`$ is $`U'=U h/g\gtrsim1`$ by (1), and the absolute offsets in those units are $`\asymp_* U'`$. After another dyadic choice these are assignments of cost $`\lesssim h M^2`$ covering $`\gtrsim M/N`$ measure of large residual values. Apply [the one-role argument for common steps](../common-steps/steps.md#1-one-role). More explicitly, (5) there follows from (9) after the scale change, using the retained measure for the lower bound and rounding a subpower width up to at least one. The overlap estimate in [Arc Overlaps §2](../common-steps/overlap.md#2-separation-and-overlaps) still applies.
Thus (6) of that argument gives

```math
(g Q)U'\lesssim h M.
```

This forces $`Q U\lesssim M`$, a contradiction. This completes the reduction to (10).
