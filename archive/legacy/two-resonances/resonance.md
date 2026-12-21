# A two-direction arithmetic inverse for exterior frequencies

[Main results and proof index](README.md)

## 1. A quantitative convention

Write $`R=N^\eta\to\infty`$, where $`\eta=o(1)`$ and the divisor bound and $`\log N`$ on every fixed polynomial range are $`R^{o(1)}`$. Write $`X\lesssim Y`$ for $`X\le Y R^{o(1)}`$, and $`\asymp`$ for both inequalities. All physical sizes below are polynomial in $`N`$ unless specified. In a subsequence argument, two positive quantities can be compared by extracting a limit for their log ratio to base $`R`$. We use $`X\gg_*Y`$ when this limit is strictly positive, including $`+\infty`$.

Take positive integers $`s_i\le N^{O(1)}`$ and positive reals $`1\le B_1\le B_2\le N^{O(1)}`$ with

```math
\operatorname{lcm}(s_1,s_2)\gtrsim NB_1.
```

Let $`W`$ be at most $`N`$ distinct positive integers at most $`N^{O(1)}`$ satisfying

```math
\max\{w/B_i,s_i/\gcd(s_i,w)\}\gtrsim R\qquad (i=1,2). \tag{1}
```

Let $`P_i(n)`$, for $`n\in\mathbb Z`$, have $`\ell^2`$ norms $`\lesssim1`$ and supports

```math
|n|\lesssim NB_i,\qquad
s_i/\gcd(s_i,n)\lesssim 1.
```

Consider the sum of absolute matches

```math
\frac1N\sum |P_1(n_1) P_2(n_2)|,\qquad
n_1+n_2=k w/d,\quad 0<|k|\lesssim N,\quad w\in W,\quad
d\mid w,\quad d\lesssim 1. \tag{2}
```

The sum is over choices of all five variables. The convention for support, the bounds on $`d,k`$ and (1) all have uniform losses $`R^{o(1)}`$. Arbitrary further restrictions on individual matches are allowed.

**Claim.** If (2) is $`\gtrsim1`$, then on a subcollection of $`\gtrsim N^2`$ matches one has the following structure. The orders $`q_i=s_i/\gcd(s_i,n_i)`$, the divisor $`d`$, and $`\gcd(gd,w)`$ are fixed, where

```math
g=\gcd(s_1/q_1,s_2/q_2),\quad
A=s_1/(g q_1),\quad B=s_2/(g q_2),\quad L=gAB.
```

There are fixed $`\alpha\mid B`$, $`\delta\mid A`$ and $`T\gtrsim1`$ with

```math
L\asymp NB_1,\quad T\lesssim B_2/B_1,\quad
\alpha\delta T\asymp N^2,\quad
\alpha\gtrsim R,\quad \delta T\gtrsim R. \tag{3}
```

The speeds and frequencies have the form

```math
\begin{aligned}
  w&=\gcd(gd,w)\,\frac{AB}{\alpha\delta}\,z,\qquad z\asymp N,
    \qquad (z,\alpha\delta)=1,\\
  n_1&=\frac{L}{\alpha}r,\qquad |r|\asymp\alpha,\qquad
    n_2=\frac{L}{\delta}s,\qquad |s|\asymp\delta T,\\
  \delta r+\alpha s&=\ell z,\qquad
    \ell=k\frac{\gcd(gd,w)}{gd},\qquad |\ell|\asymp N.
\end{aligned} \tag{4}
```

In particular $`\gcd(gd,w)\asymp g`$. Both $`r`$ and $`s`$ have their expected number of distinct values, respectively $`\asymp\alpha`$ and $`\asymp\delta T`$. The exterior list contains $`\gtrsim N`$ speeds on a single grid of length $`\lesssim N`$. This statement concerns one rich block at subpower precision. It does not produce a grid of length $`O(N)`$ carrying a fixed positive proportion.

## 2. Freezing the divisors

At a given sum $`m=n_1+n_2`$, fixing the orders $`q_i`$ gives spacing $`L\gtrsim NB_1`$ in the first summand. There are $`\lesssim1`$ choices also for the orders. For each nonzero $`m`$ and $`d`$, the speed $`w`$ must divide $`|md|`$, again giving $`\lesssim1`$ choices. Thus a pair of frequencies has multiplicity $`\lesssim1`$, and there are $`\lesssim N^2`$ matches in total. It follows by Cauchy that (2) is $`\lesssim 1`$.

Delete coefficients below $`N^{-5}`$ in absolute value, then pigeonhole dyadic sizes of the two coefficients, $`q_i`$ and $`d`$. The retained sum is still $`\gtrsim1`$. If $`X,Y`$ denote the sizes of the two frequency sets, their coefficients are respectively $`\lesssim X^{-1/2}`$ and $`\lesssim Y^{-1/2}`$. The number of matches is at most $`\lesssim\min(XY,N^2)`$, so

```math
XY\asymp N^2
```

and there are $`\gtrsim N^2`$ matches. Pigeonhole $`c=\gcd(gd,w)`$ among $`\lesssim1`$ choices. As $`gd/c\mid k`$ for all surviving matches, necessarily $`gd/c\lesssim1`$. We may fix a dyadic size of $`w'=w/c`$ and of $`|\ell|=|k|c/(gd)`$. The latter must be $`\asymp N`$ by the same count. Define $`T`$ so that $`w'\asymp AB T/N`$ on this class. The original sum restriction gives $`T\lesssim NB_2/L`$.

Pigeonhole again

```math
\alpha=B/\gcd(B,w'),\qquad
\delta=A/\gcd(A,w').
```

Coprimality of $`A,B`$ gives the first line of (4) except that so far $`z\asymp Z_0=\alpha\delta T/N`$. The equation $`A u+B v=\ell w'`$ forces $`B/\alpha\mid u`$ and $`A/\delta\mid v`$. This proves the frequency formulas and the equation in (4). Put

```math
U=L/(NB_1)\gtrsim1,\qquad
D=\delta\max(1,TU).
```

The frequency cutoffs and equation give

```math
|r|\lesssim \alpha/U,\qquad
|s|\lesssim \delta\max(T,1/U)=D/U. \tag{5}
```

For the active $`X,Y`$ we can always discard unused frequencies, since multiplicity $`\lesssim1`$ and $`\gtrsim N^2`$ matches preserve $`XY\asymp N^2`$. At fixed $`z,\ell`$ the number of matches is $`\lesssim1`$ by spacing. Thus $`Z_0\gtrsim N`$. Finally (1) gives $`\alpha,D\gtrsim R`$. In detail, $`s_2/\gcd(s_2,w)\lesssim\alpha`$ and $`w/B_2\lesssim1`$, while $`s_1/\gcd(s_1,w)\lesssim\delta`$ and $`w/B_1\lesssim TU`$.

## 3. Counting collisions

For some $`z`$ there are $`\gtrsim N`$ different $`\ell`$. A fixed $`r`$ forces $`\ell`$ into one residue class modulo $`\alpha`$. A fixed $`s`$ forces one residue modulo $`\delta`$ and also restricts $`\ell`$ to an interval of length $`\lesssim N/(TU)`$ by (5). Consequently

```math
\min(N,\alpha)\lesssim X\lesssim \alpha/U,\qquad
\min(N,D)\lesssim Y\lesssim D/U. \tag{6}
```

For the upper bounds, if either range in (5) were $`\ll1`$ in the sense of a fixed negative power of $`R`$, only zero could occur on that side, contradicting the lower bound.

Equal $`r`$ in two matches implies

```math
\ell z\equiv \ell'z'\pmod{\alpha}.
```

Equal $`s`$ implies

```math
\ell z\equiv\ell'z'\pmod{\delta},\qquad
|\ell z-\ell'z'|\lesssim\alpha\delta/U. \tag{7}
```

For either equality keep $`z,z'`$ fixed. The congruence is a rank-two lattice of determinant $`\alpha`$ or $`\delta`$, respectively, by the unit conditions on $`z,z'`$. The box on $`\ell,\ell'`$ has area $`\lesssim N^2`$, and intersecting with the strip in (7) cuts it to area $`\lesssim N^2/\max(1,TU)`$. If the admissible lattice points span two dimensions their number is therefore

```math
\lesssim N^2/\alpha\quad\text{or}\quad
  \lesssim N^2/D, \tag{8}
```

respectively. One may apply the elementary area bound to the convex hull of the points in the box and strip, triangulated with every point as a vertex. Each nondegenerate triangle has area at least half the lattice determinant. If the span is smaller, all nonzero solutions are multiples $`(\ell,\ell')=h(a,b)`$ with $`h`$ positive and $`(a,b)`$ primitive and signed, on a single line up to sign. In a dyadic range $`M\le\max(|a|,|b|)<2M`$ there are $`\lesssim N/M`$ choices for the pair at these $`z,z'`$, since there are only two primitive directions. Here and below each such pair costs multiplicity $`\lesssim1`$ in the matches.

We can suppose $`\gcd(\ell,\alpha\delta)\lesssim1`$ uniformly with $`\gtrsim N^2`$ matches still present. Indeed for $`\gcd(\ell,\alpha\delta)>H`$ there are $`\lesssim N/H`$ choices of $`\ell`$ by summing over divisors. Choose $`H=R^{o(1)}`$ larger than all the previous losses in this estimate and the retained match count. In particular $`\gcd(h,\alpha\delta)\lesssim1`$.

Suppose first $`D\lesssim N`$. Then (6) gives $`U\asymp1`$, $`Y\asymp D`$ and $`X\asymp N^2/D`$. If $`\alpha\gg_* X`$, Cauchy gives $`\gtrsim N^4/X`$ collisions in $`r`$, and (8) over at most $`N^2`$ pairs of labels accounts for a negligible fraction. A collinear dyadic range can supply $`\gtrsim N^4/X`$ only for $`M\lesssim X/N`$. In this range

```math
|az-bz'|/\alpha\lesssim M Z_0/\alpha
  \lesssim X D/N^2\asymp 1.
```

Also $`az-bz'`$ is a multiple of $`\alpha/\gcd(h,\alpha)`$, where this gcd has $`\lesssim1`$ choices and is $`\lesssim1`$. Thus there are $`\lesssim1`$ possible integer differences. At fixed $`z,a`$ and difference, the nonzero product $`bz'`$ is fixed and has $`\lesssim1`$ factorizations. Summing over $`z,a`$ and $`h`$ gives at most $`\lesssim N M (N/M)=N^2`$ collisions, impossible since $`N^2/X\asymp D\gtrsim R`$.

If $`\alpha\lesssim N`$, one has $`X\asymp\alpha`$, $`U\asymp1`$ and $`Y\asymp N^2/\alpha`$. If $`D\gg_*Y`$, argue with the $`\gtrsim N^4/Y`$ collisions in $`s`$. The rank-two estimate is again negligible. For collinear pairs we need $`M\lesssim Y/N`$, so $`h\gtrsim N/M`$ and

```math
|az-bz'|/\delta\lesssim \alpha M/(UN)
  \lesssim\alpha Y/N^2\asymp1
```

by (7). The same divisor count with $`\delta`$ gives the contradiction.

It remains that $`\alpha,D\gg_*N`$, so $`X,Y\asymp N`$. In the first collision argument there must now be $`\gtrsim N^3`$ collinear pairs in a range $`M\lesssim1`$. Therefore there are $`\gtrsim N`$ labels $`z`$ with $`\gtrsim N`$ matches each and lying in a single residue class modulo $`\alpha_0\mid\alpha`$ with $`\alpha/\alpha_0\lesssim1`$. To see this, fix $`z'`$ by averaging and pigeonhole $`a,b,\gcd(h,\alpha)`$, all with $`\lesssim1`$ choices. The resulting congruence on $`z`$ gives a single residue modulo

```math
\alpha_0=
  \frac{\alpha/\gcd(h,\alpha)}
{\gcd(a,\alpha/\gcd(h,\alpha))}.
```

The $`\gtrsim N^2`$ pairs remaining have prescribed ratio $`\ell/\ell'=a/b`$, hence $`\gtrsim N^2`$ different first matches up to subpower multiplicity. Prune labels with too few matches.

Restrict to this family of matches and run the second collision argument. It still needs $`\gtrsim N^3`$ collinear pairs with $`M\lesssim1`$. For fixed $`z,a,b,\gcd(h,\delta)`$, (7) places $`z'`$ in one residue class modulo a divisor $`\delta_0\mid\delta`$ with $`\delta/\delta_0\lesssim1`$, in an interval of length $`\lesssim\alpha\delta/(UN)`$. But $`z'`$ already lies in one residue class modulo $`\alpha_0`$ coprime to $`\delta_0`$. Hence there is at most one possibility. Including all $`z,a,b,\gcd(h,\delta)`$ and $`h`$ gives $`\lesssim N^2`$, a contradiction.

This proves $`U\asymp1`$, $`\alpha\asymp X`$, $`D\asymp Y`$. Since $`\alpha\delta T\gtrsim N^2\asymp\alpha D`$, it follows that $`\delta T\asymp D`$ and (3) holds. We have $`Z_0\asymp N`$. The bounds in (5) yield both size comparisons in (4) after deleting very small $`|r|`$ and $`|s|`$. Indeed for $`|r|\le\alpha/H`$ the pair count is $`\lesssim(1+\alpha/H)Y`$, and similarly for $`s`$. Take $`H=R^{o(1)}`$ sufficiently large as above.
