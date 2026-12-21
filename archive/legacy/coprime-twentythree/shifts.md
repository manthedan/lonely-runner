# Disjoint translates close to a period after tripling

This proves the shift estimate used in [§6](bounds.md). All sets
below are finite, and all measures on finite sets are uniform.

## A. Counting shifts

Let a finite abelian group $`H`$ of order prime to three act by
translations on a probability space $`\Omega`$, preserving the
measure. For $`Y\subseteq\Omega`$ of measure $`b>0`$ put

```math
d(a)=\mu_\Omega(Y\setminus(Y+a))
  =\tfrac12\mu_\Omega(Y\triangle(Y+a)).
```

Thus $`d(-a)=d(a)`$ and $`d(a+c)\le d(a)+d(c)`$.

**Lemma.** For $`0\le\lambda\le b`$ the proportion of $`a\in H`$ such that
$`d(a)=b`$ and $`d(3a)\le\lambda`$ is at most $`\lambda/b`$.
Consequently if $`B\subseteq H`$ has density $`\beta`$ and $`d(a)=b`$
throughout $`B`$, then

```math
\frac1{|H|}\sum_{a\in B} d(3a)\ \ge\ b\beta^2/2.
\tag{A}
```

**Proof.** For $`\lambda=0`$ the two conditions are incompatible,
since $`a`$ is an integer multiple of $`3a`$. The case $`\lambda=b`$ is
immediate. Otherwise let $`B_\lambda`$ be the set of shifts in the
first assertion and suppose it is nonempty. Put

```math
t=\lceil b/\lambda\rceil-1,\qquad
V=\{0\}\cup\{3a:a\in B_\lambda\}.
```

We have $`t\ge1`$. The sumset $`tV`$ is disjoint from $`B_\lambda`$ by
subadditivity, since $`t\lambda<b`$.

Let the stabilizer $`L`$ of $`tV`$ have index $`m`$ in $`H`$, and let $`V`$
occupy $`s`$ cosets of $`L`$. The whole coset $`L`$ belongs to $`tV`$.
Thus $`B_\lambda`$ misses $`L`$, and multiplication by three permutes
the cosets, so $`B_\lambda`$ occupies exactly $`s-1`$ cosets. By
[Kneser's theorem](https://www.sfu.ca/~mdevos/notes/misc/kneser.pdf),
$`tV`$ occupies at least $`t(s-1)+1`$ whole cosets. Indeed in $`H/L`$
the final sumset has trivial stabilizer, hence so does each
partial sumset. We get

```math
m\ge(t+1)(s-1)+1,\qquad
  \frac{|B_\lambda|}{|H|}\le\frac{s-1}m\le\frac\lambda b.
```

Now integrate $`\max(0,\beta-\lambda/b)`$ as a lower bound on
the proportion of $`a\in B`$ with $`d(3a)>\lambda`$, to obtain (A).

## B. Two adjacent layers

For two subsets $`S,T`$ of a space preserved by translation by
$`a`$, assume each of

```math
S,S+a,T \qquad\text{and}\qquad S,T-a,T
```

is a disjoint triple of sets. Write $`s,t`$ for their respective
densities and put

```math
D_1=1-2s-t,\qquad D_2=1-s-2t.
```

Then

```math
\max\{d_S(3a),d_T(3a)\}\ \le\ D_1+D_2=2-3(s+t), \tag{B}
```

where the subscript indicates which set replaces $`Y`$ in §A.

Indeed the two disjoint triples share $`S,T`$. This gives
$`\mu((S+a)\setminus(T-a))\le D_2`$ and the reverse difference
has measure at most $`D_1`$. Translating the first triple by
$`-a`$ and comparing with the second triple gives
$`\mu(T\setminus(S-a))\le D_1`$ and the reverse difference has
measure at most $`D_2`$. Thus for $`S`$ we may compare the three
sets $`S+a,T-a,S-2a`$ in succession. For $`T`$ compare
$`T-a,S+a,T+2a`$. This proves (B).

## C. The exterior estimate

Let $`D`$ and the tested primes be as in [§§5–6](bounds.md).
Suppose the current test set is $`J`$, the prime being removed
is $`q\in J`$, and $`J'=J\setminus\{q\}`$. Write $`A`$ for a set
independent on $`J`$. Use

```math
\Omega=D\setminus qD,\qquad Y=A\cap\Omega,\qquad
C=A\cap qD.
```

Let $`C_0,C_1`$ denote the points of $`C`$ divisible by none, or at
most one, respectively, of the primes of $`J'`$. Write
$`b=\mu_\Omega(Y)`$ and suppose $`b>1/p`$ for every $`p\in J'`$ and
$`b>0`$. Put $`\delta=(1-3b)_+`$. We prove

```math
\mu_{qD}((C_0-C_0)\cap C_1)
  \le \frac{4\delta}{b}+
  \sum_{p\in J'}\frac{4b\delta}{p(b-1/p)^2}. \tag{C}
```

In particular the intersection is empty for $`b\ge1/3`$.

For each $`a`$ in the intersection choose a witness $`h`$ with
$`h,h+a\in C_0`$. For either step $`h,h+a`$, no two points of $`Y`$
can differ by the step. Indeed the step belongs to $`A`$ and avoids
every prime of $`J'`$, while the exterior points avoid $`q`$.
This also holds for the step $`a`$ if $`a\in C_0`$. If its only
prime in $`J'`$ is $`p`$, it holds on all nonzero layers modulo $`p`$.

**No prime at the shift.** If $`a\in C_0`$, apply (B) to
$`S=Y`$, $`T=Y-h`$ on $`\Omega`$. The disjointness hypotheses follow
from the three steps. We obtain $`d_Y(3a)\le2\delta`$, while
$`d_Y(a)=b`$. Using (A) with $`H=qD`$ gives the bound $`4\delta/b`$
on the proportion of such $`a`$ in $`qD`$.

**One prime at the shift.** Fix $`p\in J'`$. Let $`B`$ be the set of
shifts in the intersection with just this prime in $`J'`$,
and $`\beta`$ its density in $`H=pqD`$. Write $`\Omega_j`$ for the
layer of $`\Omega`$ at residue $`j\bmod p`$, with its uniform
probability, and put

```math
Y_j=Y\cap\Omega_j,\qquad u_j=\mu_{\Omega_j}(Y_j).
```

Thus $`\sum_j u_j=pb`$. Use $`d_j`$ for the function $`d`$ of §A
on this layer. For all $`j\ne0`$ and $`a\in B`$ we have $`d_j(a)=u_j`$.

Given $`a\in B`$, let $`r=h\bmod p`$, which is nonzero.
For $`j,j+r\ne0`$ apply (B) on $`\Omega_j`$ to
$`S=Y_j`$, $`T=Y_{j+r}-h`$. Cross disjointness uses the two steps
$`h,h+a`$ and disjointness within each of the two layers uses $`a`$.
As translation by $`h`$ preserves the measures of corresponding
layers, this gives

```math
\max\{d_j(3a),d_{j+r}(3a)\}\le2-3(u_j+u_{j+r}).
```

For either pair of neighboring layers involving zero, use only
the disjoint triple with the doubled entry on the nonzero
layer. We get $`2u_r+u_0\le1`$ and $`2u_{-r}+u_0\le1`$. Consequently
$`u_0+u_r+u_{-r}\le1`$.

The remaining $`p-3`$ layers pair consecutively in the order
$`2r,3r,\ldots,(p-2)r`$. Summing over these pairs gives

```math
\sum_{j\notin\{0,r,-r\}}d_j(3a)
  \le2\left[p-3-3(pb-u_0-u_r-u_{-r})\right]
  \le 2p\delta. \tag{D}
```

For each fixed $`j\ne0`$, let $`B_j`$ consist of the shifts $`a\in B`$
for which that layer appears in (D), and let $`\beta_j`$ denote
its density in $`H`$. Put $`\beta_0=0`$. The residue $`r`$ may depend on
$`a`$, but each $`a`$ accounts for layers of total $`u_j`$ at least
$`pb-1`$. Averaging (D) over shifts in $`B`$ with denominator $`|H|`$,
then using (A) on each fixed layer, gives

```math
(pb-1)\beta\le\sum_j u_j\beta_j,\qquad
\tfrac12\sum_j u_j\beta_j^2\le2p\delta\beta.
```

A layer of measure $`u_j=0`$ contributes nothing to either side of
the application of (A). Cauchy–Schwarz now gives

```math
(pb-1)^2\beta^2\le 4p^2 b\delta\beta.
```

The density of $`B`$ within $`qD`$ is $`\beta/p`$. This proves the
corresponding summand in (C), and completes the estimate.
