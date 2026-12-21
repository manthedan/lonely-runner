# Coprime sums with up to six tested primes

**AI-assisted preprint for independent review, 16 December 2026.**
This paper addresses
[Eberhard and Mellon, Problem 1.2 and Remark 5.5](https://arxiv.org/pdf/2410.06999#page=13).
We extend the
[four-prime argument](../coprime-four/)
to six tested primes in two ranges and five in two more.
The proof uses Kneser's addition theorem and a finite check
in exact arithmetic. It has no formal verification.

## 1. The theorem

Let $`G=\mathbf Z/n\mathbf Z`$ with $`\gcd(n,6)=1`$. For a set
$`\mathcal P`$ of prime divisors of $`n`$, call an additive triple
$`x,y,x+y`$ **primitive on $`\mathcal P`$** if there is no prime in
$`\mathcal P`$ dividing both inputs. Equal inputs are allowed.

**Theorem.** Fix $`\ell`$ and $`m`$ in the same column of the table.

| $`\ell`$ | 11 | 17 | 23 | 29 |
| ---: | ---: | ---: | ---: | ---: |
| $`m`$ | 6 | 6 | 5 | 5 |

Assume $`n`$ has no prime divisor congruent to two modulo three
below $`\ell`$. If $`|\mathcal P|\le m`$ and $`A\subseteq G`$ contains
no triple primitive on $`\mathcal P`$, then

```math
|A|\le T_0 n,\qquad T_0=\frac{1+1/\ell}{3}.
```

This is sharp whenever $`\ell\mid n`$.

All exponents and all other factors are unrestricted subject to
these assumptions. In particular $`\ell`$ need not be tested.
For $`\ell=3k+2`$ dividing $`n`$, the inverse image of the interval
$`[k+1,2k+1]`$ modulo $`\ell`$ is ordinary sum-free, symmetric under
negation, and attains the bound.

When $`\mathcal P`$ contains every prime divisor of $`n`$, primitivity
means $`\gcd(x,y,n)=1`$. Thus if the least prime divisor congruent
to two modulo three is $`\ell`$ in the table and $`n`$ has at most
$`m`$ distinct prime divisors, the coprime-sum-free maximum equals
the ordinary sum-free maximum.
[A separate result](../coprime-six/)
covers five. The bound at $`\ell=29`$ also applies to orders
with larger least primes in this residue class or none, but in
general does not give the ordinary maximum there. See also the
[three-prime result](../coprime-three/)
for arbitrary orders coprime to six.

### Outline

Assume a counterexample with as few tested primes as possible.
For each pattern of divisibility by the tested primes, take a
dense coset avoiding those primes in the pattern. Its difference
set misses every point of $`A`$ having the given pattern.
Kneser's theorem then bounds the mass of that pattern.
We iterate the bounds for all nonempty patterns together.

Next split off the least tested prime $`q`$. There must be a triple
inside $`qG`$ primitive on all remaining tests. For each way those
primes can divide its entries, a cover by translates on a lattice
bounds the density outside $`qG`$. The pattern bounds serve two
purposes here. First they force a minimum density outside $`qG`$,
which increases as we rule out more types of triple by induction.
Second, they control the density on exceptional lines of the
lattice, where pair restrictions from the triple can fail.
This rules out all types in succession.

## 2. Simultaneous estimates for divisibility patterns

We use [Kneser's addition theorem](https://www.sfu.ca/~mdevos/notes/misc/kneser.pdf)
in the following form. If $`Z`$ is a nonempty subset of a finite
abelian group and meets $`s`$ cosets of the stabilizer of $`Z-Z`$,
then $`Z-Z`$ fills at least $`2s-1`$ cosets of this stabilizer.

Fix $`\ell,m`$ and induct on $`|\mathcal P|`$ for all admissible
orders simultaneously. For no tested primes, $`A`$ is ordinary
sum-free. If nonempty, apply Kneser's theorem to $`A-A`$, which
avoids $`A`$. With stabilizer index $`d`$ and $`s`$ as above, we have
$`3s\le d+1`$. Density above $`1/3`$ requires $`d\equiv2\bmod3`$, so
$`d`$ has a prime divisor congruent to two modulo three and
$`d\ge\ell`$. Hence $`|A|/n\le s/d\le T_0`$.

Suppose now $`1\le|\mathcal P|\le m`$ and $`A`$ contains no
primitive triple on $`\mathcal P`$ but has density $`T>T_0`$.
Write the tested primes in increasing order as $`p_0,p_1,\ldots`$,
padding with dummy primes $`p_j=\infty`$ through index $`m-1`$.
Dummy primes have reciprocal zero and divide no element.
Put $`q=p_0`$ and $`I=\{1,\ldots,m-1\}`$.

The **mask** $`M(h)`$ of $`h\in G`$ is the set of indices of tested
primes dividing it. Write $`x_j=1/p_j`$ and $`x_S=\prod_{j\in S}x_j`$.
For a nonempty set $`S`$ of actual indices, put

```math
H_S=\left(\prod_{j\in S}p_j\right)G,\qquad
a_S=\frac{|\{h\in A:M(h)=S\}|}{|H_S|}.
```

Then the part of $`A`$ with mask exactly $`S`$ has density $`a_S x_S`$
in $`G`$. Put $`a_S=0`$ when $`S`$ contains a dummy index.

### 2.1. Updating the bounds

Use the lower bounds $`P_j\le p_j`$ in `ROWS` of
[check.py](check.py). They are the first $`m`$ admissible primes
if $`q=7`$, or the first $`m`$ admissible primes above seven if
$`q>7`$. Set $`X_j=1/P_j`$ and $`X_J=\prod_{j\in J}X_j`$.
Start with bounds $`a_S\le w_S=1`$ for all nonempty $`S`$.
We will always keep $`w_S\ge T_0`$.

For a nonempty set $`S`$ of actual indices, the density of $`A`$
conditional on being nonzero at every index in $`S`$ is greater than

```math
\frac{T_0-\sum_{J:\,J\cap S\ne\varnothing} w_J x_J}
{\prod_{j\in S}(1-x_j)}.
```

The denominator follows by the Chinese remainder theorem.
This expression is nonincreasing in each $`x_j`$. For $`j\notin S`$
only the numerator changes. For $`j\in S`$, up to a positive
factor the dependence has form $`(u-vx_j)/(1-x_j)`$ with
$`u\le T_0\le w_{\{j\}}\le v`$. Thus we get a lower bound

```math
b_S=\frac{T_0-\sum_{J:\,J\cap S\ne\varnothing} w_J X_J}
{\prod_{j\in S}(1-X_j)}. \tag{1}
```

If $`b_S>0`$, choose a coset of $`H_S`$ nonzero at all indices in $`S`$
in which the relative density of $`A`$ is greater than $`b_S`$.
Translate its part of $`A`$ to a set $`Z\subseteq H_S`$.
The difference set $`Z-Z`$ avoids every member of $`A`$ with mask
exactly $`S`$. Otherwise the difference and one endpoint in the
original coset would yield a primitive triple on $`\mathcal P`$.
By Kneser's theorem inside $`H_S`$, with stabilizer index $`d`$
and number of occupied cosets $`s`$,

```math
a_S\le 1+\frac1d-\frac{2s}{d},
  \qquad s>d b_S. \tag{2}
```

Thus $`d=1`$ gives $`a_S=0`$. For $`d\ge211`$ we have the bound
$`v_\infty=1+1/211-2b_S`$. For smaller indices let
$`\mathcal D`$ consist of $`2\le d<211`$ coprime to six with no prime
factor congruent to two modulo three below $`\ell`$. Use (2) to
make the update

```math
\begin{aligned}
  v_d&=(d-1-2\lfloor d b_S\rfloor)/d \qquad(d\in\mathcal D),\\
  w_S'&=\min\big(w_S,\max(T_0,v_\infty,\max_{d\in\mathcal D}v_d)\big).
\end{aligned} \tag{3}
```

Leave $`w_S`$ unchanged if $`b_S\le0`$. Apply these rules also for
sets with dummy indices, for which the bounds are automatic.
Perform fifteen simultaneous rounds. We write $`w_S`$ for the
result after these rounds. Each round uses only the preceding
bounds, with no convergence claim.

### 2.2. Nonzero classes at the least prime

For $`\varnothing\ne S\subseteq I`$, we also need constants
$`U_1,\ldots,U_{m-1}`$ such that

```math
\frac{q}{q-1}a_S\le U_{|S|}. \tag{4}
```

Take the last tuple in the corresponding row of `ROWS`,
divided by $`10^4`$.
When $`q>7`$ use $`P_0 w_S/(P_0-1)`$ to bound the left side of (4).

For $`q=7`$ return to the final round of (3) when $`b_S>0`$.
If $`d\in\mathcal D`$ is not divisible by seven, each coset of the
stabilizer in $`H_S`$ has a proportion $`6/7`$ nonzero at seven.
Indeed $`S`$ omits the index of seven, and in a cyclic group a
coset of index prime to seven does not restrict that residue.
Every element of mask exactly $`S`$ is nonzero there. Thus in
this case $`a_S\le(6/7)v_d`$. For the other indices retain the
original estimates. This gives

```math
\frac76 a_S\le\max\left(\frac76 v_\infty,
  \max_{\substack{d\in\mathcal D\\7\mid d}}\frac76 v_d,
\max_{\substack{d\in\mathcal D\\7\nmid d}}v_d\right).
```

Here $`b_S\le T_0`$ by (1) and monotonicity, so the bound is
positive and covers $`d=1`$ as well. For $`b_S\le0`$ simply use
$`7w_S/6`$. The function `check_masks` verifies (4) in
every row.

## 3. Removing masks in stages

Put $`H=qG`$, $`C=A\cap H`$, $`Y=A\setminus H`$ and
$`R=\mathcal P\setminus\{q\}`$. Let $`c,b`$ be the densities of
$`C,Y`$ in $`H,G\setminus H`$ respectively, and write $`e=3b-1`$.
Then

```math
c+(q-1)b=qT>qT_0. \tag{5}
```

There must be a triple in $`C`$ primitive on $`R`$. Induction gives
such a triple in $`A`$, and it must lie in $`C`$ to fail the test
at $`q`$.

For $`h\in C`$, call $`M(h)\cap I`$ its remaining mask.
For a family $`\mathcal F`$ of subsets of $`I`$, set

```math
D(\mathcal F)=\sum_{J\in\mathcal F}w_{J\cup\{0\}}X_J.
```

By §2 this bounds the density in $`H`$ of the members of $`C`$
whose remaining masks belong to $`\mathcal F`$. Use

```math
\begin{aligned}
  \mathcal F_0&=\{J:J\subseteq I\},\\
  \mathcal F_1&=\{J:J\not\subseteq\{1\}\},\\
  \mathcal F_2&=\{J:J\not\subseteq\{1,2\}\text{ or } |J|\ge2\},\\
  \mathcal F_{j+1}&=\{J:|J|\ge j\}\qquad(2\le j\le m-1),
\end{aligned}
```

all inside $`\mathcal F_0`$.

Let $`L_0,\ldots,L_m`$ denote the nondecreasing thresholds from
the third entry of each row in `ROWS`, divided by $`10^5`$.
The function `check_masks` verifies

```math
\begin{aligned}
  \frac1\ell-\frac{3(D(\mathcal F_0)-T_0)}{P_0-1}&\ge L_0,\\
  \frac1\ell-\frac{3D(\mathcal F_i)}{P_0-1}&\ge L_i\qquad(1\le i\le m),
\end{aligned} \tag{6}
```

except for the first line when $`\ell=29,q=7`$.
For all the other rows $`c\le D(\mathcal F_0)`$ and
$`D(\mathcal F_0)\ge T_0`$ give $`e>L_0`$ by (5).
[Section 4](initial.md) proves $`e>L_0=0`$ in the exceptional row.

If deleting all members of $`C`$ with remaining masks in
$`\mathcal F_i`$ leaves no triple in $`C`$ primitive on $`R`$, then

```math
c\le T_0+D(\mathcal F_i),\qquad e>L_i
  \qquad (1\le i\le m). \tag{7}
```

For the first bound apply induction in $`H\simeq\mathbf Z/(n/q)\mathbf Z`$.
Dividing by $`q`$ preserves the tests in $`R`$ and the smaller order
still satisfies the assumptions at $`\ell`$. For the second bound
use (5), (6) and $`q\ge P_0`$.

In a triple in $`C`$ primitive on $`R`$, the remaining masks are
pairwise disjoint. The **type** lists their three sizes in
nonincreasing order, omitting zeros. We write type 0 for the
empty list. The [local estimates](triangles.md) prove that any
one such triple gives the following bounds.

| Type | Upper bound for $`e`$ |
| :--- | ---: |
| 0 or 1 | 0 |
| 1,1 | $`L_1`$ |
| 1,1,1 | $`L_2`$ |
| Largest entry $`j\ge2`$ | $`L_{j+1}`$ |

Since $`e>L_0\ge0`$, types 0 and 1 are impossible. Deleting
$`\mathcal F_1`$ leaves only masks inside $`\{1\}`$, so (7) gives
$`e>L_1`$, excluding type 1,1. Deleting $`\mathcal F_2`$ now leaves
only the empty mask and singletons at 1 or 2, hence $`e>L_2`$,
excluding type 1,1,1. For each $`j=2,\ldots,m-1`$ in turn, all
types with largest entry below $`j`$ are now impossible, so deleting
$`\mathcal F_{j+1}`$ gives $`e>L_{j+1}`$. This excludes the types
with largest entry $`j`$. Each deletion starts afresh from $`C`$.
Thus no primitive triple on $`R`$ survives as a possibility in
$`C`$, the required contradiction.

## Verification

From this directory run Python 3.10 or later with

    python3 -IB check.py

Keep [covers.dat](covers.dat) next to [check.py](check.py).
The checker uses just the standard library, with integers and
fractions throughout. It checks the eight rows of constants
in §§2–3, the [special initial estimate](initial.md) and seven
[weighted covers](triangles.md) with 2,817 positive weights
and 14,368 comparisons. The only external mathematical input is
Kneser's theorem as linked in §2.
