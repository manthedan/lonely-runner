# The six-prime lemma

This proves the claims in [§2](README.md). We use finite local
estimates whose derivation and certificate are in
[§§8–9](lattice.md). The implementation is [check.py](check.py).

## 5. Estimates for divisibility patterns

Let $`G`$ be cyclic of order prime to thirty. Fix a set $`R`$ of
**tested primes**, each dividing $`|G|`$ and belonging to
$`P=(7,11,13,17,19,23)`$. A triple is primitive on $`R`$ if no prime
in $`R`$ divides both inputs. A set is independent on $`R`$ if it
contains no such triple. Primitivity on $`R`$ is equivalent to the
three divisibility patterns on $`R`$ being pairwise disjoint.

The **mask** of $`v\in G`$ is $`M(v)=\{p\in R:p\mid v\}`$. For a set
$`B`$ we record the masses $`\mu(B\cap\{M=S\})`$ for $`S\subseteq R`$.
The same convention applies to nonnegative functions, replacing
$`1_B`$ by that function. The initial upper bounds for sets are

```math
\prod_{p\in S}\frac1p
\prod_{p\in R\setminus S}(1-1/p).
```

All these masses are relative to the whole group.

### 5.1. A single update

Suppose no triple primitive on $`R`$ has a first input in $`B`$ and
both remaining positions in $`A`$. Assume $`\mu(A)>a`$ and $`m_J`$
are upper bounds for the mask masses of $`A`$. We improve the bounds
for $`B`$. For each $`S\subseteq R`$, including $`S=\varnothing`$, put

```math
H_S=\left(\prod_{p\in S}p\right)G,\qquad
b_S=\frac{a-\sum_{J:J\cap S\ne\varnothing}m_J}
{\prod_{p\in S}(1-1/p)}.
```

If $`b_S\le0`$ make no change. Otherwise the density of $`A`$
conditional on avoiding zero at every $`p\in S`$ is greater than
$`b_S`$. Take a coset of $`H_S`$ avoiding these zeros with relative
density greater than $`b_S`$. Translate the part of $`A`$ in it to
$`Z\subseteq H_S`$. Then $`Z-Z`$ avoids every element of $`B`$ of mask
exactly $`S`$. A difference equal to such an element, together with
its endpoints in the original coset, would give a forbidden
triple. In particular $`b_S\ge1/2`$ gives a zero bound by
$`Z-Z=H_S`$.

Otherwise let the stabilizer of $`Z-Z`$ in $`H_S`$ have index $`d`$.
If $`Z`$ meets $`s`$ of its cosets, then $`s>d b_S`$ and
[Kneser's theorem](https://www.sfu.ca/~mdevos/notes/misc/kneser.pdf)
gives at least $`2s-1`$ whole cosets in $`Z-Z`$. Each remaining coset
has proportion

```math
\prod_{p\in R\setminus S,\ p\nmid d}(1-1/p)
```

nonzero at all the indicated primes. Indeed a coset here is
specified by a residue modulo $`d\prod_{p\in S}p`$, and the indicated
prime digits are free by the Chinese remainder theorem.
Consequently the mass of $`B`$ of mask $`S`$ is bounded by

```math
\mu(H_S)
  \frac{d-1-2\lfloor d b_S\rfloor}{d}
\prod_{p\in R\setminus S,\ p\nmid d}(1-1/p). \tag{4}
```

For $`d=1`$ this is zero. Use (4) for each $`2\le d<211`$ prime to
thirty. For $`d\ge211`$ we may instead use the bound

```math
\mu(H_S)(1+1/211-2b_S).
```

Take the largest of these bounds and intersect it with the old
bound, meaning that we retain the smaller upper bound.

### 5.2. Integer convention

The checker indexes masks by bit sets in the order of $`P`$, using
zero masses on masks not contained in $`R`$. It scales the masses by

```math
L=10^9\prod_{p\in P}p.
```

The initial bounds and all proportions of prescribed zero and
nonzero digits are exact in these units. An upper bound is rounded
up to an integer and a strict lower bound is rounded down. In
`improve` the fraction $`b_S`$ is computed as the ratio
of two integers, using the supplied lower bound and the upper
bounds for all masks meeting $`S`$. The short-index test in (4)
uses cross multiplication before rounding up.
Every round uses the preceding bounds with no convergence
assumption.

## 6. Independence near the maximum

**Claim.** If $`R`$ is a suffix of $`P`$ and $`B\subseteq G`$ is independent
on $`R`$ with $`\mu(B)>359/1000`$, then $`B`$ is ordinary sum-free. In
particular any set independent on such an $`R`$ has density at most
$`T=4/11`$.

First recall the ordinary case. Write $`H`$ for the stabilizer of
$`B-B`$, of index $`d`$, and suppose $`B`$ meets $`s`$ of its cosets.
For a nonempty ordinary sum-free set the cosets meeting $`B`$ miss
$`B-B`$. Thus $`3s\le d+1`$ by Kneser's theorem. If $`\mu(B)>359/1000`$
then $`3s>d`$ and $`d<13`$, so $`d=11`$ as the order is prime to thirty
and $`d\equiv2\bmod3`$. Then $`s=4`$. The four residues form an
ordinary sum-free set because $`B-B`$ is a union of entire cosets.
Checking the $`\binom{11}4`$ sets gives precisely the nonzero
dilates of $`\{4,5,6,7\}`$, as verified in `classify`. This
proves the density bound in the ordinary case, and also proves
containment in a full inverse image $`F`$ whenever the density
exceeds $`359/1000`$.

Proceed now by induction on the length of $`R`$, with the ordinary
case as base. For $`R`$ nonempty put $`q=\min R`$ and $`R'=R\setminus\{q\}`$.
Suppose $`B`$ is independent on $`R`$ with density exceeding $`359/1000`$.
Let $`C=B\cap qG`$ and $`Y=B\setminus qG`$, with relative densities
$`c,b'`$ in $`qG`$ and $`G\setminus qG`$. Put $`E=3b'-1`$. Since
$`c+(q-1)b'=q\mu(B)`$, every bound $`c\le c_*`$ gives

```math
E>\frac{3(q\cdot359/1000-c_*)}{q-1}-1. \tag{5}
```

A triple of $`B`$ primitive on $`R'`$ would necessarily lie in $`C`$.
For any such triple call a prime of $`R'`$ **active** if it divides
one of the three positions. Each active prime divides exactly
one position. Let $`r`$ count the active primes.

Use the initial bounds of §5 on $`R`$ and perform 24 simultaneous
updates with both sets equal to $`B`$ and $`a=359/1000`$. Write $`v_S`$
for the resulting bounds. In (5) first take

```math
c_*=q\sum_{S:q\in S}v_S.
```

The $`R'`$-mask masses of $`1_Y`$ relative to $`G\setminus qG`$ are
bounded by $`qv_S/(q-1)`$ for $`S\subseteq R'`$. These are the mask
bounds for the exterior in [§§8–9](lattice.md). The following
table gives the checks. The lower bounds use `ordinary`, and
the upper bounds assume a triple in $`C`$ primitive on $`R'`$ with
the indicated number of active primes.

| Least prime | Lower bound on $`E`$ | Active primes | Upper bound on $`E`$ |
| :--- | ---: | :--- | ---: |
| $`q\ge11`$ | $`>70/1000`$ | any | $`70/1000`$ |
| $`q=7`$ | $`>40/1000`$ | $`0\le r\le3`$ | $`40/1000`$ |
| $`q=7`$, after deletion estimate | $`>67/1000`$ | $`4\le r\le5`$ | $`67/1000`$ |

Here and below the local estimate at zero active primes is always
$`E\le0`$. To obtain the last lower bound, delete from $`C`$ the
points with at least two primes in their $`R'`$-mask. A triple
primitive on $`R'`$ in the remaining set could have at most three
active primes, already ruled out. The remaining set therefore
has relative density at most $`T`$ in $`qG`$ by induction. In fact
identifying $`qG`$ with the cyclic group of order $`|G|/q`$ preserves
all tests at the primes in $`R'`$. Thus in (5) we may now take

```math
c_*=T+q\sum_{S:q\in S,\ |S|\ge3}v_S.
```

The lower bounds contradict the corresponding upper bounds in
all cases. Thus $`B`$ is independent on $`R'`$ in the original group.
The induction hypothesis makes it ordinary sum-free, proving
the claim.

## 7. The estimate for completing pairs

Return to $`D,X,W,U`$ in [§2](README.md), with all six primes
tested. Write $`e=2x+w-1`$. The claim of §6 applies to $`X`$.
If $`x>359/1000`$, let $`F`$ be the full inverse image containing
$`X`$ supplied by that claim. For any $`k\notin F`$, the count in
[§4](README.md) gives more than $`0.052|D|`$ primitive
representations by two elements of $`X`$. This count uses only
$`X\subseteq F`$ and the density lower bound. Thus $`U\subseteq F`$.
Since $`x,w,u\le T`$, (S) follows from $`T+7(3T-1)=1`$. The case
$`x=0`$ is immediate.

### 7.1. Bounds under a violation

Suppose now $`0<x\le359/1000`$ and $`u+7e>1`$. Fix the interval

```math
l=i/1000<x\le(i+1)/1000=h
  \qquad(0\le i\le358).
```

Keep upper bounds $`v_S,a_S`$ for the masses of $`X,U`$ of each mask,
starting with the initial bounds from §5. Set

```math
e_0=\frac1L\left\lfloor\frac{L(1-\sum_S a_S)}7\right\rfloor,
  \qquad w_0=1+e_0-2h.
```

Then $`e>e_0`$ and $`w>w_0`$. Discard the interval if
$`\sum_S v_S\le l`$ or $`\sum_S a_S\le w_0`$, since $`W\subseteq U`$.
Otherwise do two simultaneous updates by §5.1.

* Improve the bounds on $`X`$ using differences from $`W`$, with
  lower bound $`w_0`$ and source bounds $`a_S`$. This works because
  a primitive triple in $`W`$ cannot meet $`X`$.
* Improve the bounds on $`U`$ using differences from $`X`$, with
  lower bound $`l`$ and source bounds $`v_S`$. This uses exactly the
  defining exclusion for $`U`$.

Replace the new bounds for $`X`$ by their minima with the new bounds
for $`U`$. The function `interval` runs 24 rounds, stopping also
at unchanged bounds. Of 359 intervals, 37 reach the next test.
For each of these the resulting $`e_0`$ is at least $`58/1000`$.

### 7.2. Splitting the remaining part of $`W`$

Put

```math
V=1_X+\tfrac13 1_{W\setminus X}.
```

Its mean satisfies $`3\mathbb E V-1=e`$, and the mass of $`V`$ on
each mask $`S`$ is at most $`(2v_S+a_S)/3`$. Split $`W\setminus X`$
into the points divisible by seven or eleven and all remaining
points. The first part is independent since in a primitive triple
at most one position can be divisible by each prime.

If the second part contained a primitive triple, all its active
primes would belong to $`\{13,17,19,23\}`$. The local estimate
`W` of [§§8–9](lattice.md) applied to this triple and $`V`$
would give $`e\le58/1000`$, impossible. The estimate uses the
coordinatewise largest mask bounds for $`V`$ from the 37 intervals.

Thus each part can separately be adjoined to $`X`$ while keeping
independence. By §6,

```math
x+(w-x)/2\le T,\qquad e\le x-3/11.
```

Consequently a violation requires

```math
u>1-7(h-3/11)=:\Lambda_i. \tag{6}
```

Discard the interval if $`\sum_S a_S\le\Lambda_i`$.

### 7.3. Deleting masks from $`U`$

There are sixteen remaining intervals. Choose a set $`J`$ of
allowed primes as in the table. Delete from $`U`$ every point
whose mask has more than one prime or is not contained in $`J`$.
For each interval the checker verifies both the indicated lower
bound for $`3x-1`$, using $`x>i/1000`$, and the inequality

```math
T+\sum_{S:\ |S|>1\ \mathrm{or}\ S\not\subseteq J}a_S
  \le\Lambda_i. \tag{7}
```

| Test | $`i`$ | $`J`$ | Lower bound for $`3x-1`$ | Intervals |
| :--- | :--- | :--- | ---: | ---: |
| `Ua` | $`343\ldots346`$ | $`P\setminus\{7,11\}`$ | $`>29/1000`$ | 4 |
| `Ub` | $`347\ldots350`$ | $`P\setminus\{7\}`$ | $`>41/1000`$ | 4 |
| `Uc` | $`351\ldots358`$ | $`P`$ | $`>53/1000`$ | 8 |

Any primitive triple after deletion has at most one active prime
per position, all from $`J`$. By [§§8–9](lattice.md) for such a
triple the function $`1_X`$ gives an upper bound on $`3x-1`$ equal
to the threshold in the table. Here we use the coordinatewise
largest $`v_S`$ among the intervals in that row. The strict lower
bounds exclude every such triple. By §6, the retained part of
$`U`$ has density at most $`T`$. Inequality (7) then contradicts
(6), finishing the proof of the six-prime lemma.

The function `scenarios` performs the interval checks and
records the upper bounds used in the local estimates. Its input
to the local calculation consists solely of the prime choices,
allowed group sizes, thresholds and mask bounds just specified.
