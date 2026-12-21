# The scale of the observed labels

[Main results and proof index](README.md)

## 1. Three parts of the other list

Work on a subsequence specifying a limit as in [Theorem 1](README.md#2-the-covering-law). All further extractions in this argument may start with arbitrary subsequences of it. Compact windows of normalized speed have continuity boundaries for the limiting speed measures unless otherwise indicated.

We can delete $`o(N)`$ labels and write $`H=H^-\sqcup H^0\sqcup H^+`$ with

```math
H^-\ll H^0\cup Y\ll H^+,
```

where $`L\ll W`$ means $`\max L=o(\min W)`$, ignoring empty lists. Also $`H^0`$ is tight at $`A`$, $`\max H^-=o(A)`$, and $`H^\pm`$ are outside every fixed compact range at $`A`$ eventually. Indeed take empirical limits of $`x_v`$ with weights $`1/N`$ on the compactified half-line separately for the two colors. Choose $`R_N\to\infty`$ slowly so that the labels of $`H`$ with $`x_v\in[1/R_N,R_N]`$ have limiting mass equal to the mass in $`(0,\infty)`$, and likewise with $`R_N^2`$ in place of $`R_N`$. Keep the first group as $`H^0`$ and discard the difference, using the two exterior ranges for $`H^\pm`$. Restrict $`Y`$ to $`[1/R_N,R_N]`$ in this coordinate by tightness. These deletions preserve the limit on compact windows by the first moment bound, and cost $`o(1)`$ in miss probability and in $`M_V(Y)`$. For the latter assertion, a changed election loses at most the length of the old deleted winner at that center.

By [the shifted comparison](../diffuse-exchange/shifts.md#1-a-shifted-comparison) with one copy, the upper list $`H^+`$ can be dropped while keeping almost coverage. Indeed the lower miss event has $`o(N\min H^+)`$ boundary points and the multiplier $`e^{-m_N(H^+)}`$ is bounded below by $`e^{-2C}`$. We have therefore proved

```math
\Pr\{F_{H^-}=1,\ \text{no ordinary hit of }H^0\cup Y\}=o(1), \tag{6}
```

where $`F_L`$ now always means ordinary vacancy of $`L`$. Also $`p_N(H)\ge e^{-2C}+o(1)`$ by the same result, so $`|Y|/N`$ is bounded away from zero.

Up to arbitrarily small fixed deletion tolerances on further subsequences, $`H^0`$ obeys the **single** condition (2) of the main statement. In fact approximate $`H`$ by the allowed finite decomposition. The diffuse part contributes $`o(N)`$ to $`H^0`$ by tightness there. Pass to limits of all $`B_i/A`$. At most one ratio has a positive finite limit. From any other part, tightness on both scales forces $`o(N)`$ labels in $`H^0`$. This proves the assertion, allowing an empty approximant.

Consequently the joint list $`H^0\cup Y`$ satisfies the pair condition (1). Pairs with one entry in the approximant are covered by [the linear-scale observation](../poisson-rows/close.md#1-a-linear-scale-observation) even with an arbitrary second list. The other omitted pairs cost $`O(\epsilon N^2)`$ at deletion tolerance $`\epsilon`$, with constant depending only on $`C`$. Thus (1) on $`Y`$ suffices, by letting $`\epsilon`$ decrease to zero on any subsequence under consideration.

## 2. A finite window of other roots

Use a compact speed interval $`[1/K,K]`$ and the gate $`a\in d^{-1}\widehat{\mathbb Z}`$ for a fixed integer $`d\ge1`$ on $`H^0`$. Write $`W`$ for this mark window. Let $`B_W`$ be the event that some ordinary $`Y`$ hit has **no** $`H^0`$ root in $`W`$ at its center. This refers to the actual finite sample, with $`a=h(\beta-z)`$ at label $`h`$. In particular the finite-coordinate test in $`W`$ requires exactly $`dhz\in\mathbb Z`$ and is independent of $`\beta`$.

We claim

```math
\Pr(F_{H^-}=1,\ B_W^c)=o(1). \tag{7}
```

The point is that a root of $`H^0`$ in $`W`$ need not itself give an ordinary hit. Counting only the originally winning intervals from $`Y`$ would not suffice for (7).

At a fixed tolerance $`\epsilon`$ pass as in §1 to a single approximant satisfying (2) inside $`H^0`$. Apply the [valuation decomposition and downward induction](../poisson-deletion/bands.md#1-reductions-and-decomposition) to this approximant and $`Y`$ at scale $`A`$, keeping both colors. This allows further deletions, with total cost including the first approximation at most $`O_C(\epsilon N)`$ labels. For size bound $`CN`$ the proof is unchanged. Equivalently use $`N'=kN`$ with fixed integer $`k\ge\max(1,C)`$ and scale $`A'=A/k`$ in the root construction. The process coordinates $`N'A'(t-z)`$ are the same, and all real gates can be taken with any fixed bound. The compact restrictions in that construction depend on the tolerance.

On this reduced compact list, after extraction the limiting process splits into a Poisson process $`Z`$ of times carrying some approximant root with the full marks there, and the remaining process $`Y_0`$. They are independent. The bit $`E`$ given by the limit of $`\mathbf1_{\{F_{H^-}=1\}}`$ can be included jointly. Its finite test has at most $`2CN\max H^-=o(NA)`$ boundary points. Thus $`E`$ is unchanged by real shifts at process scale. The [invariant-event argument](../poisson-deletion/bands.md#3-miss-probabilities) gives $`Z`$ independent of $`(Y_0,E)`$.

The limiting probability of a miss by the reduced compact list on $`E`$ is $`O_C(\epsilon)`$ by (6). The full ordinary test on that list passes to the limit on bounded root windows. The probability that $`Z`$ gives no ordinary hit is at least $`e^{-2C}`$, since the mean number of such points is bounded by the full raw hit intensity. Consequently

```math
\Pr(E=1,\ Y_0\text{ gives no ordinary hit})=O_C(\epsilon).
\tag{8}
```

In the reduced finite list the test of a $`Y`$ hit avoiding its remaining $`H^0`$ roots in $`W`$ converges by compact grouping. Its limit succeeds on every ordinary hit of $`Y_0`$. Therefore its failure against $`F_{H^-}`$ has upper limiting probability $`O_C(\epsilon)`$ by (8). This argument uses no convergence of a finite test excluding *all* other roots.

For passage back to the original $`W`$ test, restrict successful $`Y`$ witnesses to $`x_v\ge1/L`$ with $`L`$ fixed. The cost is at most $`2\#\{v\in Y:x_v<1/L\}/N`$. Any obstruction to a remaining success from a deleted $`H^0`$ label must now be a root in $`W`$ with $`|s|\le L`$. The expected number of such roots per deleted label is at most $`2LdK/N`$, by counting centers at denominator $`dh`$. This bound does not involve the compact ranges chosen at tolerance $`\epsilon`$. Restoring other $`Y`$ labels cannot remove success. First let $`\epsilon`$ tend to zero, then take $`L`$ large by tightness. Since this applies on further subsequences of any allegedly violating subsequence, it proves (7).

## 3. A bound using the original winner

The expected number of residual clusters giving an ordinary hit in the limit is at most $`\liminf_N M_V(Y)`$. To see this, first count $`Y`$ hits on a fixed compact speed range avoiding the finite $`W`$ above. Their distinct-center means pass to the limit by [compact grouping](../poisson-observers/process.md#3-passage-to-the-limit). At a counted center whose original winner is in $`Y`$, its counted length is bounded by the winning length. The remaining lengths have the following bounds.

* Winners in $`H^-`$ can account for $`o(1)`$ since their speeds are at most $`\max H^-=o(\min Y)`$. Each counted length is at most this speed ratio times the corresponding winning length.
* A winner in $`H^0`$ with speed in $`[A/K,KA]`$ is impossible, since its integral coordinate would lie in $`W`$. The other winners in $`H^0`$ cost at most twice their number divided by $`N`$.
* Winners in $`H^+`$ are impossible by the speed ordering.

These assertions are for the lists of §1, whose $`M_V(Y)`$ changed by $`o(1)`$. The residual test is a restriction of every limiting $`W`$ test. Let $`K`$ increase by tightness of $`H^0`$ and exhaust the counted $`Y`$ speed ranges. This proves the upper bound in (4).
