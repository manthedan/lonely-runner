# Mixing at the marked point

[Main results and proof index](README.md)

We finish the proof of the [mixed incidence theorem](setup.md#2-sparse-winners). Take $`F\ge0`$ as in [the prime inequality](pullback.md), bounded by one. We give the details for the two terms of the prime average, in which a factor $`p`$ is now present.

## 1. The averaging operator on the observation

At fixed $`p`$ write

```math
F_p(t,q)=T_p F(t,q)+R_p(t,q).
```

Here $`T_p F`$ is the conditional average in the **Haar model** over the extra line at $`p`$, evaluated at the actual old observation and the distinguished primitive point. It has the precise definition of [Incidence §§2–3](../progressions/incidence.md#2-a-primitive-incidence-and-its-congruence-orbit). Under the operation, the vertical coordinate becomes $`pz`$ and the point residue is unchanged. We put the target test equal to zero when primitiveness is lost. In the centered case this occurs at one exceptional line, of probability $`O(p^{-d})`$, and for the nonzero layer no exception occurs since $`p\nmid k`$. The operation at the actual higher congruence data gives $`F_p`$ itself.

For clarity record the three facts we use.

* For each fixed finite set of these primes, under higher-level Haar measure the $`R_p`$ at a distinguished point are bounded by two, conditionally centered and independent over the old observation and the point. This follows from CRT for the extra lines. At actual time the joint-law convergence for these tests on compact sets follows from [Bases §2](../progressions/bases.md#2-joint-haar-law), since the finite maps are continuous in charts with their congruence data.
* Let $`\phi(b,z',\rho)`$ be the mean of the test over the Haar incidence fiber with the given position and residue. It is continuous and bounded in the nonzero position range and has bounded position support. In the centered case we can extend it by zero near the origin since $`F`$ is supported over a compact part of the lattice space. The [incidence-fiber mixing estimate](../progressions/incidence.md#3-mixing-a-prime-step-on-the-incidence-fiber) gives

```math
\int\sum_q\left|T_p F(M,q)-\phi(b,pz,\rho)\right|\,dM=o(1/p)
  \qquad(p\to\infty). \tag{1}
```

Here $`dM`$ denotes old-level Haar probability, the sum runs over the distinguished primitive points in the fixed layer, and $`T_p F(M,q)`$ denotes the conditional average at that point, using chart indices. Indeed fix $`b,z',\rho`$ and use the convergence to the target mean in $`L^2`$ on the fiber at $`b,z'/p,\rho`$. The exceptional line changes the normalization by $`o(1)`$. The unmarked position intensity at each residue is a constant times Lebesgue measure, so bounded convergence over the compact target supports and $`z'=pz`$ give (1).
* For fixed $`p`$ the source lattices contributing to either $`F_p`$ or $`T_p F`$ lie in a compact set. In fact write $`L`$ for the linear lattice at the source and $`J=\operatorname{diag}(I_d,p)`$. Every possible target linear lattice contains $`JL`$. If the target shortest length is at least $`c>0`$ by compactness, then $`\lambda_1(L)\ge c/p`$. Use Mahler compactness and the compact fibers of levels and offsets. Both tests require $`|b|\le K`$ and $`|z|\le K/p`$.

These arguments concern the unmarked observations. We will not assume that the extra lines are independent of the sparse count or of the marks.

## 2. Centered errors on a dyadic block

We claim that for a dyadic block $`Q\le p<2Q`$, or for any initial part of that block,

```math
\limsup_N
  \left|\sum_p p\,\mathbb E\sum_q
f_N(j) A_p^{\ne}(t,q)R_p(t,q)\right|\ll_F Q^{-1/4}. \tag{2}
```

Fix the block before taking $`N\to\infty`$. The sum over $`q`$ runs over original primitive points in the layer. For each fixed point the counts $`A_p^{\ne}(t,q)`$ decrease with $`p`$, since the omitted equal centers do not depend on $`p`$. The total variation over the block of the sequence $`p A_p^{\ne}(t,q)`$, including its end terms, is bounded by $`O(Q A_Q^{\ne}(t,q))`$ by the product rule for differences. Thus summation by parts bounds the absolute value in (2) by a constant times

```math
Q\int A_Q^{\ne}(t,q)
\max_{Q\le R\le 2Q}\left|\sum_{Q\le p\le R}R_p(t,q)\right|
\,d\nu_Q(t,q),
```

where the partial sums are confined to the block under study. Here $`d\nu_Q`$ means expectation in time and counting the primitive points with a continuous cutoff between zero and one. The cutoff equals one on $`|b|\le K`$, $`|z|\le K/Q`$, $`\lambda_1(L)\ge c/(2Q)`$ and vanishes outside

```math
|b|\le2K,\quad |z|\le2K/Q,\quad
\lambda_1(L)\ge c/(4Q).
```

By §1 this loses no terms. We have dropped the arbitrary mark inside the upper bound. There are $`O_F(Q^D)`$ points in the cutoff at any source. Indeed the points in any fixed layer lie in a translate of $`L`$, so this follows by packing balls. This polynomial growth is the reason for using a high moment.

For every fixed integer $`s\ge2`$ the upper limit of the $`L^{2s}(\nu_Q)`$ norm of the maximum is

```math
O_{F,s}(Q^{1/2-1/(2s)}). \tag{3}
```

To see this pass first to the fixed-block joint Haar limit. The weighted sum of the $`2s`$-th powers is a continuous compactly supported unmarked test on the common higher level. Conditional on the old observation and the point, the partial sums are sums of independent centered bounded random variables. The terminal $`2s`$-th moment is $`O_s(Q^s)`$ by expansion, since each contributing index occurs at least twice. The same estimate holds for the maximum by the martingale maximal inequality. The total Haar incidence mass of the cutoff is $`O_F(1/Q)`$ by its vertical support. This proves (3).

In the other factor the unnormalized norms satisfy

```math
\|A_Q^{\ne}\|_{L^1(\nu_Q)}\ll_F Q^{-2},\qquad
\|A_Q^{\ne}\|_{L^2(\nu_Q)}^2\ll_F Q^{D-1}. \tag{4}
```

The first bound uses the distinct-center estimate for each pair in [the setup](setup.md#3-pair-estimates-used-in-the-proof). The second uses $`A_Q^{\ne}\le A_Q`$, the packing bound and $`\mathbb E A_Q^2\ll1/Q`$. Interpolation therefore gives

```math
\|A_Q^{\ne}\|_{L^{2s/(2s-1)}(\nu_Q)}
  \ll_{F,s} Q^{-2+(D+3)/(2s)}.
```

Combining with (3) by Hölder, including the outside factor $`Q`$, costs $`O_{F,s}(Q^{-1/2+(D+2)/(2s)})`$. Take $`s=2(D+2)`$ to obtain (2).

## 3. Conditional means

We now bound

```math
\mathbb E\sum_q f_N(j) A_p^{\ne}(t,q)\,T_p F(t,q)
```

for a fixed prime. We may replace $`T_p F`$ from above by $`\phi(b,pz,\rho)`$ at cost whose upper limit in $`N`$ is $`o(1/p^2)`$ as $`p\to\infty`$. Indeed multiply the difference in absolute value by a continuous compact lattice cutoff which is one on the contributing source range of §1. Off this cutoff the upper replacement is valid because $`\phi\ge0`$. Drop the mark and bound $`A_p^{\ne}`$ by $`A_p`$. The resulting error is bounded by $`A_p`$ integrated against a bounded continuous test of the old observation, obtained by summing the absolute differences with cutoff over the points. For each fixed $`p`$ the [unmarked first moment theorem](setup.md#2-sparse-winners) applies with $`A_p`$ and its mean $`\mu_N/p`$, by [the clipped version](../polynomial-marks/application.md#clipping-the-winning-intervals). Bound the Haar integral of the test by (1) to prove the assertion.

After the replacement use [the pair estimate (4)](setup.md#3-pair-estimates-used-in-the-proof). The new expression equals

```math
\frac{\mu_N}{p^2}
\mathbb E\sum_q f_N(j)\phi(Bj,z,q\bmod m)
  +o_{N\to\infty;p}(1).
```

The ordinary single-point calculation of [Incidence §4](../progressions/incidence.md#4-prime-averaging-at-a-marked-incidence) gives

```math
\mathbb E\sum_q f_N(j)\phi(Bj,z,q\bmod m)
  =\mathbb E X_N(f,F)+o(1).
```

In fact the conditional marked density on the primitive incidence fiber is constant at each position and old residue, so replacing $`F`$ by that fiber mean leaves the limiting integral unchanged. The cited assertion for zero-one marks extends to all marks in $`[0,1]`$ by integration over thresholds and uniform integrability of the ordinary unmarked counts. The proof requires $`d\ge2`$ for the centered layer, which we assumed.

## 4. Summing over primes

Use (1) of [the two-hit inequality](pullback.md). For its centered remainders (2) is summable over all dyadic blocks. For its means the main term after multiplication by $`p`$ is

```math
\frac{\mu_N}{p}\mathbb E X_N(f,F),
```

and the additional upper error after $`N\to\infty`$ is $`o(1/p)`$ as $`p\to\infty`$. Take $`N\to\infty`$ at each fixed prime cutoff and then let the cutoff tend to infinity. Since $`H_P\to\infty`$, the normalized upper error goes to zero. This proves the required upper bound. The complementary mark argument in [the setup](setup.md#2-sparse-winners) proves (2) there.

## 5. Clipping the winning intervals

The identity (2) of [the setup](setup.md#2-sparse-winners) remains true when each winning interval is restricted to a deterministic subinterval of its normalized error range $`[-1,1]`$, possibly depending on $`w`$, with its new mean.

First keep a common interval with one endpoint zero on either side and divide that interval by $`p`$ in the definition of $`A_p`$. The counts still decrease. The lift calculation uses precisely this scaling, and every error bound there and in §2 holds by domination by the old counts. The ordinary first moment used for §3 is already valid with such restrictions. The marked pair estimate still gives (4) in the setup because the second interval has only changed its endpoints and its mean. Thus the proof applies to this interval. We may use any sublist with the original winning masks and cover a general fixed interval by addition and subtraction. Finally approximate both endpoints at each speed to within $`\epsilon`$ using a fixed finite mesh, and group the speeds according to the approximations. The expected count error is $`O(\epsilon)`$ and the test sum is bounded by compact support. Taking $`\epsilon\downarrow0`$ proves the assertion.
