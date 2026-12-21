# 4. Local estimates from a primitive triple

We prove the table in [§3](README.md#3-deleting-masks-in-stages).
We use $`q,H,C,Y,R,b,e,L_i`$ from that section. A remaining mask
uses only indices $`1,2,3`$. For $`w`$ uniform on $`G\setminus H`$,
every translation by $`H`$ preserves its law. The residues of $`w`$
at the primes of $`R`$ are independent and uniform.

## 4.1. Translated shapes

For $`h\in C\cup(-C)`$, the positions $`w,w+h`$ cannot both lie
in $`Y`$ unless some prime from the remaining mask of $`h`$ divides
$`w`$. Otherwise these points and the chosen sign of $`h`$ in $`C`$
give a primitive triple on $`\mathcal P`$. This also applies to
$`h=0`$, when a forbidden pair forces the position itself to be
absent.

Fix a triple primitive on $`R`$ in $`C`$. We may permute its positions
in applying the observation. Indeed write the three elements
with signs as a zero sum. Any two sum to the negative of the other
one. Call the resulting signed differences $`x,y,z=x+y`$.
Their remaining masks are pairwise disjoint.

List the primes in the union of the remaining masks as
$`r_1,r_2,r_3`$, padding with dummy coordinates if necessary.
Assign each actual prime a direction $`s=0,1,2`$ according as it
divides $`x,y,z`$ respectively. The other two differences are
nonzero modulo that prime. Scale residues by the inverse of $`y`$
in direction 0 and by the inverse of $`x`$ in directions 1 and 2.
The shift $`i x+j y`$ then has scaled label

```math
L^{(0)}(i,j)=j,\quad L^{(1)}(i,j)=i,\quad
L^{(2)}(i,j)=i-j
```

in the respective directions. The superscript distinguishes
these linear forms from the thresholds $`L_i`$ of §3.

Use a finite ordered list $`S`$ of lattice sites, called a shape.
It is either a singleton or a cyclic list with each successive
step in

```math
\pm(1,0),\quad\pm(0,1),\quad\pm(1,1).
```

For an anchor $`w\in G\setminus H`$ consider the sites
$`w+i x+j y`$ for $`(i,j)\in S`$. For an edge $`u,v`$ in the list
the two corresponding elements cannot both lie in $`Y`$, provided
that for each actual prime of direction $`s`$ with
$`L^{(s)}(u)=L^{(s)}(v)`$ the scaled anchor residue is different
from $`-L^{(s)}(u)`$. Indeed those are precisely the primes in
the remaining mask of this difference.
Call the anchor **valid** for $`S`$ when the condition holds on
all edges. At such an anchor the number of sites in $`Y`$, counting
with multiplicity, is at most

```math
h(S)=\max(1,\lfloor |S|/2\rfloor).
```

This follows by adding the adjacent pair bounds and rounding down
for a cyclic list. Coincidences of sites in the group preserve
the pair bounds, including in the case of a zero difference.

## 4.2. Clipping the residues

We use lists of lengths 1, 2, 3 and 5 given in `SHAPES`
in [check.py](check.py). Each $`L=L^{(s)}`$ has range of width
at most two on each list. For any actual prime retain a point
residue when it has a representative in $`[-3,3]`$ and replace it
by $`*`$ otherwise. For the anchor of a shape retain the residue
instead in the interval

```math
I=[-3-\min_{u\in S}L(u),\,3-\max_{u\in S}L(u)].
```

Both intervals have at most seven integers, hence distinct
residues. Every forbidden anchor value $`-L(u)`$ is in $`I`$.
Consequently we can check validity on clipped anchor tuples.
For a dummy coordinate use the direction indicated in §4.3,
but take the clipped point and anchor to be always $`*`$, so the
coordinate imposes no restriction.

Given a point of clipped residue $`d`$ and a position $`u\in S`$,
the anchor that places $`u`$ at that point has clipped residue
$`d-L(u)`$ if $`d\ne *`$ and this integer belongs to $`I`$.
It has clipped residue $`*`$ otherwise. Indeed an explicit anchor
value always places $`u`$ in $`[-3,3]`$, where representatives are
unique.

## 4.3. Checking the inequalities

A certificate gives nonnegative weights $`W(S,a)`$ on shapes and
valid clipped anchor tuples. A missing weight means zero. For
every clipped point tuple $`d`$ the certificate must satisfy

```math
\sum_S\sum_{u\in S}W(S,a(S,u,d))\ge1, \tag{7}
```

where $`a(S,u,d)`$ is the clipped anchor placing $`u`$ at $`d`$
as in §4.2. The checker tests every tuple in the full product
of clipped point alphabets, including tuples with zero probability.

Multiply each valid shape inequality by its weight and average
over anchors. Each shift is a permutation of $`G\setminus H`$, so
by (7) the left side is at least $`b`$. Thus

```math
e\le3\sum_{S,a}h(S)W(S,a)\prod_{j=1}^3\pi_j(S,a_j)-1, \tag{8}
```

where $`\pi_j`$ is $`1/r_j`$ for an explicit anchor and
$`1-|I|/r_j`$ for a star. The product formula holds by independence
of the anchor residues. For a dummy coordinate these probabilities
give zero for explicit values and one for a star.

The weights are independent of the actual primes. The right side
of (8) is affine separately in each $`1/r_j`$. Thus an upper bound
throughout a box of primes $`r_j\ge B_j`$ follows by checking the
corners $`r_j=B_j,\infty`$ in every coordinate. A dummy coordinate
stays infinite.

Use $`P=(P_0,P_1,P_2,P_3)`$ from §2. For each of the four choices
of $`\ell`$, the checker verifies (7) and compares (8) with the
indicated threshold at every specified corner. The three digits
give the directions in order.

| Type | Certificate | Directions | Lower bounds for primes | Threshold |
| :--- | :---: | :---: | :--- | ---: |
| 0 | A | 012 | $`(\infty,\infty,\infty)`$ | $`L_0`$ |
| 1 | A | 012 | $`(P_1,\infty,\infty)`$ | $`L_0`$ |
| 1,1 | A | 012 | $`(P_1,P_2,\infty)`$ | $`L_1`$ |
| 1,1,1 | A | 012 | $`(P_1,P_2,P_3)`$ | $`L_2`$ |
| 2,1 | B | 001 | each permutation of $`(P_1,P_2,P_3)`$ | $`L_3`$ |
| 2 | C | 000 | $`(P_1,P_2,\infty)`$ | $`L_3`$ |
| 3 | C | 000 | $`(P_1,P_2,P_3)`$ | $`L_3`$ |

For A or C, sort the actual primes in increasing order, put any
dummy coordinates last, and order the differences accordingly
as in §4.1. In B, order the primes so that the first two share
a direction. The stated permutations cover all these choices.
These estimates give the table in §3.

## 4.4. Certificate format

Each line of [covers.dat](covers.dat) lists a certificate name,
a zero-based shape index, three clipped anchor values and a
positive integer weight in units of $`10^{-7}`$. The integer nine
denotes $`*`$. The file contains 331, 352 and 269 positive
weights respectively. The function `covers` in
[check.py](check.py) checks the lists, validity, nonnegativity,
coverage and costs using only exact arithmetic.

The weights were found by linear programming, minimizing an upper
bound on the ratio of the right side of (8) to the relevant
threshold across all corners, subject to (7). Positive weights
were rounded up to the stated grid. The proof requires only the
verified inequalities.
