# Transfer to the two theorems

[Main results](README.md#1-results) · [Completion of the graph proof](classes.md#4-closing-the-graph)

We check the parameters for the arguments of [Fixed Margin Transfer](../fixed-margin/transfer.md), using its fixed $`\sigma`$ replaced by the present $`s`$. Throughout we have

```math
H^{5/2+1/10}\le H^{3-s}\le N\le H^C,\qquad
H^5/N^2\le H^{-1+2s}.
```

## 1. The large-cluster bound

Suppose [Theorem 2](README.md#1-results) fails on a sequence with saving parameter tending to zero. Put $`L=M/A`$, $`Y=N h`$. Then $`L^3\gtrsim N`$ by [Joint Large Values Theorem 1](../joint-large-values/README.md#1-theorem), using it at any smaller fixed positive exponent. In particular $`L`$ grows by a fixed power.

Use [Fixed Margin Transfer §1](../fixed-margin/transfer.md#1-large-clusters-after-deleting-one-center) up to its graph application. For clarity, the [graph reduction](../odd-lifts/README.md#2-reduction-to-a-graph) with $`w=1_V`$ only uses failure of a power saving for the hit count, the stated progression exclusion, the mass and square bounds of the indicator and $`N\ge H^{5/2+\epsilon}`$. The two-prime selection, first-type assignment exclusion and sampling work with the present

```math
P=L,\qquad X=Y L,\qquad K=h L^2.
```

Indeed $`L^2/N`$ and $`K^3/X^2=h L^4/N^2`$ save fixed powers. In sampling, the square bound in (6) of the graph reduction follows by Parseval and the derivative estimate. Its first-power Fourier bound is not used at this step.

The resulting data give $`\asymp_* K`$ samples with the spacing and occupancy of [Lemma 3](README.md#2-a-graph-lemma), each admitting $`\gtrsim\ell`$ distinct multipliers $`\asymp_*L`$ into $`\lesssim h\ell^2`$ bins at resolution $`1/Y`$. Thus $`\ell\lesssim1`$. Now use [Odd Lifts §3](../odd-lifts/README.md#3-two-alternatives) starting at (7) there, exactly as in Fixed Margin Transfer. Each bin has $`\lesssim L^2`$ preimages, so $`\gtrsim h`$ separated bins have $`\gtrsim L^2`$ preimages each. The preserved prime preimages give the second-type assignment exclusion. Its path calculation needs only $`h\le H`$ and $`N\ge H^{5/2+\epsilon}`$ for the scales. The final [homogeneous amplification bound](../homogeneous-amplification/README.md#2-application-to-predictions) holds at all component scales $`\lesssim H`$. This yields the same contradiction and proves Theorem 2.

## 2. The residual bound

In [Fixed Margin Transfer §2](../fixed-margin/transfer.md#2-the-residual-estimate) take its full residual setup including $`0<h\le H`$ and the power energy saving. We claim (21) there at $`N\ge H^{3-s}`$, with some fixed positive exponent depending also on $`s`$. In its notation the estimate is

```math
\int |R|^3\ll H^{-\tau}\rho M/N.
```

The case $`h<1`$ is [Wiener Residual §5](../wiener-cubics/residual.md#5-shorter-physical-scales). Otherwise if this fails the level selection through (22) of Fixed Margin Transfer still applies. It uses the raw tail bound and disjointness of the subtraction arcs by $`h M H^{3\eta}=o(N)`$. Thus some $`1\lesssim A\ll M`$ has

```math
\Pr\{|R|\ge A\}\gtrsim M/(N A^3).
```

If $`A`$ grows by a power, use the proof there with Theorem 2 here in place of its Theorem 4. The required exclusion with tolerance $`\kappa/6`$ follows by Cauchy–Schwarz on the sumset. In detail, a violating subset of size $`N H^{-\kappa/6}`$ has sumset size at most $`4 N H^{\kappa/6}`$, contrary to the energy bound. Poisson summation at this level supplies $`\gtrsim N A/M`$ hits of radius $`H^{\beta'}/M`$ after deletion of one most populated center. Use any sufficiently small fixed $`\beta'>0`$ as there, so the subtraction arcs remove a center accounting for at least half the initially detected hits. Apply Theorem 2 to $`M/H^{\beta'},A/H^{\beta'}`$, first replacing $`A`$ by $`\min(A,M)`$ at bounded cost. The lower fixed exponent required on the new level can be taken smaller than half the limiting exponent of $`A`$. Choosing $`2\beta'`$ smaller than the saving in Theorem 2 yields a contradiction.

If $`A\asymp_*1`$, the [bounded-level sampling](../threshold-cubics/transfer.md#3-the-graph-at-bounded-levels) up to the use of its graph lemma needs the power energy saving, the subtraction rule, smooth multiplier and the same strict comparisons as in §1 with $`L=M`$. Thus apply Lemma 3 again. The conclusion $`\ell\lesssim1`$ gives $`\gtrsim h`$ separated bins at which the normalized Fourier sum has magnitude $`\gtrsim1`$. The derivative bound and integration then force fourth moment $`\gtrsim h/Y=1/N`$, whereas expansion gives $`\le H^{-\kappa}/N`$. This proves the residual estimate.

## 3. The distinct-center moment

Apply [Threshold Transfer §4](../threshold-cubics/transfer.md#4-proof-of-theorem-1) with $`\epsilon=1/20,\ \gamma=\kappa/100,\ \eta=\min(\epsilon,\gamma)/10`$ and the present residual bound. The lower bound on $`N`$ involving its parameter $`\omega`$ is used solely in the residual bound at $`M_i\ge H^\gamma`$.

Indeed the restricted lists after division by common factors inherit the energy saving. The compact multiplier support is fixed independently of smoothing tolerances. For smaller $`M_i`$ the elementary bound is unchanged. The remaining [mixed estimates](../wiener-cubics/mixed.md#1-reduction), [principal integral and no-hit argument](../wiener-cubics/transfer.md#3-the-principal-integral) use the same energy hypothesis and $`N\ge H^{5/2+\epsilon}`$. This proves [Theorem 1](README.md#1-results).
