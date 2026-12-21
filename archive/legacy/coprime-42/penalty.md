# An improved density penalty

[Main theorem](README.md) · [Conditional iteration](iteration.md)

## 1. The raw deficit

In a finite abelian group $`F`$ of order prime to six, take normalized
counting measure $`\mu`$. Let $`0\le\lambda\le1/5`$ be at least $`1/m`$
for every divisor $`m\equiv2\bmod3`$ of $`|F|`$. Fix sets $`C,Y\subseteq F`$ and write

```math
\begin{gathered}
a=3\mu C-1-\lambda>0,\quad b=\mu Y,\quad
\delta=1-3b,\quad r_Y(x)=\mu(Y\cap(Y-x)),\\
B_0=\int_C r_Y.
\end{gathered}
```

Here $`\delta`$ uses the ordinary third, irrespective of the comparison
density $`T=(1+\lambda)/3`$. We claim

```math
50 B_0\ge a(a-5\delta). \tag{1}
```

We follow the [density penalty proof](../coprime-rough/estimates.md#2-the-density-penalty),
keeping more of the gain when the group order has a divisor two modulo three.
Assume $`\delta<a/5`$, since otherwise (1) is immediate. The
popular sumset lemma used there, applied to $`Y,-Y`$ at threshold
$`0<t\le b`$, gives

```math
3B_0\ge t(a+\lambda-2\delta-3L). \tag{2}
```

In detail, $`\int\min(t,r_Y)\ge t(2b-L)`$ and restriction to $`C`$
subtracts at most $`t(1-\mu C)`$. Either $`L=4t/3`$, or we have
the structured alternative from
[the same proof, (5)](../coprime-rough/estimates.md#2-the-density-penalty).
There $`g`$ is the reciprocal of a divisor $`m`$ of the group order,
and the two trimmed sets meet the same number of subgroup cosets.
Indeed each such coset on one side has mass at least
$`g-\rho>t`$ in the trimmed set. Its negative is therefore occupied
on the other side after total trimming loss $`l<t`$.
Writing $`y`$ for the common mass after filling the occupied cosets,

```math
\begin{gathered}
\rho=2(y-b)+l\ge0,\qquad
L=t+(1-l/t)(g-\rho-t)\le g-\rho,\qquad
l\ge2(b-y).
\end{gathered}
```

For arbitrary real thresholds use inverse images on products with
cyclic groups of order $`7^j`$ and round $`t`$ down as in the cited proof.
The assumption on $`\lambda`$ persists. All bounds below on (2)
pass to the limit directly.

Write $`m=3k+\epsilon`$ with $`\epsilon=1,2`$. When $`y\le kg`$,
$`\epsilon g\le\delta+3l/2`$. Thus

```math
L\le t+(1-l/t)(\delta+3l/2-t)
  \le\delta+\frac{(5t/2-\delta)_+^2}{6t}.
```

Here and below $`u_+=\max(u,0)`$. For $`\delta\le0`$, dropping $`\delta`$
in the middle expression also gives $`L\le4t/3`$.

When $`y\ge(k+1)g`$ and $`\epsilon=1`$, the bound
$`\rho\ge(4g+2\delta)/3`$ gives
$`L\le\min(g,(-g-2\delta)/3)\le-\delta/2`$.
When $`y\ge(k+1)g`$ and $`\epsilon=2`$, we have instead
$`\rho\ge(2g+2\delta)/3`$, and hence $`L\le(\lambda-2\delta)/3`$.
In either case (2) gives $`3B_0\ge ta`$ since in the first case
the bound forces $`\delta<0`$.

For $`0\le\delta<a/5`$, take $`t=a/10`$ if $`\delta\le a/10`$ and
$`t=2a/25`$ otherwise. In addition to $`ta\ge3a(a-5\delta)/50`$,
we have

```math
\min\left(t(a-2\delta-4t),
\ t(a-5\delta)-(5t/2-\delta)_+^2/2\right)
  \ge3a(a-5\delta)/50.
```

This follows by substituting each endpoint of the two ranges,
since both differences are concave in $`\delta`$. For $`\delta<0`$
put $`u=-\delta`$ and $`t=\max(3a/20,3a/50+3u/10)`$. Then

```math
\min\left(ta,\ t(a+2u-4t)\right)\ge3a(a+5u)/50.
```

The second term achieves equality for $`u\le3a/10`$, the first
otherwise. All thresholds are legal by $`a\le2`$, $`b=(1-\delta)/3`$
and $`-2\le\delta<a/5`$. This proves (1).

## 2. Consequences at a tested prime

Return to the notation of the [main theorem](README.md) and suppose
$`|A|\ge \lfloor Tn\rfloor`$. For a tested prime $`p`$ put
$`F=H_p`$, $`C=A\cap H_p`$. Let $`Y_i\subseteq F`$ be the other $`p-1`$
fibers translated into $`F`$, choosing any representatives.
Set

```math
\begin{gathered}
a_p=3\mu C-1-\lambda,\qquad
\Delta_p=1+\lambda-3\mathbb E_i\mu Y_i,\qquad D_p=(\Delta_p)_+,\\
B_p=\mathbb E_i\int_C r_{Y_i}.
\end{gathered}
```

Here $`i`$ is uniform on the nonzero labels. If $`a_p>0`$, averaging
(1) gives

```math
50B_p\ge a_p(a_p+5\lambda-5\Delta_p). \tag{3}
```

Define $`d_p`$ as the nonnegative solution of

```math
(p-1)d_p\big((p-6)d_p+5\lambda\big)
=\begin{cases}
  50B_p&\lambda>0,\\
  65B_p&\lambda=0.
\end{cases} \tag{4}
```

We show

```math
D_p\le d_p,\qquad a_p\le(p-1)d_p. \tag{5}
```

For $`\lambda>0`$, $`Tn`$ is integral and total density gives
$`a_p\ge(p-1)\Delta_p`$. Thus if $`\Delta_p>0`$, (3) implies the
first bound in (5). For either value of the coefficient in (4),
once the first bound is proved the second follows by contradiction.
If $`a_p>(p-1)d_p`$, the right side of (3) is strictly greater than
the left side of (4).

## 3. Integrality at the ordinary third

Suppose $`\lambda=0`$ and $`\Delta_p>0`$. All prime divisors of $`n`$
are one modulo three. Put

```math
m=n/p,\qquad h=m a_p,\qquad
d_i=m(1-3\mu Y_i),\qquad N_i=m^2\int_C r_{Y_i}.
```

Thus $`h\equiv2\bmod3`$, $`d_i\equiv1\bmod3`$, and $`N_i`$ is a
nonnegative integer. Total density gives

```math
0<(p-1)m\Delta_p=\sum_i d_i\le h+1.
```

The sum is divisible by three, so $`h\ge2`$. For $`h\ge11`$, (3)
and the upper bound on $`\Delta_p`$ give

```math
\frac{(p-1)(p-6)\Delta_p^2}{50B_p}
  \le\frac{(h+1)^2}{h\big(h-5/(p-6)\big)}<\frac{13}{10}.
```

The last bound uses $`p\ge13`$. For $`h=2,5,8`$, it suffices instead
to show

```math
\sum_i N_i\ge\frac{(h+1)^2(p-6)}{65}. \tag{6}
```

When $`d_i=-u<0`$, apply (2) with $`\delta=-u/m`$. The case
$`\epsilon=2`$ is absent, so the popular sumset loss
$`L`$ in (2) is bounded by $`\max(4t/3,u/(2m))`$.
With $`t=(h+2u)/(8m)`$ for $`u\le h`$ and $`t=3u/(8m)`$ otherwise,
this gives

```math
N_i\ge\begin{cases}
  (h+2u)^2/48 &u\le h,\\
  u(h+u/2)/8 &u\ge h.
\end{cases}
```

Both thresholds are at most $`\mu Y_i=(1+u/m)/3`$ since
$`h,u\le2m`$. We obtain the bounds in the middle column below.

```math
\begin{array}{c|c|c}
  h & \text{lower bound on }N_i & \text{lower bound on }\sum_i N_i\\\hline
  2 &(1-d_i)/5 &(p-4)/5\\
  5 &2(1-d_i)/3 &2(p-7)/3\\
  8 &1+2(1-d_i)/3 &5(p-1)/3-6
\end{array}
```

For $`u=2`$ round the preceding bound up to $`1,2,3`$, respectively.
For $`u\ge5`$ compare directly. At $`d_i\ge1`$ use nonnegativity except
when $`h=8,d_i=1`$, where (1) gives $`N_i>0`$. Summing gives the last
column, which implies (6) since $`p\ge13`$. This completes (5).
