# Coprime sums with arbitrarily many tested primes from twenty-nine on

**AI-assisted preprint for independent review, 16 December 2026.**
We address [Eberhard and Mellon, Problem 1.2](https://arxiv.org/pdf/2410.06999#page=2) and [Remark 5.5](https://arxiv.org/pdf/2410.06999#page=13).
For every cyclic order whose least prime factor is at least
twenty-nine we prove that the maximum coprime-sum-free size equals
the ordinary sum-free maximum. Every maximizer is ordinary sum-free.
No upper bound on the number or sizes of the prime factors is needed.

The [stability theorem and application](alternating.md) determine the normal covering number of the alternating group when the least prime divisor congruent to two modulo three is fixed, all prime factors are at least twenty-nine and the degree is sufficiently large.

The argument allows one exceptional subgroup of each of
arbitrarily many prime indices, and extends to finite abelian groups.
A short [checker](check.py) verifies two tables of rational weights,
two prime sums and seven inequalities for each sum. The proof has
no formal verification.

## 1. The results

Let $`G`$ be a finite abelian group of order $`n>1`$, with
$`\gcd(n,6)=1`$. Put $`\lambda=1/l`$ for the least prime divisor
$`l\equiv2\bmod3`$ of $`n`$, or $`\lambda=0`$ if none exists, and write

```math
T=\frac{1+\lambda}3,\qquad B=\lfloor Tn\rfloor.
```

For each prime $`p`$ in a set $`\mathcal P`$ of prime divisors of $`n`$,
choose a subgroup $`H_p\le G`$ of index $`p`$. We require
$`p\ge29`$ on $`\mathcal P`$. An additive triple $`x,y,x+y`$ is
**primitive on the chosen subgroups** if for each $`p\in\mathcal P`$
at least one input lies outside $`H_p`$. Repetitions are allowed.

**Theorem.** If $`A\subseteq G`$ has no such primitive triple, then

```math
|A|\le B.
```

Whenever $`|A|=B`$, the set $`A`$ is ordinary sum-free.

* If $`\lambda>0`$, equality holds precisely for the inverse images
  of $`[k+1,2k+1]\bmod l`$, with $`l=3k+2`$, under surjective
  homomorphisms to $`\mathbf Z/l`$.
* If $`G`$ is cyclic, $`B`$ is always attained. When $`\lambda=0`$
  use $`[k+1,2k]\bmod n`$, with $`n=3k+1`$. Thus the full collection of
  maximizers in the cyclic case agrees with the ordinary one. Both examples are symmetric under negation, so the maximum size is unchanged if symmetry is required.

The prime quotient in the first example exists by the structure
theorem for finite abelian groups, and the examples are sum-free
by adding intervals. For the ordinary result see
[Diananda and Yap](https://projecteuclid.org/journals/proceedings-of-the-japan-academy/volume-45/issue-1/Maximal-sum-free-sets-of-elements-of-finite-groups/10.3792/pja/1195520891.pdf)
and [Green and Ruzsa](https://arxiv.org/abs/math/0307142).
When $`G`$ is noncyclic and $`\lambda=0`$, the theorem gives a cap.
It does not identify the maximum below this cap.

In particular take $`G=\mathbf Z/n`$, $`H_p=pG`$ and every prime
divisor of $`n`$ in $`\mathcal P`$. Then primitivity means
$`\gcd(x,y,n)=1`$. This gives the stated result when all prime
divisors are at least twenty-nine. For a partial test, primes below
twenty-nine may occur in $`n`$ with arbitrary exponents, subject only
to coprimality to six.

## 2. Conditional counts

Use normalized counting measure throughout. Suppose that $`A`$
has no primitive triple and $`|A|\ge B`$. Write $`\tau`$ for its
ordinary triple density, the probability for independent uniform
$`x,y\in G`$ that $`x,y,x+y\in A`$. We prove

```math
\begin{array}{c|c}
  \lambda>0&\tau<10^{-7}\\
  \lambda=0&\tau<3\cdot10^{-8}.
\end{array} \tag{1}
```

This is small enough for the [quantitative inverse theorem](../sum-free-stability/).
The purpose of the prime iteration below is to reach this small
absolute threshold from the much larger single-step estimate
$`\tau\le\sum_{p\in\mathcal P}1/p^2`$.

For $`K\subseteq\mathcal P`$ put $`H_K=\bigcap_{p\in K}H_p`$.
The quotient labels modulo the $`H_p`$ are independent and uniform,
since the indices are relatively prime. For $`p\in K`$ write

```math
\begin{aligned}
  U_{K,p}&=\Pr[x,y,x+y\in A\mid x\in H_K,\ y\in H_p],\\
  B_{K,p}&=\Pr[x,y,x+y\in A\mid x\in H_K,\ y\notin H_p],\\
  B_p&=B_{\{p\},p},\qquad
    u_j=\max_{|K|=j,\ p\in K}U_{K,p},
\end{aligned}
```

where an empty maximum is zero. Let

```math
\Delta_p=1+\lambda-3\Pr[y\in A\mid y\notin H_p],\qquad
a_p=3\Pr[y\in A\mid y\in H_p]-1-\lambda.
```

### Two estimates

We use the following simultaneous bounds. Proofs are in
[estimates.md](estimates.md) and [weights.md](weights.md).

1. When $`a_p>0`$, we have

```math
50B_p\ge a_p(a_p-5\Delta_p). \tag{2}
```

2. For **either** row of the following table, and any $`p\in K`$,

```math
\begin{gathered}
U_{K,p}\le X B_{K,p}+Y B_p+\frac{45}2 D(\Delta_p)_+^2,\\[2mm]
\begin{array}{c|rrr}
  &X&Y&D\\\hline
  1&8.64&41.5&9.8\\
  2&5.12&102&71
\end{array}
\end{gathered} \tag{3}
```

   Here $`t_+=\max(t,0)`$. In particular there is no factor
   $`[H_p:H_K]`$ in (3).

To see the correspondence with those proofs, work in the group
$`H_p`$. Take $`C=A\cap H_p`$ and as the family of sets take the
other $`p-1`$ fibers of $`A`$, translated into $`H_p`$, with equal
probability weights. Their mean self-difference function
$`\phi(x)`$ for $`x\in H_p`$ is precisely
$`\Pr[y,y+x\in A\mid y\notin H_p]`$. Thus $`B_p=\int_C\phi`$ in
$`H_p`$, and $`B_{K,p}`$ averages $`1_C\phi`$ on $`H_K`$. Apply the
conditional triple estimate with that subgroup. The parameter
$`\lambda`$ for $`G`$ still bounds the reciprocal of every divisor
of $`|H_p|`$ congruent to two modulo three.

### The cost of a positive deficit

Use the constants

```math
\begin{array}{c|rrr}
  &p_*&L&M\\\hline
  \lambda>0&29&0.078&0.00845\\
  \lambda=0&31&1/6&0.0042
\end{array}
```

We claim

```math
(\Delta_p)_+^2\le L B_p,\qquad
\sum_{p\in\mathcal P}1/p^2\le M. \tag{4}
```

For the first bound suppose $`\Delta_p>0`$. When $`\lambda>0`$,
$`Tn`$ is integral, so $`a_p\ge(p-1)\Delta_p`$ by the total
density. Thus (2) gives $`50 B_p\ge28\cdot23\Delta_p^2`$.
When $`\lambda=0`$, we have $`n\equiv1\bmod3`$ and hence
$`a_p\ge(p-1)\Delta_p-p/n`$. In this case

```math
\frac np(p-1)\Delta_p=\frac np(p-1)-3|A\setminus H_p|
```

is a positive multiple of three. Thus
$`a_p\ge2(p-1)\Delta_p/3\ge20\Delta_p`$, giving the first
inequality of (4) again.

For the second bound the checker uses every prime from
twenty-nine through $`10^5`$, restricted in the second case to
primes congruent to one modulo three. Each reciprocal square
is rounded up to a multiple of $`10^{-14}`$. The whole tail is
at most $`10^{-5}`$ by the integral bound even over integers.

## 3. Iteration over prime subsets

Take $`p\in K`$ and $`|K|=j`$. Any triple counted by $`B_{K,p}`$ has
both inputs in some $`H_r`$ with $`r\ne p`$. Therefore

```math
B_{K,p}\le\frac{p_*}{p_*-1}
  \left(\sum_{r\in K\setminus\{p\}}\frac{u_j}{r}
  +\sum_{r\in\mathcal P\setminus K}\frac{u_{j+1}}{r^2}\right).
\tag{5}
```

Indeed dropping the exclusion on $`y`$ costs at most
$`p/(p-1)\le p_* /(p_*-1)`$. If $`r\in K`$ the first input is
already in $`H_r`$. For $`r\notin K`$, both inputs have to pass a
new divisibility test, giving $`1/r^2`$ and the conditional count
$`U_{K\cup\{r\},r}`$. In particular

```math
B_p\le\frac{p_*}{p_*-1}M u_2. \tag{6}
```

We prove $`u_2\le1/57000`$. Suppose otherwise, and put

```math
\begin{array}{c|rrrrrrrr}
  j&2&3&4&5&6&7&8&9\\\hline
  Z_j&1&2.4&7&44&520&5350&32000&57000.
\end{array}
```

Start with $`u_9<Z_9u_2`$ by the trivial bound $`u_9\le1`$.
At each descending step we show that $`u_{j+1}\le Z_{j+1}u_2`$
implies $`u_j< Z_j u_2`$. This will contradict the entry at two.

Use row 1 of (3) for $`j=2,3`$ and row 2 for $`4\le j\le8`$.
Write $`R=Y+(45/2)DL`$. Let $`q_1,q_2,\ldots`$ be the primes
starting with $`p_*`$, restricted to one modulo three in the
case $`\lambda=0`$. At each step we have

```math
\begin{gathered}
2Z_{j+1}\le p_* Z_j,\\
  \frac{p_*}{p_*-1}\left[
  X\left(M Z_{j+1}+\sum_{i=1}^{j-1}
  \left(\frac{Z_j}{q_i}-\frac{Z_{j+1}}{q_i^2}\right)\right)
  +RM\right]< Z_j.
\end{gathered} \tag{7}
```

These fourteen rational comparisons for each choice of $`p_*`$
are checked directly by [check.py](check.py).

Indeed if $`u_j\ge Z_j u_2`$, take $`K,p`$ attaining $`u_j`$.
Combine (3)–(6) and divide by $`u_j/Z_j`$.
The resulting upper bound on $`Z_j`$ is at most the left side of
the second inequality of (7). For the sum in (5) we first use
the entire reciprocal square sum with coefficient $`Z_{j+1}`$.
For each of the $`j-1`$ primes in $`K\setminus\{p\}`$ we add the
correction $`Z_j/r-Z_{j+1}/r^2`$. This is decreasing for
$`r\ge p_*`$ by the first inequality in (7). We may therefore
use the first $`j-1`$ primes for the corrections. This proves
the step and hence $`u_2\le1/57000`$.

If $`|\mathcal P|\le8`$, we actually get $`u_2=0`$. For otherwise
we can start with $`u_9=0`$ and use exactly the same argument.

Finally $`\tau\le M u_1`$ by the union bound. Use (3) with row 1
and $`K=\{p\}`$, and then (4) and (6). This gives

```math
\tau\le \frac{p_*}{p_*-1}(X+R) M^2 u_2.
```

The checker verifies (1). In particular for at most eight
tested primes we have $`\tau=0`$.

## 4. Completion by a cyclic quotient

Suppose $`\lambda=0`$ and $`n<10000`$. Then there are fewer than
nine tested primes, so $`A`$ is ordinary sum-free by §3. For
completeness, the ordinary upper bound follows by Kneser on
$`A-A`$. If its stabilizer has index $`m`$ and $`A`$ meets $`c`$
cosets, we have $`3c\le m+1`$ by disjointness. Here
$`m\equiv1\bmod3`$, so $`c/m<1/3`$ and $`|A|\le B`$.

In all other cases put $`\kappa=(T-|A|/n)_+`$. Then

```math
\sqrt{10^7\tau}+10^4\kappa\le1.
```

For $`\lambda>0`$ use $`\kappa=0`$. Otherwise use
$`\kappa\le1/(3n)`$ and the second line of (1).
By [the quantitative inverse theorem, Theorem 1](../sum-free-stability/),
there is a surjection to a cyclic quotient of order $`m>1`$
with at most $`0.016n`$ vacancies in the inverse image of its
open middle third. The [local argument](local.md) proves
$`|A|=B`$ and the asserted ordinary structure, completing the theorem.

## Verification and inputs

Run Python 3.10 or later in this directory.

    python3 -IB check.py

The checker uses only integers and rational numbers. It verifies
the tables in [weights.md](weights.md), the prime sums, the induction in §3 and bounds for the [local argument](local.md) and [near equality](alternating.md#2-allowing-a-deficit-in-the-triple-estimate).
The proof uses the [quantitative inverse theorem](../sum-free-stability/),
[its collision estimates](../sum-free-stability/collisions.md)
and [Kneser's addition theorem](https://www.sfu.ca/~mdevos/notes/misc/kneser.pdf).
The underlying popular sumset theorem is due to
[Grynkiewicz and Wang](https://arxiv.org/pdf/2601.17922#page=4).
The final local argument adapts
[the cyclic middle-third proof](../coprime-middle/local.md) to the
chosen subgroups, with simpler estimates because the tested primes
are large.

OpenAI Codex and collaborating AI agents developed these arguments
under human direction. The proofs and finite checks are offered for
independent review. The [repository license](../../../LICENSE) covers the code and excludes the written mathematics.
