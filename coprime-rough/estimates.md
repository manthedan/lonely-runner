# Self-differences under restriction to a subgroup

[Main theorem](README.md) · [Triple counts](weights.md)

Let $`G`$ be a finite abelian group of order prime to six and
$`0\le\lambda\le1/5`$ with $`m\lambda\ge1`$ for every divisor
$`m\equiv2\bmod3`$ of its order. Use normalized counting measure.
For $`Y\subseteq G`$ write $`r_Y(x)=\mu(Y\cap(Y-x))`$. Average over
any finite family of sets $`Y`$ with arbitrary probability weights.
Put

```math
\phi(x)=\mathbb E_Y r_Y(x),\qquad b_*=\mathbb E_Y\mu Y,\qquad
\Delta=1+\lambda-3b_*.
```

## 1. Three estimates

For $`C\subseteq G`$ with $`a=3\mu C-1-\lambda>0`$ we have

```math
50\int_C\phi\ge a(a-5\Delta). \tag{1}
```

This gives (2) of the [main proof](README.md).

For any $`x\in G`$, $`t>0`$,

```math
\int_G\left(1-\frac{\phi(h)+\phi(h+x)}{t}\right)_+
  \le\frac52\phi(x)+2\Delta_++\frac73t. \tag{2}
```

For any subgroup $`H\le G`$ and any $`D\subseteq H`$ of relative
density $`d>0`$,

```math
\mathbb E_{h\in D}[\phi(h)+\phi(h+x)]
  \ge d/12-\Delta/4-3\phi(x)/8. \tag{3}
```

The point $`x`$ need not belong to $`H`$. We will also use the
[unrestricted estimate, equation (6)](../sum-free-stability/collisions.md#2-a-bound-that-averages-over-sets-of-different-sizes)
when $`H=G`$,

```math
\mathbb E_{h\in D}[\phi(h)+\phi(h+x)]
  \ge d/6-\Delta/2-3\phi(x)/4. \tag{4}
```

### Proof of (2)

Let $`P`$ be the positive domain on the left of (2), of measure $`s`$.
Suppose $`s\ge t`$, since otherwise we are done.
For one member $`Y`$ of the family put $`\delta=1+\lambda-3\mu Y`$,
$`r=r_Y`$ and $`I=\int_P(r(h)+r(h+x))`$.
The [local estimate, equations (1)–(2)](../sum-free-stability/collisions.md#1-local-inequality)
gives

```math
s-I/t\le\delta+\delta_++3r(x)/2+4t/3,\qquad
I\ge-s(\delta+r(x)).
```

For the first inequality, integrate the positive part over the
whole group if the right side is nonnegative. Otherwise use
the second inequality and $`s\ge t`$. The second inequality also
implies $`\delta_+\le\delta+r(x)+I/s`$. Substitute this in the first,
average over $`Y`$, and use $`\mathbb E_Y I/s\le t`$ to get (2).

## 2. The density penalty

We use the [popular sumset lemma](../sum-free-stability/README.md#2-popular-sums-and-the-proof-of-theorem-2)
from [Grynkiewicz and Wang, Theorem 1.8 and Proposition 2.1](https://arxiv.org/pdf/2601.17922#page=4).
For sets $`Y,P`$ of densities $`b,s`$, and $`0<t\le\min(b,s)`$ with
$`t|G|`$ integral and at least two, it gives

```math
\int\min(t,1_Y*1_P)\ge t(b+s-L)
```

with normalized convolution. In the generic case $`L=4t/3`$.
In the structured case there are subsets $`Y',P'`$ and a
subgroup $`K`$ of mass $`g`$ with

```math
\begin{gathered}
y=\mu(Y'+K),\qquad z'=\mu(P'+K),\qquad
\ell=\mu(Y\setminus Y')+\mu(P\setminus P')<t,\\
\rho=y+z'-b-s+\ell<g-t,\qquad
L=t+(1-\ell/t)(g-\rho-t)\le g-\rho,\qquad
Y'=Y\cap(Y'+K).
\end{gathered} \tag{5}
```

The analogous equality holds for $`P'`$.
For a prescribed real threshold, we can apply these alternatives
on products with arbitrarily large cyclic groups of order $`7^j`$,
taking inverse images and rounding the threshold down. The condition
on $`\lambda`$ persists because $`7\equiv1\bmod3`$. All resulting
inequalities below are continuous at the desired threshold.
We detail the use of this limit in §3 as well.

To prove (1) it suffices by averaging to work with one set $`Y`$
of density $`b`$ and $`\delta=1+\lambda-3b`$. Let
$`B_0=\int_C r_Y`$ and suppose $`\delta<a/5`$.
Apply the lemma to $`Y,-Y`$. Since we subtract at most $`t(1-\mu C)`$
to restrict to $`C`$, we have

```math
3B_0\ge t(a-2\delta+3\lambda-3L). \tag{6}
```

In the structured case $`y=z'`$. Indeed each occupied coset on
either side contains at least $`g-\rho>t`$ of the ambient mass
in the trimmed set, and so its negative is occupied on the other
side as well, since $`\ell<t`$.

If $`1/g`$ is two modulo three we have $`L\le g\le\lambda`$.
Write otherwise $`1/g=3k+1`$. For $`y\ge(k+1)g`$,

```math
\rho\ge2(y-b)\ge(4g+2\delta-2\lambda)/3,\qquad
L\le\min(g,g-\rho)\le(\lambda-\delta)/2.
```

For $`y\le kg`$ we have $`g\le\delta+3\ell/2`$, since
$`\ell\ge2(b-y)`$. Thus

```math
L\le t+(1-\ell/t)(\delta+3\ell/2-t)
  \le \delta+\frac{(5t/2-\delta)_+^2}{6t}.
```

The quadratic upper bound follows by maximizing over $`\ell\ge0`$.
For $`\delta\le0`$ we also have $`L\le4t/3`$ by dropping $`\delta`$
in the first bound.

For $`\delta\le0`$ take $`t=\max(3a/20,-3\delta/8)`$. It suffices in (6)
to check

```math
\min(t(a-2\delta-4t),\,t(a-\delta/2))\ge3a(a-5\delta)/50.
```

For $`\delta\ge-2a/5`$ the first term achieves equality.
For $`\delta\le-2a/5`$ the two terms coincide and their excess is
$`3(-\delta-2a/5)(-5\delta+4a)/80`$.

For $`0\le\delta<a/5`$ take $`t=a/10`$ if $`\delta\le a/10`$, and
$`t=2a/25`$ otherwise. We need only check

```math
\min\left(t(a-2\delta-4t),\
t(a-5\delta)-(5t/2-\delta)_+^2/2\right)
  \ge3a(a-5\delta)/50.
```

In both ranges subtraction of the right side gives concave
functions in $`\delta`$, so substitution of the endpoints suffices.
All chosen thresholds are legal since $`a\le2`$, $`\delta\ge-2`$
and $`b=(1+\lambda-\delta)/3`$. This proves (1).

## 3. Two layers

Here the underlying group for (5) is $`H`$. Take any two sets
$`Y,Z\subseteq H`$ with relative densities $`b,c`$, respectively.
Write

```math
v(h)=\mu_H((Y+h)\cap Z),\quad
\delta=1+\lambda-3(b+c)/2,\quad e=v(0).
```

We claim, for $`D\subseteq H`$ of relative density $`d>0`$,

```math
W:=\mathbb E_{h\in D}[r_Y(h)+r_Z(h)+2v(h)]
  \ge d/6-\delta/2-3e/4. \tag{7}
```

Here the self-difference functions also use relative densities in $`H`$.

Assume $`b\ge c`$, interchanging the sets and negating $`D`$ otherwise.
Put $`s=b+c`$, $`z=b-c`$, $`A=\delta+e`$. Intersecting $`Y+h`$ with
$`Y\cup Z`$ gives $`W\ge z/2-A`$. We may assume
$`-d/3<A<d/3`$ since we want $`W\ge d/6-A/2-e/4`$.

### Small first layer

If $`b<d/2`$, use $`W\ge s(d+s-e-1)/d`$. Indeed integrate
$`Y+h`$ and $`Z-h`$ against $`Y\cup Z`$ for $`h\in D`$. For each fixed
starting point the measure of shifts producing a hit is at
least $`d+s-e-1`$. The sum of the two intersection measures at
a given shift is at most $`r_Y(h)+r_Z(h)+2v(h)`$.

Put $`r=s/d<1`$. Then $`W\ge d(r-r^2/2)-rA`$. Since $`A<d/3`$ gives
$`s>4/9`$, this is at least $`d/6-A/2`$. For $`r\ge1/2`$ use $`A<d/3`$,
and for $`r<1/2`$ use $`A\ge0`$.

### The popular sumset

Now $`b\ge d/2`$. Set $`t=d/4`$ if $`\delta\ge3z/2`$ and $`t=d/2`$
otherwise. Write $`\xi=t/d`$. Apply (5) with $`P=D`$ and intersect
the popular sumset with $`Y\cup Z`$. More precisely,

```math
dW\ge\int_{Y\cup Z}(1_Y*1_D)
  \ge t(b+d-L)-t(1-s+e).
```

Thus

```math
W\ge \xi(d-A+z/2+\lambda-L). \tag{8}
```

For the approximation by products described in §2, this display
holds first with the rounded threshold and its corresponding
$`\xi`$. Pass to a subsequence for one of the cases below. Its
final bounds on $`W`$ pass to the limit, since they use only
$`b,c,d,\delta,e,z`$, the threshold and $`\xi`$.

In the generic case, when $`1/g\equiv2\bmod3`$, and when $`1/g=3k+1`$
with $`y\le kg`$, we have

```math
L\le4t/3+\lambda+(1+\lambda-3b)_+.
```

Indeed in the last case use $`g\le3\ell+1-3b`$ in (5) and
$`t+(1-\ell/t)(3\ell-t)\le4t/3`$. Now
$`1+\lambda-3b=\delta-3z/2`$. When $`\delta\ge3z/2`$, (8) gives
$`W\ge d/6-\delta/2-e/4+z/2`$. Otherwise it gives
$`W\ge d/6-A/2+z/4`$. Both suffice.

If $`g=1`$, the bound $`\rho<g-t`$ gives $`b+d-1>t`$.
Thus the convolution is everywhere at least $`t`$ and
$`W\ge\xi(s-e)`$. For $`\xi=1/4`$ we have $`\delta\ge0`$ and
$`1+\lambda-s\ge(1+\lambda)/3\ge d/3`$, which gives (7).
For $`\xi=1/2`$ the comparison follows from
$`d/6+(s-e)/4\le(1+\lambda)/2`$ since $`s-e\le1`$.

### Large support in a proper quotient

It remains to treat $`1/g=3k+1>1`$ with $`y\ge(k+1)g`$.
Put $`U=Y'+K`$, $`\ell_Y=\mu_H(Y\setminus Y')`$ and
$`\rho_Y=\mu_H(U\setminus Y')=y-b+\ell_Y`$. We have

```math
3y\ge1+2g,\qquad
L\le g-\rho\le g-\rho_Y\le(g-1+3b)/3.
```

For each $`h\in D`$ such that $`U,U+h`$ meet we have $`r_Y(h)\ge L`$.
Indeed between distinct cosets of $`U`$ we lose at most the total
vacancy $`\rho_Y`$ from $`g`$. For $`h\in K`$ use
$`r_Y(h)\ge y-2\rho_Y\ge2(g-\rho_Y)`$.

If $`U,U+h`$ are disjoint, count $`Z`$ on these two copies. For
$`u\in U\cap Y`$ pay for the hits at $`u,u+h`$ by their contributions
to $`e,v(h)`$. For the remaining $`u\in U`$ pay once by $`\rho_Y`$
and for a second hit use $`r_Z(h)`$. This gives

```math
c\le1-2y+\rho_Y+e+v(h)+r_Z(h).
```

Consequently

```math
v(h)+r_Z(h)\ge y+b+c-1-\ell_Y-e\ge2L-z-t-e.
```

We conclude that $`W\ge\min(L,2L-z-t-e)`$.
If $`L\le W`$, (8) gives $`W\ge\xi(d-A)/(1+\xi)`$. Otherwise
$`2L\le W+z+t+e`$, and (8) gives

```math
W\ge\frac{\xi}{1+\xi/2}
\big((1-\xi/2)d-A-e/2\big).
```

At $`\xi=1/4`$ use $`A\ge e`$ in both bounds. At $`\xi=1/2`$ use
$`A>-d/3`$. Both give $`W\ge d/6-A/2-e/4`$, proving (7).

## 4. From two layers to (3)

First work with a single set $`Y`$ in $`G`$. For each coset of $`H`$,
pair it with its translate by $`x`$, using the two restrictions of
$`Y`$ after identifying the second coset with the first by that
translation. Apply (7) in each pair. For the uniform choice of
starting coset, $`v(0)`$ averages to $`r_Y(x)`$, and for $`h\in H`$,
$`v(h)`$ averages to $`r_Y(h+x)`$. The two within-layer terms in
(7) together average to $`2r_Y(h)`$. Therefore division by two and
averaging over the family of $`Y`$ gives (3).
