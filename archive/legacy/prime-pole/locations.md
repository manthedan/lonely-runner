# Conditional locations

[Results](README.md) · [Entropy cost](entropy.md)

Here we prove the second part of Theorem 2. The argument applies to any stationary selection carried to itself by the projections and by multiplication by $`p`$, satisfying the same entropy bound (2). In this chapter selections are measurable functions of the original process. Joint stationarity and the transport assertions hold for $`A`$ by [Scales §1](scales.md#1-projecting-around-a-point).

## 1. Conditional independence

Let $`\Pi`$ be the Pinsker factor of $`X`$ for $`L`$, the largest factor with zero entropy rate. Use the conditional intensity

```math
\Gamma=\mathbb E[A\mid\Pi]
```

including all the marks. It is a random locally finite measure on $`G\times K\times[a,b]`$. All conditional processes can be taken as regular conditional laws since we use standard Borel spaces and conditioning fields generated up to null sets by countably many events.

For every $`d`$ coprime to $`p`$, the restrictions of $`A`$ to different residues of $`\lambda\bmod d`$ are conditionally independent given $`\Pi`$. This is [the lane calculation](../prime-entropy/selections.md#3-information-between-lanes) applied with $`A`$ in place of $`C`$. To recall the argument, observe counts in $`D`$ at real mesh $`1/m`$, fixed $`p`$-adic resolution, labels modulo $`de`$ with $`e`$ coprime to $`p`$ and a fixed finite length partition. In any one residue the rate of this observation is $`1/d`$ times the rate for the full selection at mesh $`1/(dm)`$ with labels modulo $`e`$. This uses (1) and the transversal $`0,\ldots,d-1`$ for $`dL`$ in $`L`$. Thus the sum of rates minus the joint rate is at most the increment between meshes $`1/m`$ and $`1/(dm)`$ at label modulus $`e`$. A positive difference would persist upon each refinement $`m\mapsto dm`$ by monotonicity of mutual information, contradicting (2) by summation. Fixed additional resolutions cost only a bounded amount per tile, by coding one extra cell per point. Therefore the total information rate of these restrictions vanishes, and the stated independence follows by [the information lemma](../prime-entropy/entropy.md#2-information-and-replicas).

Also $`\Gamma`$ is stationary in $`G`$ and has the same transport laws as $`A`$. For translations and multiplication by $`p`$ this follows from preservation of $`\Pi`$ by conjugacy. For (1) it follows from [projection of the Pinsker field](../prime-entropy/entropy.md#4-projection-of-the-pinsker-field).
Indeed (1) intertwines the $`dL`$ action in the original process with the $`L`$ action in the image. The image of the selected process is the selection in the image of $`X`$, so conditioning each of its tests on $`\Pi`$ agrees with conditioning in that factor process on its own Pinsker field.

## 2. A finite measure of equal-label differences

Ignoring the lengths in $`\Gamma`$, define a measure $`J`$ on $`G`$ by

```math
J(F)=\mathbb E
\int 1_{\{g\in D,\ \lambda=\lambda'\}}
1_{\{g'-g\in F\}}\,
d\Gamma(g,\lambda)\,d\Gamma(g',\lambda').
```

It is finite. In fact under almost every conditional law all actual points have distinct labels almost surely. Hence for every label the mass of $`\Gamma`$ at it, even across all of $`G`$, is at most one. This follows for all labels together by fixing the conditional law first, then taking the expectation of the pointwise bound for any label. Thus $`J(G)\le c`$. Replacing $`D`$ by any bounded window multiplies the answer by its Haar volume by stationarity.

For any prime $`q\ne p`$ apply (1) with $`d=q`$ to $`\Gamma`$ and evaluate the same measure. The transformed result for each residue is $`J`$. The sum over residues is the integral above with $`g\in qD`$ and difference divided by $`q`$, since the equal labels belong to exactly one common residue. As $`|qD|=q`$, this gives

```math
J(F)=J(qF).
```

Dilation by $`p`$ similarly gives $`J(F)=J(pF)`$ directly by invariance and $`|pD|=1`$.
Consequently $`J`$ is supported at zero, since a finite measure on $`\mathbb R`$ or $`\mathbb Q_p`$ invariant under multiplication by $`p`$ is supported at zero, by disjoint translates of an annulus. In this one-prime setting the $`p`$ identity alone suffices.

It follows by countable exhaustion that almost surely $`\Gamma^{\otimes2}`$ gives no mass to pairs at different positions with equal labels. Conversely on pairs at different labels, the conditional second factorial measure of $`A`$ equals $`\Gamma^{\otimes2}`$. Indeed distinct labels eventually fall in distinct residues along a divisibility exhaustion, so apply §1 and take the increasing union. Thus this product measure gives no mass to different labels at a common time either, by simplicity of times. In particular every time atom is concentrated at a single $`(g,\lambda)`$.

## 3. Binomial choices and the diffuse part

The conditional factorial measures of $`A`$ at every order $`k`$ are exactly

```math
\Gamma^{\otimes k}
1_{\{\text{pairwise distinct times}\}}.
```

On tuples at distinct labels this follows as above by conditional independence. The actual factorial measures are supported on such tuples, and §2 gives the corresponding assertion for the stated product away from repeated times.

Consequently the conditional law consists of independent marked Bernoulli choices at the time atoms, and independently a Poisson process of the restriction $`\Gamma_0`$ off those atoms. Indeed these experiments give the stated factorial measures, with the total mass at each atom used as its probability and the normalized length measure there used for its length. The measures determine the law since in each bounded window the factorial moments are bounded by powers of the conditional first moment. This gives absolutely convergent generating function expansions on each finite subdivision.

It remains to show $`\Gamma_0=0`$. Write $`a_i`$ for its mass in real bin $`i`$ of $`D`$, for $`0\le i<m`$. Since $`\Gamma_0^{\otimes2}`$ puts no mass on equal times, we have

```math
\mathbb E a_i^2\le c^2/m^2
```

by the original product pair bound and the conditional factorial formula. Condition on $`\Pi`$ and all the Bernoulli outcomes in the word of translates used to compute entropy. The remaining counts are independent Poisson counts, giving

```math
\begin{aligned}
  h_A(m)&\ge\sum_i\mathbb E H(\mathrm{Poisson}(a_i))\\
  &\ge\sum_i\mathbb E[-a_i\log a_i]\\
  &\ge (\log m)\mathbb E\Gamma_0(D)-m\sum_i\mathbb E a_i^2
    \ \ge\ (\log m)\mathbb E\Gamma_0(D)-c^2.
\end{aligned}
```

The first step uses stationarity for the conditional intensities. The second follows from the Poisson mass formula, and the third uses $`\log u\le u`$ for $`u>0`$, with zero terms interpreted by continuity. By (2) the expected mass of $`\Gamma_0`$ in $`D`$ is zero, hence $`\Gamma_0`$ vanishes almost surely by tiling. This proves [Theorem 2](README.md#2-results).
