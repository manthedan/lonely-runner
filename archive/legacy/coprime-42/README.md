# Coprime sums at orders prime to forty-two

**AI-assisted preprint for independent review, 16 December 2026.**
For every cyclic order greater than one and prime to 42 the maximum coprime-sum-free
size equals the ordinary sum-free maximum. All maximizers are
ordinary sum-free. This addresses [Eberhard and Mellon, Problem 1.2](https://arxiv.org/pdf/2410.06999#page=2)
and [Remark 5.5](https://arxiv.org/pdf/2410.06999#page=13).
The new step allows both 13 and 19 in addition to all prime
tests from 29 on, in arbitrary finite abelian groups. The
proof includes a short [exact checker](check.py). There is
no proof-assistant verification.

The [stability theorem](stability.md) gives a vanishing error even when the comparison prime varies. It also gives a [normal-covering formula for alternating groups](stability.md#4-alternating-groups-at-each-fixed-comparison-prime) at each fixed comparison prime.

## 1. Results

Let $`G`$ be a finite abelian group of order $`n>1`$ prime to six.
Write $`\lambda=1/l`$ for the least prime divisor $`l\equiv2\bmod3`$
of $`n`$, and $`\lambda=0`$ if there is none. Put

```math
T=\frac{1+\lambda}3,\qquad B=\lfloor Tn\rfloor.
```

**Cyclic corollary.** Suppose $`G=\mathbf Z/n`$ and $`\gcd(n,42)=1`$.
If $`A\subseteq G`$ has no $`x,y,x+y`$ with $`\gcd(x,y,n)=1`$,
then $`|A|\le B`$. The sets of size $`B`$ satisfying this condition
are exactly the ordinary maximum sum-free sets. When $`\lambda>0`$
these are the inverse images of nonzero dilates of
$`[k+1,2k+1]\bmod l`$, where $`l=3k+2`$.

Here equal summands are allowed. The ordinary maximum is due to
[Diananda and Yap](https://projecteuclid.org/journals/proceedings-of-the-japan-academy/volume-45/issue-1/Maximal-sum-free-sets-of-elements-of-finite-groups/10.3792/pja/1195520891.pdf).
It is attained for $`\lambda>0`$ by the stated examples and for
$`\lambda=0`$ by $`[k+1,2k]`$ when $`n=3k+1`$. For the classification in
the latter case see [Balasubramanian, Prakash and Ramana](https://arxiv.org/abs/0711.4317).

We prove the following generalization of the [theorem for primes
from 29 on](../coprime-rough/). Choose any set $`\mathcal P`$ of
prime divisors of $`n`$ such that each $`p\in\mathcal P`$ satisfies

```math
p\in\{13,19\}\quad\text{or}\quad p\ge29.
```

For each $`p\in\mathcal P`$ choose one subgroup $`H_p`$ of index $`p`$.
An additive triple $`x,y,x+y`$ is **primitive on the chosen subgroups**
when for every $`p\in\mathcal P`$ at least one input lies outside $`H_p`$.

**Theorem.** If $`A\subseteq G`$ contains no such primitive triple,
then $`|A|\le B`$. Every set attaining $`B`$ is ordinary sum-free.
When $`\lambda>0`$, equality holds precisely for the inverse images
of $`[k+1,2k+1]\bmod l`$ under surjective homomorphisms to $`\mathbf Z/l`$,
where $`l=3k+2`$.

As in [the preceding theorem](../coprime-rough/), primes
outside the test set are unrestricted subject to $`\gcd(n,6)=1`$,
and the bound need not be attained for noncyclic $`G`$ when
$`\lambda=0`$. The cyclic corollary follows on taking every prime
divisor in the test set, unless $`l`$ is
[five](../coprime-six/), [eleven](../coprime-eleven/),
[seventeen](../coprime-seventeen/) or
[twenty-three](../coprime-twentythree/). Those four cases follow
from the indicated earlier theorems.

## 2. Reduction to the local argument

Assume $`A`$ is as in the theorem and $`|A|\ge B`$. Let $`\tau`$ be
its ordinary triple density, the probability for independent
uniform $`x,y\in G`$ that $`x,y,x+y\in A`$. The [conditional iteration](iteration.md)
gives

```math
\begin{cases}
  \tau<10^{-7}&\lambda>0,\\
  \tau<10^{-8}&\lambda=0.
\end{cases}
```

The iteration uses [a density penalty](penalty.md) for the
intersection with an index-$`p`$ subgroup, and [weighted triple
bounds](weights.md) derived from [estimates on two differences](layers.md).
In particular we keep track of whether the previous step had to
use an input outside one of the subgroups of index 13 or 19.

When $`\lambda=0`$ and $`n<10000`$, the bound gives $`\tau=0`$ by
integrality. Then $`|A|\le B`$ follows as in
[the proof for primes from 29 on, §4](../coprime-rough/#4-completion-by-a-cyclic-quotient)
by Kneser's theorem. In all other cases, with
$`\kappa=(T-|A|/n)_+`$,

```math
\sqrt{10^7\tau}+10^4\kappa\le1
```

since either $`\kappa=0`$ or $`\lambda=0`$ and $`\kappa\le1/(3n)`$.
The [quantitative inverse theorem, Theorem 1](../sum-free-stability/)
provides a cyclic quotient $`\pi:G\to\mathbf Z/m`$ of order $`m>1`$
such that at most $`0.016n`$ points are missing from the inverse
image of its open middle third.

## 3. Local proof with 13 and 19

Apply the [local argument for selected subgroups](../coprime-rough/local.md).
For clarity we give all changes required by the two new indices.
The argument there allows up to $`n/50`$ vacancies, so the above
hypothesis suffices.

* In [§1](../coprime-rough/local.md#1-label-pairs) the lower bound
  $`A(b)\ge0.9 b\rho(g)`$ in (3) still holds. The divisor $`g`$ is
  squarefree with primes in $`\mathcal P`$. For $`g>1`$ other than
  $`13,19`$ we have $`2^{\omega(g)}/\varphi(g)\le1/14`$ as there.
  For $`g=13`$ or $`19`$, since $`g\equiv1\bmod3`$, the same
  inclusion-exclusion formula gives
  $`A(b)=b-\lfloor b/g\rfloor\ge b\rho(g)`$.
* In [§2](../coprime-rough/local.md#2-bounding-the-mass-at-low-values-of-a-product)
  the count of $`1\le b\le W`$ with $`d\mid3b+\epsilon`$ is still at
  most $`4W/d`$, since $`d\ge13`$ for every nontrivial divisor used.
  The fiftieth moment bound needed there is

```math
P=\prod_{p\in\mathcal P}\left(1+\frac{(p/(p-1))^{50}-1}{p}\right)<24.
```

  The function `sieve` in [check.py](check.py) includes 13 and 19
  and every prime from 29 through $`10^5`$, rounding up after each
  multiplication to a multiple of $`10^{-14}`$. The resulting bound
  is less than $`24\cdot999/1000`$. For $`p>10^5`$ the factor is at
  most $`1+51/p^2`$ by the mean value theorem. The remaining product
  is at most $`\exp(51/10^5)<1000/999`$ by summing over all integers.
  This proves the same moment bound with both new indices included.
* In [§3](../coprime-rough/local.md#3-the-furthest-good-lift) for
  $`g>1`$, the integer $`3M+\epsilon`$ in (8) is now at least $`13`$.
  Thus $`M\ge4`$, and still
  $`0.8(3M+\epsilon)>(200/99)(M+1)`$.
  The remaining comparisons there and in [§4](../coprime-rough/local.md#4-the-endpoints)
  are unchanged.

This gives $`|A|=B`$ and the ordinary structure asserted in the theorem.

## Verification and inputs

Run Python 3.10 or later in this directory.

    python3 -IB check.py

The checker verifies the two-layer inequality by interval
bounds, nine rational score tables by a grid check, the local
moment, seven prime sums and every round of the conditional
iteration. The coefficients of the tables were found by linear
optimization, but the checks use only integers and fractions.

The proof uses the [preceding argument for large tested primes](../coprime-rough/),
the [quantitative inverse theorem](../sum-free-stability/)
and [its local collision estimates](../sum-free-stability/collisions.md).
The sumset inputs are [Kneser's theorem](https://www.sfu.ca/~mdevos/notes/misc/kneser.pdf)
and the popular sumset theorem of [Grynkiewicz and Wang,
Theorem 1.8 and Proposition 2.1](https://arxiv.org/pdf/2601.17922#page=4).

OpenAI Codex and collaborating AI agents developed these proofs
under human direction. They are offered for independent review.
The [repository license](../../../LICENSE) covers the code and excludes the written mathematics.
