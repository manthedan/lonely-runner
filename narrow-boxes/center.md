# Rational arcs without multiplier gcd restrictions

[Main results and proof index](README.md)

Use the [setup](plane.md#2-parameters-and-fourier-formula) on $`\ell(u)\le Q_0`$. In this chapter write $`Q`$ for $`Q_0=\sqrt J/H^{1/8}`$ in every occurrence, including in the arcs (2). Return to the usual normalization $`\mathcal G_i=(K/\sqrt J)P_i`$, so the factor before the integral in (1) is $`NY^2`$ and becomes $`NY/J=IY/K`$ after the change of variable in (2).

## 1. Small arcs

If $`I\ge H^\varepsilon`$, use the simultaneous arcs

```math
(\theta,u)=\gamma'/q'+w'/(Y(I,J)),\qquad
(\gamma'_1,\gamma'_2,q')=1,\quad
q'\le H^\eta,\quad \|w'\|_\infty\le H^\eta.
```

Keep only arcs for which the reduced second-coordinate denominator is at most $`H^{\eta/100}`$. They are disjoint by the side lengths and lie in (2) after reducing the second coordinate fraction, since $`H^{2\eta}<Q`$. Here [the Riemann approximation and unrestricted main term](../dense-boxes/intermediate.md#4-removing-pair-gcd-restrictions-on-the-small-arcs) apply immediately with all divisibility indices one. The only side requirements in those estimates are ample for disjointness and the arithmetic factor uses the determinant cut. The additional restriction gives a union of complete unit orbits of $`\gamma'`$, because multiplication by a unit preserves the reduced denominator. In the arithmetic estimate (6) there the absolute orbit sums were bounded before addition. Thus the same estimate applies to the omitted orbits, all with $`q'>H^{\eta/100}`$. Their tail costs $`H^{-9\eta/1000+3\rho+o(1)}`$ after the real integral. This gives the desired main term with error $`O(H^{-c})`$ by $`200\rho<c\ll\eta`$.

For $`I=H^{o(1)}`$ take $`q\le H^{\eta/100}`$, $`|w|\le H^\eta`$ in (2) and the whole first circle. For fixed short coordinates $`z=(x_1,x_2,x_3)`$ the $`\theta`$ integration imposes $`z\cdot h=kB`$. Now use [the small-arc proof with a short side](../dense-boxes/short.md#4-main-term-on-small-arcs) starting directly at its unrestricted plane sum (4). Its arithmetic summability uses only $`I=H^{o(1)}`$ and $`q\le2 I J`$ when the arithmetic factor can be nonzero. Its real integral and mesh errors give $`O(H^{-c})`$ in our parameters, since the arithmetic and real tail cost is $`H^{-9\eta/1000+2\rho+o(1)}`$. Thus this case gives the same main term.

## 2. Sampling and estimates in the complement of the small arcs

For each $`q`$ and position put $`d_i=\gcd(h_i,q)`$ and $`s_i=q/d_i`$. The normalized factors at fixed gcds are

```math
V_i(\theta,\gamma,w)=
  \frac1Y\sum_{\substack{h\in\mathcal I_i\\(h,q)=d_i}}
\mathcal G_i(h\theta,h\gamma/q+(h/Y) w/J).
```

Use the sampled energy $`A_i(s)^2`$ of [Two growing sides §3](../dense-boxes/intermediate.md#3-the-long-coordinate-arcs-outside-the-small-simultaneous-arcs), including its part with the short coordinates fixed, now with neighborhoods of radii $`6Q/(sJ)`$. This notation is local to the rational-arc calculation. At a fixed $`s\le Q`$ the primitive centers have disjoint neighborhoods even after expanding the mesh cells by fixed factors, since $`Q/J\to0`$. At dyadic scales of denominators through $`S\le Q`$, each mesh interval is used at most $`O(1+QS/J)`$ times by spacing $`1/S^2`$ within one scale. Therefore

```math
A_i(s)\le H^{o(1)},\qquad
\sum_{s\le S} A_i(s)^2\le H^{o(1)}(1+Q S/J). \tag{14}
```

This uses only [frequency sampling](../dense-boxes/fourier.md#1-sampling-and-rational-boxes).

With counting measure on the primitive residues $`\gamma`$ at $`q`$ and Lebesgue measure on $`\theta,w`$ as in (2), we have

```math
\|V_i\|_{2}\le (IY)^{-1/2}H^{\rho+o(1)} A_i(s_i),\qquad
|V_i|\le H^{o(1)} d_i^{-1/2}(Y^{-1}+q^{-1})^{1/2} A_i(s_i). \tag{15}
```

The first estimate is the Parseval calculation in Two growing sides. For each nonzero short frequency $`h x`$ there are $`H^{o(1)}`$ factorizations. For fixed $`h`$ the lifts of a reduced center have multiplicity at most $`d_i`$ and the change from $`w`$ to its scaled offset in mesh units costs $`O(H^{2\rho})`$. Summing over $`O(Y/d_i)`$ values of $`h`$ gives the stated bound. For the second estimate Cauchy–Schwarz uses the same $`O(Y/d_i)`$ count and the first of [the two repetition bounds](../dense-boxes/fourier.md#1-sampling-and-rational-boxes), $`O(1+Y/q)`$ per rectangle. These estimates hold also when $`I=H^{o(1)}`$.

When $`q\le H^{\eta/100}`$ and we are outside the small arcs there is the alternative bound

```math
|V_i|\le H^{-\eta/20+o(1)}. \tag{16}
```

In the growing case this follows from the simultaneous repeated-rectangle argument of Two growing sides, valid since $`I\ge H^\varepsilon`$. Indeed at $`q\le H^{\eta/100}`$ all simultaneous small arcs of the original cutoffs which can intersect this long-coordinate arc were kept, by disjointness in (2). The argument bounds the number of multipliers giving a common rectangle by $`H^{1-\eta/10}`$, and uses only the exclusion of the small simultaneous arcs. For $`I=H^{o(1)}`$ one has $`|w|>H^\eta`$ and the second repetition bound $`O(1+Y/(d_i|w|))`$ suffices. Using (16) at one position and the first estimate of (15) at the others gives total cost

```math
H^{2\rho-\eta/20+\eta/100+o(1)}=O(H^{-c})
```

after including $`IY/K`$ and summing the stated range of $`q`$, since the $`d_i`$ have subpower many choices there.

## 3. Larger denominators

We retain the whole short angle for every $`H^{\eta/100}<q\le Q`$. In particular the integral at fixed $`d_i`$ vanishes unless

```math
e_0:=\gcd(d_1,d_2,d_3)\mid k B
```

by short-angle orthogonality with the phase from (1). The number of possible $`e_0`$ is $`H^{o(1)}`$ because $`kB\ne0`$ has polynomial size. No other condition on common divisors is imposed.

Split into dyadic ranges $`S/2<q\le S\le Q`$ and $`D_i/2<d_i\le D_i`$, taking $`D_1\ge D_2\ge D_3`$ after permutation. Put $`R_1=1+Q S/J`$. Using (15) pointwise at the first position and in norm at the other two, the cost for the band is at most

```math
H^{2\rho+o(1)}(Y^{-1/2}+S^{-1/2})D_1^{-1/2}
\sum_{q,d_1,d_2,d_3}\prod_i A_i(q/d_i). \tag{17}
```

Use $`A_1\le H^{o(1)}`$ and Cauchy–Schwarz on the two other factors. For fixed $`s_i`$ the equation $`q=s_i d_i`$ leaves at most $`D_i`$ choices of $`q`$ and then at most $`H^{o(1)}`$ choices of the other divisors. Summing over $`s_i\le2S/D_i`$ by (14), truncated at $`Q`$ if needed, gives

```math
D_1^{-1/2}\sum_{q,d_1,d_2,d_3}\prod_i A_i(q/d_i)
  \le H^{o(1)}
\sqrt{\frac{(D_2+R_1)(D_3+R_1)}{D_1}}
  \ll H^{o(1)}(\sqrt{D_3}+R_1).
```

If $`D_3>S^{9/10}`$, use instead $`e_0\ge d_1d_2d_3/q^2\gg S^{7/10}`$, by taking the lcm of $`q/d_i`$. There are then at most $`S^{3/10}H^{o(1)}`$ relevant $`q`$ since $`e_0\mid kB`$. The trivial energy bound suffices. Thus in all cases the summed factor including $`D_1^{-1/2}`$ is at most

```math
H^{o(1)}(S^{9/20}+R_1).
```

Equation (17) now gives a power saving. Indeed $`R_1\le1+Q^2/J=1+H^{-1/4}`$ and

```math
(Y^{-1/2}+S^{-1/2})S^{9/20}
  \ll H^{-\eta/2000}
```

since $`H^{\eta/100}<S\le Q\le H^{9/10}`$. This more than covers $`H^{2\rho}`$ and the dyadic summation, leaving $`O(H^{-c})`$. This concludes the comparison on the central arcs.
