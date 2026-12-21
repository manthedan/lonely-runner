# Poisson counts at divisibility frequency one half

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

At frequency $`1/2`$ every fixed collection of elected hits is asymptotically independent in the divisibility tests. This gives the full Poisson law, including fixed numerator periods and colors. There is no height or covering hypothesis. This treats the first of the prime-power parameters left open by the [earlier Poisson theorem](../panel-poisson/README.md).

## 1. The theorem

Take at most $`N`$ distinct positive integer speeds $`V=V_N`$. At a center $`n/v`$ elect the least speed in $`V`$ supplying that center. Take for each $`N`$ a probability law on finitely many positive integers $`D`$ and write $`d(S)=\Pr(D\mid v\text{ for all }v\in S)`$. Assume

```math
\sup_{D\text{ in the support}}\ \sum_{p\mid D,\ p\text{ prime}}1/p=o(1),
  \qquad\sum_{v\in V}|d(\{v\})-1/2|=o(N),
  \qquad\sum_{v,w\in V}|d(\{v,w\})-1/4|=o(N^2).
```

Use time $`t`$ uniform modulo a fixed positive integer $`M`$ and a fixed radius $`R>0`$. Count elected hits $`|N(vt-n)|\le R`$, with consistent real lifts.

**Theorem.** For every fixed $`r\ge2`$ the probability that some $`r`$ distinct elected hits have labels satisfying

```math
d(\{v_1,\ldots,v_r\})>3/2^{r+1} \tag{1}
```

tends to zero. For a fixed finite set of colors one can mark a hit by the data

```math
v,\quad g=\gcd(n,v),\quad n/g\bmod M
```

and the position of $`N(vt-n)`$ in a partition of $`[-R,R]`$ into a bounded number of intervals chosen using those data. The joint color counts approach the product of the Poisson laws with their actual means in total variation.

In particular the uncolored Poisson mean is $`(2R/N)\sum_v\alpha_v`$, where $`\alpha_v`$ is the fraction of numerators modulo $`v`$ on which $`v`$ wins. At $`R=1`$ the probability of a miss is $`\exp(-(2/N)\sum_v\alpha_v)+o(1)`$. No higher-moment convergence of the finite counts is asserted.

## 2. Two ideas in the proof

The [rank law](../divisibility-panels/rank.md#2-the-rank-and-its-moments) makes the limiting record a matroid. At frequency one half the signs of the divisibility tests give vectors over $`\mathbb F_2`$. A circuit is a minimal dependent set. We use two consequences of the identity that appends a point outside a tuple's linear span with its original intensity.

**One measure for all circuit lengths.** In any such binary law with mark intensity $`\mu`$, there is a unique positive measure on nonzero functions $`|F|\le1`$ such that for every $`r\ge3`$,

```math
\mathbb E\sum_{(x_1,\ldots,x_r)\ \mathrm{circuit}}
\prod_i h_i(x_i)
  =\int\prod_i\left(\int h_i F\,d\mu\right)d\Lambda(F).
```

The sum is ordered. In particular the absence of four-circuits excludes every circuit. Also a mark set meeting a positive measure of four-circuits supports a positive measure with all four entries in that set. [Circuit representation](profiles.md) proves the identity by testing centered event indicators at independent points and using symmetry of the resulting tensors.

The representation also holds with $`-1\le F\le q-1`$ at **any** frequency $`1/q`$ with $`q\ge2`$ under the stated matroid and extension rules. Thus at every such frequency any dependence within a limiting hit record forces a positive four-circuit intensity there. For example, the [near-cubic growth conclusion](../panel-wedges/README.md#1-the-result) follows at every frequency in that range whenever there is a dependent set with positive probability at a fixed radius, since the assumptions there give the required rules.

**A finite affine model built from independent points.** Weight configurations by the number of ordered independent tuples with specified mark weights. Use the tuple as a basis for a finite space and record the points in its translates. This is consistent under adding more basis entries. The resulting [row construction](latent.md) can be made asymptotically stationary under the required arithmetic changes of coordinates. Four-circuits of positive intensity supply four [aligned affine spaces](alignment.md) with positive additive density. This works at a fixed physical radius, even if the four-circuit density tends to zero at broad radii.

The obstruction in the second step is that certain subsets with relative mass $`1/p`$ in one affine space must be cut out by affine subspaces up to a small error. The primes can be chosen far from powers of two. The point set itself can be sparse and the subspaces can depend on the subsets. The [discrepancy estimate](discrepancy.md) handles these two issues by transferring a mean-square bound on pairs to a weighted bound on the subspaces.

## 3. Proof of the theorem

Suppose (1) has probability bounded below along a subsequence. Its event is periodic modulo one and we may use $`M=1`$. In a limiting ordinary record of the hits the joint probability on every subset is two to the negative rank. The threshold in (1) is strictly between the independent and dependent possibilities. By the rank law the limiting record therefore contains a circuit with positive probability. By the representation in §2 on this finite-intensity record its four-circuit intensity is positive.

* [Arithmetic windows](windows.md) first uses the representation to restrict to a single valuation level at one fixed prime $`b`$. After dividing out a common factor, all speeds are units at $`b`$. It then constructs a countable record admitting the extension rule with full marks, including other occurrences of a point in translated windows.
* [Transport](transport.md) rescales time by $`k/p`$, where $`k`$ is a power of $`b`$ comparable to the moving prime $`p`$. The unit condition gives a unique inverse shift on every image point. This controls the exceptional sets from the affine approximation and changes of elected speed, with no bound on the number of labels sharing a center.
* [The final argument](conclusion.md) locates a positive proportion at one valuation level in a smaller affine space. Applying the discrepancy estimate to the transported sets contradicts the prime choice.

This proves (1). For the color conclusion use the [fixed-period sampling identity](../panel-deletion/periods.md#1-sampling-identity). Its proof needs only the sampling hypotheses, which hold here. Every extension by a distinct point in any limiting record is independent by (1) for all sizes, so the mixed factorial moments of limiting color counts are products of their means by repeated application of the extension rule. These give the product Poisson laws and total variation conclusion by the [power-series argument](../panel-poisson/README.md#3-counts-and-colors).

## 4. Varied frequencies and deletion

**Conditional Poisson law.** In [the one- and two-time records of Divisor profiles](../divisor-profiles/marks.md#1-limiting-records), the points of frequency $`1/2`$ give a Poisson process of the indicated intensity conditional on the whole remaining record of **positive** frequencies. Use the type marks of those records, counting a center shared by the two times just once. At two times condition also on the displacement parameter, as there.

Indeed the $`1/2`$ restriction obeys the binary law with the [extension identity](../divisor-profiles/absence.md#2-testing-the-closure) by the direct sum over frequencies. Track the atom by actual sublists in shrinking bands. If there is no such atom the process is empty. Original winners stay elected on these sublists. Thus (1) rules out any circuit supported on the frequency-$`1/2`$ points of either individual endpoint. In the two-time case the same holds for almost every displacement parameter. By the representation of §2, the fourth power of the profile integral on each endpoint has integral zero against $`\Lambda`$. Hölder then excludes four-circuits on the union, and the representation excludes all circuits there. In the one-time case the same conclusion already follows from (1). Now the [expansion testing the other positive frequencies](../panel-poisson/profiles.md) applies exactly as for its second assertion. The argument for appending independent tuples works at both times with the indicated conditioning. No conditioning on the frequency-zero record is asserted.

**Local deletion.** In the [top-scale deletion theorem and its minimal-cover consequence](../panel-deletion/README.md#1-a-local-deletion-theorem) one may replace the closed set of exceptions by

```math
\{0,1\}\ \cup\
\{1/q:q\ge3 \text{ a prime power}\}.
```

Indeed in [the fixed-period proposition](../panel-deletion/periods.md#2-no-dependent-sets), the additional possible atom $`1/2`$ is handled by (1) on its slowly shrinking actual band. All remaining steps of [the proof with valuation bands](../panel-deletion/bands.md) use the same fixed-period conclusion. The product argument for minimal almost covers continues to apply with this smaller closed set. This conclusion retains the top-scale condition. It leaves the other reciprocal prime powers open, as well as the unrestricted single-grid problem.

## 5. Checks

Run the [circuit and arithmetic checks](check.py) and [affine row checks](check_latent.py) with standard Python and assertions enabled.

~~~sh
python3 -IB check.py
python3 -IB check_latent.py
~~~

The tests illustrate finite identities and bounds used in the proof. The limiting arguments are separate.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
