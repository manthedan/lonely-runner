# Removing a common prime from the multipliers

[Main results and proof index](README.md)

Use [Single §7](single.md#7-a-single-prime-at-one-angle). Write $`D=H^{\gamma+o(1)}`$, $`0<\gamma\le1/20`$, $`P^{\sigma_0}\le H\le P`$ for fixed $`\sigma_0>0`$, and $`N\ge P^{3-\Delta}`$ with $`0\le\Delta\le\gamma/200`$. Use three roles as in [the determinant reduction](../energy-height/README.md#2-reduction-and-normalizations) with

```math
H=h_1\ge h_2\ge h_3\ge H/P.
```

Thus in each interval $`(Nh_i/2,Nh_i]`$ take at most $`\mu N`$ labels, $`P^{-5}\le\mu\le1`$, with the divisor bounds there and energy at most $`N^3 H^{-\kappa}`$, $`0<\kappa<1`$. For each prime at most $`P^{110}`$, at least one of the three supports contains no multiple of that prime. In this chapter the label coefficients $`f_i`$ have subpower size, with the support, divisor and energy restrictions applying even to majorants used below. Take the smooth multiplier tests $`\psi_i`$ of [Single §1](single.md#1-statement) and $`1\le Q_i\le H`$. The notation $`\lesssim`$ allows $`H^{o(1)}`$.

For each prime $`\pi\in[D,2D]`$, independently of the labels, impose $`\pi\mid m_i`$ in all three roles. We claim that for some fixed $`c>0`$

```math
\frac1{N^2 H}
\sum_{\substack{\sum_i\pm m_i v_i=0\\ m_i\ge1,\ \pi\mid m_i\ \forall i}}
\prod_i |f_i(v_i)\psi_i(Q_i m_i/H)|
  \ll \frac{\mu}{\pi} H^{-c}. \tag{1}
```

Either sign may be used at each position. In particular summing over the primes in the interval preserves a power saving. Prime weights on the other multipliers can be discarded at subpower cost, as each $`m_i\ll H`$ has only $`H^{o(1)}`$ divisors. No restriction on the label factors at $`\pi`$ beyond the stated separation is needed.

## 1. The shorter scale

Use smooth nonnegative majorants with support in a fixed compact subinterval of $`(0,\infty)`$. We may suppose $`Q_1\gg H/h_2`$, since otherwise the first term in the equation exceeds the sum of both others in absolute value. Write $`X=H/\pi`$ and $`m_i=\pi n_i`$. Every nonempty sum has $`Q_i\ll X`$. Write $`e(t)=\exp(2\pi i t)`$. With the new label weights $`|f_i|`$ and the majorants denoted again by $`\psi_i`$, let

```math
B_i(\theta)=\frac1{NX}\sum_{v}|f_i(v)|
\sum_{n\ge1}\psi_i(Q_i n/X)e(\pm nv\theta),
  \qquad {\mathcal{I}}(F)=N X^2\int_{\mathbb R/\mathbb Z}F.
```

Orthogonality gives the upper bound $`\pi^{-1}{\mathcal{I}}(B_1B_2B_3)`$ in (1).

Apply Single at scale $`X`$ as in its §7. For clarity the physical heights are still $`h_i`$, only the multiplier scale is changed. At any reduced fraction $`a/q`$ write $`u=NX^2(\theta-a/q)`$ locally. Put

```math
t_i=u h_i/(Q_i X),\quad
Z_i=\text{the terms of }B_i\text{ with }q\mid v
\ \text{ on }\ q\le h_i X P^\epsilon/Q_i,\quad |t_i|\le X^\eta,
  \qquad R_i=B_i-Z_i.
```

Use $`Z_i=0`$ elsewhere. Choose $`\epsilon,\eta`$ as in Single (1), decreasing $`\epsilon`$ also to be below $`\gamma/10^4`$. At any role these arcs have $`q\le H X P^\epsilon`$ and $`q |u|\le X^{2+\eta}P^\epsilon`$. Thus arcs at different fractions are disjoint even across roles, by

```math
2H X^{1+\eta} P^{2\epsilon}<N.
```

As in [the square estimates](../energy-height/README.md#3-arcs-for-unequal-heights), writing $`\mu_{i,d}=N^{-1}\#\{v:d\mid v\}`$ at each role, we have

```math
\begin{split}
|Z_i|&\lesssim\mu_{i,q}/Q_i,\qquad
\mu_{i,d}\ll\min\{\mu,h_i/d,(h_iX^{-\kappa}/d)^{1/4}\},\\
{\mathcal{I}}(|B_i|^2+|Z_i|^2)&\lesssim \mu X^{1+\eta},
  \qquad {\mathcal{I}}(|R_i|^3)\ll \mu H^{-c}.
\end{split} \tag{2}
```

Here and below $`c>0`$ may decrease between displays. The cubic estimate is Single. The square bounds need only divisor counting on the labels and the duration $`O(X^{1+\eta}Q_i/h_i)`$ for the central factor. All sums over divisors are within the indicated cutoffs.

## 2. A mixed square

We verify

```math
{\mathcal{I}}(|Z_i|\,|R_j|^2)\ll\mu H^{-c}
  \qquad(i\ne j). \tag{3}
```

Use $`h',Q'`$ for the parameters of $`i`$ and $`h,Q`$ for those of $`j`$. On the central support of $`i`$, use the local remainder at $`a/q`$ for $`j`$, subtracting the terms $`q\mid v`$ on $`|t_j|\le X^\eta`$ even if $`q>h X P^\epsilon/Q`$. Any extra term subtracted there has size $`\lesssim h/(Qq)\le X^{-1}P^{-\epsilon}`$ and square integral $`\lesssim\mu X^{1+\eta}`$ by exactly the central calculation of (2), summing over this larger denominator range. Its mixed square against $`Z_i`$ is therefore negligible by Cauchy.

Apply [the mixed argument](../below-four/finite.md#2-the-mixed-square) to the local remainder. We give the scale checks since the physical heights can be larger than $`X`$. With $`U`$ the dyadic size of $`\max(1,|t_j|)`$ we have

```math
qU\ll q+X^{1+\eta} h P^\epsilon/Q,\quad
q\le H X P^\epsilon,\qquad h\ge H/P.
```

In particular $`qU P^\epsilon/(Nh)=o(1)`$ with a power margin, enough for all individual smoothing and character bounds there.

For $`U>1`$ and $`q^2 U\gg Nh P^{-\epsilon}`$ we have

```math
|Z_i|\lesssim\frac{h'}{qQ'}
  \ll \sqrt{\frac{H X^\eta P^\epsilon}{N}},
```

using $`U\ll X^\eta Q'h/(Qh')`$. Use the square estimate (2) and its variant just proved on this region before projecting the local remainder. This saves a power because

```math
X^{1+\eta}\sqrt{H X^\eta P^\epsilon/N}
  \le P^{-\gamma+(\Delta+\epsilon+3\eta)/2+o(1)}.
```

In the projected estimates let $`q=kdr`$ as there, with $`r\asymp R`$ a multiplicative conductor. For $`k R^2 U P^\epsilon/(Nh)\ll1`$ the [ordinary mixed square](../energy-height/finite.md#6-the-mixed-square) applies with its scale $`H`$ replaced by $`X`$. Its inequalities use $`h,h'`$ only in the explicit ratios $`T=h/k`$, $`kr/h'`$ and $`Q'h/(Qh')`$ and the bounds for multiples in (2). The [constant projection near zero](../speed-energy/range.md#4-a-mixed-square-estimate) uses $`\sup_k k\mu_{j,k}^2\ll h X^{-\kappa/3}`$, also from (2).

In all remaining ranges $`U=1`$, and $`r>1`$ by the individual smoothing inequality. With the short-interval factor $`O(\min(1,X^\eta Q'h/(Qh')))`$ on the integral in $`t_j`$, the last display of the mixed argument bounds the cost by

```math
\lesssim\mu X^\eta P^\epsilon R^{11/8}/N
  \ll \mu P^{11/4+(19/8)\epsilon+\eta-3+\Delta},
```

using $`R\ll P^{2+\epsilon}`$. This proves (3).

## 3. At least two central factors

For distinct roles $`i,j,l`$ we claim

```math
|{\mathcal{I}}(Z_i Z_j B_l)|\ll\mu H^{-c}. \tag{4}
```

At contributing $`q`$ every label in role $`l`$ is prime to $`q`$ by the separation hypothesis. The central weights at given $`q,u`$ are independent of the reduced numerator, and all reduced numerators occur. Summing $`B_l`$ over them gives $`\lesssim\mu/Q_l`$. Indeed each label and multiplier $`n`$ costs at most $`(n,q)`$ for the Ramanujan sum, and

```math
\sum_{n\ll X/Q_l}(n,q)
  \le\sum_{b\mid q} b\lfloor C X/(b Q_l)\rfloor
  \lesssim X/Q_l.
```

This also holds at $`q=1`$. Use (2) on both central roles and sum $`\sum_q\mu_{i,q}\lesssim\mu`$. The duration satisfies

```math
\frac{\min(Q_i X/h_i,Q_j X/h_j)}{Q_1Q_2Q_3}
  \ll X/H=\pi^{-1}.
```

Indeed this is immediate if role one is central and otherwise follows from $`Q_1\gg H/h_2`$. Thus the cost is $`\lesssim\mu X^\eta/\pi`$, proving (4). The integral with three central roles has the same bound, since then $`q=1`$.

Now expand the product into residual and central terms. The three-residual term saves a power by Hölder and (2), and the terms with one central factor do so by Cauchy and (3). Each term with two central factors is a difference of the integrals just estimated. This finishes (1).
