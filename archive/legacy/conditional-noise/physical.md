# The component that remains Poisson at the original clock

[Main results and proof index](README.md)

Work under the joint law of [the coupling](coupling.md). Use the usual augmentation of the natural filtration of $`X=X^0`$. Let $`S`$ consist of the actual points on the time atoms of its predictable compensator, and $`P=X-S`$. Write $`\nu`$ for the part of this compensator away from its time atoms. With $`\eta`$ the intensity of $`X`$, the [diffuse compensator calculation](../profile-clocks/diffuse.md#2-the-density-is-invariant-in-time) gives

```math
\nu\le\eta,\qquad \nu=\mathbb E[P\mid\mathcal I],
```

where $`\mathcal I`$ is the completed invariant field of $`X`$ for real translations. In particular $`\nu`$ itself is invariant in time and known from the original clock's past at every earlier cutoff. That calculation through the density and invariant field uses stationarity, the factorial measure and dilation symmetry. It applies to $`X`$ alone with its own filtration.

**Proposition 2.** The conditional law of $`P`$ given

```math
\big(S,\nu,\Xi,(A^\gamma)_{\gamma\in\Gamma}\big)
```

is the Poisson law of intensity $`\nu`$. In particular the active observations of [the clock decomposition](separation.md#1-active-and-inactive-classes) do not modify this conditional law.

## 1. A single class

Take finitely many clock names, a finite $`E`$ containing their supports and $`q\notin E`$ as in [the coupling](coupling.md#3-dilations-that-keep-a-finite-set-of-clock-names). Write $`X_j`$ for the original process at one class $`j`$ at $`q`$. It inherits the exact factorial measure, full dilation symmetry and shear symmetry at $`q`$ under its own law. Use its own natural filtration to define $`S_j,P_j,\nu_j`$ by the construction above. At this point these symbols refer to a separate compensator for that class.

By [the conditional Poisson and completion calculation](../profile-clocks/diffuse.md#3-adding-independent-points), $`P_j`$ is marginally conditionally Poisson given its real invariant field, with intensity $`\nu_j`$. With $`\eta_j`$ the intensity of $`X_j`$, add a process $`P'_j`$ having, conditional on the **whole** observation, Poisson law of intensity $`\eta_j-\nu_j`$. Use fresh randomness and put $`Z_j=P_j+P'_j`$. Then $`Z_j`$ is Poisson of deterministic intensity $`\eta_j`$ in its marginal law.

We claim that $`Z_j`$ is independent of the tuple

```math
\left(S_j,\ (X_i)_{i\ne j},\
(A^\gamma)_{\gamma\text{ selected}},\ \Xi,\ \nu_j\right).
\tag{8}
```

All the original processes and active restrictions here have the required joint invariance under real translations and permitted dilations. The additional variables $`\Xi,\nu_j`$ are fixed by real translations and have the induced dilation actions. The completion is compatible with the symmetries since the class's own compensator transforms in law by uniqueness. This applies also to the shear on class $`j`$, which transports $`X_j`$ by its ordinary shear and preserves the natural filtration. For a shear at a lower class in a marginal involving all higher ones, $`X_j`$ is fixed.

Apply [the common-shear tool](families.md#1-a-common-shear) to $`Z_j`$ against $`S_j`$ and the active clock restrictions in class $`j`$, with all higher processes of (8) fixed. Indeed almost surely $`P_j`$ shares no $`\lambda_q`$ with $`S_j`$ by the exact pair law and the diffuse coordinate under the intensity. Nor does it share one with the active processes by [the further-prime comparison](separation.md#3-no-common-normalized-coordinate-at-a-further-prime). The added $`P'_j`$ conditionally has no point at any of these countably many coordinates since its intensity is dominated by $`\eta_j`$. This gives the independence in (8) apart from the lower classes.

Now add the lower classes by [ordered separation](families.md#2-lower-classes-moving-together). At each lower class the original process and the active observations move together, with all higher ones fixed. Use $`S_j`$, the active class-$`j`$ observations and the higher processes as the indicated additional tuple $`F`$. Use $`(\Xi,\nu_j)`$ as $`J`$. These arguments may first be made on arbitrary finite sets of classes with their induced order and then exhausted, so no first or last class is assumed. This proves (8).

Using the conditional Laplace functional of $`P'_j`$ given the whole data in that of $`Z_j`$ given (8), the factor for $`P'_j`$ can be taken outside the remaining expectation since $`\nu_j`$ is included. Division gives

```math
\mathcal L(P_j\mid\text{tuple in (8)})
  =\operatorname{Pois}(\nu_j). \tag{9}
```

Use bounded nonnegative tests on windows of finite intensity, then a countable determining family.

## 2. Agreement with the original classification

In the natural filtration of the full $`X`$, the process $`P_j`$ still has compensator $`\nu_j`$. It is adapted and this measure is predictable since both facts hold in the filtration of $`X_j`$. For the compensator identity, the past of $`X`$ is supplied by (8) and the past of $`P_j`$. Use (9) and independent increments to test against bounded multipliers from the raw past. For the right-continuous augmentation, with a multiplier available through $`t`$ test first on $`(t+1/n,b]`$, using versions of the multiplier at the raw cutoffs $`t+1/n`$ up to null sets. Then exhaust $`(t,b]`$ on finite mark sets. This proves the assertion by the predictable generating tests.

Thus no $`P_j`$ point is at any time atom of the compensator of $`X`$, since the set of these times is predictable with countable sections and $`\nu_j`$ has a diffuse time marginal. Conversely all $`S_j`$ points are at atoms of that full compensator. Indeed they lie on the predictable graph of time atoms of the compensator of $`X_j`$, a graph still predictable in the full filtration. Its part of zero atom mass for the full compensator contains almost surely no actual $`X`$ point by compensation. Exhaustions in time and marks justify these statements for the full countable graphs. We obtain

```math
P_j=P|_j,\qquad S_j=S|_j,\qquad \nu_j=\nu|_j \tag{10}
```

almost surely. For the last identity, the restriction of $`\nu`$ to class $`j`$ compensates $`P|_j`$, by predictable restriction, and we have just proved it also has compensator $`\nu_j`$.

## 3. Combining the classes

Set

```math
\mathcal D=\sigma(S,\nu,\Xi,(A^\gamma)_{\gamma\text{ selected}}).
```

By (10), for every $`j`$ the field generated by (8) contains $`\mathcal D`$ and all $`P_i`$ with $`i\ne j`$ up to completion. Indeed each other $`X_i`$ supplies its own $`S_i,P_i,\nu_i`$, and the original classes exhaust all points. Consequently (9) gives the conditional Poisson law of $`P_j`$ given $`\mathcal D`$ and all those $`P_i`$, with parameter measure $`\nu|_j`$ already known in $`\mathcal D`$. Iterating on finite products of Laplace tests and then exhausting the classes proves

```math
\mathcal L(P\mid\mathcal D)
  =\operatorname{Pois}(\nu).
```

The definitions of $`P,S,\nu`$ from $`X`$ and of the active restrictions are independent of the prime $`q`$ used for this proof. The identity therefore holds for every finite selection of clocks with a fresh prime available for each selection. By countability this proves Proposition 2.

The same facts show that the two classifications of $`X`$ agree whether using its original natural filtration or the past of all the clocks including $`\Xi`$. The data in Proposition 2 together with the past of $`P`$ give all clock histories by (6). Thus $`\nu`$ still compensates $`P`$ by the conditional Poisson identity and the raw-to-augmented argument of §2. Use the same predictable graphs to get the classification. In the application we will use directly the conditional law in Proposition 2.
