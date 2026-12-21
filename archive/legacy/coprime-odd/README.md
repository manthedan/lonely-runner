# Symmetric coprime-sum-free sets at every cyclic order

**AI-assisted computational preprint for independent review, 17 December 2026.** We propose an answer to [Eberhard and Mellon, Problem 1.2](https://arxiv.org/pdf/2410.06999#page=2) and an [exact normal covering formula for alternating groups of every sufficiently large odd degree](alternating.md). Both rely on written arguments, finite certificates and earlier preprints in this repository. The finite calculations use integer and rational arithmetic. The proofs have no proof-assistant verification.

The new case has seven among the prime factors, with no bound on how many other small prime factors occur. The key is to find a Fourier character that sees more than just the residue modulo seven. A growing character gives a circle interval. A character of bounded order makes one prime visible. Looking at the set along that prime either gives the expected interval or forces the character to grow after all.

## 1. The maximum

Write $`G=\mathbf Z/n`$ and $`\mu`$ for normalized counting measure. An additive triple $`x,y,x+y`$ in $`G`$ is **primitive** if $`\gcd(x,y,n)=1`$. Equal summands are allowed. A set is coprime-sum-free if it contains no such triple. Symmetric means $`A=-A`$.

**Theorem A.** Let $`b(n)`$ be the maximum size of a symmetric coprime-sum-free subset of $`G`$. Here are its values. In the even rows $`q`$ is the smallest odd prime divisor when present. In the row $`3\parallel n`$ it is the smallest prime divisor other than three. Write $`\ell`$ for the least prime divisor congruent to two modulo three, when present.

| Order | $`b(n)`$ |
| --- | --- |
| $`n=1`$ | $`0`$ |
| $`n=2^a`$ with $`a\ge1`$ | $`n/2`$ |
| Even with an odd prime divisor | $`(1+1/q)n/2`$ |
| $`n=3`$ | $`1`$ |
| Odd with $`15\mid n`$ | $`7n/15`$ |
| Odd with $`9\mid n`$ and $`5\nmid n`$ | $`4n/9`$ |
| Odd with $`3\parallel n`$, $`5\nmid n`$, $`n>3`$ | $`(1+2/q)n/3`$ |
| $`n>1`$, $`\gcd(n,6)=1`$, $`\ell`$ present | $`(1+1/\ell)n/3`$ |
| $`n>1`$, every prime divisor one modulo three | $`(n-1)/3`$ |

The trivial group has the forbidden triple $`0,0,0`$. At orders divisible by two or three the result follows from [the theorem and examples for those orders](../coprime-thirds/#1-statements). All those maxima have symmetric examples, using $`\{0\}`$ at three.

For the rest of this paper assume $`n>1`$ and $`\gcd(n,6)=1`$. Set

```math
\lambda=\begin{cases}1/\ell&\ell\text{ present},\\0&\text{otherwise},\end{cases}
\qquad T=(1+\lambda)/3,\qquad
I_m=\{j\bmod m:m/3<j<2m/3\}
```

using representatives from zero to $`m-1`$. Our bound in these two rows is $`\lfloor Tn\rfloor`$. It is attained by an ordinary sum-free set, the inverse image of $`I_\ell`$ when $`\ell`$ exists and $`I_n`$ otherwise. These are symmetric, and sums of two points of the open middle third avoid it.

**Theorem B (stability).** Suppose $`n\to\infty`$ and $`A=-A`$ has $`o(n^2)`$ primitive triples and $`\mu A\ge T-o(1)`$. There are cyclic quotient maps $`\psi:G\to\mathbf Z/m`$ onto groups of order $`m>1`$ with

```math
\mu(A\triangle\psi^{-1}(I_m))=o(1).
```

When $`\ell`$ is fixed use $`m=\ell`$. When $`\lambda\to0`$ the orders $`m`$ tend to infinity. In particular the density is $`T+o(1)`$.

**Corollary C (maximizers).** When $`\ell`$ exists, the maximizers in Theorem A are exactly the inverse images of $`I_\ell`$ under maps onto $`\mathbf Z/\ell`$. When all primes are one modulo three, for all sufficiently large $`n`$ they are exactly the symmetric members of [the list of examples in the middle-third paper](../coprime-middle/#2-the-examples). The latter list includes nonordinary examples at seven.

The symmetry hypothesis matters to the proof in the remaining case at seven. We make no assertion here that it can be dropped.

## 2. Reduction to one character

For both theorems and the corollary we may first remove the following cases.

* If $`\ell=5,11,17,23`$, respectively, use the sharp estimates and their stability forms at [five](../coprime-six/), [eleven](../coprime-eleven/), [seventeen](../coprime-seventeen/) and [twenty-three](../coprime-twentythree/). The required coprimalities follow from the choice of $`\ell`$. For stability one can first delete $`o(n)`$ points by [uniform primitive removal](../coprime-finite-primes/primitive-removal.md).
* When $`7\nmid n`$, use the [cyclic theorem away from seven](../coprime-42/#1-results) and its [stability form](../coprime-42/stability.md#1-statement).

Thus assume

```math
7\mid n,\qquad p\mid n\ \Longrightarrow\
p\in\{7,13,19\}\ \text{or }p\ge29
  \quad(p\text{ prime}).
```

Normalize Fourier coefficients by $`n`$. The [spectrum lemma](spectrum.md) gives the following implication for $`A=-A`$ with no primitive triples.

```math
\mu A\ge T\quad\Longrightarrow\quad
\widehat{1_A}(\chi)<-.14\quad\text{for some }\chi
\text{ with }\operatorname{ord}(\chi)\ne7. \tag{1}
```

The conclusion holds eventually also under $`\mu A\ge T-o(1)`$. The character is automatically nontrivial. The proof keeps the positive square and cube contributions from the characters of each prime quotient when estimating the ordinary triple count.

### Exact bound

Suppose $`\mu A\ge T`$ and choose the character in (1). If a prime $`p\equiv2\bmod3`$ divides its order, the hypotheses of [the second residue class theorem](second/) hold since $`p\ge\ell`$. In its exact version the conclusion is

```math
\operatorname{ord}(\chi)=p,\qquad
A=\psi^{-1}(I_p),\qquad \chi=\exp(2\pi i\psi/p).
```

Thus $`\mu A=(1+1/p)/3`$, forcing $`p=\ell`$ and giving the equality statement.

Otherwise every prime divisor of the character order is one modulo three. We have either a divisor $`p\ge13`$ or $`49\mid\operatorname{ord}(\chi)`$. In the first case use that $`p`$, in the second use seven. If $`\ell`$ exists the [fixed comparison prime theorem](all-primes/#1-statements) excludes this coefficient. When $`\ell`$ is absent, [the projection theorem](axis/hidden/#1-result) for $`p\ge13`$ and [the repeated seven theorem](seven/#1-statements) for $`p=7`$ both give $`|A|\le(n-1)/3`$, a contradiction. This proves Theorem A and Corollary C for positive $`\lambda`$.

### Stability

After uniform removal intersect the retained set with its negative. This preserves symmetry and loses only $`o(n)`$ points in total. Restoring these points at the end preserves all approximations. Take a subsequence with $`\ell`$ fixed or $`\lambda\to0`$, and choose the characters in (1).

* On a subsequence with character orders tending to infinity, [the connected quotient argument](phase.md) gives density $`1/3+o(1)`$ and the stated approximation with $`m\to\infty`$. Thus $`\lambda\to0`$ in this case.
* Otherwise pass to a subsequence with fixed character order. If it has a prime divisor $`p\equiv2\bmod3`$, then $`\ell\le p`$ and we are in the fixed-$`\ell`$ case. The [second residue class theorem](second/) applies with fixed $`p`$ and gives $`p=\ell`$ and the approximation with this modulus.
* In the remaining fixed-order case take the prime one modulo three as in the exact argument. For fixed $`\ell`$ the sequential assertion of [the fixed comparison prime theorem](all-primes/#1-statements) excludes this. For $`\lambda\to0`$ every fixed prime two modulo three is eventually absent. The sequential assertions of [the projection theorem](axis/hidden/#1-result) and [the repeated seven theorem](seven/#1-statements) give the desired approximation with $`m\to\infty`$. In fact the [last character comparison](all-primes/vacancy.md#4-the-case-of-a-growing-or-absent-comparison-prime) then forces the original character to have growing order as well, excluding this case.

Each subsequence therefore admits a further subsequence with the conclusion. For the unrestricted approximation one may minimize the symmetric difference over all quotient maps at each order. For fixed $`\ell`$ minimize over maps of order $`\ell`$, and for $`\lambda\to0`$ minimize the normalized difference plus $`1/m`$. This proves Theorem B. Finally, any sequence of maximizers with $`\lambda=0`$ and $`n\to\infty`$ now has vacancy $`o(n)`$ in the inverse image of a middle third. Apply the [local classification](../coprime-middle/local.md) to prove the last assertion of Corollary C.

## 3. Proof index

The following chapters contain the new arguments. The [normal covering application](alternating.md) uses Theorem B together with earlier group results.

| Step | Chapters |
| --- | --- |
| Find a character and handle growing order | [Spectrum](spectrum.md) and [connected quotient](phase.md) |
| A visible prime two modulo three | [Weighted rank inequalities and rigidity](second/). This uses the first two estimates of the [rank profile](axis/profile.md), independently of the later geometric arguments. |
| A visible prime one modulo three from 31 up | [Setup](axis/), [rank profile](axis/profile.md), [progressions](axis/marker.md), [common direction](axis/orientation.md), [lifting centers](axis/center.md), [angles](axis/angles.md) |
| Thirteen and nineteen | [Setup](axis/small/), [repeated primes](axis/small/repeated.md), [intervals](axis/small/geometry.md), [simple nineteen](axis/small/nineteen.md), [simple thirteen](axis/small/thirteen.md) |
| When part of the prime power is invisible | [Projection](axis/hidden/), [threshold rows](axis/hidden/project.md), [auxiliary cyclic coordinate](axis/hidden/angles.md), [return to the original rows](axis/hidden/thirteen.md) |
| A visible power of seven from 49 up | [Seven ranks and missing middle points](seven/), [angular bound](seven/angles.md) |
| Extra primes when $`\ell\ge29`$ is fixed | [Tail and geometry estimates](all-primes/), [angles at thirteen and above](all-primes/angles.md), [changes at seven](all-primes/seven.md) |
| Final step for every prime one modulo three | [Common vacancy estimate](all-primes/vacancy.md) |

We call a prime repeated if its exponent is at least two **in the character order**. The first two groups of chapters at primes one modulo three treat a character that sees the full power in $`n`$. The projection chapters extend the row estimates to every positive visible exponent. The chapters for additional primes change the numerical estimates when the density threshold is strictly above one third. For the last step it suffices to have the indicated angles and row bounds. The [vacancy proof](all-primes/vacancy.md) covers both density regimes and uses the [local pair estimates](../coprime-middle/local.md). It requires no further result on the global spectrum.

## 4. Checking the finite parts

From the repository root, the [preprint verifier](../../../scripts/verify_preprints.py) registers the expected outputs of the programs. To run only the new calculations use the following shell commands. They require Python 3.10 or later and a C++ compiler. The numerical certificates are supplied. Replaying them requires no optimization software.

```sh
set -eu
cd coprime-odd
for f in phase.py axis/*.py axis/small/*.py second/check.py seven/check.py all-primes/verify.py
do
    python3 -IB "$f"
done
build=$(mktemp -d)
for f in axis/*.cpp axis/small/*.cpp axis/hidden/*.cpp
do
    c++ -std=c++20 -O3 "$f" -o "$build/check"
    (cd "$(dirname "$f")" && "$build/check")
done
rm "$build/check"
rmdir "$build"
```

Each argument states which inequalities its program verifies. The analytic, compactness and group-theoretic deductions require mathematical review. The exact size statement in Theorem A has no threshold on the order. The classification in the last case of Corollary C and the alternating-group application have ineffective thresholds.
