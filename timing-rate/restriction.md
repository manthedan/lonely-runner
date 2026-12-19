# Restricting the natural classification to a set of classes

[Statement and proof index](README.md)

Use the original process $`X`$ in [the proof of the arithmetic theorem](arithmetic.md#3-passing-to-clocks). Write $`S,P`$ for the actual points at, and off, the time atoms of its natural compensator. The labels retain all index classes. Here the filtration does not use other clocks. We establish two facts.

* For any deterministic measurable set $`D`$ of profiles in a single class at $`p`$, the same classification on $`X_D`$ in its natural filtration agrees almost surely at actual points with restricting $`S,P`$ to $`D`$.
* If $`X`$ has a point almost surely in a fixed finite-intensity window, so does $`S`$.

## 1. A Poisson completion on the chosen set

Write $`S_D,P_D`$ for the classification made on $`X_D`$ alone. The class at $`p`$ containing all of $`D`$ will be denoted by $`j`$. The [diffuse compensator argument](../profile-clocks/diffuse.md) applies to $`X_D`$ alone, with the natural filtration. Its hypotheses concern the raw intensity, exact pairs, real shifts and simultaneous positive rational dilations. Thus $`P_D`$ has predictable intensity measure $`\nu_D=\mathbb E[P_D\mid\mathcal I_D]`$ with $`\mathcal I_D`$ the real-shift invariant field of $`X_D`$. It is diffuse in time, depends on this initial field only and is bounded above by the deterministic intensity measure $`\eta_D`$ of $`X_D`$. Conditional on $`\mathcal I_D`$, $`P_D`$ is Poisson with this intensity.

As there, add a conditionally Poisson process $`P'_D`$ of intensity $`\eta_D-\nu_D`$ with independent randomness given all the original observations. Then $`Z_D=P_D+P'_D`$ is marginally Poisson of intensity $`\eta_D`$. The symmetries of $`X_D`$ together with other observations transport this classification and addition whenever they act on $`X_D`$ by a dilation, a shear or the identity. This follows by uniqueness of the natural compensator and the conditional law used in the addition.

## 2. Independence of the addition from the other observations

By [the shared-shear theorem](../shared-shear/README.md#1-independence-from-a-common-shear), $`Z_D`$ is independent of the joint observation of $`S_D`$, the remaining points of class $`j`$ and all higher classes. Indeed the shear at $`j`$ acts on $`Z_D`$ and on class $`j`$ observations, fixing higher classes. No point of $`Z_D`$ shares its $`\lambda_p`$ with any of the indicated points in class $`j`$. This follows by the exact factorial law for actual points, and by independence of the added points given the original observations, their countable actual locations and $`\eta_D-\nu_D\le\eta_D`$.

This independence includes all lower classes as well by [the ordered ranges theorem](../poisson-separation/layers.md#1-the-process-statement). One can add any finite set of lower classes in descending order. At each step the shear on the next class fixes $`X_D`$ and all observations already present in the joint law, and hence preserves the joint law with $`Z_D`$ added. Take the already present observation other than $`Z_D`$ as the additional factor independent of it. If needed, first restrict the lower observation to roots with $`\nu_p(u_p)\ge-k`$, using the integral tag $`p^k u_p`$ and its rescaled coordinate. These projections exhaust it as in [the class induction](../profile-clocks/independence.md#2-combining-the-classes). Exhaust all finite sets of lower classes. We have proved

```math
Z_D\ \perp\ (S_D,X-X_D).
```

The independence holds jointly with the invariant field $`\mathcal I`$ of the full observation $`X`$ as well, by [the real-shift averaging argument](../profile-clocks/independence.md#3-removing-the-addition). The field contains $`\mathcal I_D`$, so dividing by the positive conditional Laplace functional of $`P'_D`$ gives

```math
\mathcal L(P_D\mid S_D,X-X_D,\mathcal I)
  =\operatorname{Poisson}(\nu_D). \tag{9}
```

Here the right side is the Poisson point-process law at the indicated intensity.

## 3. Classification and coverage

By (9), $`P_D`$ has compensator $`\nu_D`$ even in the entire original filtration. Indeed the latter field through a given time is generated up to augmentation by the past of $`P_D,S_D,X-X_D`$, since the classification on $`D`$ is adapted there. Given the last two processes and the invariant field, the increments of $`P_D`$ are conditionally independent and the intensity is known in every past. Testing on elementary predictable intervals and delaying their left endpoints first for the augmentation proves the assertion. Consequently $`P_D`$ has no actual points at time atoms of the full compensator, by diffuseness and predictability of this countable set. Conversely the $`S_D`$ points occur at time atoms in the smaller filtration. This countable graph is predictable also in the full filtration, so by compensation no point on it can occur where the full compensator gives the time zero mass. This proves the first fact.

Now take $`D`$ successively equal to each whole class at $`p`$. For each such class (9) implies the same conditional Poisson law given all of $`S`$, all the other $`P`$ classes and $`\mathcal I`$. Indeed the first fact shows that the other classifications are measurable in the corresponding other observations. Iterating conditional Laplace functionals on any finite family of classes gives the product of their Poisson laws conditionally on $`(S,\mathcal I)`$. Exhaust the countable family. The total intensity $`\sum_D\nu_D`$ is at most $`\sum_D\eta_D=\eta`$. Thus conditional on $`(S,\mathcal I)`$ the process $`P`$ misses any deterministic finite-intensity window with strictly positive probability. This proves the second fact.
