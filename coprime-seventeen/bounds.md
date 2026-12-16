# From seven prime tests to ordinary sum-freeness

We establish the near-maximum part of [§2](README.md). We use finite local
estimates whose derivation and certificate are in
[§§9–10](lattice.md). The implementation is [check.py](check.py).

## 5. Estimates for divisibility patterns

Let $`G`$ be cyclic of order prime to $`330`$. Fix a set $`R`$ of
**tested primes**, each dividing $`|G|`$ and belonging to
$`P=(7,13,17,19,23,29,31)`$. A triple is primitive on $`R`$ if no prime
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
\prod_{p\in R\setminus S,\ p\nmid d}(1-1/p). \tag{5}
```

For $`d=1`$ this is zero. Use a cutoff $`K`$ specified below.
Apply (5) for each $`2\le d<K`$ prime to $`330`$. For $`d\ge K`$ we may instead use the bound

```math
\mu(H_S)(1+1/K-2b_S).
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
bounds for all masks meeting $`S`$. The short-index test in (5)
uses cross multiplication before rounding up.
Use $`K=211`$ unless otherwise specified.
Every round uses the preceding bounds with no convergence
assumption.

## 6. Removing tests with deletions

Return to $`D`$ of [§2](README.md), with precisely the prime factors
$`P`$. We prove the following claim.

**Claim.** If $`B\subseteq D`$ is independent on $`P`$ and has density
greater than $`3505/10000`$, then $`B`$ contains an ordinary sum-free
set $`B_*`$ of density greater than $`3470/10000`$.

### 6.1. The removal step

Remove the primes of $`P`$ in increasing order. Denote the current
set by $`A`$ and the remaining tests by $`R`$, so $`A`$ is independent
on $`R`$. Let $`q=\min R`$ and $`R'=R\setminus\{q\}`$. The density of
$`A`$ is strictly greater than the working lower bound

```math
l_q=\begin{cases}
  3505/10000 & q=7,\\
  3470/10000 & q\ge13.
\end{cases}
```

The loss calculation below also verifies this condition for each
successive step.

Take $`C=A\cap qD`$ and $`Y=A\setminus qD`$, with relative densities
$`c,b'`$ in $`qD,D\setminus qD`$ respectively. Put $`E=3b'-1`$. For
any bound $`c\le c_*`$ we have

```math
E>\frac{3(ql_q-c_*)}{q-1}-1, \tag{6}
```

since $`c+(q-1)b'=q\mu(A)`$. Within $`C`$ let $`C_0`$ consist of the
points with empty mask on $`R'`$, and $`C_1`$ of those with at most
one prime in their mask on $`R'`$. Thus $`C_0\subseteq C_1`$.

At each step we will discard $`C\setminus C_1`$ and remove the
test at $`q`$, keeping all of $`Y`$. A triple in $`A`$ primitive on
$`R'`$ must lie in $`C`$, since it must fail at $`q`$. To justify the
step it suffices to rule out any triple primitive on $`R'`$ in
$`C_1`$. Every such triple has $`r\le3`$ **active primes** in $`R'`$,
meaning those dividing one of its entries. By primitivity each
active prime divides exactly one entry, and by the definition
of $`C_1`$ each entry has at most one active prime.

### 6.2. The numerical bounds

Starting from the initial bounds of §5 on $`R`$, perform 24
simultaneous updates with both sets equal to $`A`$ and $`a=l_q`$.
Use $`K=1001`$ when $`q=7`$ and $`K=211`$ otherwise. Write $`v_S`$ for
the resulting bounds. Put

```math
\begin{aligned}
  c_*&=q\sum_{S:q\in S}v_S,\\
  \eta&=q\sum_{S:q\in S,\ |S|\ge2}v_S,\qquad
    \tau=q\sum_{S:q\in S,\ |S|\ge3}v_S.
\end{aligned}
```

These bound the masses of $`C,C\setminus C_0,C\setminus C_1`$
relative to $`qD`$. The mask masses of $`1_Y`$ on $`R'`$ relative to
$`D\setminus qD`$ are bounded by $`qv_S/(q-1)`$ for $`S\subseteq R'`$.
These are the bounds used in the local calculation.

The function `ordinary` verifies that (6) gives $`E>0`$ when
$`q=7`$ and $`E>280/10000`$ when $`q\ge13`$. In addition, the total
density lost through all the discards is bounded by the sum
of $`\tau/q`$ over the steps. The checker verifies that subtracting
this from $`3505/10000`$ leaves at least $`3470/10000`$.

For every $`q`$ the cases $`r=0,1`$ would give $`E\le0`$, as shown in
[§9](lattice.md). When $`q\ge13`$ a triple in $`C_1`$ with $`r=2,3`$
would give $`E\le280/10000`$ by the local checks. This proves the
validity of all steps after the first.

### 6.3. Improving the first step

Suppose $`q=7`$. We already know there is no triple in $`C_1`$
primitive on $`R'`$ with $`r=0,1`$. We apply Kneser's theorem twice
inside $`qD`$, first to $`C_0-C_0`$ and then to $`C_0-C_1`$. These two
estimates are in `start` of the checker. If $`C_0`$ is empty
then $`c\le\eta`$, which is also covered by both estimates below.

**First estimate.** The difference set $`C_0-C_0`$ misses $`C_1`$,
since an intersection would give a triple primitive on $`R'`$
with at most one active prime. Let its stabilizer have index $`d`$
inside $`qD`$, with $`C_0`$ occupying $`s`$ cosets. Then $`3s\le d+1`$
by Kneser's theorem and $`C_0\subseteq C_1`$. Also

```math
\begin{aligned}
  c &\le \frac{s}{d}\prod_{p\in R',\,p\nmid d}(1-1/p)+\eta,\\
  c &\le \frac{d+1-2s}{d}+\tau.
\end{aligned} \tag{7}
```

The first bound uses the nonzero digits of $`C_0`$ as in (5).
The second uses the cosets available for $`C_1`$. For $`d\ge211`$
we may take twice the first bound plus the second and use

```math
3c\le 1+1/211+2\eta+\tau.
```

Take the largest bound on $`c`$ from this case and the minima in
(7) for $`2\le d<211`$ prime to $`330`$, $`1\le s\le(d+1)/3`$.
The checker verifies that (6) now gives $`E>170/10000`$.
With two active primes in different positions the local test
`Y7a` gives $`E\le170/10000`$, so this case too is excluded.

**Second estimate.** Now $`C_0-C_1`$ misses $`C_1`$. Otherwise a
point of $`C_0`$ would be a sum of two points of $`C_1`$. They
cannot share a prime in $`R'`$ since their sum avoids all these
primes. Thus the triple is primitive on $`R'`$ with at most two
active primes. Use the stabilizer of this new difference set,
again calling its index $`d`$. If $`C_0,C_1`$ occupy $`s,t`$ cosets
respectively, Kneser's theorem gives at least $`s+t-1`$ cosets
in $`C_0-C_1`$, all missing $`C_1`$. Hence $`s\le t`$ and
$`s+2t\le d+1`$. In particular $`3s\le d+1`$.

Retain the first bound of (7) and replace the second by

```math
c\le\frac{\lfloor(d+1-s)/2\rfloor}{d}+\tau.
```

For $`d\ge211`$ we therefore have $`3c\le1+1/211+\eta+2\tau`$.
The same finite procedure now gives $`E>340/10000`$ by (6).
The local test `Y7b` at three active primes gives
$`E\le340/10000`$, ruling out the last case. This justifies the
first removal step. After all seven steps there are no tests
left, so the retained set $`B_*`$ is ordinary sum-free. This
proves the claim.

## 7. Recovering all deleted points

Let $`B,B_*`$ be as in §6. Take the stabilizer of $`B_*-B_*`$ in $`D`$,
of index $`d`$, with $`B_*`$ meeting $`s`$ of its cosets. Since
$`B_*-B_*`$ is a union of whole cosets missing $`B_*`$, Kneser's
theorem gives $`3s\le d+1`$. But $`s/d>3470/10000`$, so
$`3s=d+1`$ and $`d<25`$. As $`d`$ is prime to $`330`$ and congruent
to two modulo three, $`d=17`$ or $`23`$.

Let $`F`$ be the inverse image of the $`s`$ occupied residues modulo
$`d`$. They form an ordinary sum-free set and their differences
fill the complement, since the difference set misses them and
occupies at least $`2s-1=d-s`$ residues. In particular none of
the occupied residues is zero. For any $`k\notin F`$, fix two
occupied residues with difference $`k\bmod d`$. The number of
ordered pairs in their full inverse images with difference
$`k`$ and forming a primitive triple with $`k`$ is at least

```math
c_d|D|,\qquad
c_d=\frac1d\prod_{p\in P,\ p\ne d}(1-1/p).
```

Indeed when a prime other than $`d`$ divides $`k`$, exclude a zero
at that prime in the first entry. The Chinese remainder theorem
gives the stated lower bound.

Since $`\mu(F)=(d+1)/(3d)`$ and

```math
c_d>2\left(\frac{d+1}{3d}-\frac{3470}{10000}\right)
  \qquad(d=17,23),
```

at least one such pair remains in $`B_*`$. Thus $`U(B_*)\subseteq F`$.
It contains $`B`$ by independence, so $`d=23`$ is impossible since
$`8/23<3505/10000`$. For $`d=17`$ the occupied residues are a
nonzero dilate of $`\{6,\ldots,11\}`$, by inspection of the
$`\binom{17}6`$ sets in `classify`.

Consequently every set independent on $`P`$ has density at most
$`T`$, and above density $`3505/10000`$ it and the set $`U(B)\subseteq U(B_*)`$ lie in a full inverse image
$`F`$ as in the theorem. This proves the second assertion of
[§2](README.md).
