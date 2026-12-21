# Stability with a varying comparison prime

**AI-assisted preprint for independent review, 16 December 2026.** We give a stability form of the [coprime-sum theorem](README.md). In particular we allow all prime factors of a cyclic order prime to 42 and do not require the prime determining the density bound to stay bounded.

## 1. Statement

Use the finite abelian group $`G`$, the tested subgroups and the parameter $`\lambda`$ from the main theorem. Suppose $`n=|G|\to\infty`$ and $`A\subseteq G`$ satisfies

```math
|A|/n\ge(1+\lambda)/3-o(1)
```

and contains no triple primitive on the tested subgroups. Put $`I_m=\{j\bmod m:m/3<j<2m/3\}`$, taking representatives from zero to $`m-1`$.

**Theorem.** There are surjections $`\pi:G\to\mathbb Z/m`$ with $`m>1`$ for all sufficiently large indices such that

```math
|A\triangle\pi^{-1}(I_m)|=o(n).
```

When $`\lambda=1/\ell`$ is fixed and positive, one can take $`m=\ell`$. When $`\lambda\to0`$, necessarily $`m\to\infty`$.

**Cyclic form.** For $`G=\mathbb Z/n`$ with $`\gcd(n,42)=1`$, the same statement holds if $`A`$ has $`o(n^2)`$ triples $`x,y,x+y`$ with $`\gcd(x,y,n)=1`$. In particular this includes orders with no prime factor congruent to two modulo three.

Indeed [uniform removal](../coprime-finite-primes/primitive-removal.md) lets us delete $`o(n)`$ elements for exact avoidance. If a prime factor is $`5,11,17`$ or $`23`$, pass to a subsequence fixing the least such factor and apply the corresponding stability result at [five](../coprime-six/), [eleven](../coprime-eleven/), [seventeen](../coprime-seventeen/) or [twenty-three](../coprime-twentythree/). Otherwise every prime factor is an allowed test for the theorem. These cases suffice by the subsequence criterion. In both versions of the theorem we can always pass to further subsequences on which $`\lambda`$ is fixed or tends to zero.

## 2. Stability of the iteration

Write $`\epsilon=(1+\lambda)/3-|A|/n\ge0`$ by the main theorem. For each tested prime $`p`$, the [raw penalty, (3)](penalty.md#2-consequences-at-a-tested-prime) still gives

```math
50B_p\ge a_p(a_p+5\lambda-5\Delta_p)\quad\text{when }a_p>0,
  \qquad a_p=(p-1)\Delta_p-3p\epsilon.
```

Define $`d_p`$ by [(4) there](penalty.md#2-consequences-at-a-tested-prime). Then

```math
(\Delta_p)_+\le d_p+6\epsilon,\qquad
a_p\le(p-1)d_p+28\epsilon. \tag{1}
```

To see this, for $`a_p>0`$ put $`u=a_p/(p-1)`$ and $`v=15p\epsilon/((p-1)(p-6))`$. We have

```math
(p-1)u\big((p-6)(u-v)+5\lambda\big)\le50B_p.
```

Thus $`u\le d_p+v`$. The two bounds follow since $`p\ge13`$ and $`3p/(p-6)\le6`$, $`15p/(p-6)\le28`$. For $`a_p\le0`$ they are immediate.

Use the [seven cases of the finite iteration](iteration.md#2-seven-cases-for-the-prime-sum), passing to a subsequence fixing a case. In each round the stored upper bounds hold with a uniform additive $`o(1)`$ error. Indeed the estimates for the two conditional counts are unchanged. The charge in (5) of that proof has finitely many terms with bounded multipliers, including the maximum over $`r\ge t_i`$, which is Lipschitz in its two coefficients. The roots at the three representative primes are continuous in the charges, including at zero. Apply (1) and then the same monotonicity in the actual prime as in the iteration. This adds at most $`6\epsilon`$ to the bound on the deficit and $`28\epsilon`$ to the bound on $`a_p`$, uniformly even for unbounded $`p`$. The nine cost functions and the mass bound are continuous in these bounds. Directed rounding in the checked tables only increases upper bounds. Thus the assertion follows by induction over the fixed finite number of rounds.

The last comparisons are strict, so the ordinary triple density $`\tau`$ is eventually bounded above by a fixed constant strictly below $`10^{-7}`$. In particular $`\sqrt{10^7\tau}+10^4\epsilon\le1`$ eventually. The [quantitative inverse theorem](../sum-free-stability/) supplies a quotient $`m>1`$ with at most $`0.016n`$ points missing from the lifted middle third.

## 3. From a small fixed error to a vanishing error

Write $`D`$ for the sum of the vacancies inside $`I_m`$ and $`L`$ for the sum of the masses outside, each label measured in units of $`n/m`$. Put $`m=3k+e`$ with $`e\in\{1,2\}`$. We have

```math
D\le0.016m,\qquad
\delta=L-D=
\begin{cases}
  (1+m\lambda)/3-m\epsilon & e=1,\\
  (m\lambda-1)/3-m\epsilon & e=2.
\end{cases} \tag{2}
```

The [local estimates](../coprime-rough/local.md) apply with the [changes for 13 and 19](README.md#3-local-proof-with-13-and-19). Their use of the size hypothesis is through $`\delta`$ and the initial bound on $`D`$.

For fixed positive $`\lambda=1/\ell`$, use [the fixed-prime argument, Section 3](../coprime-rough/alternating.md#3-identifying-the-quotient). Its exclusion of $`m\ne\ell`$ works with the two additional primes by those same local changes. At $`m=\ell`$ all its estimates still apply. In particular $`g>1`$ at positive distance $`M`$ would now give $`3M+2\ge13`$ and $`M\ge4`$, so

```math
0.8(3M+2)>(200/99)(M+1)+(100/99)/500.
```

This gives $`(D+L)/m\le21\epsilon/20`$ eventually.

Suppose $`\lambda\to0`$. If $`m`$ stays bounded on a subsequence, it must be one modulo three there eventually, since any divisor two modulo three has a prime factor two modulo three. Then $`\delta\ge1/3-o(1)>4/15`$. [Sections 3 and 4 of the local proof](../coprime-rough/local.md#3-the-furthest-good-lift) exclude positive exterior mass with just this lower bound, contradicting $`L\ge\delta`$. Thus $`m\to\infty`$, so $`\delta=o(m)`$.

If $`D`$ does not satisfy $`D=o(m)`$, take a subsequence with $`D\gg m`$. In the notation of that local proof, all but at most $`D/100`$ of the mass at positive distance occurs in good lifts. Since $`L=D+o(m)`$, the furthest such distance $`M`$ exists and is $`\gg m`$. As there,

```math
D\le 2(M+1)+D/100+o(m),\qquad M\le m/18.
```

Consequently the disjoint vacancy counts of [(7) and (8) there](../coprime-rough/local.md#3-the-furthest-good-lift) give

```math
0.8(3M+e)\le (200/99)(M+1)+o(m).
```

This contradicts $`M\gg m`$. Hence $`D+L=o(m)`$, as required.

## 4. Alternating groups at each fixed comparison prime

For every fixed prime $`\ell\equiv2\bmod3`$ and all sufficiently large multiples $`n`$ of $`\ell`$ prime to 42 with no smaller prime divisor two modulo three, the cyclic form and the [fixed-prime transfer](../coprime-eleven/alternating.md#6-transfer-at-other-fixed-primes) give

```math
\gamma(A_n)=\frac{(2\ell-1)n}{6\ell}+\frac12.
```

At a minimum, after enlarging to maximal subgroups, there is one transitive member and the omitted subset sizes are precisely a lifted dilate of $`I_\ell`$. The transfer uses the classification in [Eberhard and Mellon, Lemmas 3.1 and 3.2](https://arxiv.org/pdf/2410.06999#page=7). This application alone gives no uniform threshold in $`\ell`$.

OpenAI Codex and collaborating AI agents developed these arguments under human direction. The finite inequalities are checked in [check.py](check.py) for the main theorem. The limiting argument is a written proof.
