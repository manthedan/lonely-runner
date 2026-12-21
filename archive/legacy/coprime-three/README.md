# Coprime sums with three tested primes

**AI-assisted preprint for independent review, 16 December 2026.**
This paper addresses [Eberhard and Mellon, Problem 1.2 and Remark 5.5](https://arxiv.org/pdf/2410.06999#page=13).
We determine the maximum size for orders coprime to six with
at most three distinct prime factors. The theorem allows
arbitrary other prime factors in the order when only three primes
are tested. The proof uses a short [integer checker](check.py)
and has no formal verification.

## The theorem

Let $`G=\mathbf Z/n\mathbf Z`$ with $`\gcd(n,6)=1`$.
For a set $`\mathcal P`$ of prime divisors of $`n`$, a pair $`a,b`$
is **primitive on $`\mathcal P`$** if for each $`p\in\mathcal P`$
at least one of $`a,b`$ is nonzero modulo $`p`$. An additive triple
$`a,b,a+b`$ is primitive on $`\mathcal P`$ when the pair is.
Equal summands are allowed. Put

```math
\lambda=
\begin{cases}
  1/l_0 & \text{if }l_0\text{ is the least prime divisor of }n
    \text{ congruent to two modulo three},\\
  0     & \text{if there is no such prime}.
\end{cases}
```

**Theorem.** If $`|\mathcal P|\le3`$, the largest cardinality of
$`A\subseteq G`$ containing no additive triple primitive on
$`\mathcal P`$ is

```math
\left\lfloor\frac{(1+\lambda)n}{3}\right\rfloor.
```

Equivalently, allowing additive triples each lying in at least
one of three prescribed subgroups $`pG`$ leaves the ordinary
sum-free maximum unchanged. The primes in $`\mathcal P`$ can occur
to arbitrary positive powers and all other prime divisors of $`n`$
are unrestricted except for coprimality to six.

In particular, if $`n`$ has at most three distinct prime divisors,
take $`\mathcal P`$ to contain them all. Then primitivity means
$`\gcd(a,b,n)=1`$ and the theorem gives the largest coprime-sum-free
size. The examples below are symmetric, so imposing $`A=-A`$
gives the same maximum.

The case of coprime-sum-free sets for $`5\mid n`$ also follows
from [the separate bound at orders prime to six](../coprime-six/).
Here we give an independent proof including five. We do not
settle the general case of four or more tested primes or classify
all maximizers.

## Examples and the ordinary bound

The ordinary result for cyclic groups is classical, due to
[Diananda and Yap](https://projecteuclid.org/journals/proceedings-of-the-japan-academy/volume-45/issue-1/Maximal-sum-free-sets-of-elements-of-finite-groups/10.3792/pja/1195520891.pdf).
We include the short argument to fix the normalization.

If $`l_0=3k+2`$ exists, take the inverse image of $`[k+1,2k+1]`$
modulo $`l_0`$. Otherwise $`n=3k+1`$ and we take $`[k+1,2k]`$
modulo $`n`$. These sets are ordinary sum-free and attain the
stated sizes.

For the ordinary upper bound, let a nonempty sum-free subset
of a cyclic group of order dividing $`n`$ have density $`\delta`$.
If its sumset has stabilizer of index $`d`$, the set projects to
a sum-free set of $`b\ge d\delta`$ classes. Kneser's theorem gives
$`3b\le d+1`$. Thus $`3\delta>1`$ forces $`d\equiv2\bmod3`$,
so $`d`$ has a prime factor congruent to two modulo three and
$`1/d\le\lambda`$. In particular $`3\delta\le1+\lambda`$ in every
case. We use this bound for subgroups with the same parameter
$`\lambda`$.

It suffices to prove the density bound with exactly three tested
primes. If necessary take the inverse image in the cyclic group
of order $`\operatorname{lcm}(n,7\cdot13\cdot19)`$ and add tested
primes from $`7,13,19`$ until there are three. Density and
$`\lambda`$ are unchanged and the inverse image still has no
primitive triple on the enlarged set.

## Structure of the proof

1. [Signed sizes, periods and levels](levels.md). A comparison
   of the periods of two sumsets sharing a fiber gives two nested
   levels for its positive deviation from the target density.
2. [Two tested primes](grid.md). The level inequalities reduce the
   problem on a two-prime grid to counting nested sets. We also
   obtain a version with the zero label omitted when the two
   primes are one modulo three.
3. [A punctured group](punctured.md). We control ordinary
   differences forbidden by a subset outside a prime-index
   subgroup. A second period comparison handles the extremal
   progression case.
4. [Estimates for two rows](mixed.md). We bound a family of
   forbidden differences between two rows, permitting one
   exceptional pair of labels.
5. [A tested prime congruent to two modulo three](type-I.md).
   This part uses Sections 1 and 2. We study a triple in the
   zero slice of a tested prime and pack translates in the other
   slices. Two small computations concern rectangles and cycles.
6. [Three tested primes congruent to one modulo three](type-III.md).
   Here deviations of both signs matter. We combine the three
   zero slices using Sections 1–4 and the rectangle and cycle
   arguments of Section 5.

The notation for local sums resets in each section. In Section 5
the deviations are from one third, with the excess permitted by
$`\lambda`$ kept in the final inequality. In Section 6 we measure
deviations from $`(1+\lambda)/3`$ throughout.

## Finite verification

From this directory run Python 3.10 or later with

    python3 -IB check.py

Only the standard library is needed. Keep [Section 6](type-III.md)
next to the script because it reads two sets of displayed
coefficients directly from the text. The finite arguments are

* the rectangle recursion of §5.3, with respective maxima
  $`31,26,41`$ and two required positions in the first rectangle,
* $`39`$, $`890`$ and $`461`$ matchings with eight, eighteen and
  twenty pairs respectively in §§5.4–5.5 and §6.6,
* the weights modulo 19 in §6.4, the maximum $`1271/1296`$ in
  §6.5 and the triangle multiplicities in §6.7.

The matching routine uses a deterministic search to find witnesses.
A separate check of each witness verifies the incidences and all
capacities. The rectangle recursion computes its optimum by exact
integer operations. No optimization software or precomputed files
are needed to check the results.

## A consequence allowing rare violations

Suppose $`n\to\infty`$ through orders prime to six and the fourth
smallest distinct prime divisor tends to infinity, with a missing
fourth prime counted as infinity. If $`A\subseteq G`$ has $`o(n^2)`$
ordered pairs $`a,b\in A`$ with $`a+b\in A`$ and $`\gcd(a,b,n)=1`$,
then

```math
|A|\le (1+\lambda)n/3+o(n).
```

Take the at most three smallest distinct prime divisors as
$`\mathcal P`$. The number of additional solutions primitive on
$`\mathcal P`$ is at most

```math
n^2\sum_{p\mid n,\ p\notin\mathcal P,\ p\ \mathrm{prime}}
  \frac1{p^2}=o(n^2).
```

Partition $`A`$ into at most eight sets according to which tested
primes divide a member. For each ordered pair of disjoint
divisibility patterns, the equation with inputs in those two
parts and output in $`A`$ has $`o(n^2)`$ solutions. Apply Green's
arithmetic removal lemma to these three sets, negating the output
in the zero-sum formulation. Deleting the union of all resulting
exceptional sets costs $`o(n)`$ elements and eliminates every
triple primitive on $`\mathcal P`$. The theorem proves the claim.

## External inputs

* We use [Kneser's addition theorem](https://www.sfu.ca/~mdevos/notes/misc/kneser.pdf)
  for nonempty finite sets $`A,B`$. If $`H`$ is the stabilizer of
  $`A+B`$, then $`|A+B|\ge |A+H|+|B+H|-|H|`$. In a prime cyclic
  group this gives Cauchy–Davenport.
* We use [Vosper's theorem](https://www.cs.umd.edu/~gasarch/COURSES/752/S25/BOOKS/AddComb.pdf#page=225)
  in §3.4. In $`\mathbf F_P`$ with $`P`$ prime, if $`|A|,|B|\ge2`$
  and $`|A+B|=|A|+|B|-1\le P-2`$, then the two sets are
  arithmetic progressions of common step.
* We use [Hall's marriage theorem](https://webspace.maths.qmul.ac.uk/l.h.soicher/designtheory.org/library/encyc/topics/sdr.pdf#page=1)
  in §3.4. Distinct representatives exist if every subfamily
  has union at least as large as its number of members.
* Only the consequence on rare violations uses
  [Green's arithmetic removal lemma, as stated by Král’, Serra and Vena, Theorem 1](https://arxiv.org/pdf/0804.4847#page=1).

The [repository license](../../../LICENSE) covers the code only.
