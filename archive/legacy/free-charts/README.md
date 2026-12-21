# Recurrence under measurable changes of coordinates

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

A displacement that recurs in one set of coordinates can disappear when the coordinates change. We allow random invertible measure-preserving changes on the line or on the finite adèles, subject to symmetry of their joint law with the configuration. All their recurrence lists together can be removed in the [replacement theorem](../joint-removal/README.md#2-results). The maps can have unbounded distortion and can depend on the entire configuration.

## 1. Charts

Write $`F=\mathbb A_f`$, $`K=\widehat{\mathbb Z}`$ and $`G=\mathbb R\times F`$, with $`[0,1]\times K`$ of Haar volume one. Use a process $`X`$ on $`G`$, with marks in a standard Borel space, invariant under subtraction of translations $`T_g`$ and simultaneous positive rational dilations $`D_d`$. Assume intensity $`\mu=dg\,\alpha(dx)`$ for a finite positive mark measure $`\alpha`$ and ordered factorial pair intensity $`\mu^{\otimes2}`$.

Take $`U=\mathbb R`$ or $`F`$. A chart $`J`$ is a measure space automorphism of $`U`$ with Haar measure, taken modulo null sets. Call a joint law **admissible** if it is invariant under the following operations, acting as usual on the process.

* A translation in the other variable leaves $`J`$ unchanged.
* Subtracting $`a\in U`$ replaces $`J`$ by $`z\mapsto J(z+a)-J(a)`$. Require this for Haar almost every $`a`$.
* Dilation by $`d`$ replaces $`J`$ by $`z\mapsto dJ(z/d)`$.

Allow countable families with joint invariance, using the same operations separately. The translation rule at almost every argument is independent of versions. [Reanchoring](origins.md) details the measurable setting. For a single chart let $`X^J`$ have the changed coordinate $`J`$ at each point, retaining all marks and the other coordinate. We use the [real and finite lists](../four-cosets/README.md#1-result) $`Y_R,Y_F`$ of points with a recurring displacement in the corresponding translation component. Use $`Y_R`$ on the output of a real chart and $`Y_F`$ on the output of a finite chart. Pull each list back to points of $`X`$.

## 2. Conclusions

**Theorem 1.** In any admissible law the following hold.

1. Almost surely a finite chart acts separately at each prime, modulo null sets. For almost every pair $`a,b\in F`$, the ratio $`(J(b)-J(a))/(b-a)`$ is an idèle. In particular, the displacement changes valuation at only finitely many primes.
2. Given all the charts, the original first and factorial pair intensities remain $`\mu,\mu^{\otimes2}`$. In particular evaluating any chart on the points is unambiguous almost surely. Each $`X^J`$ again has the same symmetries and intensities as $`X`$.
3. There is a largest list $`Y`$ on $`X`$ obtained by taking a union of pulled-back lists in a countable admissible family. It is measurable on $`X`$ and equivariant, and contains the list of every admissible chart in its joint law, almost surely. The two identity charts and all the [residue tree charts](../tree-charts/README.md#1-charts) qualify.

**Theorem 2.** All three conclusions of [Joint Removal](../joint-removal/README.md#2-results) hold with this $`Y`$ in place of the previous union. Thus the replacement laws can be taken to have **no recurrence in either coordinate in any admissible chart**. In particular, for a cover by intervals of finite mean, the total length per unit time from points outside $`Y`$ exceeds $`1.504`$ almost surely, using the rate on the affine-invariant field. For a $`k`$-fold cover by jointly Borel sets of finite mean, their corresponding weight exceeds $`k+1/4`$. The covering condition uses the original coordinates only.

The enlargement can be strict even at one prime. In the [examples with missing levels](../split-charts/README.md#2-examples) the original real list and all the lists from tree charts are empty, while an admissible map at the prime two recovers every point. Those examples do not give covers.

We keep the pair tests on the original points throughout. The changed coordinates bound the chance of seeing specified points in a fixed box. Existence of a stationary cover of mean two remains open.

## 3. Proof

1. [Locality](locality.md) recovers the separate prime coordinates from dilation ergodicity. [Conditional moments](moments.md) proves the two exact moment identities by changes at large primes and a broad average in the unobserved places.
2. [Reanchoring](origins.md) gives the new actions and the largest list. [Averaging](averaging.md) compares a finite phase in the changed coordinates to observations in the original system.
3. [Several real lists](frames.md) explains how to use the lattice theorem with different real charts and with the finite charts. [Suppressing points](transfer.md) compares windows under the changes of coordinates and proves Theorem 2.

## 4. Checks

See the [finite checks](checks.md) for the scope of the arithmetic diagnostics.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
