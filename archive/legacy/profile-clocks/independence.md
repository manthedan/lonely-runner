# Independence and coverage by listed points

[Statement and proof index](README.md)

## 1. A single valuation class

Keep $`S,P,\nu,P',Z`$ of [the diffuse part](diffuse.md). We show that given the invariant field $`\mathcal I`$, $`P`$ is independent of $`S`$ and has its original conditional Poisson law. The proof uses one prime, taken to be $`2`$.

Write subscripts $`j`$ for restriction to index $`j\in J_2`$. For each class $`j`$, the joint law on this class and any set of higher classes is invariant under the common shear on class $`j`$, with all higher processes fixed, simultaneously for $`S`$ and $`Z`$.

To verify this, first restrict $`X`$ and $`A`$ to one class. The restriction of $`A`$ compensates that of $`X`$ in $`\mathcal G_t`$ by testing on the deterministic class of marks. The clock translation at $`j`$ therefore transports the restricted compensator, acting by the shear on class $`j`$ and trivially on each higher class. This uses [the clock actions](clocks.md#2-actions-on-the-observations), preservation of the filtration and uniqueness. The classification into $`P`$ and $`S`$ at actual points in one class can be made using **only its own restricted time atoms** in this same filtration. In fact an actual point in that class at a time atom of a different class with zero time mass in its own class has expected count zero by compensation on this countable predictable set. Take a countable union over classes and exhaust the time and mark windows. Thus the colors transport on the indicated processes.

The diffuse part restricted to a class is also the diffuse part of the restricted compensator, since removing a countable set does not affect a diffuse measure. Hence $`\nu`$ transforms in the same way. The corresponding restrictions of $`\eta`$ are invariant under these transformations. Since the added $`P'`$ is conditionally Poisson with intensity $`\eta-\nu`$, the asserted joint law holds for rational shears. For all parameters in $`\mathbb Q_2`$ use approximation on compact tag annuli as in [the clock argument](clocks.md#2-actions-on-the-observations). Real shifts and rational dilations act jointly on the whole construction by the same conditional-law argument.

## 2. Combining the classes

In each class $`j`$, almost surely no point of $`Z_j`$ has the same $`\lambda_2`$ as any point of $`S_j`$. For $`P_j`$ this follows because distinct actual points have distinct coordinates there by the exact pair law and the diffuse projection of $`\eta`$ on each finite window. For $`P'_j`$ condition on the observations and use $`\eta-\nu\le\eta`$ together with countability of the actual points.

Take a finite set of classes and work downwards in the order of [the valuation classes](classes.md#2-simultaneous-selection). Suppose the union $`Z_+`$ in the higher classes already considered is independent of the corresponding $`S_+`$, true initially for empty processes. For the next class $`j`$ we have the following two statements.

1. $`Z_j`$ is independent of $`(S_j,S_+,Z_+)`$ by [independence from a common shear](../shared-shear/README.md#1-independence-from-a-common-shear). The hypotheses hold by §1 and the absence of shared coordinates, taking the higher pair as the additional observation.
2. $`Z_+`$ is independent of $`(S_j,S_+)`$ by [the ordered ranges theorem](../poisson-separation/layers.md#1-the-process-statement). Use one lower process $`S_j`$ and the additional process $`F=S_+`$. The shear acts trivially on both higher processes and the required independence from $`F`$ is the induction hypothesis. To use the stated integral-tag version first keep in $`S_j`$ only roots with $`\nu_2(u_2)\ge -k`$, discarding empty marks. Use the nonzero integral tag $`2^k u_2`$ there, so the common coordinate is multiplied by $`2^{-k}`$. A shear with parameter $`c`$ for the new tag is the original shear with parameter $`2^k c`$. These projections exhaust $`S_j`$ with the original labels retained, so independence holds for it as well.

Together the two statements establish the induction on adding $`j`$. Exhausting the countable family of classes proves $`Z`$ independent of $`S`$.

## 3. Removing the addition

The Poisson process $`Z`$ is independent of $`(S,\mathcal I)`$ jointly. To see this take a centered bounded cylinder function $`f`$ of $`Z`$ using a bounded time window, a bounded function $`g`$ of $`S`$, and an invariant event $`E`$. By joint stationarity the expectation of $`\mathbf1_E f g`$ equals that with $`fg`$ replaced by its average over the first $`n`$ integer time translates. The latter average tends to zero in mean square. In fact using independence of $`Z`$ and $`S`$, the covariance of two such translates is zero once the two $`Z`$ windows are disjoint. Exhaustion of the observation windows and a monotone class argument give the asserted joint independence.

Thus for $`g\ge0`$ bounded on a finite-intensity window,

```math
\mathbb E[e^{-Z(g)}\mid S,\mathcal I]
  =\exp(-\eta(1-e^{-g})).
```

On the left replace the factor from $`P'`$ by its conditional Laplace functional given the observations, then take it outside the remaining conditional expectation by measurability of $`\nu`$ in $`\mathcal I`$. Dividing the positive factors gives

```math
\mathbb E[e^{-P(g)}\mid S,\mathcal I]
  =\exp(-\nu(1-e^{-g})).
```

This proves the claimed conditional independence.

In particular if $`X`$ has a point almost surely in a deterministic finite-intensity window, then $`S`$ has a point there almost surely. Indeed $`P`$ conditionally has positive probability of a miss. For the ordinary hit window we therefore have a hit on the countable predictable set of time atoms of $`A`$, the enlarged compensator, almost surely. The [detection statement](profiles.md#1-a-statement-for-the-limiting-observations) applies to this set.
