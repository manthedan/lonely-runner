# Coprime sums at density four elevenths

**AI-assisted preprint for independent review, 16 December 2026.**
This gives a sharp bound in the case of least prime congruent to
two modulo three equal to eleven, in the setting of
[Eberhard and Mellon, Problem 1.2 and Remark 5.5](https://arxiv.org/pdf/2410.06999#page=13).
There is no restriction on the number of other prime factors or
on their exponents. Part of the proof uses a finite certificate
checked in exact arithmetic. The proof has no formal verification.

The [application to alternating groups](alternating.md) gives the exact normal
covering number at large multiples of eleven prime to thirty, with two sharp
stability constants.

## 1. The result

Let $`G=\mathbf Z/n\mathbf Z`$. An additive triple $`a,b,a+b`$ is
**primitive** when $`\gcd(a,b,n)=1`$. Repeated entries are allowed.
Write $`\mu`$ for uniform probability and put $`T=4/11`$.

**Theorem.** Suppose $`\gcd(n,30)=1`$. If $`A\subseteq G`$ contains no
primitive triple, then

```math
\mu(A)\le T.
```

Equality holds precisely when $`11\mid n`$ and $`A`$ is the inverse
image modulo eleven of a nonzero dilate of $`\{4,5,6,7\}`$. Moreover,
if $`\mu(A)=T-\epsilon`$ with $`0\le\epsilon\le 1/300000`$, then $`11\mid n`$
and one such inverse image $`F`$ satisfies

```math
\mu(A\triangle F)\le 6\epsilon.
```

These inverse images are ordinary sum-free, so when $`11\mid n`$
the coprime-sum-free and ordinary maxima coincide. For orders
without eleven this bound need not be sharp. For orders prime
to six and divisible by five see the
[five case](../coprime-six/).

### Idea

Keep the full powers of the primes from seven through twenty-three and average
out every other prime using the [rank lemma](../coprime-thirds/rank.md).
The result is a signed function. Its positive part can be rounded
exactly in mean to functions taking values $`0,1/3,1`$. We bound the
negative part by studying the residues completing two ones to a
primitive triple. The requisite estimate on six primes relates
the mean of the rounded function to the size of this set of
residues. Its proof uses Kneser's theorem and weighted covers by
lattice points, edges and triangles. We give the details here,
including the needed refinement of the
[four-prime argument](../coprime-four/) and its
[extension to six tested primes](../coprime-five-plus/).

## 2. A lemma on six primes

Put $`P=(7,11,13,17,19,23)`$. In a cyclic group $`D`$ whose order has
precisely these six distinct prime factors, suppose $`X\subseteq W`$
and no primitive triple lying in $`W`$ has a position in $`X`$.
Let $`U=U(X)`$ consist of the elements that **do not** complete two
elements of $`X`$ to a primitive triple, in any of the three positions.
In particular $`W\subseteq U`$. Write $`x,w,u`$ for the densities of
$`X,W,U`$ and $`b=(2x+w)/3`$.

**Six-prime lemma.** Under these hypotheses

```math
u+7(2x+w-1)\le 1. \tag{S}
```

In addition, whenever $`x>359/1000`$, both $`X`$ and $`U`$ are contained
in an inverse image $`F`$ of a nonzero dilate of $`\{4,5,6,7\}`$
modulo eleven.

See [§§5–7](bounds.md) and [§§8–9](lattice.md) for the proof.
We will use the following consequences of (S).

```math
u\le T+21(T-b),\qquad b\le T,\qquad
x\ge T-12(T-b). \tag{1}
```

Indeed the first inequality is a rearrangement. For the others
use $`u\ge w\ge b`$ and $`2x=3b-w`$.

## 3. Averaging and rounding

First adjoin to the order $`n`$ one copy of each missing prime of
$`P`$, and pull back $`A`$. A primitive triple for the larger order
would project to a primitive triple for the original order, so
the condition is preserved. The density is unchanged. By the
Chinese remainder theorem the enlarged group is $`D\times H`$,
where $`D`$ has the full powers of $`P`$ and all primes of $`|H|`$
are at least twenty-nine.

Let $`f_i`$ be the density of the fiber of $`A`$ over $`i\in D`$. Define

```math
z_i=L_{29}(f_i),\qquad L_Q(v)=\min\left(Qv-1,\frac{Qv-1}{Q-1}\right).
```

For every primitive triple $`i,j,k=i+j`$ in $`D`$ we have

```math
z_i+z_j+z_k\le1. \tag{2}
```

In fact, on the full group the $`L_{29}`$ values of the indicator are
$`1`$ on the set and $`-1`$ elsewhere, so (2) holds there. Average
away one prime power of $`H`$ at a time. For fixed primitive labels
in the remaining group, at every first-digit solution of addition
modulo the removed prime $`p`$ other than the pair $`(0,0)`$ the
$`p`$-test passes. For such digits all higher-digit choices respecting
addition are allowed. Average from the highest digit down, using
the [rank lemma, §1](../coprime-thirds/rank.md) with $`Q=29\le p`$.
In each application an incoming carry just translates the output
row. Only at the lowest digit is there an exception, the pair
$`(0,0)`$. This proves (2), including for repeated prefix labels.

Set $`h_i=\max(z_i,0)`$ and $`s_i=1+\min(z_i,0)`$, so

```math
29f_i=28h_i+s_i.
```

For $`0\le t\le1`$ put

```math
X_t=\{i:h_i>1-2t/3\},\qquad
W_t=\{i:h_i>t/3\}.
```

Then $`X_t\subseteq W_t`$, and a primitive triple in $`W_t`$ meeting
$`X_t`$ would contradict (2). Denote the quantities of §2 at this
time by $`x_t,w_t,u_t,b_t`$. We have

```math
\mathbb E h=\int_0^1 b_t\,dt.
```

Indeed at a value $`h\le1/3`$ the time in $`W_t`$ is $`3h`$ and the time
in $`X_t`$ is zero. At $`h>1/3`$ the corresponding times are one and
$`(3h-1)/2`$.

If $`i\notin U(X_t)`$, the two other positions from $`X_t`$ give
$`z_i<-1+4t/3`$ by (2). Thus for every $`t<3s_i/4`$ we must have
$`i\in U(X_t)`$. Integrating,

```math
\mathbb E s\le\frac43\int_0^{3/4}u_t\,dt.
```

This is where the negative values in (2) enter. Using (1) gives

```math
\begin{aligned}
  29\mu(A)&\le 28\int_0^1 b_t\,dt+\frac43\int_0^{3/4}u_t\,dt\\
  &\le 29T-28\int_{3/4}^1(T-b_t)\,dt.
\end{aligned}\tag{3}
```

This proves the bound.

## 4. Stability and equality

Write $`\mu(A)=T-\epsilon`$ and assume $`\epsilon\le1/300000`$.
By (3) there is $`3/4<t<19/25`$ with
$`T-b_t\le 100\cdot29\epsilon/28`$. By (1),

```math
x_t\ge T-12\cdot100\cdot29\epsilon/28
  >359/1000.
```

Fix such a time and let $`F\subseteq D`$ be the inverse image
supplied by the six-prime lemma. We have $`X_t\subseteq F`$.

For every $`k\notin F`$ there is a pair of the four chosen residues
modulo eleven summing to $`k\bmod11`$, since the sums of $`4,5,6,7`$
cover their complement. In the full inverse images of that
pair of residues, the number of ordered primitive representations
$`i+j=k`$ is at least $`c|D|`$, where

```math
c=\frac1{11}\prod_{p\in P,\ p\ne11}(1-1/p).
```

Indeed $`i`$ varies freely off eleven, and when $`p\mid k`$ we exclude
the digit zero at $`p`$. Losing either position to $`F\setminus X_t`$
costs at most $`2(T-x_t)|D|`$ representations. Thus with both inputs
in $`X_t`$ the number is greater than $`\rho|D|`$, where

```math
\rho=c-2(T-359/1000)>52/1000.
```

For $`i\in X_t`$ put $`d_i=1-h_i`$. We have $`h_i>37/75`$ there, so
each such primitive representation gives

```math
1+z_k\le d_i+d_j,\qquad z_k<1/75.
```

If $`z_k\le0`$, then $`29 f_k=1+z_k`$. If $`z_k>0`$, then
$`29f_k=1+28z_k<103/75`$. In both cases

```math
29 f_k\le(103/75)(d_i+d_j).
```

Sum over all $`k\notin F`$ and all these representations. Each input
in $`X_t`$ occurs at most $`2T|D|`$ times, counting both positions.
Since $`(103/75)\cdot 2T/\rho<20`$, it follows that

```math
29\sum_{k\notin F} f_k\le20\sum_{i\in X_t}d_i
  \le\frac{20}{28}\,29\sum_{i\in F}(1-f_i).
```

The last step uses $`29(1-f_i)=28d_i`$ on $`X_t`$.

Thus the excess mass outside $`F`$ is at most $`5/7`$ of the missing
mass inside it. Their difference in the other order is $`\epsilon`$,
so their sum is at most $`6\epsilon`$. If eleven had to be adjoined
at the start, the pulled-back $`A`$ would be independent of the
eleven digit and its symmetric difference from $`F`$ would have
density at least $`T`$, impossible. Therefore eleven was already
present. Projecting back to the original group preserves the
distance to this inverse image. This proves the stability and,
at $`\epsilon=0`$, the equality statement.

## Verification

The analytical inputs are the
[rank lemma](../coprime-thirds/rank.md) and
[Kneser's addition theorem](https://www.sfu.ca/~mdevos/notes/misc/kneser.pdf).
The six-prime lemma's arithmetic is in
[check.py](check.py) and [covers.dat](covers.dat). Keep these files
together and run Python 3.10 or later with

    python3 -IB check.py

The program uses the standard library and exact arithmetic. It
checks 359 density intervals, the successive prime removals,
the four-point sets modulo eleven, and five lattice covers with
2,417 positive weights and 795 assignments of prime labels.
The [proof of the certificate](lattice.md) explains what these
checks establish.

OpenAI Codex and collaborating AI agents developed the proof and certificates under human direction. We welcome independent checks of the mathematical reductions and the verification program.
