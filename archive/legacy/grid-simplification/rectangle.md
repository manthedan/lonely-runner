# Primitive directions in a rectangle

[Main results and proof index](README.md)

## 1. The bound

Let $`\Lambda`$ be a planar lattice of covolume $`1/C`$, with $`C\ge1`$. In the open square $`(-1,1)^2`$ there are at most

```math
\lceil 2C\rceil+1
```

pairs of opposite primitive vectors of $`\Lambda`$.

In the [Farey calculation](cells.md#2-cells), take the image of $`\mathbb Z^2`$ in coordinates $`(h/C,e)`$. The absolute determinant of this map is $`1/C`$. Off the null boundaries, every candidate gives a primitive pair in the open square. Only one sign has $`h>0`$. Thus the bound applies directly.

## 2. Parallel rows

Choose a shortest nonzero lattice vector in the $`\ell^1`$ norm. By reflections and coordinate exchange let it be $`v=(a,b)`$ with $`a\ge b\ge0`$. Set

```math
H=C(a+b),\qquad u=a/(a+b),\qquad K=2C/H^2.
```

Then $`K\ge1`$. Indeed the open $`\ell^1`$ ball of radius $`(a+b)/2`$ has disjoint lattice translates, so its area $`(a+b)^2/2`$ is at most $`1/C`$.

The vector $`v`$ is primitive, so complete it to a lattice basis $`v,w`$ of determinant $`1/C`$. Write $`m`$ for the largest nonnegative integer strictly below $`H`$. Row zero contributes at most one pair. All other pairs have one representative $`i v+jw`$ with $`1\le j\le m`$. For real $`0\le t<H`$ let $`L(t)`$ be the length of the open interval of real $`i`$ for which $`iv+tw`$ lies in the square. Its supporting line is given by $`C\det(v,\cdot)=t`$. Direct intersection gives

```math
L(0)=2/a=K H/u,\qquad
L(t)=\min\left(L(0),\frac{K(H-t)}{2u(1-u)}\right),
```

omitting the second entry if $`b=0`$. This is nonincreasing and concave. Its integral over $`[0,H]`$ is $`2C`$ by the area of the half square and the basis determinant. Write $`L_j=L(j)`$. We have

```math
L_j>\min(m,2(m-j)),\qquad
\sum_{j=1}^m L_j\le 2C,\qquad
2C-\sum_{j=1}^m L_j\ge (L_0-L_m)/2. \tag{1}
```

The first inequality uses $`H>m`$ and $`K\ge1`$. The second follows by monotonicity and the last by integrating the chords from zero to $`m`$.

## 3. Rounding and primitivity

Let $`n_j`$ count primitive representatives in row $`j\ge1`$. There are at most $`\lceil L_j\rceil`$ consecutive integral possibilities before requiring primitivity. For even $`j`$ we must exclude even $`i`$. Hence

```math
n_j\le \lceil L_j\rceil -
  1_{2\mid j}\left\lfloor\frac{\lceil L_j\rceil}{2}\right\rfloor.
```

It suffices to prove $`\sum_{j=1}^m n_j<2C+1`$. This holds for $`m\le1`$ by (1). For $`m\ge5`$ the saving from parity is at least

```math
S(m)=\sum_{2\mid j,\ 1\le j\le m}
\min(\lceil m/2\rceil,m-j)\ \ge\ m-1
```

by the strict lower bound in (1). Indeed $`S(5)=4`$, $`S(6)=5`$, and on increasing $`m`$ by two the terms at $`j=2`$ and the largest even $`j\le m`$ each increase by at least one. Since rounding adds strictly less than $`m`$, this proves the bound.

For $`2\le m\le4`$ we are again done if parity saves at least $`m-1`$. A saving of $`m-2`$ suffices whenever $`L_0-L_m\ge2`$, by the last inequality of (1).

* If $`m=2`$, the only remaining case has $`L_2\le1`$ and $`L_0<3`$. Then $`n_1+n_2\le4<2C`$ since $`2C\ge H^2>4`$.
* If $`m=3`$, parity saves at least one since $`L_2>2`$. We need only consider $`L_2\le3`$. Then $`L_2<L_0`$, so the decreasing linear part gives $`L_3/L_2=(H-3)/(H-2)\le1/2`$. This suffices if $`L_0\ge4`$. Otherwise $`n_1\le4`$, $`n_2\le2`$, $`n_3\le3`$, so their sum is at most $`9<2C`$.
* If $`m=4`$, the second row saves at least two since $`L_2>4`$. We need only consider $`L_4\le1`$, when $`L_0>4`$ gives the required difference.

This proves the bound.

For $`C>1`$ the count is sharp for planar lattices. Choose $`b<1`$ close enough to one that $`a=1/(Cb)<1`$ and $`2/a>\lceil2C\rceil-1`$. Take the basis $`(a,0),(s,b)`$ and choose $`s`$ so that $`\lceil2C\rceil`$ consecutive points in row one are centered on the vertical axis. These points lie in the open square and are primitive. Row zero supplies one more pair.
