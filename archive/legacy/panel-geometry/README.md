# Poisson counts at every interior divisibility frequency

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

The single and pair divisibility hypotheses force a full marked Poisson law at every fixed frequency strictly between zero and one. This includes the reciprocal prime powers left over after [the earlier power exclusions](../panel-poisson/README.md) and [the binary case](../panel-spectrum/README.md). No speed bound or almost-coverage hypothesis is needed. We also obtain a bound strictly below one quarter for the disagreement of two tests in a large family on an almost cover.

## 1. The theorem

Take $`V=V_N`$ of at most $`N`$ distinct positive integers, and for each $`N`$ a probability law on finitely many positive integers $`D`$. Put

```math
d(S)=\Pr(D\mid v\text{ for every }v\in S),\qquad
w(D)=\sum_{p\mid D,\ p\text{ prime}}1/p.
```

For fixed $`0<a<1`$ assume

```math
\sup_{D\text{ in the support}}w(D)=o(1),\qquad
\sum_{v\in V}|d(\{v\})-a|=o(N),\qquad
\sum_{v,u\in V}|d(\{v,u\})-a^2|=o(N^2).
```

At each center $`n/v`$ elect the least speed giving it. Take $`t`$ uniform modulo a fixed positive integer $`M`$, and count elected hits $`|N(vt-n)|\le R`$ for fixed $`R>0`$ with consistent real lifts.

**Theorem.** For every fixed $`k\ge2`$, with probability tending to one there are no $`k`$ distinct elected hits with labels satisfying

```math
d(\{v_1,\ldots,v_k\})>(a^k+a^{k-1})/2. \tag{1}
```

For finitely many colors one may mark each hit using

```math
v,\qquad g=\gcd(n,v),\qquad n/g\bmod M
```

and the position of $`N(vt-n)`$ in a partition of $`[-R,R]`$ into a bounded number of intervals chosen using those data. The count vector differs in total variation by $`o(1)`$ from the product of Poisson laws of its actual means.

In particular if $`\alpha_v`$ denotes the fraction of numerators modulo $`v`$ on which $`v`$ wins, then the miss probability is

```math
\Pr(\|vt\|>R/N\text{ for all }v\in V)
  =\exp\left(-\frac{2R}{N}\sum_v\alpha_v\right)+o(1).
```

Here $`\|\cdot\|`$ denotes distance to the nearest integer. No convergence of higher moments of the finite counts is asserted.

## 2. Proof

The uncolored test in (1) is periodic modulo one. If it occurs with probability bounded below on a subsequence, take a limiting ordinary record by the [rank law](../divisibility-panels/rank.md#2-the-rank-and-its-moments). Its points form a simple matroid with subset probabilities $`a^{r(S)}`$. The threshold in (1) separates the dependent and independent possibilities. Hence a circuit, a minimal dependent set, occurs with positive probability.

Write $`q=1/a`$. When $`q<2`$ this is impossible directly. Contract all but three entries of a circuit and restrict to the three remaining ones. The event law with parameter $`q`$ persists by conditioning on the contracted events, giving three distinct points of rank two, contrary to the [closure bound](../divisibility-panels/rank.md#2-the-rank-and-its-moments) $`[2]_q=1+q<3`$.

For $`q\ge2`$ the [circuit representation](../panel-spectrum/profiles.md#1-hypotheses) applies by the rank law and its extension rule. A positive circuit intensity at any length forces a positive four-circuit intensity. Indeed if the latter vanishes, the fourth power of the profile integral on the window vanishes almost everywhere, so every length also gives zero. We exclude this four-circuit by three steps.

* [Completing finite spans](completion.md) uses an infinite auxiliary sequence of independent anchors. Contracting it completes the finite spans observed at independent tuples to disjoint projective pieces. Exchangeability forces the line intersections needed here, and a weighted change of basis extends the conclusion to all points of the sampled spans.
* [Affine rows](rows.md) uses the same auxiliary sequence for four rows seen by a circuit, with a distribution made asymptotically invariant under the required arithmetic changes of marks. Each row's completion is intrinsic to its own augmented record. In a common chart the circuit count is the number of solutions of $`u_1+u_2+u_3=u_4`$ over a finite field.
* [Transfer to the index obstruction](transfer.md) applies the arithmetic and Fourier estimates of the binary proof over the prime fields of these charts. The primes can be kept away from powers of every possible characteristic. This contradicts the approximation of the moving arithmetic windows by affine subspaces.

This proves (1). For the colors use [the fixed-period sampling identity](../panel-deletion/periods.md#1-sampling-identity), whose proof uses just the sampling hypotheses here. In a limiting record all distinct points extend independently by (1) for all sizes. Hence the mixed falling factorial moments of that record are products of its color means by the extension identity. The [power series argument](../panel-poisson/README.md#3-counts-and-colors) gives the joint Poisson law and the total variation conclusion.

## 3. Varied frequencies

Use [the one- and two-time records of Divisor profiles](../divisor-profiles/marks.md#1-limiting-records) with their hypotheses. At two times count an interval common to both endpoints once, retaining its type, and condition throughout on the displacement parameter as there.

**Conditional law.** All the interior frequencies together form a Poisson process of the stated intensity on frequency and type, conditional on the entire frequency-one record. All their points are independent in the matroid almost surely. No independence from the frequency-zero record is asserted.

Indeed by [the direct sum over frequencies](../divisor-profiles/absence.md#1-a-direct-sum-over-frequencies) each circuit has constant frequency. By the ordered pair intensity equal frequencies in a pair come almost surely from atoms. At each such interior atom track a sufficiently slowly shrinking actual band, as in the construction of those records. The labels there inherit the homogeneous hypotheses. Original winners remain elected on restricting to the band. Thus (1) excludes circuits on either individual endpoint, also for almost every displacement parameter in the two-time setting by its marginal laws.

For the union of the endpoints restrict to the atom in question. The event law and extension rule hold by the direct sum and [identity (7)](../divisor-profiles/absence.md#2-testing-the-closure). For $`q<2`$ use the same contraction argument as above. For $`q\ge2`$ use the circuit representation with the type marks. The fourth power of the profile integral on each individual endpoint has integral zero, as does the fourth power for the common type by restriction. Hence the profile integral on their union vanishes almost everywhere, and there are no circuits there. This excludes circuits simultaneously at all the countably many relevant atoms. Now append distinct interior points in identity (7), allowing any bounded test of the frequency-one record. The conditional factorial moments give the asserted conditional Poisson process.

**Local deletion.** In [the local deletion theorem and its minimal-cover consequence](../panel-deletion/README.md#1-a-local-deletion-theorem) the closed exceptional set may be reduced to

```math
E=\{0,1\}.
```

Indeed in [the fixed-period proposition](../panel-deletion/periods.md#2-no-dependent-sets) every possible interior atom is covered by (1) on its shrinking band. The rest of [the proof with valuation bands](../panel-deletion/bands.md) then gives that theorem with the smaller closed set. In particular on a minimal almost cover satisfying the top-scale assumption, the limiting frequencies on the indicated part are supported on the two endpoints.

## 4. Separated tests on an almost cover

Write $`p_N(V)=\Pr(\|vt\|>1/N\text{ for all }v\in V)`$ and $`B(D)=\{v\in V:D\mid v\}`$.

**Corollary.** There are absolute $`\eta>0`$, $`L<\infty`$ and $`N_0`$ such that for $`N\ge N_0`$ and $`p_N(V)<\eta`$, among any $`L`$ integers $`D`$ with $`w(D)<\eta`$ two satisfy

```math
|B(D)\triangle B(D')|\le (1/4-\eta)|V|.
```

Use the notation and assumptions of [the profile theorem](../divisor-profiles/README.md#2-the-profile-theorem). On an almost cover either $`m_0>1+c`$ for an absolute $`c>0`$, or $`\{1\}`$ suffices. Indeed the [frequency-zero argument](../divisor-profiles/elimination.md#1-frequency-zero) gives the first alternative or removes that group with the retained winners still almost covering. In the latter case, conditional on absence at frequency one the entire interior group has positive probability of a miss by §3. Thus absence at frequency one has probability zero in each limit, as claimed.

If the corollary fails, use [the extraction of a law](../divisor-profiles/packing.md#1-extracting-a-law) along violations with $`\eta\to0`$, $`L,N\to\infty`$. The limiting mean disagreement as a fraction of $`|V|`$ is

```math
\frac{\int 2a(1-a)\,d\nu(a)}{\nu([0,1])}.
```

In the first alternative $`\nu(\{0\})>(1+c)/2`$. In the second, $`\nu(\{1\})\ge .51`$ by the common-start bound on tracking lists used in [the disagreement estimate](../divisor-profiles/packing.md#2-bounding-the-disagreement). Since $`\nu([0,1])\le1`$ and $`2a(1-a)\le 1/2`$, the disagreement is at most $`\max((1-c)/4,.245)`$, a contradiction.

These consequences leave the unrestricted single-grid question open. In particular the first alternative in the profile argument does not itself give an almost-covering sublist near frequency zero.

## 5. Finite checks

Run the [finite checks](check.py) with standard Python and assertions enabled.

~~~sh
python3 -IB check.py
~~~

The checks illustrate finite identities in the construction. They do not verify the limiting arguments.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The auxiliary contraction was suggested in a separate AI-assisted mathematical discussion. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
