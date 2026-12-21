# Removing nine prime tests

We prove the assertion of [§2](README.md) about $`x>345/1000`$.
We use [the shift estimate](shifts.md) and local inequalities
proved in [§§9–10](lattice.md). The verification is in
[check.py](check.py).

## 5. Bounds for divisibility patterns

Let $`D`$ be as in §2 with prime set $`P=(7,13,19,23,29,31,37,41,43)`$.
Use a subset $`J\subseteq P`$ of **tested primes**. A triple is
primitive on $`J`$ if no prime in $`J`$ divides both inputs. A set
is independent on $`J`$ if it contains no such triple. The **mask**
of $`v`$ is $`M(v)=\{p\in J:p\mid v\}`$. A triple is primitive on $`J`$
exactly when its three masks are pairwise disjoint.

For a set $`A`$ record the masses $`\mu(A\cap\{M=S\})`$ for
$`S\subseteq J`$ relative to the full group. For a nonnegative
function replace $`1_A`$ by that function. Initial bounds for sets
are

```math
\prod_{p\in S}\frac1p
\prod_{p\in J\setminus S}(1-1/p).
```

### 5.1. A single update

Suppose no triple primitive on $`J`$ has its first input in $`B`$
and its two remaining positions in $`A`$. Assume $`\mu(A)>a`$ and
let $`m_L`$ be upper bounds for the mask masses of $`A`$. To bound
the mass of $`B`$ on mask $`S`$ put

```math
H_S=\left(\prod_{p\in S}p\right)D,\qquad
b_S=\frac{a-\sum_{L:L\cap S\ne\varnothing}m_L}
{\prod_{p\in S}(1-1/p)}.
```

If $`b_S\le0`$ make no change. Otherwise, among the cosets of
$`H_S`$ avoiding zero at each prime of $`S`$, some coset has relative
density of $`A`$ greater than $`b_S`$. Translate its part of $`A`$ to
$`Z\subseteq H_S`$. Then $`Z-Z`$ misses all elements of $`B`$ of
mask $`S`$, since a difference equal to such an element would
give a forbidden triple with the endpoints in the original
coset. If $`b_S\ge1/2`$, then $`Z-Z=H_S`$, giving bound zero.

Otherwise let the stabilizer of $`Z-Z`$ in $`H_S`$ have index $`d`$.
If $`Z`$ meets $`s`$ of its cosets, then $`s>d b_S`$ and
[Kneser's theorem](https://www.sfu.ca/~mdevos/notes/misc/kneser.pdf)
gives at least $`2s-1`$ whole cosets in $`Z-Z`$. Each remaining coset
has proportion

```math
c_d=\prod_{p\in J\setminus S,\ p\nmid d}(1-1/p)
```

nonzero at all the indicated primes. Indeed a coset is specified
by a residue modulo $`d\prod_{p\in S}p`$, leaving these digits free
by the Chinese remainder theorem. Hence the mass of $`B`$ on $`S`$
is at most

```math
\mu(H_S)c_d\frac{d-1-2\lfloor db_S\rfloor}{d}. \tag{5}
```

For $`d=1`$ this gives zero. Use a cutoff $`K`$, normally $`601`$.
Maximize (5) over $`2\le d<K`$ prime to $`5610`$, also including
as a candidate the bound for $`d\ge K`$ given by

```math
\mu(H_S)(1+1/K-2b_S).
```

Retain the smaller of the resulting bound and the previous one.

### 5.2. Implementation

The checker indexes masks by bit sets in the order of $`P`$, with
zero masses for masks outside $`J`$. Its scale is

```math
L=10^9\prod_{p\in P}p.
```

Initial bounds and proportions of prescribed zero and nonzero
digits are exact in these units. An upper bound is rounded up
to an integer and a strict lower bound down.

In `improve` the sums of the source bounds over subsets
of each mask are computed by successively adding across one
bit at a time. The sum for masks meeting $`S`$ is then obtained
by subtracting the sum for subsets of $`J\setminus S`$ from the
total. For (5), $`b_S`$ is used as a ratio of integers.
A shortcut in `profile` applies for $`b_S\le2/5`$. If

```math
c_d/d-1/K\le(1-c_d)/5,
```

then $`c_d(1+1/d-2b_S)\le 1+1/K-2b_S`$, so (5) can be skipped.
No convergence assumption is made in repeated updates.

## 6. Near the maximum

**Claim.** If $`B\subseteq D`$ is independent on $`P`$ and has density
greater than $`345/1000`$, then it contains an ordinary sum-free
set $`B_*`$ of density greater than $`341/1000`$.

### 6.1. The removal step

Remove primes in the order

```math
13,19,23,29,31,37,41,43,7.
```

Call the current independent set $`A`$, the tested primes $`J`$,
the prime being removed $`q`$ and the remaining primes
$`J'=J\setminus\{q\}`$. Let $`l`$ be a strict lower bound on $`\mu(A)`$,
initially $`345/1000`$. Take $`C=A\cap qD`$, $`Y=A\setminus qD`$, of
relative densities $`c,b'`$ in $`qD,D\setminus qD`$. Write $`E=3b'-1`$.
For any upper bound $`c\le c_*`$ we have

```math
E>\frac{3(ql-c_*)}{q-1}-1 \tag{6}
```

by $`c+(q-1)b'=q\mu(A)`$. Within $`C`$ let $`C_0`$ consist of the
points with empty mask on $`J'`$, and $`C_1`$ of those with at most
one prime in their mask on $`J'`$. Thus $`C_0\subseteq C_1`$.

Discard $`C\setminus C_1`$ and remove the test at $`q`$, keeping all
of $`Y`$. A triple of $`A`$ primitive on $`J'`$ would have to fail at
$`q`$, hence lie wholly in $`C`$. Thus we must rule out a triple in
$`C_1`$ primitive on $`J'`$. It would have at most three **active**
primes in $`J'`$, meaning those dividing one of its entries. They
would divide different entries by the definition of $`C_1`$.

At each step use 24 updates of §5.1 with both sets equal to $`A`$
and $`a=l`$, with $`K=3001`$ at $`q=13`$ and $`K=601`$ otherwise.
Write $`v_S`$ for the resulting bounds on masks in $`J`$. Use

```math
c_* = q\sum_{S:q\in S}v_S,\qquad
\eta = q\sum_{S:q\in S,\ |S|\ge2}v_S,\qquad
\tau = q\sum_{S:q\in S,\ |S|\ge3}v_S.
```

These bound respectively $`C,C\setminus C_0,C\setminus C_1`$
relative to $`qD`$. The mass bounds for $`1_Y`$ on $`J'`$, relative to
$`D\setminus qD`$, are $`qv_S/(q-1)`$ for $`S\subseteq J'`$.
The loss on the whole group is at most $`\tau/q`$, so the next
lower bound is $`l-\tau/q`$.

### 6.2. Two estimates on the central subgroup

Use densities relative to $`qD`$ in this subsection.

**First estimate.** Suppose
$`(C_0-C_0)\cap C_1`$ has density at most $`\sigma`$. Put
$`\lambda=\tau+\sigma`$. If $`C_0`$ is empty use $`c\le\eta`$.
Otherwise take the stabilizer of $`C_0-C_0`$, of index $`d`$ in
$`qD`$, with $`C_0`$ occupying $`s`$ cosets. Its difference set occupies
at least $`2s-1`$ whole cosets. Thus

```math
\begin{aligned}
  c &\le\frac{s}{d}\prod_{p\in J',\,p\nmid d}(1-1/p)+\eta,\\
  c &\le\frac{d+1-2s}{d}+\lambda.
\end{aligned} \tag{7}
```

The first uses the nonzero digits of $`C_0`$ as in (5).
The second bounds the mass of $`C_1`$ outside the difference set
by the available cosets, with loss $`\lambda`$ including both the
intersection and $`C\setminus C_1`$. For $`d\ge K`$ combine twice the
first estimate with the second to get $`3c\le1+1/K+2\eta+\lambda`$.

**Second estimate.** Suppose $`C_0-C_1`$ misses $`C_1`$. Take the
stabilizer of this new difference set, calling its index $`d`$
again. If $`C_0,C_1`$ occupy $`s,t`$ cosets, with $`s>0`$, Kneser's
theorem gives $`s+t-1`$ whole cosets missing $`C_1`$, so
$`s+2t\le d+1`$. Retain the first bound of (7) and replace the
second by

```math
c\le\frac{\lfloor(d+1-s)/2\rfloor}{d}+\tau.
```

For $`d\ge K`$ this gives $`3c\le1+1/K+\eta+2\tau`$.

For either estimate, `start` takes the maximum over
$`\eta`$, the loss ($`\lambda`$ or $`\tau`$, also covering $`d=1`$),
the large-index bound and the minima of the two bounds for
$`2\le d<K`$ prime to $`5610`$, $`1\le s\le d`$.

### 6.3. Applying the estimates

The following finite comparisons are made by `ordinary`.

* For $`q\ne13`$ the initial $`c_*`$ in (6) gives $`E>0`$.
* For $`q=13`$ let $`E_0`$ be the lower bound from (6), rounded
  down as in §5.2. We get $`E_0>-17/4000`$. Put
  $`\delta=(-E_0)_+`$, $`b_0=(1-\delta)/3`$. The
  [shift estimate (C)](shifts.md) gives

```math
\sigma=\frac{4\delta}{b_0}+
  \sum_{p\in J'}\frac{4b_0\delta}{p(b_0-1/p)^2}
```

  as an upper bound on the intersection in the first estimate.
  Indeed $`b'\ge b_0>1/7`$, and each summand decreases as $`b_0`$
  increases with $`\delta`$ fixed. This is `bad` in the checker.
  The first estimate with this $`\sigma`$ now gives $`E>0`$ by (6).

For every $`q`$, a triple with at most one active prime would
give $`E\le0`$ by [§9.3](lattice.md), and so is impossible.
In particular $`C_0-C_0`$ misses $`C_1`$. If $`|J'|\ge2`$, use
the first estimate again with $`\sigma=0`$. It gives
$`E>84/10000`$ by (6). A triple with two active primes would
give $`E\le84/10000`$ by the local checks in
[§§9–10](lattice.md).

Now $`C_0-C_1`$ misses $`C_1`$ as well. Otherwise a point of $`C_0`$
would be a sum of two points of $`C_1`$. They cannot share any
prime in $`J'`$ since that prime would divide the sum. Thus the
triple would be primitive on $`J'`$ with at most two active primes.
If $`|J'|\ge3`$, use the second estimate. It gives $`E>198/10000`$
by (6), whereas the local checks give $`E\le198/10000`$ for
three active primes. This completes the removal step.

The checker verifies that the lower bound after all discards
is at least $`341/1000`$. With no tests left, the retained set is
ordinary sum-free, proving the claim.

## 7. Recovering the deleted points

Let $`B,B_*`$ be as in §6. Take the stabilizer of $`B_*-B_*`$ in $`D`$,
of index $`d`$, with $`B_*`$ meeting $`s`$ cosets. The difference set
misses $`B_*`$ and is a union of whole cosets. Kneser's theorem
gives $`3s\le d+1`$. But $`s/d>341/1000`$, so $`3s=d+1`$ and
$`d<1000/23`$. The only possibilities prime to $`5610`$ and
congruent to two modulo three are $`23,29,41`$.

Let $`F`$ be the full inverse image of the $`s`$ occupied residues.
They form an ordinary sum-free set modulo $`d`$ and their
differences fill the complement, since the difference set
misses them and occupies at least $`2s-1=d-s`$ residues.
In particular no occupied residue is zero.

For each $`k\notin F`$ choose two occupied residues with
difference $`k\bmod d`$. The number of pairs in their inverse
images with difference $`k`$, forming a primitive triple with $`k`$,
is at least $`c_d|D|`$, where now

```math
c_d=\frac1d\prod_{p\in P,\ p\ne d}(1-1/p).
```

Indeed for every prime other than $`d`$ dividing $`k`$, exclude the
zero digit in the first entry. The Chinese remainder theorem
gives the stated bound.

Since

```math
c_d>2\left(\frac{d+1}{3d}-\frac{341}{1000}\right)
  \qquad(d=23,29,41),
```

at least one such pair survives in $`B_*`$, by the same deletion
count as in [§4](README.md). Thus $`U(B_*)\subseteq F`$.
Independence gives $`B\subseteq U(B_*)`$, ruling out $`d=29,41`$
since then $`\mu(F)<345/1000`$. The occupied residues for $`d=23`$
are a nonzero dilate of $`\{8,\ldots,15\}`$, by checking the
$`\binom{23}8`$ candidates in `classify`.

Consequently every set independent on $`P`$ has density at most
$`T`$, and above density $`345/1000`$ both the set and
$`U(B)\subseteq U(B_*)`$ lie in a full inverse image $`F`$ as in
the theorem. This proves the second assertion of [§2](README.md).
