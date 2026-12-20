# Coding on compact orbits

[Positive entropy](positive.md) · [The second action](second.md)

Use the [split law and its allowed restrictions](frames.md#3-disjoint-pairs). Let $`T=A`$ or $`B`$ and let $`U_+`$ denote its expanding group $`W`$ or $`V_+`$, respectively. In $`U_+`$ use $`U_0`$ consisting of integral shear entries. This is compact open. Let $`\pi x`$ record the base and the orbit $`xU_0`$. This quotient by a compact group is a standard Borel space with its usual quotient topology. Write $`\mathcal P=\sigma(\pi)`$, and $`T\mathcal P`$ for the images of its sets.

The shear actions are free. In each branch the conjugation of relative displacements under $`T`$ expands $`U_0`$ by bounded index, so $`T\mathcal P\subset\mathcal P`$ with refinements of bounded cardinality. Also $`\bigvee_{n\ge0}T^{-n}\mathcal P`$ generates all point information, since its compact orbits shrink to the point.

## 1. A relative entropy criterion

**Lemma 2.** Let $`\mathcal C`$ be a countably generated invariant factor containing the base. If $`x`$ is almost surely determined by $`\mathcal C`$ together with $`\pi x`$, then $`h(T\mid\mathcal C)=0`$.

We give the coding argument. Use a standard metric model for the factor with code $`c(x)`$. Fix a finite observable with alphabet size $`b`$ and $`0<\xi<1/16`$. On a compact set $`K_0`$ of mass $`>1-\xi`$ we can take this observable and $`c`$ continuous, and $`(\pi,c)`$ injective, by the hypothesis and Lusin's theorem.

At the finite places take the compact open subgroup $`J_m`$ obtained by imposing membership in $`U_0`$ modulo $`\ell^m`$ at every selected prime $`\ell`$, with the identity condition at inactive primes. Write $`C_a(h)=a^{-1}h a`$ for conjugation at a branch of $`T`$. For each branch,

```math
C_a(J_m)\subset C_a(U_0) J_m
```

for $`m`$ large. Indeed in each active matrix one can first take out its expanding shear on the left and leave a block triangular matrix congruent to the identity modulo $`\ell^m`$ in the nonexpanding parabolic. For instance at the upper-right shear use the invertible lower-right block to eliminate the upper-right entries by row operations. The remaining triangular factor stays in that congruence group. Thus $`C_a(J_m)`$ is covered by at most $`D_0`$ left cosets of $`J_m`$, with $`D_0`$ independent of $`m,\xi`$.

For large enough $`m`$ and a sufficiently small real tolerance, two points of $`K_0`$ in the same factor fiber, with relative right displacement in $`J_m`$ and within the real tolerance of the identity, give the same observable. Moreover the finite relative displacement stays in $`J_m`$ upon applying $`C_a`$. To see both uniform assertions suppose a sequence with $`m\to\infty`$ and tolerance tending to zero fails them. Pass to limits on the compact set and in the compact finite groups. The limiting displacement belongs to $`U_0`$. Hence the limits have the same $`\pi`$ and $`c`$, so are equal. The displacement is the identity by freeness. Now the observable agrees eventually by continuity, and the shear factor in the preceding block elimination tends to identity. Its conjugate belongs to $`U_0`$ eventually for every one of the finitely many branches. The other factor stays congruent to identity as proved above. This gives the contradiction.

Consider length $`n`$ forward words in a fixed $`\mathcal C`$ fiber. All branch choices agree because the base is given. We work on conull invariant sets where common codes stay common. Initially, apart from mass $`\xi`$, take a fixed finite cover by cells in which pairwise displacements satisfy the finite and real requirements, using common local lifts. Such a cover exists by compact exhaustion. Group by initial cell and by the set of times outside $`K_0`$. At good times the preceding paragraph gives a common symbol in each group and preserves the requirements at the next time. At bad times split by symbol and into at most $`D_0`$ further groups using the left cosets, so the finite requirements again hold within groups. Indeed one transports the chosen lifts by the same successive right matrices, takes all displacements from one of them and groups by coset. Real relative matrices remain unchanged since the real action is identity.

Except for mass at most $`\sqrt\xi`$, at most $`n\sqrt\xi`$ times are bad by stationarity and Markov's inequality. Thus the number of possible words of positive conditional probability on the retained set in any typical fiber is at most

```math
O(1)\sum_{j\le n\sqrt\xi} \binom nj (bD_0)^j.
```

One can take one representative for each such word in the fiber when counting, so measurability of the intermediate groupings is unnecessary. The omitted mass costs at most $`(\xi+\sqrt\xi)n\log b`$ in conditional entropy, with one extra binary choice. Taking the entropy rate and sending $`\xi`$ to zero proves Lemma 2.

For $`T=A`$ and $`U_0=W_0`$ the consequence is

```math
\alpha=H(\mathcal P\mid A\mathcal P)>0,\qquad
H(\mathcal P\mid A^n\mathcal P)=n\alpha. \tag{11}
```

These are entropies of finite refinements. The equality follows by the chain rule. If $`\alpha=0`$, then $`\mathcal P`$ agrees with $`A\mathcal P`$ modulo null sets, hence by iteration generates all information. Lemma 2 with just the base gives zero entropy since the base is a circle rotation with the other coordinates fixed. This contradicts [positive entropy](positive.md#4-stabilization-of-the-line).

## 2. Conditional measures along the other expanding group

Use $`V_+`$ for the group at the second pair, with unit ball $`V_0`$. Take an increasing exhaustion $`V_k`$ by compact open product balls, starting with $`V_0`$. For each $`k`$ disintegrate over $`xV_k`$ with the base. Write this conditional probability in the coordinates of $`V_k`$ based at $`x`$. Divide by its mass on $`V_0`$, positive almost surely because the smaller orbits give a finite refinement. The resulting measures agree on smaller balls by successive conditioning. They define a Radon measure $`\nu_x`$ on $`V_+`$, normalized by $`\nu_x(V_0)=1`$. This is a measurable construction by freeness and compact disintegration.

Within a common $`V_k`$ orbit, on a conull subset for its conditional measure, changing the point from $`x`$ to $`xv`$ translates $`\nu_x`$ by $`-v`$ and renormalizes. This follows in every larger ball from the common conditional probabilities, simultaneously by countability. Also each generator transforms $`\nu_x`$ by conjugating displacements and renormalizing. Indeed the branches are fixed on each orbit by the base. The construction works with all images and preimages of the balls at the countably many branch products, since any two exhaustions agree by compatibility within a common larger ball. In particular $`\nu_{Ax}=\nu_x`$.

Let $`I_x`$ be the closed subgroup of translations preserving $`\nu_x`$ up to a positive scalar. The scalar has to be one, since the integer multiples of any element remain in a compact subgroup and translation acts continuously on Radon measures. The subgroup is measurable as a closed set. For instance one can test intersection with compact balls by minimizing a metric distance of the translated measure from the original over that ball. It splits into the two local subgroups by approximating the two coordinate projections by integer multiples using the Chinese remainder theorem. Each local subgroup is a closed $`\mathbb Z_\ell`$-module by continuity.

Under $`B`$ the two local subgroups transform by expanding scalar powers. Iterating, their increasing union is their product of local vector spans, since those powers are unbounded at both primes. The spans are unchanged. Therefore $`I_x`$ already equals the product of these spans almost surely. Indeed the closed subgroups converge to this product in the topology of closed subgroups and have unchanged distribution jointly with the spans. It follows that $`I_x`$ is invariant under all generators, and as above it is constant on each $`V_k`$ orbit up to conditional null sets.
