# A stronger common divisor obstruction for almost covers

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

This supplement to [Conditional pair moments](../tilt-frame/README.md) strengthens the common divisor obstruction there. Write $`H^*(B)=\sum_{p\le B}1/p`$, with $`p`$ always prime. For a hypothetical almost cover with few low-height pairs, a positive proportion of the speeds must share prime divisors whose cumulative reciprocal sum grows faster than $`\sqrt{H^*(B)}`$.

## 1. Conditional pairs

Use the [full setting of the conditional pair formula](../tilt-frame/README.md#1-the-conditional-pair-formula). In brief, take a list $`W`$ of at most $`N`$ positive integer speeds bounded by a fixed power of $`N`$ with additive energy $`o(N^3)`$. Require all but $`o(N^2)`$ ordered pairs to have height

```math
H(v,w)=\max(v,w)/\gcd(v,w)\ge N^{\mu-\eta_N}
```

for a fixed $`\mu>b=2.702762943\ldots`$ from [the four-omission estimate](../four-omissions/README.md#1-weighted-triples), with $`\eta_N\to0`$. Elect the least speed of $`W`$ at each rational center $`n/v`$. At uniform time $`t`$ modulo $`N!`$, let $`X_I`$ count the winning hits with $`N(vt-n)\in I_v`$ for bounded intervals $`I_v`$ in a fixed compact window. For a second such family $`J`$ write $`Y_{I,J}=X_I X_J-X_{I\cap J}`$ for the ordered count of pairs at distinct centers.

Use the [ordinary observations](../pair-sparse/README.md#1-statement) $`Z`$ with all principal levels and the allowed polynomial observations, under the prescribed polynomial bounds on fixed windows. In a primary progression presentation choose a primitive extended column $`c`$ measurably from $`Z`$, at a fixed layer $`k`$, on the event of choice.
Require horizontal dimension $`d\ge2`$ or $`k\ne0`$. The speed at original horizontal index $`j`$ is $`s_N j+h_N^T k`$ with integral coefficients converging profinitely to $`s,h`$. Put

```math
D=\{p:\ s=0\bmod p,\ h^T k=0\bmod p\},
  \qquad d_D(B)=\sum_{\substack{p\in D\\p\le B}}1/p.
```

Let $`r`$ be the limit of an arbitrary mark on the horizontal index, in a fixed compact metrizable space.

**Theorem.** Suppose

```math
\liminf_{B\to\infty}
  \frac{d_D(B)}{\sqrt{H^*(B)}}<\infty.
```

Then in every joint weak limit with convergent sparse means $`m_I,m_J`$,

```math
\mathbb E[Y_{I,J}\mid Z,c,r]=m_I m_J.
```

The [proof](proof.md) permits any finite upper bound on the ratio along a sequence of cutoffs. The real part of the prime sum has an upper spectral bound on this sequence. Its imaginary part translates a centered count of prime divisors. This translation pushes any contribution from labels missing a positive fraction of prime weight into a region with a Gaussian upper tail. That tail beats the cost of the real part.

## 2. Consequence for almost covers

**Corollary.** Let $`V_N`$ consist of at most $`N`$ distinct positive integers of polynomial size with the same pair height hypothesis. Suppose

```math
\Pr_t(\|v t\|>1/N\text{ for every }v\in V_N)\to0
```

at uniform time modulo one. Along a subsequence there are $`A_N\subseteq V_N`$ with $`|A_N|\ge\delta N`$ for some fixed $`\delta>0`$ and a fixed set of primes $`D`$ such that

```math
\lim_{B\to\infty}\frac{d_D(B)}{\sqrt{H^*(B)}}=\infty
```

and every fixed finite product of distinct primes in $`D`$ eventually divides every member of $`A_N`$.
Indeed use the [common divisor argument](../tilt-frame/exceptional.md#2-the-common-divisor) with the theorem above. If every positive-proportion layer in every finite merger has finite lower limit for the ratio, then each primitive layer of a possible occupied line also does. Its exceptional set is contained in that for any selected multiple. The theorem therefore supplies the conditional sparse pair identity upon revealing any one line's occupancy. Passage to the limiting sorted probabilities contradicts the [conditional moment obstruction](../fiber-mean/README.md#2-result). Thus the lower limit is infinite at one positive-proportion layer, whose selected speeds give $`A_N`$ by profinite convergence.

There is no rate for how rapidly the finite products become available with $`N`$. This obstruction leaves open the existence of such almost covers and the Lonely Runner conjecture.

## 3. Exact checks

Run the [transport checks](check_transport.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_transport.py
```

They test 1,050 weighted valuation atoms, 6,480 shift and Taylor identities, and 25,920 commutations between different primes. These are finite checks of the formulas. The limiting argument is analytic.
