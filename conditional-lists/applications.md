# High confidence on a miss and departures from the Poisson law

[Main results and proof index](README.md)

## 1. A second list at arbitrary scales

Let $`V=Y\sqcup H_0`$ satisfy the hypotheses of [residual occupancy](../residual-occupancy/README.md#1-lists), omitting all speed-tag assumptions. Thus $`Y`$ is as in [Theorem 1](README.md#1-setting), $`|V|\le CN`$ and $`H_0`$ belongs to the [diffuse exchange class](../diffuse-exchange/README.md#1-concentration). Suppose the miss probability of $`V`$ tends to zero at the original $`N`$.

**Corollary 3.** On a subsequence use $`W`$ and the observations of [Theorem 1](README.md#2-predictions-and-scoring). For any $`0<\epsilon<1`$ there is $`T>0`$ and for each fixed lead $`H>0`$ a finite $`L`$ such that for every fixed $`M\ge2`$ an earlier list of length at most $`L`$ succeeds with probability greater than $`1-\epsilon`$ **conditional on $`H_0`$ missing** for all sufficiently large $`N`$. Success means a hit with $`|s|\le T`$ whose winner in the original $`V`$ belongs to $`W`$ and has tuple (2) on the list. The earlier observations only use $`W`$.

In fact there is a sublist $`H^-\subseteq H_0`$ with $`\max H^-=o(A)`$, ignoring empty lists, such that

```math
\Pr\{H^-\text{ misses},\ X_N=0\}=o(1),\qquad
\Pr\{H_0\text{ misses}\}\ge e^{-2C}+o(1). \tag{13}
```

These follow on a further subsequence by [the scale reduction and finite-window bound](../residual-occupancy/scale.md#2-a-finite-window-of-other-roots). The upper labels there are first dropped by scale separation. The same-scale labels carried by a Poisson process can then be removed against the real-shift invariant lower miss. For (13) the finite-window conclusion is more than needed since any successful witness gives a $`Y`$ hit. The $`o(N)`$ preliminary deletions cost $`o(1)`$ in miss probability.

Set $`B_N`$ equal to the miss bit of $`H^-`$. It is slow by (1). Use the first line of (3) with tolerance $`\epsilon e^{-2C}/4`$. By (13) the upper limit of $`\Pr\{B_N=1,\ K_N=0\}`$ is at most that tolerance. The full miss of $`H_0`$ implies $`B_N=1`$ and has the lower bound in (13). At any hit of $`Y`$ on this event a smaller speed in $`H_0`$ at the same center would also hit, which is impossible. Every score on this event is therefore a success for the original $`V`$. This proves the corollary.

The same proof uses only (13) and the slowness of its first bit. In particular if $`H_0`$ consists entirely of speeds $`o(A)`$ uniformly, one may take $`H^-=H_0`$ and drop the diffuse exchange assumption, provided its miss probability is bounded below by any fixed positive constant. Use that lower bound in choosing the tolerance.

## 2. Detecting arbitrary departures

Use only the setting of [Theorem 1](README.md#1-setting), with no covering assumption. Suppose on a sequence and for some slow observations

```math
\mathbb E\,d_{\mathrm{TV}}(\mathcal L_B(X_N),\operatorname{Pois}(m_N))
  \ge\alpha>0.
```

Taking the theorem's subsequence and any tolerance below $`\alpha/4`$, we obtain, at each fixed lead, earlier rules of bounded list length independently of the modulus such that for each fixed $`M`$ eventually

```math
\mathbb E K_N>\alpha/4,\qquad
\Pr\{K_N>0\}>\frac{\alpha^2}{16(2C+4C^2)}.
```

Indeed use (3), then $`K_N\le X_N`$ and Cauchy–Schwarz with (7). For a deficit of the void probability, the first line of (3) gives the stronger direct bound

```math
\liminf_N\big(\Pr\{K_N>0\}
  -1+e^{m_N}\Pr\{X_N=0\}\big)\ge-\epsilon.
```

These estimates apply also to the trivial observation.

For comparison, a bounded list independent of the scored sample has success probability tending to zero as $`M=2^j`$ with $`j\to\infty`$ after the upper limit in $`N`$. At a fixed label conditional on its hit, the residue of $`vz`$ modulo $`v`$ is uniform. The independent $`\beta_2`$ then makes $`v\beta_2-vz`$ Haar in $`\mathbb Z_2`$. For $`|\nu_2(u_{v,2})|\le J`$, matching one prescribed digit costs at most $`2^{J-j}`$. Thus a length $`L`$ list costs at most $`2CL\,2^{J-j}`$ plus twice the normalized number of exceptional $`W`$ labels. Increase $`j`$ first, then $`J`$. This comparison holds after conditioning on any event whose probability is bounded away from zero, by division by that lower bound.
