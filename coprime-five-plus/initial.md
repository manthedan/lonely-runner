# 4. Initial estimate when the least tested prime is seven and the target comes from 29

Use the notation of [§3](README.md#3-removing-masks-in-stages).
In this section

```math
\ell=29,\quad q=7,\quad P=(7,13,19,29,31),\quad T_0=10/29.
```

We prove $`e>0`$. Suppose otherwise. Then $`b\le1/3`$,
so (5) gives

```math
c>c_0=12/29,\qquad b>\tfrac13-(c-c_0)/6. \tag{8}
```

Define

```math
Z(x)=\sum_{\varnothing\ne J\subseteq I}w_{J\cup\{0\}}x_J,
  \qquad \tau=Z(X).
```

Thus the contribution of nonempty remaining masks to $`c`$ is
at most $`Z(x)\le\tau`$. The checker verifies

```math
\tau+\tfrac13+\tfrac1{2500}<c_0. \tag{9}
```

In particular there are elements of $`C`$ with empty remaining mask.

Choose a nonzero coset of $`H`$ with density at least $`b`$ and translate
the part of $`A`$ in it to a subset of $`H`$. This subset is nonempty
by (8). Its difference set avoids the elements of $`C`$ with empty
remaining mask. Let $`d`$ be the index of its stabilizer in $`H`$
and $`s`$ the number of cosets of this stabilizer meeting the
translated subset. We have $`s/d\ge b`$. Kneser's theorem leaves
at most $`d+1-2s`$ cosets for the elements of $`C`$ with empty
remaining mask, so $`d>1`$ and $`1\le s\le d/2`$. In any coset the
prime residues not restricted by the period are still uniform.
In detail, for actual $`p_i`$ with $`i\in I`$ and $`p_i\nmid d`$,
the residues at such primes are jointly uniform, since in the
cyclic group $`H`$ we have fixed only one class modulo $`d`$.
Consequently

```math
c\le Z(x)+t\,U(x),\qquad
t=\frac{d+1-2s}{d},\quad U(x)=\prod_{\substack{i\in I\\p_i\nmid d}}
(1-x_i). \tag{10}
```

A dummy coordinate contributes one to the product. By (8)
we have $`t<1/3+1/d+(c-c_0)/3`$.

**Large indices.** For $`d\ge2500`$ use $`U(x)\le1`$ in (10).
We obtain $`c<\tau+1/3+1/2500+(c-c_0)/3`$, contradicting (9).

**Intermediate indices.** Suppose $`100\le d<2500`$. At most
two primes indexed by $`I`$ divide $`d`$, since $`13\cdot19\cdot29>2500`$.
Put $`t_0=1/3+1/100<T_0`$. The expression $`Z(x)+t_0 U(x)`$ is
nondecreasing in each $`x_i`$. Indeed the linear term of $`Z`$
alone has coefficient $`w_{\{0,i\}}\ge T_0`$, whereas the slope
from $`t_0 U`$ is at least $`-t_0`$. Replacing each $`x_i`$ by $`X_i`$
therefore gives

```math
c<\tau+t_0(1-1/29)(1-1/31)+(c-c_0)/3.
```

The first two terms total less than $`c_0`$, another contradiction.

**Small indices.** For $`d<100`$ at most one prime indexed by
$`I`$ divides $`d`$. For every $`d\in\mathcal D`$ below 100, every
$`1\le s\le\lfloor d/2\rfloor`$, and every $`j\in I`$, use

```math
F_j(x)=Z(x)+t\prod_{\substack{i\in I\\i\ne j}}(1-x_i).
```

Omit a prime dividing $`d`$ if present, and otherwise any one
prime, so $`c\le F_j(x)`$ by (10). Since $`F_j`$ is affine separately
in each variable, its maximum on $`0\le x_i\le X_i`$ occurs at a
corner. At every corner the checker verifies

```math
F_j(x)\le c_0\quad\text{or}\quad
F_j(x)+6s/d\le7T_0.
```

For fixed $`d,s`$ these alternatives together just give a single
upper bound, the larger of $`c_0`$ and $`7T_0-6s/d`$.
This contradicts (5) and (8), proving the claim.

All numerical checks in this section are made by `initial_29`
in [check.py](check.py).
