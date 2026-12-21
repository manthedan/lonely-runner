# Simultaneous coverage with several valuation classes at each prime

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

In [residual occupancy](../residual-occupancy/README.md), one can use a finite-prime shear when the speed valuations are tight from below relative to the chosen level. Here we remove that condition by observing several translated configurations, called clocks as in [the forecast with valuation classes](../profile-clocks/README.md). We can retain countably many different levels at every prime. The translations use deterministic unit multipliers selected in the proof.

The main input is a comparison for slow observations made at several rational shifts of **unbounded denominators** supported on fixed primes. It controls the conditional factorial pair measure of a faster list from above. No new almost-cover assumption is used for this comparison.

## 1. The clocks

Use [the speed lists and almost cover of residual occupancy](../residual-occupancy/README.md#1-lists), dropping the entire paragraph on the tags. Thus $`V=Y\sqcup H`$ has at most $`CN`$ distinct positive integer speeds, $`Y`$ tight in $`v/A\in(0,\infty)`$ with

```math
\#\{(v,w)\in Y^2:\max(v,w)/\gcd(v,w)\le JN\}
  =o_J(N^2)\qquad(J>0\text{ fixed}),
```

and $`H`$ is in the [class of diffuse exchange](../diffuse-exchange/README.md#1-concentration). This permits a diffuse list together with separated parts satisfying the denominator condition there, and approximation to within $`\epsilon N`$ deletions at each fixed tolerance. There is no ordering requirement between $`H`$ and $`Y`$. Use the original times, one common start and

```math
\Pr\{\|vt\|>1/N\text{ for all }v\in V\}=o(1)
  \qquad(t\text{ uniform modulo one}).
```

At each prime $`p`$ prescribe a finite or countably infinite index set $`J_p`$, possibly empty, and **arbitrary** sequences $`\rho_{p,j,N}\in\mathbb Q_p`$ for $`j\in J_p`$. Take $`\Gamma`$ to be the countable rational vector space of finitely supported arrays $`\xi=(\xi_{p,j})`$. We will choose units $`\kappa_{p,N}\in\mathbb Z_p^\times`$. For a clock $`\xi`$ put

```math
(c_{\xi,N})_p=\kappa_{p,N}\sum_{j\in J_p}
\xi_{p,j}\rho_{p,j,N},\qquad
c_{\xi,N}\in\mathbb A_f. \tag{1}
```

Use the same independent samples $`t`$ uniform in $`[0,1)`$ and $`\beta`$ Haar in $`\widehat{\mathbb Z}`$ throughout. At clock $`\xi`$ record for all $`v\in V`$ and $`z\in\mathbb Q`$ the root

```math
s=NA(t-z),\qquad x_v=v/A,\qquad
a^\xi=v(\beta+c_{\xi,N}-z).
```

Keep the two colors and any further labels in a fixed compact metric space. Labels are deterministic and common to all clocks.

Take a subsequential joint limit of the raw processes, and at each clock separately group by equal real times. As in [the residual construction](../residual-occupancy/README.md#2-the-covering-law), retain all $`Y`$ roots with a bit which is one if and only if there is no $`H`$ root at the same time in that limiting clock. Denote the resulting tuple by $`\omega=(X^\xi)_{\xi\in\Gamma}`$. Its individual clocks all have the same marginal law. Write $`\eta`$ for the cluster intensity at clock zero, including the bit.

## 2. A supported law

**Theorem 1.** On a subsequence there are deterministic choices of the units in (1) for which the following holds for every further joint limit as above. There is a law supported on the support of the law of $`\omega`$, in the product of the vague topologies, with the following properties.

1. At each clock the cluster intensity is $`\eta`$ and the ordered pair measure of distinct clusters is $`\eta\otimes\eta`$.
2. The law is invariant under simultaneous real time translations, clock changes $`T_\gamma`$ and rational dilations $`D_q`$ for $`\gamma\in\Gamma`$, $`q\in\mathbb Q_{>0}`$. The last two actions are

```math
(T_\gamma\omega)_\xi=X^{\xi+\gamma},\qquad
(D_q\omega)_\xi=D_q X^{\xi/q},
```

   where on the right $`D_q`$ multiplies $`s,a`$ by $`q`$ and keeps labels and bits.
3. For every $`\xi\in\Gamma`$ and $`q\in\mathbb Q_{>0}`$ use the intervals

```math
[s-1/(qx),s+1/(qx)]
  \quad\text{from bit-one roots of }X^\xi
\text{ with }qa\in\widehat{\mathbb Z}.
```

   At every fixed real point these intervals cover the point almost surely. Coverage holds simultaneously for all these choices at almost every real point, and everywhere under a compact speed range for $`Y`$.

The mean number of distinct covering clusters at clock zero for $`q=1`$ is at most $`\liminf M_V(Y)`$ on the subsequence specifying the joint limit, where $`M_V(Y)`$ is the sum of the lengths won by $`Y`$ in the original list. The theorem makes no product assertion between different clocks. Its law need not agree with the original law at higher orders.

## 3. The finite comparison

Write $`[u]\in\mathbb Q/\mathbb Z`$ for $`u\in\mathbb A_f`$ reduced modulo $`\widehat{\mathbb Z}`$ by the Chinese remainder theorem. Fix finitely many primes $`P`$ and a fixed number $`b`$ of shifts $`u_i=u_{i,N}`$ in the product of $`\mathbb Q_p`$ over $`p\in P`$, extended by zero. In this section $`\kappa`$ consists of independent Haar units at these primes, acting by simultaneous multiplication on **all** the shifts. For $`b`$ deterministic sublists $`L_i`$ of one list $`L`$ in the class allowed for $`H`$, with $`|L|\le CN`$, write

```math
F^\kappa(t)=
  \mathbf1\{\|h(t-[\kappa u_i])\|>1/N
\text{ for all }i,\ h\in L_i\}. \tag{2}
```

Here $`t`$ is uniform modulo one independently of $`\kappa`$. Let $`m`$ be the mean number of distinct hit centers in this collection at $`\kappa=1`$, using the widest interval at each shifted center. It is the same at every $`\kappa`$ by the automorphism of $`\mathbb Q/\mathbb Z`$.

Take $`W`$ with $`|W|\le CN`$, satisfying the same pair-height condition as $`Y`$ in §1 and $`\max L=o(\min W)`$. Ignore conditions involving empty lists. Permit a fixed level $`D\ge1`$ dividing all the labels in $`W`$. An observed assignment at the center $`n/v`$ may use $`v`$ and

```math
g=\gcd(n,v/D),\qquad n/g\bmod D. \tag{3}
```

These are the period-$`D`$ marks on the original labels $`v/D`$ after changing variables to $`Dt`$. At each center an assignment may retain at most one representative. Use any two such assignments for an ordered pair count $`R(t)`$ at distinct centers, with error tests on $`N(vt-n),N(wt-n')`$ from a fixed bounded box. Allow any rectangular indicator times a coefficient in $`[0,1]`$ depending on the ordered labels.

**Theorem 2.** Uniformly along these sequences, as $`N\to\infty`$,

```math
\begin{aligned}
  &\mathbb E_\kappa|\mathbb E_t F^\kappa-e^{-m}|\to0,\\
  &\mathbb E_\kappa\sup_R
    \left(\mathbb E_t[F^\kappa R]-e^{-m}\mathbb E_t R\right)_+
    \to0.
\end{aligned} \tag{4}
```

Thus the observed tests may be chosen after the units are known. The supremum uses the fixed error box and level. It is measurable since the shifts modulo one have finite ranges at each $`N`$. For a single count with a bounded interval at each label one has the corresponding assertion with absolute difference, by the [small-boundary estimate](../prime-exchange/residues.md#1-extension-of-the-comparison) and the first assertion of (4). The miss in (2) has $`O_{C,b}(N\max L)`$ boundary points irrespective of the denominators of the shifts.

### Proof index

* [Shifted centers](election.md) gives two elementary ingredients. The winning assignment after shifting is readable at a fixed residue level with arbitrarily small loss. Averaged over the units, different shifted centers have the same upper estimate as before up to a constant.
* [Void laws](void.md) proves the first part of (4) and the additional joint tests required by prime exchange.
* [Products of primes](influence.md) controls the influence of the moving shifts using dilation of the finite adèles and a separation at large denominators.
* [The comparison](pair.md) completes (4).
* [Choosing the clocks](construction.md) applies (4) to every finite set of transformed slow vacancies.
* [The limiting law](limits.md) proves Theorem 1.
* [Valuation profiles](profiles.md) explains the resulting triangular shear actions and how to arrange tightness within the classes.
* [Checks](checks.md) gives the finite tests.
