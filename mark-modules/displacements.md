# A displacement observed together with frequency

[Results](README.md) · [Averaging at sites](averaging.md)

Identify $`G`$ with its dual by the [ordinary and finite pairings](../prime-entropy/white.md#2-a-conditional-mean). For a real translation here we mean translation of the real coordinate alone, while “translations” without qualification allows the entire group $`G`$.

## 1. A positive operator measure

Let $`\mathcal H`$ be a separable complex Hilbert space with unitary action $`U`$ of the translations and positive rational dilations of $`G`$. Let $`I:L^2(G)\to\mathcal H`$ be bounded, intertwining their usual actions. We take $`U_q f(g)=f(g/q)`$ on $`L^2(G)`$ for dilation by $`q`$. This is unitary because a rational dilation preserves Haar volume.

Suppose $`A(L)`$ is a positive bounded operator measure on displacements $`d\in G`$. This means that on Borel sets $`L`$ the operators are positive, weakly countably additive, with $`\|A(G)\|<\infty`$. Assume that they vanish on Haar null sets, commute with translations and satisfy

```math
U_q A(L)U_q^{-1}=A(qL).
```

**Lemma 1.** We have $`A(G) I=0`$.

Consider $`T(L)=I^*A(L)I`$. It is positive, commutes with every translation and hence acts in Fourier coordinates by multiplication by a bounded nonnegative function. Indeed the translation characters there generate the Borel field, so the operator commutes with multiplication by indicators. Apply it to indicators of increasing finite-volume sets to obtain the multiplier.

The multipliers have versions $`\rho_\xi(L)`$ forming a measurable kernel of finite measures at frequency $`\xi`$. To see this, pair the operator measure $`T`$ with a countable dense rational space of continuous functions on the one-point compactification of $`G`$, including the constant one. The associated multipliers obey positivity and the uniform bound by $`\|T(G)\|`$ times the sup norm, simultaneously outside one null set. Extend continuously there and use representation of positive functionals by measures on the compactification. Integrating the measures against $`|\widehat f(\xi)|^2`$ for any $`f\in L^2(G)`$ gives the measure $`\langle T(\cdot)f,f\rangle`$ by equality on continuous tests. Thus there is no mass at infinity almost everywhere, and the multiplier formula holds for every Borel set. In particular, when $`\xi`$ is sampled with a bounded density on a finite-volume box, the displacement marginal from this kernel vanishes on Haar null sets. We do not require such absolute continuity for a fixed frequency.

## 2. The product

In Fourier coordinates $`U_q`$ acts by $`\widehat f(\xi)\mapsto\widehat f(q\xi)`$. The transformation rule therefore gives

```math
\rho_{q\xi}(L)=\rho_\xi(qL)
```

as a measure identity almost everywhere, simultaneously for all positive rational $`q`$ by a countable determining family. Thus the image of $`\rho_\xi`$ by the coordinatewise product $`d\mapsto z=\xi d`$ is unchanged on replacing $`\xi`$ by $`q\xi`$. By the [invariant function lemma](../prime-entropy/white.md#1-invariant-functions) this image is constant almost everywhere on each real half-space. This uses the lemma on a countable generating algebra, or first on the real and imaginary parts of continuous tests.

If the mass is positive on one such half-space, normalize on that half. Draw $`\xi`$ uniformly in a real unit interval in that half-line times $`K=\widehat{\mathbb Z}`$, then draw $`d`$ from the normalized kernel. Both $`\xi`$ and $`d`$ have marginal laws absolutely continuous with respect to Haar. For each of them the primes on which its coordinate is in $`p\mathbb Z_p`$ have finite reciprocal sum almost surely. Indeed on a Haar box with finite coordinates in $`n^{-1}K`$, the probability is $`1/p`$ for each $`p\nmid n`$. Exhaust by boxes and use $`\sum_p p^{-2}<\infty`$. The same finite sum property holds for their product $`z`$ since the two factors are integral at all but finitely many primes. This uses only the two marginal laws.

But $`z`$ is independent of $`\xi`$. Conditional on $`z`$, there are almost surely infinitely many primes where $`z_p`$ is a unit and $`\xi_p\in p\mathbb Z_p`$, by independence of the prime coordinates of $`\xi`$ and divergence of the remaining reciprocal sum. These force infinitely many nonintegral coordinates of $`d`$, a contradiction. Thus $`I^*A(G)I=0`$, and positivity proves Lemma 1.
