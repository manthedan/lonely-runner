# Fourier coefficients on three grids

[Results](README.md) · [Short relations on the steps](relations.md)

Work at fixed polynomial height, with $`0\le\rho<1`$. Use at most $`N^{\rho+o(1)}`$ different steps $`a\le N^C`$, each with a grid of length at most $`N^{1-\rho+o(1)}`$. In each of three roles use a list of $`O(N)`$ distinct positive speeds with a fixed assignment to these grids. A label may occur in several roles. In one role a label $`v=a u`$ gives a marked hit of weight

```math
F_v(\gcd(v,n))\,\mathbf1_{I_v}(N(vt-n)),\qquad n\in\mathbb Z,
\tag{1}
```

where $`0\le F_v\le1`$, $`I_v\subseteq[-R,R]`$ is an interval and $`R`$ is fixed. The marks and intervals are fixed for each label in each role. In particular they can be the winners in an election using other grids. Write $`\mu_{ia}`$ for the sum of hit means in role $`i`$ on step $`a`$.

A nonnegative total score sums over ordered hit triples from the three roles, each score bounded by the product of the three marks. Require uniform integrability of the total score, for example a fixed total cutoff. Suppose the scores use only step triples in a specified family $`\mathcal F`$ of ordered triples of distinct steps.

Write $`R(a,b)=\max(a,b)/\gcd(a,b)`$, $`D(a,b,c)=\max(a,b,c)/\gcd(a,b,c)`$, and use $`s(a,b,c)`$ of [the relation estimate](relations.md). The same letter $`R`$ without arguments is the interval bound.

## 1. Product criterion

Suppose that on $`\mathcal F`$ for some fixed $`\delta>0`$,

```math
R(a,b),R(a,c),R(b,c)\ge N^{\rho+\delta},
  \qquad D(a,b,c)\ge N^{1+\rho+\delta},
\tag{2}
```

and suppose also

```math
\sum_{\mathcal F} 1/s(a,b,c)\le N^{1+\rho-\delta}.
\tag{3}
```

Then the expected score is bounded above by

```math
\sum_{(a,b,c)\in\mathcal F}\mu_{1a}\mu_{2b}\mu_{3c}+o(1).
\tag{4}
```

In particular for subpower many near-linear grids ($`\rho=0`$) condition (3) is automatic after decreasing $`\delta`$.

## 2. Positive mask approximation

Take $`L=N^{o(1)}`$ tending to infinity sufficiently fast that the maximum divisor count $`\tau(v)`$ for these polynomially bounded speeds is $`L^{o(1)}`$. For the moment ignore all times at which any tested hit has $`\gcd(v,n)>L`$. These times have probability $`o(1)`$ since the fraction of such numerators at each label is at most $`\tau(v)/L`$. The cost in the original score is $`o(1)`$ by uniform integrability.

For a mark $`F_v`$ write $`\sqrt{F_v(g)}=\sum_{d\mid g}c_{v,d}`$ on divisors of $`v`$, so $`|c_{v,d}|\le\tau(v)`$ by Möbius inversion. Use the mark

```math
\left(\sum_{d\mid(v,n),\, d\le L}c_{v,d}\right)^2.
```

It is exact away from the discarded numerators and nonnegative everywhere. It is bounded by $`\tau(v)^4`$, so even including the discarded numerators changes the sum of the means by $`o(1)`$. In the resulting upper bound we take **all** triples on the specified products and reinstate all times.

Fix $`0<\epsilon<\min(\delta/10,1/10)`$. Enlarge each scaled interval at both ends by $`N^{-\epsilon/2}`$ and convolve with a nonnegative smooth probability kernel supported in $`[-N^{-\epsilon/2},N^{-\epsilon/2}]`$, a fixed rescaled bump. This gives a majorant $`\psi_v`$ with

```math
|\widehat\psi_v(\theta)|\ll_{j,R}
(1+N^{-\epsilon/2}|\theta|)^{-j}
  \qquad(j\ge1),
```

using the real Fourier transform with phase $`-2\pi i\theta x`$. The means change in sum by $`o(1)`$. All products of means in (4) therefore change by $`o(1)`$ in sum by telescoping and bounded total means, since the sum of absolute changes at the labels tends to zero.

## 3. Nonconstant frequencies

Expand the square. At a fixed step $`a`$ group the terms by $`l=\operatorname{lcm}(d,e)\le L^2`$ for the two divisors. In this group with $`l\mid a u`$, the numerator must be divisible by $`l`$. Put

```math
A=a/\gcd(a,l),\qquad U=u/(l/\gcd(a,l)).
```

Then $`v/l=AU`$, with $`U`$ integral and distinct among contributing labels for fixed $`a,l`$. As a function of $`A t`$ the periodized profile at this label has Fourier coefficients

```math
\frac{\mathbf1_{U\mid h}}{Nl}\,
\widehat\psi_v\left(\frac h{N l U}\right)
  \quad(h\in\mathbb Z).
```

The scalar coefficients of this expansion are bounded by $`N^{o(1)}`$. Thus for the group with fixed $`a,l`$ the zero coefficient is $`O(N^{-\rho+o(1)})`$ in absolute value. For

```math
0<|h|\le T=N^{2-\rho+\epsilon}
```

each coefficient is at most $`N^{-1+o(1)}`$ in absolute value, by the divisor bound on $`h`$. Frequencies above $`T`$ in absolute value can be dropped with total error $`o(1)`$. Indeed the sum of the absolute tail at each label is smaller than any fixed negative power of $`N`$ by taking $`j`$ sufficiently large, since $`N l U\le N^{2-\rho+o(1)}`$. The remaining absolute sums and number of products are polynomially bounded.

For the three fixed divisor groups denote the modified steps by $`A,B,C'`$, where $`C'`$ is the step in the third position. Conditions (2) hold for them up to subpower factors. Indeed each original step is the modified step times a divisor of its corresponding $`l`$. Also

```math
s(A,B,C')\ge s(a,b,c) N^{-o(1)},
```

by clearing these divisors from any relation on the modified steps.

In taking the mean we require $`A h_1+B h_2+C'h_3=0`$. The zero vector gives the term already accounted for by the product of means after summing over the divisor groups. There are at most $`2T/R(A,B)`$ possibilities with just the first two coordinates nonzero, and likewise after permutations. Thus the total with just two nonzero coordinates is at most

```math
N^{3\rho+o(1)} N^{-2-\rho} T N^{-\rho-\delta}
  = N^{-\delta+\epsilon+o(1)}.
```

The number with all three coordinates nonzero is

```math
\ll T/s(A,B,C') + T^2/D(A,B,C').
\tag{5}
```

For an elementary proof take a shortest vector among those with all three coordinates nonzero, of sup norm $`s=s(A,B,C')`$. If $`s>T`$ there are no points of the required type. Otherwise any independent solution vector makes with it a parallelogram of area at least $`D=D(A,B,C')`$, since the cross product is a nonzero integral multiple of the primitive normal. Hence parallel lines through solution vectors in the plane, in the shortest direction, have spacing at least $`D/(\sqrt3 s)`$. There are $`O(1+Ts/D)`$ such lines meeting the cube and each contributes $`O(T/s)`$ points.

With (2)–(3) the total cost of (5), including all $`l`$ choices, is bounded by

```math
N^{-3+o(1)}
(T N^{1+\rho-\delta}+ T^2 N^{3\rho-1-\rho-\delta})
  \ll N^{-\delta+2\epsilon+o(1)}.
```

This proves (4).
