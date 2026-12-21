# Consequences for hitting times

[Main result](README.md#1-result)

## 1. Large clusters after deleting one center

We first strengthen [Joint Large Values Theorem 1](../joint-large-values/README.md#1-theorem), using the fixed $`\sigma`$ of [the main result](README.md#1-result).

**Theorem 4.** Fix $`0<\epsilon<1/10`$, $`\kappa>0`$ and $`C>3`$. Use

```math
H^{3-\sigma}\le N\le H^C,\quad 1\le h\le H,\quad Y=N h,
  \quad H^\epsilon\le A\le M\le H,\quad L=M/A.
```

Let $`V\subset[Y/2,Y]`$ consist of at most $`N`$ integers. Assume no progression

```math
\{a i+b j:i,j\in\mathbb Z,\ |i|\le I,\ |j|\le J\},
  \qquad (2I+1)(2J+1)\le NH^\kappa
```

contains at least $`N H^{-\kappa}`$ labels of $`V`$, with $`a,b`$ integers and $`I,J`$ nonnegative integers. Let $`T(t)`$ count hits at radius $`1/M`$ after deleting all hits at one most populated center. Then for some fixed $`\delta'>0`$ depending only on $`\epsilon,\kappa,C`$, for all sufficiently large $`H`$,

```math
\Pr\{T(t)\ge H^{-\delta'}N/L\}
  \le H^{-\delta'}\frac{M}{N A^3}. \tag{20}
```

In particular no additional comparison between $`L^3`$ and $`N`$ is needed in this height range. The hypothesis concerns only concentration in progressions.

Suppose (20) fails. Take a sequence with $`\delta'\to0`$, $`H\to\infty`$, using the subpower convention of [Lemma 2](README.md#2-graph-formulation). Joint Large Values Theorem 1 at any smaller fixed positive $`\epsilon'`$ forces $`L^3\gtrsim N`$. In particular $`L\ge H^{.85}`$ eventually. Use [Odd Lifts §2](../odd-lifts/README.md#2-reduction-to-a-graph) with $`w=1_V`$ through (6) there. To clarify why this part of the reduction applies, it uses failure of a power saving at the threshold in (20), the stated progression exclusion and $`L`$ growing by a power. In its mixed count the weighted inequality is automatic for this $`w`$. The bounds on its total mass, squared mass and support hold directly. The first-power Fourier norm need not be estimated, since only the square bound in (6) is needed. We recall the steps.

* Two primes as in [Joint Transfer §1](../joint-large-values/transfer.md#1-target-times) yield a set of times of measure $`\gtrsim L/N`$ with at least $`\gtrsim N/L`$ hits at radius $`1/L_*`$ left after removing a most populated center. Here $`L_*\asymp_*L`$ is chosen so this lower bound divided by $`N/L_*`$ tends to infinity. Each time retains a preimage under multiplication by the two primes, with $`\gtrsim N/L`$ original hits on labels coprime to both.
* Use $`X=Y L`$, $`K=h L^2`$. The [assignment exclusion](../joint-large-values/assignments.md#2-assignments) and [first-type sampling](../joint-large-values/paths.md#1-separated-samples-and-occupancy) give $`\asymp_* K`$ times spaced by $`\gtrsim1/X`$ with [occupancy (2)](README.md#2-graph-formulation). Indeed $`L^2/N`$ and $`K^3/X^2=hL^4/N^2`$ save fixed powers, as required by these steps.
* On a restriction of $`\gtrsim K`$ samples, Poisson summation with a nonnegative physical kernel and the dyadic splitting in Odd Lifts §2 give $`\gtrsim\ell`$ multipliers $`m\asymp_* L`$ per sample $`s`$, for which

```math
\left|\frac1N\sum_{v\in V} e^{2\pi i m s v}\right|
\gtrsim1/\ell,\qquad
1\le\ell\lesssim L.
```

  All $`m s`$ together belong to $`\lesssim h\ell^2`$ bins of length comparable to $`1/Y`$.

These data satisfy Lemma 2 with $`P=L`$ since $`X/K=N/L\ge H^{2-\sigma}`$ and $`P^2\le K\le H^3`$. Thus $`\ell\lesssim1`$.

Apply the exclusion of precisely this case in [Odd Lifts §3](../odd-lifts/README.md#3-two-alternatives), starting at its (7). Each image bin has at most $`\lesssim L^2`$ preimages by branch counting, so $`\gtrsim h`$ separated bins have $`\gtrsim L^2`$ preimages each. The first-type exclusion implies the assignment exclusion at these second-type samples as there. This uses the retained multipliers, with the original prime preimages still available. The second-type path bound only requires $`h\le H`$ and $`N\ge H^{5/2+\epsilon}`$ for its size comparisons. The resulting prediction estimate uses [Homogeneous Amplification Corollary 2](../homogeneous-amplification/README.md#2-application-to-predictions), valid for all component scales $`\lesssim H`$. Thus the contradiction in Odd Lifts applies without any further restriction on $`L`$, proving (20).

## 2. The residual estimate

Take the [residual setup of Threshold Cubics](../threshold-cubics/transfer.md#1-the-residual-estimate) with $`H^{3-\sigma}\le N\le H^C`$. Thus $`0<\kappa<1/10`$, $`C>3`$, $`\epsilon=1/20`$, $`0<\gamma<1`$, $`0<\eta<\min(\epsilon,\gamma)/4`$, and

```math
0<h\le H,\quad Y=N h\ge1,\quad H^\gamma\le M\le H.
```

Let $`V\subset[Y/2,Y]`$ have $`\rho N\le N`$ positive integer labels, with $`E(V)\le N^3 H^{-\kappa}`$. Use

```math
F(t)=N^{-1}\sum_{v\in V} c_v e^{2\pi i v t},\qquad
G(t)=\sum_m\psi(m/M) F(m t),
```

where $`|c_v|\le1`$ and $`\psi`$ is smooth with all fixed derivatives uniformly bounded, supported on a fixed compact set away from zero. Define $`R`$ by removing from $`G`$ the labels divisible by $`q`$ on the arcs

```math
q\le h M H^\eta,\qquad
\|t-a/q\|\le H^\eta/(YM)
```

at reduced fractions modulo one. Elsewhere set $`R=G`$.

**Lemma 5.** For some $`\tau>0`$ depending only on the fixed parameters and compact set,

```math
\int |R|^3\ll H^{-\tau}\rho M/N. \tag{21}
```

Suppose otherwise. As in [Threshold Transfer §2](../threshold-cubics/transfer.md#2-reductions), take a diagonal sequence of nonempty lists with $`\int |R|^3\gtrsim\rho M/N`$, keeping uniform derivative bounds by a subpower normalization if needed. The case $`h<1`$ is excluded by [Wiener Residual §5](../wiener-cubics/residual.md#5-shorter-physical-scales). For $`h\ge1`$ use the level selection and low-mass argument from Threshold Transfer §2 through its (23). They use $`N\ge H^{5/2+\epsilon}`$, disjoint arcs by $`h M H^{3\eta}=o(N)`$ and the height-free raw tail estimate. Thus for some $`1\lesssim A\ll M`$,

```math
\Pr\{|R|\ge A\}\gtrsim M/(N A^3). \tag{22}
```

If $`A`$ has limiting exponent $`a>0`$ to base $`H`$, replacing it by $`\min(A,M)`$ costs at most a constant. Use Theorem 4 with $`\epsilon'<\min(a/2,\gamma/2,1/20)`$ in place of $`\epsilon`$ and tolerance $`\kappa/6`$ in place of $`\kappa`$. Its progression hypothesis holds, since a violating subset has sumset size at most $`4 N H^{\kappa/6}`$. Cauchy–Schwarz on pair sums would then give $`E(V)\ge N^3 H^{-5\kappa/6}/4`$, impossible for large $`H`$. Take $`0<\beta<\min(\eta,\epsilon',\delta')/4`$ where $`\delta'`$ is the saving in (20) at these parameters.

At $`|R|\ge A`$, Poisson summation gives $`\gg N A/M`$ hits at radius $`H^\beta/M`$ even after removing one most populated center. Indeed each retained label contributes $`O(M/N)`$ and those without such a hit have negligible total by rapid decay. A center containing half the resulting hits would have denominator $`\ll h M/A`$ by counting multiples, and would be within $`2 H^\beta/(YM)`$ of the time. Its arc would therefore have removed its labels. Restoring all labels cannot decrease the count after deletion of a most populated center. Apply (20) at $`M/H^\beta,A/H^\beta`$. The length ratio $`L`$ is unchanged and the upper bound $`H^{2\beta-\delta'}M/(N A^3)`$ contradicts (22).

Thus $`A\asymp_*1`$. By [Threshold Transfer §3](../threshold-cubics/transfer.md#3-the-graph-at-bounded-levels) up to the application of its graph lemma we now have the same graph data as in §1 here, with $`L=M`$, $`X=Y L`$, $`K=h L^2`$ and $`F`$ the current sum, allowing reflection. For clarity, the [assignment argument](../wiener-cubics/residual.md#3-rational-assignments) only uses the energy saving to exclude translated progressions, the smooth tests and the subtraction rule. The same strict comparisons $`L^2/N`$ and $`K^3/X^2`$ as in §1 suffice, and the bin bound uses only Parseval and the derivative estimate.

Apply [Lemma 2](README.md#2-graph-formulation) if $`L\ge H^{.85}`$. Otherwise use [Joint Paths §§2–3](../joint-large-values/paths.md#2-repeated-multiplier-choices) at first-type samples since then $`L^3/N`$ saves a fixed power. Both give $`\ell\lesssim1`$. Thus $`\gtrsim h`$ bins contain values $`|F|\gtrsim1`$ by the same preimage count. The derivative bound $`|F'|\ll Y`$ and separation after thinning give

```math
\int |F|^4\gtrsim h/Y=1/N.
```

Expansion bounds this integral by $`E(V)/N^4`$, contradicting the assumed energy saving. This proves (21).

## 3. Proof of Theorem 1

Use [Threshold Transfer §4](../threshold-cubics/transfer.md#4-proof-of-theorem-1), taking $`\epsilon=1/20`$, $`\gamma=\kappa/100`$, $`\eta=\min(\epsilon,\gamma)/10`$. Its requirement on $`\omega`$ is solely for the residual estimate at $`M_i\ge H^\gamma`$, so take $`\omega=\sigma`$ and use (21) here. In detail, the restricted lists in the tensor terms preserve the energy bound after division by a common integer. The physical scales include $`h_i<1`$, covered above. The compact set for the multiplier tests can be fixed independently of smoothing tolerances, and each fixed tolerance gives uniform derivative bounds. All remaining estimates there use $`N\ge H^{5/2+\epsilon}`$ and the same energy hypothesis, including the pair estimate for the no-hit conclusion. This yields both claims of [Theorem 1](README.md#1-result).
