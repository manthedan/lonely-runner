# The recurring process

[Main statements](README.md) · [Carrier lemma](carriers.md) · [Remote history](remote.md)

## 1. Conditional product on the extension

Use the entire extension to $`G`$ from [the setting](README.md#1-the-two-actions). Take $`B`$ to be the conditional law of this process given the real Kronecker factor, thus a standard Borel observation generating that factor. Write $`\Pi_f`$ for the Pinsker factor of the full process for **unit shifts in real time**. All fixed translations preserve this field by commutation. We will use naturality of projections. For an observation belonging to a factor, its conditional expectation given the Kronecker field is the same as given the factor's own Kronecker field. This follows from [the real spectral projection](../prime-peaks/prediction.md#1-the-factor). The same statement holds for Pinsker fields by [the entropy projection lemma](../prime-entropy/entropy.md#4-projection-of-the-pinsker-field). For standard Borel observations we can apply each statement to the full conditional law, by a countable determining family.

The information $`B`$ has zero unit-shift entropy. Here is a direct check. On each real ergodic component a bounded Kronecker observable has precompact real translation orbit in $`L^2`$ by approximation with finite sums of eigenfunctions. For a finite partition of $`B`$ apply this to the indicator vector. Given an error tolerance, each integer translate is approximated in probability within that tolerance by one of a fixed finite list of translates on that component. A word of length $`n`$ costs at most the entropy of this list plus $`n`$ times the binary error entropy and the cost of giving correct letters at errors. Divide by $`n`$ and decrease the tolerance.
Integrating the componentwise rates by dominated convergence gives zero rate conditional on the real component. The latter is fixed by the unit shift, hence conditioning on it leaves rates unchanged by [the information formula](../prime-entropy/entropy.md#2-information-and-replicas).

Let $`C_n`$ consist of atoms of mass at least $`1/n`$ of $`\mathbb E[Y\mid B]`$ on positions. By [atomic prediction](../prime-locality/recurrent.md#2-the-extended-process-and-its-factor), their union $`C`$ contains every actual $`Y`$ point almost surely and $`\mathbb E[Z\mid B]`$ gives $`C`$ mass zero. The $`C_n`$ are covariant simple carriers of finite intensity on $`G`$. Give each site the mark $`M_a`$ in [Theorem 3](README.md#2-the-source-of-the-entropy), including possible absence. By [Lemma 1](carriers.md#1-the-conditional-laws) the laws $`P`$ defined by (3), together with $`B`$, lie in $`\Pi_f`$. Indeed any finite observation has zero rate given $`B`$ and conditioning on $`B`$ leaves rates unchanged. The marks are conditionally independent given $`B,P`$.

Their joint law is unchanged by conditioning further on $`\Pi_f`$. Take the finite-entropy color word $`W`$ of [Lemma 1](carriers.md#2-entropy-in-residue-classes) in any of the finite-coordinate regions. Its entropy rate satisfies

```math
h(W)=h(W\mid B,P)=H(W_0\mid B,P)
  =h(W\mid\Pi_f)=H(W_0\mid\Pi_f,W_{<0}). \tag{6}
```

Here the second equality uses conditional independence and the other equalities use zero entropy and (4). Equality in conditioning gives the product law of the current word given $`\Pi_f`$ and all preceding words. Iterate and exhaust regions, levels and finite color partitions.

## 2. Restriction and the entropy formula

Restrict to $`\mathbb R\times K`$. The candidates and the conditional product statement for this region are the same statements for its own Kronecker and Pinsker fields, by naturality. More explicitly, the conditional first intensity of $`Y`$ restricted to this region is computed on its Kronecker field, so the enumeration can use that field. Similarly the conditional law of the restriction given $`\Pi_f`$ is computed on its Pinsker field. These are assertions about kernels of the entire marked configuration, hence may include evaluation at sites known to the conditioning field. Moreover both fields can be taken from the restriction of $`Y`$ itself when computing its own kernels.

To remove the common Haar translation, use the stationary joining of original and translated configurations with the translating element. In it the two assertions for the translated restriction still hold by naturality. The translating element is fixed under real translations, so it belongs to both fields. Undo the translation in the conditional measures and use naturality again. This proves the candidate and mark assertions of Theorem 3 on the original process, including measurability of the candidates and their conditional laws given $`\Pi(Y)`$.

In the ordinary region choose $`C_n`$ and the $`n`$th finite color alphabet from an increasing generating sequence including absence. Put

```math
e_n=\mathbb E\sum_{a\in C_n\cap D}
H(P_a^{(n)}), \tag{7}
```

with $`P_a^{(n)}`$ the corresponding color law and $`D=[0,1)\times K`$. This number is the same in the full extension and the original process by the kernel identifications above.
The finite-entropy word of colors in $`D`$ has rate $`e_n`$ given $`\Pi(Y)`$, hence also unconditionally. Its translates belong to the $`Y`$ observations and all the words together with $`\Pi(Y)`$ generate $`Y`$. They are increasing in information with $`n`$ when $`\Pi(Y)`$ is known. By [finite-partition approximation](../prime-entropy/entropy.md#1-rates), joining a zero entropy factor being free, $`h(Y)=\lim_n e_n`$. Monotone convergence gives the entropy formula in (2).

## 3. Comparing with the pole action

First $`h_p(Y_p)\ge e_n`$ for each $`n`$. Use the word on $`C_n\cap D`$ in the full extension. The translates $`D+t`$, $`t\in L_p`$, partition $`G_p`$. In fact every $`p`$-adic coordinate determines $`t`$ modulo $`\mathbb Z`$ by membership in $`t+\mathbb Z_p`$ and the real unit interval determines its remaining integer part. For finite $`F\subset L_p`$ the entropy of the translated words given $`\Pi_f`$ is therefore exactly $`|F|e_n`$, by (6) and stationarity.

The word $`W_0`$ is known from $`Y_p`$ and $`\Pi_f`$. For any $`\epsilon>0`$ choose a finite observation $`Q`$ of $`Y_p`$ such that $`H(W_0\mid Q,\Pi_f)<\epsilon`$ by finite entropy and conditional approximation. Thus

```math
|F|e_n\le H(Q_F)+|F|\epsilon.
```

Taking rates then decreasing $`\epsilon`$ proves the bound. This argument requires no pole entropy bound on $`\Pi_f`$.
Conversely the pole entropy of **any** of our extended lists is at most the ordinary entropy of its restriction to $`\mathbb R\times K`$. Use increasing finite observations of its restriction to $`D`$, counting points in real bins, finite residues and finite extra mark cells, truncating counts at increasing cutoffs. Use complete partitions into all residues for each modulus. Their $`L_p`$ translates generate the whole list. For any one observation, its pole rate is bounded by the rate for the integer subgroup by the [infimum formula](../prime-entropy/entropy.md#1-rates). The subgroup includes $`p`$-adic shifts by the same integers, which merely permute the finite residue cells separately at each step. Thus its word entropies agree exactly with those for ordinary real unit shifts. Finally a common independent finite-coordinate translation leaves the ordinary entropy unchanged, since adjoining its value costs zero rate in either direction.

This proves (1) by §2 and by $`Y_p`$ being a factor of $`X_p`$, which follows from consistency of the selection on the increasing regions. The minimizing-law assertion follows from [zero pole entropy](../prime-pole/README.md#3-a-covering-selection).

## 4. First intensity of the other points

Return to the full extension. Apply the [attached variables theorem](../prime-locality/marks.md#1-hypotheses) to $`X`$, with background $`B,P`$ and marks $`M_a`$ on $`C_n`$. The hypotheses on the actions and conditional product hold by Lemma 1. For each restriction to an extra mark set, $`X`$ has the squared $`L^2`$ variance bound by the product pair law. Also $`C_n`$ has finite local second moments since its count on a compact set is at most $`n`$ times the conditional expectation of the $`Y`$ count given $`B`$. This gives the required mixed moments by Cauchy–Schwarz.
The two conditional intensities in that theorem agree off $`C_n`$. Restrict both to the complement of the whole $`B`$-known set $`C`$. There $`X`$ coincides with $`Z`$, and $`Z`$ has no points on $`C`$ by §1. Exhaust $`n`$ and apply martingale convergence. We obtain

```math
\mathbb E[Z\mid B,P,Y]=\mathbb E[Z\mid B,P]. \tag{8}
```

On a stationary extension adjoining the translating element of §2 we may retain (8), now including that element on both sides of the conditioning. Indeed, take the joining independent over the translated ordinary configuration. The conditional law of the translating element given this configuration is invariant under the real flow, by its being fixed, so that law is already known to $`B`$. Thus adjoining the element leaves both intensities unchanged.

The right hand side, restricted back to the ordinary region and translated back with this element, is measurable on a zero-entropy factor for the unit shift. The original $`Y`$ is measurable on the enlarged left hand conditioning field. Consequently $`\mathbb E[Z\mid Y]`$ on the original region is the conditional expectation of that zero-entropy observation given $`Y`$. This belongs to $`\Pi(Y)`$ by [the projection lemma](../prime-entropy/entropy.md#2-information-and-replicas), applied first after truncating the intensity observation, then taking integrable limits. This proves (2).
