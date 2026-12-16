# Stronger estimates on two differences

[Main theorem](README.md) · [Triple weights](weights.md) · [Checker](check.py)

Let $`F`$ be a finite abelian group of order prime to six and let
$`0\le\lambda\le1/5`$ satisfy $`m\lambda\ge1`$ for every divisor
$`m\equiv2\bmod3`$ of $`|F|`$. Use normalized counting measure.
For a finite family of subsets $`Y`$ of $`F`$ with any probability
weights put

```math
r_Y(x)=\mu(Y\cap(Y-x)),\quad \phi(x)=\mathbb E_Y r_Y(x),\quad
\Delta=1+\lambda-3\mathbb E_Y\mu Y.
```

Fix $`x\in F`$, any subgroup $`H\le F`$ and $`D\subseteq H`$ of relative
density $`d>0`$. We prove

```math
\begin{aligned}
  \mathbb E_{h\in D}\big(\phi(h)+\phi(h+x)\big)
  &\ge \tfrac{71}{400}d-\tfrac25\Delta-\tfrac12\phi(x)
  &&(H=F),\quad(1)\\
  \mathbb E_{h\in D}\big(\phi(h)+\phi(h+x)\big)
  &\ge \tfrac{27}{200}d-\tfrac{23}{80}\Delta-\tfrac38\phi(x)
  &&(H\le F).\quad(2)
\end{aligned}
```

These refine estimates (4) and (3) of
[the proof for primes from 29 on](../coprime-rough/estimates.md#1-three-estimates).
The two estimates here use the same popular sumset lemma, with
the real threshold convention and the structured loss bound
given [there in (5)](../coprime-rough/estimates.md#2-the-density-penalty).

## 1. Unrestricted shifts

First take one set $`Y`$ of density $`b`$ and write $`\delta=1+\lambda-3b`$,
$`r=r_Y`$, $`e=r(x)`$. Define

```math
Q(t,u)=u_++\frac{(4t-u_+)_+^2}{12t}\ge4t/3.
```

In the [local collision inequality](../sum-free-stability/collisions.md#1-local-inequality)
we may take

```math
\int_F\left(1-\frac{r(h)+r(h+x)}t\right)_+
  \le\big(\delta+e+\max(Q(t,\delta),e/2)\big)_+. \tag{3}
```

Here is the change to that proof. For $`t\ge b`$, the upper bound
$`1-2b^2/\max(t,b+e)`$ there suffices using
$`3b\le2b^2/t+4t/3`$ and, for $`b>0`$,
$`2/(1+u)+u\ge2\sqrt2-1>5/3`$ at $`u=e/b`$.
For $`t<b`$, all branches there already give the desired bound
except possibly the structured case of quotient order
$`1/g=3k+1`$ and filled support $`y\le kg`$.
There $`g\le3l+\delta`$ for total trimming loss $`l<t`$, so the loss
parameter in that proof satisfies

```math
L\le t+(1-l/t)(3l+\delta_+-t)
  \le Q(t,\delta)
```

by maximizing the quadratic in $`l\ge0`$. This proves (3).

Suppose now $`H=F`$. Divide $`\delta,e`$ and the threshold by $`d`$,
calling the resulting parameters $`u,v,t`$ respectively. Put
$`W=\mathbb E_{h\in D}(r(h)+r(h+x))/d`$. Then $`W\ge\max(0,-u-v)`$
by [the elementary intersection bound](../sum-free-stability/collisions.md#1-local-inequality).
For $`0<t\le1`$, (3) implies

```math
W\ge t\big(1-u-v-\max(Q(t,u),v/2)\big).
```

Indeed integrate the expression before taking the positive part
in the integrand over $`D`$, using homogeneity of $`Q`$.
If $`u+v+\max(Q(t,u),v/2)<0`$, the display follows instead from
$`W\ge-u-v`$, $`t\le1`$ and $`Q(t,u)\ge t`$.

We want $`W\ge0.1775-0.4u-0.5v`$. For $`u\le0`$ use $`t=0.4`$,
so the two lower bounds inside the minimum are
$`14/75-0.4u-0.4v`$ and $`0.4-0.4u-0.6v`$. Both suffice for
$`v\le2.225`$. For larger $`v`$ use $`W\ge\max(0,-u-v)`$.

For $`u\ge0`$ we may assume the target is positive, so
$`u<0.44375`$ and $`v<0.355`$. Take $`t=3/8-u/2`$, for which $`4t>u`$.
The expression with $`Q`$ is
$`3/16-u/2+u^2/4-tv`$, exceeding the target by
$`(u-1/5)^2/4+(1/2-t)v`$ or more. For the other expression the
difference is

```math
0.1975-0.475u+0.5u^2+(-0.0625+0.75u)v>0.
```

This follows by minimizing the quadratic and using $`v<0.355`$.
Multiplying by $`d`$ and averaging proves (1).

## 2. Shifts inside a subgroup

Following [the two-layer proof](../coprime-rough/estimates.md#3-two-layers),
take $`Y,Z\subseteq H`$ of relative densities $`b,c`$. For the present
calculation all measures and self-difference functions are in $`H`$.
Put

```math
v(h)=\mu_H((Y+h)\cap Z),\quad \delta=1+\lambda-3(b+c)/2,
  \quad e_0=v(0).
```

We prove

```math
\mathbb E_{h\in D}\big(r_Y(h)+r_Z(h)+2v(h)\big)
  \ge0.27d-0.575\delta-0.75 e_0. \tag{4}
```

This yields (2) immediately. Indeed for a subset of $`F`$, use
its restrictions to pairs of cosets separated by $`x`$, identified
by that translation. Averaging (4) over the starting coset
and dividing by two gives (2) for a single set, exactly as in
[the earlier argument](../coprime-rough/estimates.md#4-from-two-layers-to-3).
Average again over the family.

For (4) assume $`b\ge c`$, exchanging the two sets and negating $`D`$
otherwise. Use the variables

```math
a=(\delta+e_0)/d,\quad e=e_0/d,\quad z=(b-c)/d,\quad r=(b+c)/d.
```

Let $`I_+`$ be the mean of $`r_Y(h)+v(h)`$ on $`D`$ divided by $`d`$,
and $`I_-`$ the mean of $`r_Z(h)+v(h)`$ divided by $`d`$.
Write $`W=I_++I_-`$. Suppose for a contradiction that

```math
W<R=0.27-0.575a-0.175e.
```

For either direction, let $`q=z`$ for $`I_+`$ and $`q=-z`$ for $`I_-`$.
Then

```math
I_\pm\ge\max(0,q/2-a).
```

For the first direction intersect $`Y+h`$ with $`Y\cup Z`$.
For the second intersect $`Z-h`$ with the same union.
It follows that $`R>\max(0,-2a,z/2-a)`$. In particular

```math
-1\le a\le1,\qquad 0\le e,z\le2.
```

Also

```math
r\ge2(1-a+e)/3,\qquad W\ge r(1-r/2-a). \tag{5}
```

The first inequality uses $`d\le1`$ in the definition of $`\delta`$.
For the second integrate the same intersections against $`h\in D`$.
Each starting point has at least $`d+b+c-e_0-1`$ mass of shifts
producing a hit, giving
$`W\ge(b+c)(d+b+c-e_0-1)/d^2\ge r(1-r/2-a)`$.

## 3. Directed popular sumset bounds

For either direction let $`\xi`$ satisfy
$`0<\xi\le1`$ and $`2\xi\le r+q`$. We have

```math
\begin{aligned}
  I_\pm &\ge \xi\min\big(r-e,\ 1-a+q/2-L_*\big),\\
  L_* &= \max\left(
    Q(\xi,a-e-3q/2),\ R,\ (R+q+\xi+e)/2
    \right).
\end{aligned} \tag{6}
```

To prove this it suffices to treat the first direction without
requiring an ordering of $`b,c`$, taking $`q=(b-c)/d`$. This allows
the second direction by interchange and negation. Apply the
popular sumset lemma to $`Y,D`$ at $`t=\xi d\le\min(b,d)`$.
Intersect the resulting convolution with $`Y\cup Z`$. Thus

```math
d^2 I_+\ge t(b+d-L)-t(1-b-c+e_0),
  \qquad I_+\ge\xi(1-a+q/2+(\lambda-L)/d).
```

In the generic case $`L=4t/3`$. If the structured quotient order
$`1/g`$ is two modulo three then $`L\le g\le\lambda`$. When
$`1/g=3k+1`$ and the filled support of $`Y`$ has mass $`y\le kg`$,
use the estimate from §1 with $`1+\lambda-3b`$ in place of
$`\delta`$. This gives $`L/d\le Q(\xi,a-e-3q/2)`$.
When $`g=1`$, the convolution is everywhere at least $`t`$ since
$`\rho<g-t`$ forces $`b+d-1>t`$. Then $`I_+\ge\xi(r-e)`$.

In the remaining structured case $`1/g=3k+1>1`$, $`y\ge(k+1)g`$,
the [large-support estimate](../coprime-rough/estimates.md#large-support-in-a-proper-quotient)
gives

```math
dW\ge\min(L,\ 2L-(b-c)-t-e_0).
```

For clarity, this estimate uses no ordering of the two sizes.
Write $`U`$ for the filled support of the trimmed $`Y`$,
$`l_Y`$ for the mass of $`Y`$ outside $`U`$ and $`\rho_Y=y-b+l_Y`$.
Then $`L\le g-\rho_Y\le(g-1+3b)/3`$. At any $`h\in D`$, if
$`U+h`$ meets $`U`$, then $`r_Y(h)\ge L`$ by subtracting vacancies
between distinct cosets, or by $`y-2\rho_Y\ge2g-2\rho_Y`$ for
a shift inside the subgroup. If disjoint, the hits of $`Z`$ on
$`U,U+h`$ have total mass at most $`\rho_Y+e_0+v(h)+r_Z(h)`$.
Indeed points of $`U\cap Y`$ use $`e_0,v(h)`$, and over each point
of $`U\setminus Y`$ a second hit uses $`r_Z(h)`$. Consequently

```math
v(h)+r_Z(h)\ge y+b+c-1-l_Y-e_0\ge2L-(b-c)-t-e_0,
```

using $`3y\ge1+2g`$. This proves the large-support estimate.
Since $`W<R`$, we obtain
$`L/d\le\max(R,(R+q+\xi+e)/2)`$. All the alternatives therefore
imply (6), including for real thresholds by continuity.

## 4. Interval verification of (4)

The function $`Q(\xi,u)`$ admits the upper bound

```math
\max\left(4\xi/3,\ 4\xi/3+u/2,\ 2\xi/3+5u/6,\ u\right).
```

Use chords on $`[0,2\xi]`$ and $`[2\xi,4\xi]`$. We give the
details of the finite check to make its rounding explicit.
The function `layers()` in [check.py](check.py) starts with
the full box in $`a,e,z`$ from §2, bisecting a longest side
when the following tests do not exclude the box. Write its
intervals as $`[a,A],[e,E],[z,Z]`$, now using lower-case letters
for lower bounds. Compute an upper bound $`R^*`$ for $`R`$ at
the lower endpoints. Reject if
$`R^*\le\max(0,-2A,z/2-A)`$. Let $`r_0=2(1-A+e)/3`$ rounded down.
If $`r_0(1-r_0/2-A)\ge R^*`$, replace $`r_0`$ by

```math
1-A+\sqrt{(1-A)^2-2R^*}
```

rounded down. This is still a lower bound for $`r`$ by (5) and
$`W<R^*`$, since the quadratic is at least $`R^*`$ from the old
lower bound through that upper root.

In each direction take $`[q,q']=[z,Z]`$ or $`[-Z,-z]`$.
Start with the lower bound $`\max(0,q/2-A)`$. For each

```math
\xi\in\{1/8,1/6,1/5,1/4,1/3,3/8,2/5,1/2\}
```

with $`r_0+q\ge2\xi`$, take (6) with the lower bound
$`\xi\min(r_0-E,1-A+q/2-L^*)`$. Here $`L^*`$ uses the chord
bound at $`u=A-e-3q/2`$, together with $`R^*`$ and
$`(R^*+q'+\xi+E)/2`$. Take the maximum in each direction
separately. Reject if their sum is at least $`R^*`$.

All bounds are rounded outwards to multiples of
$`1/(1200\cdot2^{15})`$. The checker visits 3,493 boxes,
including those bisected, and excludes the whole initial box.
This proves (4) and hence (2).
