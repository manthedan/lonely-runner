# 5. Local estimates from one primitive triple

We prove the table in [§3](README.md#3-removing-masks-in-stages).
For $`w`$ uniform on $`G\setminus H`$, translation by any member of
$`H`$ preserves this law. The residues of $`w`$ at the primes of $`R`$
are independent and uniform.

For $`h\in C\cup(-C)`$, the positions $`w,w+h`$ cannot both lie in
$`Y`$ unless a prime in the remaining mask of $`h`$ divides $`w`$.
Otherwise these points and the chosen sign of $`h`$ in $`C`$ give a
primitive triple on $`\mathcal P`$. This also applies to $`h=0`$,
when a forbidden pair forces that position to be absent.

Fix a triple primitive on $`R`$ in $`C`$. We can permute its entries
when using the observation, writing them with signs as a zero
sum and taking the first two to sum to the negative of the third.
Call the resulting differences $`x,y,z=x+y`$. Their remaining
masks are pairwise disjoint. Use the order for which their sizes
are nonincreasing.

## 5.1. Types 0 and 1

For type 0, the three positions $`w,w+x,w+z`$ contain at most one
element of $`Y`$. Hence $`3b\le1`$ as required.

For type 1 let $`p`$ be the prime in the remaining mask of $`x`$.
Scale residues modulo $`p`$ by the inverse of $`y`$, so the shifts
$`x,y,z`$ have labels $`0,1,1`$ respectively. For $`i\bmod p`$ let
$`v_i`$ be the conditional density of $`Y`$ at label $`i`$ outside
$`H`$. At label $`i\ne0`$, the three pairs among $`w,w+x,w+z`$ are
forbidden, as are those among $`w,w+x,w-y`$. Thus

```math
2v_i+v_{i\pm1}\le1\qquad(i\ne0).
```

The two inequalities pointing at zero give
$`v_{-1}+v_0+v_1\le1`$. The remaining $`p-3`$ labels fall in
consecutive pairs, each pair of densities summing to at most
$`2/3`$ by adding the two inequalities pointing at each other.
Therefore $`3b\le1`$.

## 5.2. Translated shapes for the other types

Group the indices in $`I`$ according to which of the differences
they divide. Use $`D_0,D_1,D_2`$ for the remaining masks of
$`x,y,z`$, and let $`D_3`$ contain all the other indices. At each
prime in $`D_0`$ scale residues by the inverse of $`y`$, at primes
in $`D_1,D_2`$ by the inverse of $`x`$. Then the shift $`i x+j y`$
has scaled residue $`\phi_s(i,j)`$ at primes in $`D_s`$, where

```math
\phi_0(i,j)=j,\qquad\phi_1(i,j)=i,\qquad\phi_2(i,j)=i-j.
```

Indices in $`D_3`$ impose no restriction on the differences.

A shape $`S`$ is a singleton lattice site or a cyclic list of
sites with each successive step in

```math
\pm(1,0),\quad\pm(0,1),\quad\pm(1,1).
```

For an anchor $`w\in G\setminus H`$ consider $`w+i x+j y`$ for
$`(i,j)\in S`$. At an edge $`u,v`$ of the shape the two corresponding
elements cannot both lie in $`Y`$ provided the following condition
holds for each $`s=0,1,2`$. If $`\phi_s(u)=\phi_s(v)`$, no prime
indexed by $`D_s`$ has scaled anchor residue $`-\phi_s(u)`$.
Indeed these groups are precisely the remaining masks of the
corresponding differences.

Call an anchor **valid** for $`S`$ when this condition holds on
every edge. For any valid anchor we have

```math
\sum_{(i,j)\in S}1_Y(w+i x+j y)\le
  h(S)=\max(1,\lfloor |S|/2\rfloor). \tag{11}
```

For a cyclic list add the adjacent pair bounds and round down.
This counts with multiplicity even if some translated sites
coincide in the group.

## 5.3. Recording only the residues near zero

Choose a template from the table in §5.5. It fixes maxima
$`g_s\ge|D_s|`$ for $`s=0,1,2`$ and a radius $`K\in\{2,3,4,5\}`$.
The shapes are the twelve lists of lengths 1, 2, 3 and 5 in
`SHAPES` of [check.py](check.py). Each $`\phi_s`$ ranges over
an interval of width at most two on each list.

For a point of $`G\setminus H`$ its **state** is a triple
$`d=(d_0,d_1,d_2)`$ of sets. The set $`d_s`$ records all the scaled
residues at primes indexed by $`D_s`$ with representatives in
$`[-K,K]`$, as integers in that interval. Omit residue values
outside the interval and ignore multiplicities. For the anchor
of a shape record instead the sets $`a_s`$ of representatives in

```math
I_s(S)=[-K-\min_{u\in S}\phi_s(u),\,
K-\max_{u\in S}\phi_s(u)].
```

All intervals have at most eleven integers and all actual primes
in the three groups are at least eleven. Representatives are
therefore unique. The forbidden values $`-\phi_s(u)`$ all lie
in $`I_s(S)`$, so validity depends only on the anchor state
$`a=(a_0,a_1,a_2)`$.

If the point has state $`d`$, the anchor placing site $`u`$ of
$`S`$ at this point has state given exactly by

```math
a_s(S,u,d)=\{r-\phi_s(u): r\in d_s\}\cap I_s(S).
```

Indeed every recorded anchor value places $`u`$ in $`[-K,K]`$,
where representatives are unique. Conversely each integer on
the right gives the required representative for the anchor
modulo the corresponding prime.

## 5.4. Covering by shapes and divisibility patterns

A certificate gives nonnegative weights $`W(S,a)`$ on shapes
and valid anchor states, and nonnegative weights $`V(F)`$ on
nonempty sets $`F\subseteq\{0,1,2\}`$. Unspecified weights,
including $`V(\varnothing)`$, are zero. Put

```math
F(d)=\{s:0\in d_s\},\qquad
f(J)=\{s\in\{0,1,2\}:D_s\cap J\ne\varnothing\}.
```

For a point of mask $`J`$ outside $`H`$ we have $`F(d)=f(J)`$.
Each point state $`d`$ must be covered with weight at least one,
meaning

```math
V(F(d))+\sum_S\sum_{u\in S}W(S,a(S,u,d))\ge1. \tag{12}
```

This is checked for the full product of sets $`d_s\subseteq[-K,K]`$
of sizes at most $`g_s`$, including states that may have zero
probability for some choices of the primes.

For each group let $`\pi_s(S,a_s)`$ denote the probability of the
specified anchor state. Write $`w_s=|I_s(S)|`$, $`k_s=|a_s|`$.
By inclusion and exclusion,

```math
\pi_s(S,a_s)
  =\sum_{j=0}^{k_s}(-1)^j\binom{k_s}{j}
\prod_{i\in D_s}\big(1-(w_s-k_s+j)x_i\big). \tag{13}
```

Indeed the residues must avoid all $`w_s-k_s`$ positions outside
$`a_s`$ and hit every one of its $`k_s`$ positions. Independence
gives the full anchor probability as the product over the three
groups.

Multiply (11) by the anchor weight and average over all anchors.
Each shift is a permutation outside $`H`$, so each point receives
its total shape weight in (12). Add the expectation of
$`1_Y V(F(d))`$ over points. By (12) the total left side is at
least $`b`$. On the right use (4) of §2, since the part of $`Y`$
with mask exactly $`J\ne\varnothing`$ has density
$`q a_J x_J/(q-1)`$ outside $`H`$. Thus

```math
b\le
  \sum_{S,a} h(S) W(S,a)\prod_{s=0}^2\pi_s(S,a_s)
  +\sum_{\varnothing\ne J\subseteq I} V(f(J))U_{|J|}x_J. \tag{14}
```

The expression on the right is affine separately in each
$`x_i=1/p_i`$ by (13) and disjointness of the groups. For indices
in $`D_3`$ it is even nondecreasing. It suffices to check an upper
bound on the corners $`x_i=0,X_i`$ for $`i\in D_0\cup D_1\cup D_2`$,
using $`x_i=X_i`$ for $`i\in D_3`$. This also covers dummy primes,
which appear only in $`D_3`$.

## 5.5. Templates and finite checks

For each row, each type using at most $`m-1`$ primes and each
assignment to the groups $`D_0,D_1,D_2,D_3`$ with the prescribed
sizes, the checker verifies that three times the right side of
(14), minus one, is at most the threshold in this table.

| Certificate | Maxima $`g_0,g_1,g_2`$ | Radius $`K`$ | Types | Threshold |
| :---: | :---: | ---: | :--- | ---: |
| Z | 1,1,0 | 5 | 1,1 | $`L_1`$ |
| A | 1,1,1 | 3 | 1,1,1 | $`L_2`$ |
| B | 2,2,1 | 2 | 2 or 2,1 or 2,2 or 2,1,1 or 2,2,1 | $`L_3`$ |
| C | 3,2,0 | 2 | 3 or 3,1 or 3,2 | $`L_4`$ |
| D | 3,1,1 | 2 | 3,1,1 | $`L_4`$ |
| E | 4,1,0 | 2 | 4,1 | $`L_5`$ |
| F | 5,0,0 | 4 | 4 or 5 | $`L_5`$ or $`L_6`$ respectively |

Only assignments with total size at most five can occur.
This covers all types left after §5.1. The thresholds give the
desired bounds for $`e=3b-1`$.

Each line of [covers.dat](covers.dat) begins with a certificate
name. For a shape weight this is followed by the zero-based
index of the shape, the three sets of integers $`a_s`$ and the
weight in units of $`10^{-8}`$. A dot denotes the empty set.
A line with index $`-1`$ specifies $`V(F)`$ instead, with the
nonempty set encoded by $`\sum_{s\in F}2^s`$ and the weight in
the same units.

The function `covers` in [check.py](check.py) checks validity
and (12). It combines shape weights multiplied by $`h(S)`$ that
have the same three pairs $`(|I_s(S)|,|a_s|)`$ to evaluate (14)
by (13). At a corner it discards any primes whose reciprocal
is zero, since these do not change (13) and make all terms of
the second sum involving them vanish. Let $`D`$ be the product
of all retained primes, including those in the inactive group.
The function `charge` gives the costs for (14) multiplied
by $`10^4 D`$, accounting for both the residue counts and the
scale of the constants $`U_j`$. All these checks use integers
or fractions.

The weights were found by linear programming. We required (12)
and minimized an upper bound on the ratio of three times the
right side of (14) minus one to the corresponding threshold.
It sufficed to use a subset of corners in the search, rounding
positive weights up to the stated grid. The proof requires
only the exact checks at all relevant corners.
