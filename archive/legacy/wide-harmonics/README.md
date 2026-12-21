# The cutoff comparison with a smaller third scale

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

The harmonic comparison extends to the setting in which two labels have the upper scale and the other may be much smaller. In the case of a grid, we use small real shifts together with the finite group of shifts preserving that grid. Their combined effect tests both congruence and distance in the original label interval.

## 1. The result

Use the notation and hypotheses of [Cut Harmonics Theorem 1](../cut-harmonics/README.md#1-the-result), except that the sizes now satisfy

```math
1\le h_i\lesssim H,\qquad \#\{i:h_i\asymp_*H\}\ge2,\qquad
U_i\asymp_* H\quad(1\le i\le3).
```

Here the second condition means that at each instance the second largest $`h_i`$ is at least $`H`$ divided by a common subpower factor. The roles with grid exclusions are always 1 and 2. The third role can have either a large or a small scale.

**Theorem 1.** The conclusion (2) of that theorem still holds, with a fixed power saving under these hypotheses.

For clarity, $`V_i\subset[N h_i/2,N h_i]`$ have size at most $`N`$. For fixed $`\kappa>0`$, neither of the first two lists has $`N H^{-\kappa}`$ labels in a grid $`a[1,N H^\kappa]`$. No centered integer progression of rank at most two of volume at most $`N H^\kappa`$ contains that many labels from each of the three lists. Write

```math
c(v)=\mathbb E_\omega\prod_i c_i(v_i;\omega)
```

for a complex weight on $`v\in\prod_i V_i`$, with $`|c_i|\lesssim1`$ and $`(v_1,v_2)\lesssim1`$ on the support of $`c`$.
With $`N^{1/C}\le H\le N^{\alpha_0}`$ for fixed $`C>3`$ and $`0<\alpha_0<\alpha`$ as in Cut Harmonics, the conclusion is

```math
\begin{aligned}
  &\frac{N}{H N^3}\sum_v c(v)
    \sum_{\substack{m\in\mathbb Z^3,\ v\cdot m=0\\
  (B_1m_1,B_2m_2,B_3m_3)\le T}}
    \prod_{i=1}^3\psi_i(m_i/U_i)\\
  &\qquad=
    \frac{U_1 U_2 U_3}{H^3 N^3}
    \sum_v c(v)(v_1,v_2,v_3)
    \int_{\mathbb R}\prod_{i=1}^3
    \widehat\psi_i\left(-\frac{U_i v_i}{N H^2}s\right)ds
    +O(H^{-\delta})
\end{aligned} \tag{1}
```

for some fixed $`\delta>0`$, positive integers $`B_i\lesssim1`$, $`T\asymp_*H^{1/10}`$ and smooth tests of common compact support away from zero with subpower bounds on all fixed derivatives. As before, $`\lesssim,\asymp_*`$ allow subpower factors uniform in each instance.

## 2. Structure of the proof

[The reduction](reduction.md) gives the changes to the central and high terms of Cut Harmonics, and the case where every list excludes short grids. It remains to consider

```math
V_3\subset g\mathbb Z,\qquad g\asymp_*h_3. \tag{2}
```

The combined discrete and real averages handle both [dispersed sets](projection.md) and [two translated progressions](translations.md).
Indeed under (2) cut each of the first two lists into cells by residue modulo $`g`$ and by the quotient $`\lfloor v/(Ng)\rfloor`$. Separate each cell of size above $`N H^{-\zeta}`$ for some sufficiently small fixed $`\zeta>0`$. A set of remaining labels satisfies the hypothesis of [Projection](projection.md#1-hypotheses) with exponent $`\zeta/2`$ since any $`b+g[-N,N]`$ meets at most four cells. Apply it first with the remainder of role 1 and the whole of role 2, then with the union of separated cells of role 1 and the remainder of role 2. For pairs of separated cells apply [Translations](translations.md#1-hypotheses) with a saving exponent independent of $`\zeta`$. Take $`\zeta`$ smaller than one quarter of this saving exponent before applying Projection. Summing the bounds proves (1) under (2).

By the same diagonal argument as in [the partition of the third list](../cut-harmonics/finish.md), (1) then has fixed saving exponent $`\delta_0>0`$ in the case $`V_3\subset g\mathbb Z`$ with $`H^{-\lambda_0}\le g/h_3\le H^{\lambda_0}`$ for some fixed $`\lambda_0>0`$. Remove successive sublists of at least $`N H^{-\lambda}`$ labels on grids of length $`N H^\lambda`$, taking $`\lambda<\min(\lambda_0,\delta_0)/3`$ positive. Their steps satisfy $`h_3/(2H^\lambda)\le g\le h_3 H^\lambda`$. Sum the estimates on these at most $`H^\lambda`$ sublists and use the three grid exclusions on any remainder. All partitions are additive in (1), so the result follows.

## 3. Finite checks

Use Python 3.10 or later with assertions enabled.

~~~sh
python3 -IB check.py
~~~

The [checker](check.py) tests the simultaneous residue and distance conditions of Projection for 20,280 selections, the relation extracted from 51,453 exact congruences in Translations, and the phase identity for 39,204 choices of discrete and mesh shifts. The power bounds use the arguments in the text.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
