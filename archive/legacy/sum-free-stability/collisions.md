# Collision control from a popular sumset

[Main inverse theorem](README.md)

We estimate the Schur triple count inside a subgroup of prime
index using the count of triples outside. Section 6 gives the
result with an explicit constant and applies it to coprime sums.
The underlying sumset theorem is
[Grynkiewicz and Wang, Theorem 1.8](https://arxiv.org/pdf/2601.17922#page=4).
We address the structured alternative as well as the generic bound.

## 1. Local inequality

Suppose $`G`$ is a finite abelian group of order coprime to six.
Let $`0\le\lambda\le1/5`$ be such that every divisor $`m`$ of its
order congruent to two modulo three has $`m\lambda\ge1`$.
Use normalized counting measure everywhere.
Write $`Y\subseteq G`$, $`b=\mu(Y)`$, $`\delta=1+\lambda-3b`$ and

```math
r(x)=\mu(Y\cap(Y-x)).
```

Then for any $`x\in G`$ and $`t>0`$,

```math
\int_G\left(1-\frac{r(h)+r(h+x)}{t}\right)_+\,dh
  \le \left(\delta+\delta_+ +\tfrac32 r(x)+\tfrac43 t\right)_+. \tag{1}
```

The argument will also give the stronger alternative replacing
$`\delta+\delta_++3r(x)/2`$ by $`\delta+\max(\delta_+,r(x)/2)+r(x)`$.

For $`t\ge b`$ use $`r(h)+r(h+x)\le b+r(x)`$ by taking the union of the two
translated copies of $`Y`$ meeting $`Y`$. Its integral is $`2b^2`$. Thus
the left side of (1) is at most $`1-2b^2/\max(t,b+r(x))`$.
We have $`3b\le 2b^2/t+4t/3`$ and also

```math
3b\le 2b^2/(b+r(x))+3r(x)/2+4b/3
```

when $`b>0`$, proving the claim.

Assume $`t<b`$. By passing to $`G\times\mathbf Z/7^j`$ and using inverse
images we may first prove (1) for $`T=t|G|`$ an integer at least two,
then use continuity. Take

```math
P=\{h:r(h)+r(h+x)<t\},\qquad s=\mu(P).
```

If $`s\le t`$ and $`\delta+r(x)\ge0`$ nothing remains to prove.
When $`\delta+r(x)<0`$ we have

```math
r(h)+r(h+x)\ge -\delta-r(x) \tag{2}
```

by intersecting a translate of $`Y`$ with $`Y\cup(Y-x)`$.
If $`P\ne\varnothing`$ the integral is therefore at most
$`t+\delta+r(x)`$ when $`s\le t`$. The empty case is immediate.

Let $`s>t`$ and let $`R(z)=\mu(\{h\in P:z-h\in Y\})`$.
Then

```math
\int_P(r(h)+r(h+x))\,dh
\ \ge\ \int_G\min(t,R(z))\,dz-t(1-2b+r(x)). \tag{3}
```

Indeed on $`Y\cup(Y-x)`$ the left counts at least the full integral
of $`R`$. If
$`\int\min(t,R)\ge t(s+b)-4t^2/3`$, this gives (1).

Otherwise apply Grynkiewicz and Wang's Theorem 1.8 to $`Y,P`$ at
threshold $`T`$. Write $`Q=\{z:R(z)\ge t\}`$ and $`H`$ for its stabilizer,
$`g=\mu(H)`$. The structured alternative, using the maximal choices
of their Proposition 2.1, gives $`Y'\subseteq Y`$, $`P'\subseteq P`$
with $`Q=Y'+P'`$ and

```math
\begin{gathered}
y=\mu(Y'+H),\qquad z=\mu(P'+H),\qquad
\ell=\mu(Y\setminus Y')+\mu(P\setminus P')<t,\\
\rho=y+z-b-s+\ell<g-t,\qquad
\int_G\min(t,R)\ \ge\ t(s+b)-t^2-(t-\ell)(g-\rho-t).
\end{gathered}
```

The strict bound on $`\rho`$ follows from the last inequality and our
strict upper bound. Thus the left of (1) is at most

```math
\delta+r(x)+L,\qquad
L=t+(1-\ell/t)(g-\rho-t). \tag{4}
```

If $`H=G`$, then $`s>1-b+t`$ by the bound on $`\rho`$. Each $`R(z)`$ is at
least $`b+s-1`$. Counting it on both copies of $`Y`$ with multiplicity
bounds the left of (1) by
$`s-2b(b+s-1)/t\le\delta+t`$.

If $`1/g`$ is two modulo three, then $`L\le g\le\lambda`$. In
this case retain the exact constant $`1-3b=\delta-\lambda`$ in
(4), giving $`\delta+r(x)`$ as an upper bound.

Otherwise $`1/g=3k+1`$ for some positive integer $`k`$. If $`y\le kg`$ then
$`\ell\ge b-y\ge (g-\delta)/3`$. Using $`g\le 3\ell+\delta_+`$ yields

```math
L\le t+(1-\ell/t)(3\ell-t)+\delta_+
  \le 4t/3+\delta_+.
```

Suppose instead $`y\ge(k+1)g`$. Write $`U=Y'+H`$. For every $`h\in P'`$
both $`U+h`$ and $`U+h+x`$ miss $`U`$. Indeed any overlap between distinct
cosets of the original copy would give the corresponding $`r`$ value
at least $`g-\rho>t`$, because the total vacancies in $`U`$ are at most
$`\rho`$. A shift in $`H`$ itself has $`r`$ value at least
$`y-2\rho\ge2g-2\rho>t`$.
Thus $`U+h`$ avoids $`U\cup(U-x)`$. This forces an overlap of size
at least $`3y-1\ge2g`$ between the latter two copies. Consequently
$`r(x)\ge2(g-\rho)\ge2L`$, completing (4) and the proof.

## 2. A bound that averages over sets of different sizes

For any set $`D\subset G`$ of density $`d`$ put

```math
W=\int_D(r(h)+r(h+x))\,dh.
```

Then

```math
W\ge d^2/6-d(\delta+\tfrac32 r(x))/2. \tag{5}
```

If $`d=0`$ this is clear. For any $`t>0`$ write
$`M=\max(\delta+3r(x)/2,2\delta+r(x))`$.
From §1 we have $`W\ge t(d-M-4t/3)`$ when $`M\ge-4t/3`$.
For $`M<-4t/3`$ and $`d\ge t`$, (2) gives
$`W\ge -dM\ge t(d-M-4t/3)`$ as well. Thus if $`M=\delta+3r(x)/2`$
take $`t=d/2`$. If $`M=2\delta+r(x)`$ take $`t=d/4`$, giving (5)
with the stronger coefficient $`1/2`$ instead of $`3/2`$ on $`r(x)`$.

Take any finite family of sets $`Y_i`$ and average (5) with
arbitrary probability weights. Write $`\phi`$ for the weighted mean
of their functions $`r`$ and $`\Delta`$ for the weighted mean of their
$`\delta`$ values. This gives

```math
\int_D(\phi(h)+\phi(h+x))\,dh\ge
  \frac{d^2}6-\frac d2(\Delta+\tfrac32\phi(x)). \tag{6}
```

In particular for $`C\subset G`$ write

```math
s(x)=\mu(C\cap(C-x)),\quad u(x)=\mu(C\cap(x-C)),\quad
\tau=\int_C s(x)\,dx=\int_C u(x)\,dx.
```

For $`x\in C`$ take $`D=C\cap(C-x)`$ twice and
$`D=(-C)\cap(C-x)`$ once in (6). Adding and integrating gives

```math
\int_C(2s^2+u^2)\le
  \frac{33}2\int_C(2s+u)\phi +9\Delta\tau. \tag{7}
```

Indeed the three choices take each member of an additive triple
as the fixed label once, and $`\phi`$ is even. For $`\Delta\le0`$ this
implies by Cauchy–Schwarz

```math
\left(\int_C(2s^2+u^2)/3\right)^{1/2}
  \le\frac{33}2\left(\int_C\phi^2\right)^{1/2}.
```

A further option, for $`t>0`$, is

```math
\int_G\left(1-\frac{\phi(h)+\phi(h+x)}t\right)_+\,dh
  \le \frac32 t\left(1+\frac{\Delta+3\phi(x)/2}{2t}\right)_+^2.
\tag{8}
```

Take the positive domain as $`D`$ in (6) and optimize the quadratic in
$`d`$ to obtain (8).

## 3. A linear triple estimate

Suppose $`\Delta\le0`$. Then

```math
\tau\le \frac{2025}{64}\int_C\phi. \tag{9}
```

For nonnegative numbers $`a_1,a_2,a_3`$ of positive sum,

```math
\sum_i \left(1-\frac{a_j+a_k}{3a_i}\right)_+\ge\frac23,
  \qquad\{i,j,k\}=\{1,2,3\},
```

with the term taken to be zero for $`a_i=0`$. Normalize the sum to one.
Each summand equals $`f(a_i)=(4a_i-1)_+/(3a_i)`$, defined by zero
at zero. The function is concave separately on $`[0,1/4]`$
and $`[1/4,1]`$. A minimum can thus be taken with at least two
variables at endpoints, so at $`(1,0,0),(3/4,1/4,0)`$ or
$`(1/2,1/4,1/4)`$ up to permutation, proving the bound.

For each additive triple in $`C`$ use its three $`\phi`$ values in the
display. If the sum of the three is zero, take all three summands
to be one. Bound the sum of each summand over triples by (8)
with $`t=3\phi(x)`$ and $`x`$ in the corresponding fixed position.
For $`\phi(x)=0`$ take the right limit as $`t\downarrow0`$ in (8).
For each fixed position this gives at most
$`(225/32)\int_C\phi`$. Multiplication by $`9/2`$ gives (9).

For just one $`Y`$ with $`b\ge(1+\lambda)/3`$, (1) gives in the same way

```math
\tau\le \frac{99}4\int_C r.
```

## 4. Self-differences meeting a large set of shifts

Assume $`C`$ has density $`c`$ with $`a=3c-1-\lambda>0`$. We claim

```math
\int_C r\ \ge\ \frac{(a-5\delta_++\delta_-/2)_+^2}{48}. \tag{10}
```

Here $`\delta_-=\max(-\delta,0)`$.

Write $`v=(a-5\delta_++\delta_-/2)_+`$, assuming $`v>0`$, and
take $`t=v/8`$. The bound $`a\le 2-\lambda`$ gives $`t<b`$ directly
in both cases $`\delta\ge0,\delta<0`$. Again pass to products with
cyclic groups of order $`7^j`$ and approximate $`t`$ by thresholds
with $`T=t|G|`$ integral and at least two. The condition on $`\lambda`$
is unchanged because seven is one modulo three.
The estimate we prove for every such threshold is

```math
\int_C r\ge t(v/3-4t/3).
```

At $`t=v/8`$ this gives (10). The generic alternative
$`\int\min(t,r)\ge t(2b-4t/3)`$ is sufficient, since one subtracts
at most $`t(1-c)`$ to obtain a lower bound for the integral over
$`C`$, and $`c+2b-1=\lambda+(a-2\delta)/3`$.

In the structured alternative for $`Y,-Y`$, take the subsets and
notations of §1 with $`P=-Y`$, so $`s=b`$. Now $`y=z`$. Indeed
$`g-\rho>t`$ gives more than $`t`$ in each occupied coset of either
trimmed set. The two saturated sets must be negatives, since
$`\ell<t`$. We have

```math
\int_C r\ge t(\lambda+(a-2\delta)/3-L)
```

for $`L`$ as in (4). Again, if $`1/g`$ is two modulo three we have
$`L\le g\le\lambda`$, which suffices.

Write $`1/g=3k+1`$, allowing $`k=0`$. For $`y\le kg`$ we have
$`\ell\ge 2(b-y)\ge2(g-\delta)/3`$, so $`L\le\delta_++4t/3`$
as in §1. For $`y\ge(k+1)g`$, use

```math
\rho\ge 2(y-b)\ge (4g+2\delta-2\lambda)/3,\qquad
L\le\min(g,g-\rho)\le(\lambda-\delta)/2.
```

In this case the bound on $`\int_C r`$ is at least
$`t(\lambda/2+(a-\delta/2)/3)`$, also sufficient.

Now average (10) over $`Y_i`$ as in §2. In either case
$`\delta_i\ge0`$ or $`\delta_i<0`$, we have the same linear estimate

```math
48\int_C r_i
  \ge \frac{40a^2}{121}-\frac{20a\delta_i}{11}.
```

Indeed for $`v=(a-h\delta_i)_+`$, take $`w=10a/(11h)`$ with
$`h=5`$ or $`h=1/2`$ and use $`v^2\ge2w(a-h\delta_i)-w^2`$.
Writing $`B=\int_C\phi`$, this gives

```math
5808 B\ge40a^2-220a\Delta.
```

In particular,

```math
a\ge6\Delta>0\quad\Longrightarrow\quad
\Delta^2\le 48.4 B. \tag{11}
```

## 5. Bounding the triple count at a positive mean deficit

Continue with §2, writing $`B=\int_C\phi`$ and $`d_0=\Delta`$.
Assume $`0<d_0\le 0.01`$. We claim

```math
\tau\le 352 B+24.5 d_0^2. \tag{12}
```

### 5.1. Triangles with a large value

Consider the additive triples in $`C`$ whose largest $`\phi`$ value
is $`m\ge0.03d_0`$. Each has a position $`x`$ with that largest
value. The other two values have sum at most $`2m`$, so the
integrand in (8), using the position $`x`$ and $`t=20\phi(x)`$, is
at least $`0.9`$. Thus (8) bounds their total measure by

```math
\frac3{0.9}\cdot30\left(1+\frac{100/3+3/2}{40}\right)^2
\int_C\phi\ \le\ 352B.
```

### 5.2. Triangles with three small values

Let $`C_0=\{x\in C:\phi(x)<0.03d_0\}`$. For $`x\in C_0`$ take
$`D=C_0\cap(C_0-x)`$ in (6). On $`D`$ both values of $`\phi`$ are
at most $`0.03d_0`$, whence

```math
\mu(D)\le(3+16.5\cdot0.03)d_0<3.5d_0. \tag{13}
```

We show that the set of $`x\in C_0`$ admitting such a witness
has measure at most $`7d_0`$.

Let $`G`$ act by translation on all the spaces containing the
$`Y_i`$, with disjoint union given the probability weights of §2.
Write $`Y`$ for the union of these sets, $`b_*`$ for its measure, and

```math
d(x)=\mu(Y\setminus(Y+x))=b_*-\phi(x).
```

This function is symmetric and subadditive by the triangle
inequality for symmetric differences. We have
$`b_*=(1+\lambda-d_0)/3\ge0.33`$.

For $`x,h,h+x\in C_0`$, we have

```math
d(3x)\le 2d_0+4\phi(x)+3\phi(h)+3\phi(h+x)\le 2.3d_0. \tag{14}
```

To see this, write $`S=Y`$, $`T=Y-h`$ and
$`R=\phi(x)+\phi(h)+\phi(h+x)`$. Each of the triples

```math
S,S+x,T\quad\text{and}\quad S,T-x,T
```

has union of measure at least $`3b_*-R`$. The part of $`S+x`$ outside
$`T-x`$ is bounded by the complement of the second union plus its
intersections with $`S,T`$, giving at most
$`d_0+R+\phi(x)+\phi(h+x)`$. Also the part of $`T`$ outside $`S-x`$
is bounded using the first triple shifted by $`-x`$ and the
intersections of $`T`$ with $`S,T-x`$, giving at most
$`d_0+R+\phi(h)+\phi(x)`$. Compare $`S+x,T-x,S-2x`$ successively to
obtain (14).

We include the near-period counting argument from the
[shift estimate](../coprime-twentythree/shifts.md).
For any $`0<\eta<r`$ the set

```math
U=\{x:d(x)\ge r,\ d(3x)\le\eta\}
```

has measure at most $`\eta/r`$. Take $`j=\lceil r/\eta\rceil-1`$
and $`V=\{0\}\cup 3\cdot U`$, where $`3\cdot U`$ denotes the dilation.
The $`j`$-fold sumset of $`V`$ misses $`U`$ by subadditivity. If its period
has index $`m`$ and $`V`$ meets $`s`$ cosets, then it fills at least
$`j(s-1)+1`$ cosets by [Kneser](https://www.sfu.ca/~mdevos/notes/misc/kneser.pdf). The period itself is filled, and
tripling is invertible. Hence $`U`$ meets exactly $`s-1`$ cosets,
so $`m\ge(j+1)(s-1)+1`$ and $`\mu(U)\le1/(j+1)\le\eta/r`$.

Now apply this observation with $`r=0.3297`$ and $`\eta=2.3d_0`$.
By (14), every $`x`$ under consideration belongs to $`U`$. The resulting
bound $`\mu(U)<7d_0`$, with (13), gives at most $`24.5d_0^2`$ for the
measure of the remaining triples. This proves (12).

## 6. An exceptional subgroup of prime index

Use now a finite abelian group $`G`$ of order coprime to six, and
$`\lambda,\kappa`$ as in [the main theorem](README.md). Write
$`\tau_A`$ for the ordinary triple density of $`A`$. For a subgroup
$`H`$ of prime index $`p\ge7`$, set

```math
R_H=\Pr_{x,y\in G}[x,y,x+y\in A,\ (x,y)\notin H^2].
```

**Theorem.** If $`\kappa\le 10^{-4}`$, then

```math
\sqrt{\tau_A}
  \le \sqrt{(1+1108/(p-1))R_H}+\frac{261}{p}\kappa. \tag{15}
```

In particular if one has a small deficit compared with
$`(1+\lambda)/3`$, the main inverse theorem still applies with
the displayed upper bound in place of $`\sqrt{\tau_A}`$, whenever
the resulting $`w`$ is at most one.

**Proof.** Apply the preceding estimates in the group $`H`$.
Take $`C=A\cap H`$, and take $`Y_i`$ to be the other $`p-1`$ fibers of
$`A`$ translated into $`H`$, with equal weights. The parameter
$`\lambda`$ still bounds all inverse orders of quotients of order
two modulo three. Write $`\tau_C`$ for triple density in $`H`$, and
$`B=\int_C\phi`$ computed there. Thus $`B`$ is the probability of a
Schur triple in $`A`$ when one input is uniform in $`H`$ and the
other independently uniform outside. We claim

```math
\sqrt{\tau_C}\le\sqrt{2216B}+261\kappa. \tag{16}
```

If $`\Delta\le0`$, use (9). Otherwise by the total density we have

```math
a=3\mu_H(C)-1-\lambda\ge(p-1)\Delta-3p\kappa.
```

We first show

```math
\Delta\le\sqrt{48.4 B}+42\kappa.
```

It is enough to treat $`\Delta>42\kappa`$. Then
$`a\ge6\Delta-21\kappa>0`$, and the bound just before (11)
gives

```math
5808 B\ge 40a(a-5.5\Delta)\ge120(\Delta-42\kappa)^2.
```

Also $`\Delta\le(2+3p\kappa)/(p-1)\le0.334`$. Thus in the argument
of §5.2 we always have
$`b_*-0.03\Delta\ge(1-0.334)/3-0.03(0.334)>0.21`$.
We may replace $`7d_0`$ by $`11d_0`$ there, using the trivial bound
if $`2.3d_0\ge0.21`$. Therefore

```math
\sqrt{\tau_C}\le\sqrt{352B+38.5\Delta^2}
  \le \sqrt{(352+38.5\cdot48.4)B}+42\sqrt{38.5}\,\kappa.
```

This proves (16). If $`\kappa=0`$ and $`B\le10^{-6}`$ then
$`\Delta\le0.01`$, and (12) gives the sharper
$`\tau_C\le1538B`$.

The residual probability $`R_H`$ includes disjoint cases with the
first input in $`H`$ and the second outside, and with the inputs
reversed. Thus $`R_H\ge2(p-1)B/p^2`$. Since
$`\tau_A=R_H+\tau_C/p^2`$, (16) and the triangle inequality for
the Euclidean norm give (15).

## 7. An effective criterion for coprime sums

Let $`G=\mathbf Z/n`$, $`\gcd(n,30)=1`$, and $`p\mid n`$ prime.
Define

```math
S=\sum_{\substack{q\mid n,\ q\ne p\\q\ {\mathrm{prime}}}}
q^{-2}.
```

Let $`A`$ be coprime-sum-free. For the subgroup $`H=pG`$ in §6 we have
$`R_H\le S`$ and $`B\le S`$. Indeed, for an input uniform in $`H`$ and
the other independently uniform outside, each additional prime $`q`$
divides both with probability $`1/q^2`$. The same probabilities hold
for two uniform independent inputs in the whole group.

**Corollary.** If

```math
(1+2216/p^2)S\le\max(10^{-7},\lambda^2/20),
```

then $`|A|\le\lfloor(1+\lambda)n/3\rfloor`$, with equality in
the case $`\lambda>0`$ only for the inverse image of a middle third
modulo $`l`$. For $`S\le10^{-6}`$ one can replace $`2216`$ by $`1538`$.
In particular $`S\le3\cdot10^{-9}`$ suffices for the upper bound.

Indeed to prove the assertion we may suppose $`\kappa=0`$.
Then (16) gives
$`\tau_A\le(1+2216/p^2)S`$, or $`\tau_A\le(1+1538/p^2)S`$
under the additional hypothesis. The conclusion follows from
[§8 of the main theorem](README.md).

**Classification in a smaller range.** If $`S\le10^{-9}`$
and either $`n`$ has at least two distinct prime divisors or
$`n\ge50000`$, all maximizers are exactly those in the
[middle-third list](../coprime-middle/README.md#2-the-examples).

Only $`\lambda=0`$ remains to be treated. Take a maximizer.
The ordinary example guarantees $`\kappa\le1/(3n)`$. We have
$`n\ge50000`$ in both cases since any prime $`q\ne p`$ dividing $`n`$
must satisfy $`q\ge\sqrt{10^9}`$. From (16) and $`R_H,B\le S`$ we have

```math
w=\sqrt{10^7\tau_A}+10^4\kappa
  \le \sqrt{10^7(1+2216/p^2)S}
  +\frac{10^4+261\sqrt{10^7}/p}{3n}\le1.
```

For $`S=0`$ use $`n\ge50000`$ in the last term. For $`S>0`$ use
$`n\ge7\sqrt{10^9}`$ in that term and $`S\le10^{-9}`$ in the first.
Hence [Theorem 1](README.md) supplies a cyclic quotient with at
most $`1/25`$ vacancies in the open middle third. The
[local theorem](../coprime-middle/local.md) proves the claim.

For example, the classification holds for all $`n\ge50000`$ prime
to 30 whose second distinct prime factor, if present, exceeds
$`10^9`$. This follows by summing even over all integers greater
than $`10^9`$ in the bound for $`S`$. The number of prime factors and
their exponents are unrestricted. This gives an effective case of
the qualitative result for [up to three bounded prime factors](../coprime-middle/).
