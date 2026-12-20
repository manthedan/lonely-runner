# The smallest singular set

[Result](README.md) · [One further coordinate](tests.md)

## 1. The singular events

Use the [setting of the theorem](README.md#1-result). All identities of events are understood up to joint pair null sets, simultaneously for countably many choices.

For a finite set $`S\subseteq I`$ write $`B_S`$ for the event that $`\Phi_S`$ belongs to a measurable Haar-null carrier of the singular part of its law conditional on $`z`$. In particular $`B_\emptyset`$ is empty. Such events can be chosen by the usual Lebesgue decomposition relative to product Haar in the fibers, using the measurable bases in each component. They are respected by all changes (4) of [the transport argument](tests.md#1-transport-with-additional-observations). They are increasing in $`S`$, since pulling a Haar-null set back by a projection gives a Haar-null set.

For $`i\notin C`$ with $`C`$ finite,

```math
B_{C\cup\{i\}}=B_C\cup E(i\mid C). \tag{7}
```

Indeed both events on the right sit on Haar-null sets for $`C\cup\{i\}`$, the second by integrating null sections. Choose empty sections on exceptional conditioning data. Off their union the marginal on $`C`$ is absolutely continuous, and the additional coordinate has an absolutely continuous kernel, so the restricted joint measure is absolutely continuous as well. Moreover, (7) is disjoint by [Lemma 3](tests.md#3-two-tests). To see this, order $`C`$ first and apply (7) successively. Any singular step in this list excludes $`E(i\mid C)`$.

For finite $`S,T`$ we obtain

```math
B_S\cap B_T=B_{S\cap T}. \tag{8}
```

In both lists order $`S\cap T`$ first. If both events on the left occur without $`B_{S\cap T}`$, there must be a singular step in each of the disjoint tails. This contradicts Lemma 3 since neither of these last two steps uses the other's coordinate.

## 2. The restricted laws

On the union of the $`B_S`$ there is exactly one smallest nonempty finite $`S`$ for which $`B_S`$ occurs. Indeed choose one of least cardinality and apply (8) with every other set. Write

```math
L_S=B_S\setminus\bigcup_{J\subsetneq S} B_J
```

for this event. It is determined by $`(z,\Phi_S)`$ and respected by the changes. Write $`\tau_{S,z}`$ for the marginal on $`S`$ of $`\mu_z`$ restricted to $`L_S`$.

We use an immediate consequence of [Lemma 1](tests.md#1-transport-with-additional-observations). On any transported restriction whose conditional marginal on a finite set $`J`$ is absolutely continuous over $`m_J`$, this marginal equals product Haar times the mass of the restriction conditional on $`z`$. Indeed after normalizing where the mass is positive, take successive coordinates in $`J`$. Their conditional laws given $`z`$ and earlier coordinates are absolutely continuous by Fubini applied to the joint density. Each is Haar by Lemma 1, proving the assertion.

The measure $`\tau_{S,z}`$ is singular. On every proper subset of $`S`$ its projection is absolutely continuous since the corresponding $`B_J`$ fails. The preceding consequence gives the asserted product Haar projection. To add any finite set of coordinates from outside $`S`$, order $`S`$ first. Each subsequent singular step is excluded by Lemma 3. As $`L_S`$ is already determined before these further steps, their conditional kernels there are unchanged by the restriction. They are Haar by Lemma 1, hence the full conditional measure on $`L_S`$ is $`\tau_{S,z}\otimes m_{I\setminus S}`$.

On the complement of the union of the $`B_S`$ every finite marginal is absolutely continuous and the restriction is transported. It therefore gives product Haar times its mass by the same consequence and determination by finite marginals. This proves (1) even for countably many indices.

## 3. Uniqueness

In any decomposition (1) the summand indexed by $`S\ne\emptyset`$ projects to a singular measure on every finite $`J`$ containing $`S`$ and to a multiple of Haar on every other finite $`J`$. Thus it gives full mass to $`L_S`$ and zero mass to all the other pieces of the partition, using that it is dominated by $`\mu_z`$. Product Haar gives zero mass to every $`B_J`$. This identifies each summand with the corresponding restriction and proves uniqueness.
