# Coprime sums with four tested primes and a factor 11, 17, 23 or 29

**AI-assisted preprint for independent review, 16 December 2026.**
This paper addresses
[Eberhard and Mellon, Problem 1.2 and Remark 5.5](https://arxiv.org/pdf/2410.06999#page=13).
We extend [the result for three tested primes](https://github.com/manthedan/lonely-runner/tree/main/coprime-three)
in four ranges. The proof below is independent of that result.
It uses Kneser's theorem and a finite check in exact arithmetic.
It has no formal verification.

## 1. Statement and examples

Let $`G=\mathbf Z/n\mathbf Z`$ with $`\gcd(n,6)=1`$.
For a set $`\mathcal P`$ of prime divisors of $`n`$, an additive
triple $`x,y,x+y`$ is **primitive on $`\mathcal P`$** if there is no
$`p\in\mathcal P`$ dividing both inputs. Equal inputs are allowed.

**Theorem.** Fix $`\ell\in\{11,17,23,29\}`$. Assume that $`n`$ has
no prime divisor congruent to two modulo three below $`\ell`$.
If $`|\mathcal P|\le4`$ and $`A\subseteq G`$ contains no additive
triple primitive on $`\mathcal P`$, then

```math
|A|\le T_0 n,\qquad T_0=\frac{1+1/\ell}{3}.
```

If $`\ell\mid n`$, the bound is sharp.

All exponents and all remaining prime factors are unrestricted
subject to the assumptions above. In particular $`\ell`$ need not be
tested. For $`\ell=3k+2`$ dividing $`n`$, the inverse image of
$`[k+1,2k+1]`$ modulo $`\ell`$ is ordinary sum-free, symmetric under
negation and has the claimed size.

When $`n`$ has four distinct prime factors and all are tested,
primitivity means $`\gcd(x,y,n)=1`$. Thus the coprime-sum-free
maximum is the ordinary sum-free maximum for such orders whenever
the least prime divisor congruent to two modulo three is 11, 17,
23 or 29. [A separate result](https://github.com/manthedan/lonely-runner/tree/main/coprime-six)
covers five. The bound at $`\ell=29`$ applies also to larger least
primes in that residue class and to orders with no such prime, but
does not give the ordinary maximum in general.

For example, at order $`7\cdot11\cdot13\cdot17=17017`$ the largest
coprime-sum-free set has $`6188`$ elements. One takes all residues
congruent to 4, 5, 6 or 7 modulo 11. Requiring symmetry leaves the
maximum unchanged.

## 2. An induction and an estimate for each divisibility pattern

We use [Kneser's addition theorem](https://www.sfu.ca/~mdevos/notes/misc/kneser.pdf)
in the following form. If the difference set $`Z-Z`$ of a nonempty
set in a finite abelian group has stabilizer of index $`d`$, and $`Z`$ meets
$`s`$ cosets of the stabilizer, then $`Z-Z`$ fills at least $`2s-1`$
cosets. All groups used below are cyclic.

Fix $`\ell`$ and induct on $`|\mathcal P|`$ for all admissible orders
simultaneously. For no tested primes, $`A`$ is ordinary sum-free.
If it is nonempty, apply Kneser's theorem to $`A-A`$, disjoint from
$`A`$. In the preceding notation $`3s\le d+1`$. To have density
greater than $`1/3`$ requires $`d\equiv2\bmod3`$, so $`d`$ has a prime
divisor congruent to two modulo three and $`d\ge\ell`$. Thus
$`|A|/n\le s/d\le T_0`$.

Now let $`1\le|\mathcal P|\le4`$ and suppose for contradiction that
$`A`$ has no triple primitive on $`\mathcal P`$ and $`|A|/n=T>T_0`$.
List the tested primes in increasing order as $`p_0,p_1,\ldots`$.
If necessary append dummy coordinates with $`p_j=\infty`$ to obtain
four indices $`0,1,2,3`$. An infinite prime divides no element and
has reciprocal zero.

The **mask** $`M(h)`$ of an element is the set of indices of
tested primes dividing it. Write $`x_j=1/p_j`$ and
$`x_S=\prod_{j\in S}x_j`$. For each nonempty set $`S`$ of actual
indices, put

```math
H_S=\left(\prod_{j\in S}p_j\right)G,\qquad
a_S=\frac{|\{h\in A:M(h)=S\}|}{|H_S|}.
```

Thus the part of $`A`$ with mask exactly $`S`$ has density
$`a_S x_S`$ in $`G`$. When $`S`$ includes a dummy index, set $`a_S=0`$.

We will iterate simultaneous upper bounds $`a_S\le w_S`$ for
nonempty $`S`$, starting with all $`w_S=1`$ and always keeping
$`w_S\ge T_0`$. Use the following lower bounds $`P=(P_0,P_1,P_2,P_3)`$
for the actual primes, also valid for dummy coordinates. The other
columns are thresholds used in §3.

| $`\ell`$ | $`P`$ | $`1000 L_0`$ | $`1000 L_1`$ | $`1000 L_2`$ | $`1000 L_3`$ |
| ---: | :--- | ---: | ---: | ---: | ---: |
| 11 | 7,11,13,17 | 46 | 62 | 76 | 87 |
| 17 | 7,13,17,19 | 23 | 36 | 47 | 56 |
| 23 | 7,13,19,23 | 11 | 24 | 34 | 41 |
| 29 | 7,13,19,29 | 3 | 17 | 26 | 32 |

For a nonempty set $`S`$ of actual indices, the density of $`A`$
conditional on being nonzero at all indices in $`S`$ is greater than

```math
\frac{T_0-\sum_{J:\,J\cap S\ne\varnothing} w_J x_J}
{\prod_{j\in S}(1-x_j)}.
```

The denominator follows by the Chinese remainder theorem.
This expression is nonincreasing in each $`x_j`$. For $`j\notin S`$
only the numerator changes. For $`j\in S`$, up to a positive factor
the dependence has form $`(u-v x_j)/(1-x_j)`$ with
$`u\le T_0\le w_{\{j\}}\le v`$. We may therefore replace each
$`x_j`$ by $`X_j=1/P_j`$. Write $`X_J=\prod_{j\in J}X_j`$ and

```math
b_S=\frac{T_0-\sum_{J:\,J\cap S\ne\varnothing} w_J X_J}
{\prod_{j\in S}(1-X_j)}. \tag{1}
```

When $`b_S>0`$, choose one coset of $`H_S`$ nonzero at all indices in
$`S`$ with relative density of $`A`$ greater than $`b_S`$. Translate
the part of $`A`$ in this coset to a set $`Z\subseteq H_S`$.
The difference set $`Z-Z`$ avoids every member of $`A`$ with mask
exactly $`S`$. Otherwise the difference and one endpoint in the
original coset would form a primitive triple on $`\mathcal P`$.
By Kneser's theorem inside $`H_S`$, for the associated index $`d`$
and number of occupied cosets $`s`$,

```math
a_S\le1+\frac1d-\frac{2s}{d},
  \qquad s>d b_S. \tag{2}
```

If $`d=1`$, this gives $`a_S=0`$. If $`d\ge102`$, the right side is at
most $`1+1/102-2b_S`$. For the remaining indices use the integer
lower bound on $`s`$. More precisely let $`\mathcal D`$ consist of
$`2\le d<102`$ coprime to six and having no prime divisor congruent
to two modulo three below $`\ell`$. Replace $`w_S`$ by

```math
\min\left(w_S,\max\left\{
  T_0,\ 1+\frac1{102}-2b_S,
\max_{d\in\mathcal D}\frac{d-1-2\lfloor db_S\rfloor}{d}
\right\}\right). \tag{3}
```

Leave $`w_S`$ unchanged for $`b_S\le0`$.
Use (1) and (3) even for sets including dummy indices, for which
$`a_S=0`$ makes the bounds automatic. Perform twelve rounds, with
all updates in each round simultaneous. The validity at each round
uses only the previous upper bounds. No convergence is needed.

## 3. Deleting masks in stages

Put $`q=p_0`$, $`H=qG`$, $`C=A\cap H`$, $`Y=A\setminus H`$ and
$`R=\mathcal P\setminus\{q\}`$. Let $`c`$ and $`b`$ be the densities
of $`C`$ in $`H`$ and $`Y`$ in $`G\setminus H`$ respectively.
Write $`e=3b-1`$. Then

```math
c+(q-1)b=qT>qT_0. \tag{4}
```

There must be a triple in $`C`$ primitive on $`R`$. Indeed, induction
gives a triple in $`A`$ primitive on $`R`$, and it must lie in $`C`$
to fail the test at $`q`$.

For a family $`\mathcal F`$ of subsets of $`\{1,2,3\}`$ define

```math
m(\mathcal F)=\sum_{J\in\mathcal F}w_{J\cup\{0\}}X_J.
```

By §2 this bounds the density in $`H`$ of the elements of $`C`$ whose
remaining mask $`M(h)\setminus\{0\}`$ belongs to $`\mathcal F`$.
Use four families

```math
\begin{aligned}
  \mathcal F_0&=\{J:J\subseteq\{1,2,3\}\},\\
  \mathcal F_1&=\{J:2\in J\text{ or }3\in J\},\\
  \mathcal F_2&=\{J:3\in J\text{ or }\{1,2\}\subseteq J\},\\
  \mathcal F_3&=\{J:|J|\ge2\},
\end{aligned}
```

all inside $`\mathcal F_0`$. The function `check_masks` in
[check.py](check.py) verifies in each row of §2 that

```math
\begin{aligned}
  \frac1\ell-\frac{3(m(\mathcal F_0)-T_0)}{P_0-1}&\ge L_0,\\
  \frac1\ell-\frac{3m(\mathcal F_i)}{P_0-1}&\ge L_i\qquad (1\le i\le3).
\end{aligned} \tag{5}
```

In particular $`c\le m(\mathcal F_0)`$ and $`m(\mathcal F_0)\ge T_0`$,
so (4) gives $`e>L_0`$.

If deleting the elements with remaining masks in $`\mathcal F_i`$
leaves $`C`$ with no triple primitive on $`R`$, induction gives

```math
c\le T_0+m(\mathcal F_i),\qquad e>L_i
  \qquad (1\le i\le3). \tag{6}
```

For the first bound we apply induction in $`H\simeq\mathbf Z/(n/q)\mathbf Z`$.
Dividing by $`q`$ preserves the tests in $`R`$ and the smaller order
still satisfies our assumptions with the same $`\ell`$.
For the second use (4), (5) and $`q\ge P_0`$.

In a triple primitive on $`R`$ in $`C`$, the three remaining masks
are pairwise disjoint. Its **type** is the list of their nonzero
sizes in decreasing order, with 0 denoting the empty list.
The [local estimates](triangles.md) bound $`e`$ using any one such
triple.

| Type | Upper bound for $`e`$ |
| :--- | ---: |
| 0 or 1 | $`L_0`$ |
| 1,1 | $`L_1`$ |
| 1,1,1 | $`L_2`$ |
| 2 or 2,1 or 3 | $`L_3`$ |

We already have $`e>L_0`$, so the first two types are impossible.
Deleting $`\mathcal F_1`$ leaves masks using at most the single
index 1, so no primitive triple on $`R`$ survives. We get $`e>L_1`$
by (6), excluding type 1,1. Next delete $`\mathcal F_2`$ from the
original $`C`$. Only the empty mask and the singletons at 1 or 2
can survive. We get $`e>L_2`$, excluding type 1,1,1. Finally
deleting $`\mathcal F_3`$ from $`C`$ gives $`e>L_3`$, ruling out
every remaining type. This contradicts the existence of a triple
in $`C`$ primitive on $`R`$ and completes the induction.

## Verification

Run Python 3.10 or later with

    python3 -IB check.py

Keep [covers.dat](covers.dat) in the same folder as the
[checker](check.py). Only the standard library is needed.
The checks use integers and fractions for (5) and for the
three families of weighted covers in [§4](triangles.md).
The external mathematical input is Kneser's theorem.
