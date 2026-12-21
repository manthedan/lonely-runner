# Least possible heights in three-term harmonic families

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

We show that the least attainable height exponent of a critical family of three-term equations is exactly the least exponent of a largest prime factor occurring on any one coefficient. This also gives a reduction to families whose three coefficients are each a prime times a subpower. When large row multiplicities occur, we obtain an interval of attainable heights with prescribed factors in the coefficients.

## 1. The minimum height

Suppose the list $`V`$ has at most $`N`$ distinct positive integers, with

```math
[v]=\mu>5/2,\qquad (v,w)\le N^{o(1)}\quad(v\ne w\in V),
  \qquad E(V)\le N^{3-\kappa} \tag{1}
```

where $`\mu`$ is fixed and finite, $`(v,w)`$ denotes the gcd, $`\kappa>0`$ is fixed and $`E`$ counts ordered quadruples with equal pair sums. A common scale factor may first be divided out. We use $`[u]`$ for a uniform limit of $`\log_N |u|`$, and a subpower bound means $`N^{o(1)}`$.

On distinct labels consider primitive equations

```math
a x+b y+c z=0,\qquad a b c\ne0,\qquad
H=\max(|a|,|b|,|c|),\qquad [H]=h\le1. \tag{2}
```

Take one sign and count ordered triples. The [raw bound](../raw-relations/README.md#1-statements) is $`N^{2+h+o(1)}`$. Call a family attaining this count exponent **critical**, and a restriction retaining this exponent **full**. Always allow subsequences, including in taking minima or maxima.

Assume at least one critical family exists on the given sequence. Write $`P_c`$ for the largest prime factor of $`|c|`$, using one for a unit, and similarly for $`a,b`$. Define

```math
H_0=\min h,\qquad \Pi=\min [P_c],
```

where both minima are over all critical families and all permutations of the positions. Both minima exist by [diagonal selection](../raw-walks/prepare.md#1-restrictions). The [smooth coefficient bound](../raw-relations/README.md#1-statements) gives $`A=(\mu-1)/2\le\Pi`$.

A row fixes two labels and their opposite coefficient, for instance $`x,y,c`$. We use regular families with all occupied rows in all three positions having $`N^{r+o(1)}`$ distinct completing labels. A full regular restriction always exists by [row comparison](../raw-relations/rows.md#2-rows-of-completions).

**Theorem 1.** We have

```math
H_0=\Pi. \tag{3}
```

At height $`H_0`$ all three coefficients are, on a full restriction, primes times subpower factors, and the regular row exponent is zero. In [the marked row and setting estimates](../marked-rows/README.md) one can replace $`A`$ by $`H_0`$, including the allowed range of prime factors of the mark.

More generally, fix an attainable exponent $`\theta=[P_c]`$. Among critical families realizing it take the least height $`h`$. If $`h>\theta`$, then

```math
r=h-\theta,\qquad |c|=P_c\,p_c\,N^{o(1)}
  \quad\text{with }p_c\text{ prime},\
[p_c]=r. \tag{4}
```

Here the subpower factor in the product is a positive integer. This holds on a full restriction of any regular such family.

## 2. An interval of attained heights

Suppose a regular critical family with $`r>0`$ exists. As in [the maximal row construction](../raw-walks/README.md#3-a-consequence-for-high-row-multiplicities), maximize $`r`$ and then minimize $`h`$ at this maximum. Put $`\theta=h-r`$. A profile of size $`\lambda>0`$ means any fixed finite list of positive real numbers with sum $`\lambda`$. A coefficient contains the profile if it has **distinct** prime factors with these limiting exponents, even when entries are equal.

**Theorem 2.** Every number in $`[\theta,h]`$ is the height of a regular critical family. At height $`\theta+\lambda`$ one can obtain row exponent exactly $`\lambda`$. For $`0<\lambda\le r`$ and any two profiles of size $`\lambda`$, one can in addition impose the following conditions.

* Two of the coefficients have largest prime exponent $`\theta`$ and each contains the first profile. Their remaining factors after these primes and the largest prime are subpower.
* The third coefficient contains the second profile. Its largest prime exponent lies in $`[H_0,\theta]`$. At $`\lambda=r`$ it equals $`\theta`$.

At $`\lambda=0`$ all three coefficients can be taken to be primes times subpower integers.

The endpoints, and all assertions about multiple profiles, allow passage to subsequences depending on the parameters. We do not assert that critical families exist under (1). In particular if the set of attained heights has empty interior, every regular critical family has $`r=0`$.

There is a sharper boundary statement. Write

```math
L(\lambda)=\min\{h' : \text{some regular critical family has height }h'
\text{ and row exponent at least }\lambda\}.
```

This is defined for $`0\le\lambda\le r`$, with $`L(0)=H_0`$ and $`L(r)=h`$.

**Theorem 3.** The function $`L(\lambda)-\lambda`$ is nondecreasing and left continuous. At height $`L(\lambda)`$ every regular critical family with row exponent at least $`\lambda`$ has row exponent exactly $`\lambda`$. If $`\lambda>0`$, there exists such a family with **all three** largest prime exponents $`L(\lambda)-\lambda`$ and both profiles from Theorem 2, with only subpower residuals on all three coefficients.

## 3. Proofs

* [Minimum height](minimum.md) uses the residue multiplicities to shorten the coefficient while retaining its largest prime. A product of two forced primes then rules out a positive cofactor exponent at the least prime.
* [Varying the row exponent](interval.md) shortens through an arbitrary prescribed portion of the prime factors. A second-moment argument after deleting one prime shows that division to primitive coefficients leaves the profile intact.

Run the [finite checks](checks.md) with Python 3.10 or later and assertions enabled. The conclusions about uniform exponents require proof review.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
