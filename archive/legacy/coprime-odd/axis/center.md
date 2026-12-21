# Lifting the row centers

[Main results and proof index](../README.md)

Assume $`p=3k+1\ge31`$ and use [the orientation and set $`S`$](orientation.md). Write $`\pi:G\to H`$ and take a generator $`v`$ of its kernel giving the common step. For a lift $`g`$ of $`x\in S`$, use the row

```math
U(g)=\{j\in\mathbf F_p:g+jv\in A\}.
```

Take the center of its shortest containing interval of span $`w_x`$ and subtract $`p/2`$, in $`\mathbf R/p\mathbf Z`$. Denote this value by $`c(g)`$. Then $`c(-g)=-c(g)`$ and $`c(g+v)=c(g)-1`$.

## 1. Triangle errors

Call $`x,y,z\in S`$ a regular triangle if $`x+y+z=0`$ and $`\gcd(x,y,|H|)=1`$. Take arbitrary lifts $`g,g',g''`$ summing to zero. Let $`D(x,y,z)`$ be the principal representative of

```math
c(g)+c(g')+c(g'')\pmod p.
```

The sum is independent of the chosen lifts. We claim

```math
|D(x,y,z)|\le7.5. \tag{1}
```

Write the three rows in order as translates of subsets $`U_i`$ of $`[0,w_i]`$ containing both endpoints, with $`h_i`$ holes. Let $`m`$ denote the negative of the sum of their starting points modulo $`p`$. There is at most one representation of $`m`$ as a sum from the three sets, since the only possible exception is the triple of zero entries at a simple prime. Put $`W=w_1+w_2+w_3`$. Then

```math
D(x,y,z)\equiv W/2-m-p/2\pmod p.
```

First suppose $`k\ge12`$. Order the rows with $`h_1\le h_2\le h_3`$. Every integer from $`h_1+h_2+1`$ through $`w_1+w_2-h_1-h_2-1`$ has at least two representations using the first two sets. Indeed among the full intervals it has at least $`h_1+h_2+2`$ representations, since $`w_i\ge k-3+h_i`$. At most $`h_1+h_2`$ are lost. This central interval has length at least $`2k-17\ge7`$, while the third set has gaps of step at most six. Consequently every integer from $`h_1+h_2+1`$ through $`W-h_1-h_2-1`$ has at least two representations. Avoidance gives

```math
|D(x,y,z)|\le p/2-W/2+h_1+h_2
  \le 5+(h_1+h_2-h_3)/2\le7.5.
```

For $`k=10`$ we give an exact [check](triangle.cpp). If (1) fails some integer representative $`m`$ satisfies $`|2m-W|\le15`$. Shrink each set to size eight retaining both endpoints. Enumerate the 792 possible sets of eight integers containing zero and with maximum $`\le12`$. For each of the first two choices mark in two bit masks their integer sums having at least one and at least two representations. For each width $`7\le w_3\le12`$ and each indicated $`m`$, the possible third summands form $`[0,w_3]`$. To obtain at most one representation at $`m`$, both required endpoints must avoid the second mask after reflection around $`m`$, and at most one can meet the first. At least seven of the available positions must avoid the first mask, and at least eight must avoid the second. The check verifies these necessary conditions never all hold.

Thus $`D`$ is symmetric in the three increments and odd under simultaneous negation. Write

```math
D[a,b,c]=D(b-a,c-b,a-c)
```

on regular faces of three vertices of $`H`$. Whenever all faces are regular,

```math
D[a,b,c]-D[a,b,d]+D[a,c,d]-D[b,c,d]=0. \tag{2}
```

In fact it vanishes modulo $`p`$ using any lifts of the four vertices, and its magnitude is at most $`30<p`$.

## 2. A real function on increments

We include the harmonic argument for completeness. There exists an odd real function $`b`$ on $`S`$ with

```math
D(x,y,z)=b(x)+b(y)+b(z) \tag{3}
```

on all regular triangles. Take an odd function minimizing the sum of squared errors over all ordered regular triples, counting multiplicity. Write $`F(x,y,z)`$ for the error on regular triangles and zero on all other triples of sum zero. The normal equations give

```math
\sum_y F(x,y,-x-y)=0
```

for every $`x`$, by symmetry and oddness, also at $`x=0`$. Use vertex notation for $`F`$ as in §1. For independent uniform vertices $`a,b',c,d`$ put

```math
N=\mathbb E F[a,b',c]^2,\qquad
T=F[a,b',c]-F[a,b',d]+F[a,c,d]-F[b',c,d].
```

Distinct faces are orthogonal after conditioning on their common edge, so $`\mathbb E T^2=4N`$. The variable $`T`$ vanishes when all faces are regular by (2).

A missing increment on an edge, say $`d-c=m\notin S`$, has conditional cost at most $`3N`$. Only the first two faces can survive. Up to sign their difference has the form

```math
F(x,y+m,z)-F(x,y,z+m)
```

for uniform $`x+y+z=-m`$. By symmetry the expected square is unchanged by averaging over the three pairwise differences of the values obtained by adding $`m`$ to one argument. Their sum of squared differences is at most three times the sum of their squares, each value having second moment $`N`$. Thus all six edges cost at most $`18\delta N`$ for $`\delta=\mu(H\setminus S)`$.

The remaining failures occur when three vertices coincide modulo a prime dividing $`|H|`$. For any such event the face on those vertices vanishes. The three surviving faces have nonpositive cross terms in conditional expectation with the indicated orientations. Indeed, given the fourth vertex and common residue the first three are independent uniform in that residue. For example

```math
\mathbb E(F[a,b',d]F[b',c,d]\mid b',d,\text{residue})
  =-\mathbb E(F[a,b',d]\mid b',d,\text{residue})^2.
```

So charge only the surviving face squares on the event. At a fixed regular face the sum of these conditional charges over all primes and all other faces is at most the sum of $`\gamma`$ on its three increments times its square, by taking the fourth vertex uniform. At most one increment is divisible by seven, so the multiplier is at most $`.23+2\cdot.145=.52`$.

Combining, we get

```math
4N\le(18\delta+4\cdot.52)N,
```

forcing $`N=0`$ as $`\delta<.085`$. This proves (3).

## 3. An actual character

On $`\pi^{-1}(S)`$ put

```math
f(g)=b(\pi g)-c(g)\pmod p.
```

This odd function is additive on all triangles whose projections are regular. We claim it extends to a homomorphism $`\phi:G\to\mathbf R/p\mathbf Z`$.

For each $`t\in G`$ the value $`f(u)+f(t-u)`$ is independent of a decomposition with both summands over $`S`$. Such decompositions exist since $`2\delta<1`$. For any two choices $`u,u'`$, take a common intermediary $`w`$ such that

```math
w,\quad t-w,\quad w-u,\quad w-u'
```

all lie over $`S`$. Also require $`\pi w,\pi u`$ to be partners in $`H`$, and similarly $`\pi(t-w),\pi(t-u)`$, with both requirements repeated using $`u'`$. At seven these conditions exclude at most two residues of $`\pi w`$, and likewise at each prime $`r\ge13`$ dividing $`|H|`$. If $`m_r`$ residues are excluded there then

```math
\sum_{r\ge13}m_r/r\le4\cdot.145.
```

Indeed the four summands are over admissible labels. By the Chinese remainder theorem the proportion meeting the partner requirements is at least

```math
\frac57\prod_{r\ge13}(1-m_r/r)
  \ge\frac57\exp(-13\cdot4\cdot.145/11)>.35>4\delta.
```

Here $`-\log(1-s)\le13s/11`$ for $`0\le s\le2/13`$. Hence such a $`w`$ exists. The regular triangles involving $`w-u`$ and $`w-u'`$ give equality of both values with $`f(w)+f(t-w)`$.

Define $`\phi(t)`$ by this common value. At $`\pi t\in S`$ choose the decomposition also with $`\pi u,\pi t`$ partners by $`2\delta+.23<1`$, obtaining $`\phi(t)=f(t)`$. For arbitrary $`a,b'\in G`$ take $`u,u+a,u+a+b'`$ over $`S`$, possible by $`3\delta<1`$. The three difference representations prove additivity. Also $`\phi(v)=1`$ by subtraction on any single row.

On a row above $`x\in S`$ the values of $`\phi`$ on the elements of $`A`$ thus have real lifts

```math
L_x+U_x,\qquad L_x=p/2+b(x)-w_x/2, \tag{4}
```

where $`U_x\subset[0,w_x]`$ is the set of occupied offsets from the initial endpoint. In particular $`L_x+L_{-x}=p-w_x`$. On regular triangles, (3) gives

```math
L_x+L_y+L_z=3p/2+D(x,y,z)-(w_x+w_y+w_z)/2. \tag{5}
```
