# Real stationarity and exact difference frequencies

[Statement and proof index](README.md)

Use the [process assumptions](README.md#1-the-process), initially without requiring coverage. Write $`T_t`$ for translation of the observation point to time $`t`$. Thus a point at $`s`$ moves to $`s-t`$, retaining its marks. Disintegrate the law over the ergodic components for this real flow, denoting a component by $`\omega`$. We use standard Borel spaces of locally finite marked configurations, and all assertions on components concern almost every component.

## 1. Pair measures in a component

Write $`c=\int\alpha(dx)`$ and $`K=\widehat{\mathbb Z}`$. In every component under consideration the first intensity is the original

```math
ds\,\alpha(dx)\,d\lambda.
```

Indeed the number in $`[0,T]`$ in any fixed mark set has variance equal to its mean by the product pair formula. Dividing by $`T`$ gives convergence in mean square to the original intensity of the mark set. Project onto the invariant sigma algebra and use real stationarity and a countable generating algebra.

At a point $`i`$ use the coordinate $`z_i=(s_i,\lambda_i)`$ in $`G=\mathbb R\times K`$. In the component let

```math
\gamma_\omega(E)=\frac1c\mathbb E_\omega
\sum_{i:s_i\in[0,1)}\sum_{j\ne i}1_{\{z_j-z_i\in E\}}.
```

This measure on displacements is locally finite by the original pair formula and countable exhaustion. Write

```math
a_\omega(h)=\gamma_\omega(\{h\}).
```

It lies in $`[0,1]`$ by simplicity of the real coordinates. This is the frequency per point of a particular displacement, with no condition on the other marks. One can also compute it by averaging over a long real interval by ergodicity for any fixed $`h`$ in the component. All the atoms in a component can be tested simultaneously, since there are only countably many. These definitions are measurable. In particular singleton masses can be obtained by decreasing balls, and the countable sets of atoms can be listed measurably by taking bounded windows and applying finite positive thresholds to the masses.

We use the component law viewed at a typical point, defined on functions of the configuration rooted at a point by summing over roots $`i`$ in $`[0,1)`$ and dividing the expectation by $`c`$. Move the root to time zero without changing its finite coordinate. Its coordinate $`\lambda_i`$ is Haar by the first intensity. Under this law $`a_\omega(h)`$ for $`h\ne0`$ is the probability of a point at displacement $`h`$.

Fix any bounded nonnegative weight $`w(x_i,x_j)`$ on the two speed labels, and any bounded continuous $`\phi`$ on $`[0,1]`$. By the product pair law there is a bounded measurable function $`F`$ on $`\mathbb R`$ with

```math
\int f(s)F(s)\,ds
  =\frac1c\mathbb E
\sum_{i:s_i\in[0,1)}\sum_{j\ne i}
f(s_j-s_i)\,w(x_i,x_j)\,\phi(a_\omega(z_j-z_i)). \tag{1}
```

Use bounded compactly supported tests. The component in this expression is the one attached to the sample. By reflection of the test or exchange of labels, positive and negative gaps can be treated separately.

**Frequency lemma.** $`F`$ is constant almost everywhere on the positive half-line, and likewise on the negative half-line. The same holds for the test $`\phi(a)=1_{\{a>0\}}`$.

## 2. Reading an atom after projection

Use a prime $`p`$ and the $`p`$ projections $`X\mapsto X_{p,r}`$ of the process assumptions. A projected real ergodic component is real ergodic because the map intertwines the flows with time scaled by $`p`$. For each fixed $`p,r`$ its distribution over input components gives the original ergodic decomposition, by the equality in law. These component identifications hold simultaneously for the countably many projections.

Write $`p\mid h`$ when the finite part of $`h`$ belongs to $`pK`$. For $`p\mid h`$ the projected atom frequency at $`h/p`$ in the projection indexed by $`r`$ is

```math
a_{\omega,p,r}(h)=
  \Pr_\omega^*\{\text{point at displacement }h
\mid \lambda_i\equiv r\bmod p\}, \tag{2}
```

using the typical point law just defined. Indeed roots of that residue occur at rate $`c/p`$ and the projection multiplies this rate by $`p`$. Both endpoints are retained, and the projected displacement determines the original displacement uniquely. Equivalently the full projected displacement measure pulls back to the restriction $`p\mid h`$ of the original one rooted conditionally on residue $`r`$. This measure identity holds on all Borel sets at once. In particular a nonatom cannot become an atom. Define the right side of (2) for every $`h\ne0`$, whether or not $`p\mid h`$.

For each fixed atom $`h`$, on the typical point space apply orthogonality to the indicator of its occurrence. Spaces of mean-zero functions of $`\lambda_i\bmod p`$ for different primes are orthogonal by the Haar law. Consequently

```math
\sum_p \frac1p\sum_{r\bmod p}
(a_{\omega,p,r}(h)-a_\omega(h))^2\le1. \tag{3}
```

For the original pairs with that displacement in the component the root residue distribution is proportional to $`a_{\omega,p,r}(h)`$. Thus the conditional expected absolute error in replacing the projected frequency by $`a_\omega(h)`$ tends to zero as $`p\to\infty`$ through primes dividing $`h`$. This follows from (3), $`a_{\omega,p,r}\le1`$ and division by the fixed positive $`a_\omega(h)`$. The assertion still holds with absolute errors multiplied by $`w`$, by its boundedness, or after applying $`\phi`$ to both frequencies, by uniform continuity.

## 3. Real rescaling

Let $`L(P)=\sum_{p\le P}1/p`$. In the full ordered pair measure on a bounded gap window,

```math
U_P(h)=\frac1{L(P)}\sum_{\substack{p\le P\\p\mid h}}1
  \longrightarrow1
```

in mean square and almost everywhere. Indeed the finite difference is Haar by the product pair law. Use independence, the variance bound and squeezing between cutoffs with reciprocal sum near successive squares.

Insert $`U_P`$ on the right of (1), at a cost tending to zero. In each summand replace the original atom frequency by its projected value with the root residue. The total error tends to zero after normalization. For clarity, integrate first conditionally on $`\omega,h`$ under the pair measure on the bounded gap window. The conditional absolute errors tend to zero along its agreement primes by §2 if $`h`$ is an atom, and vanish otherwise. Their normalized sum tends to zero almost everywhere and is bounded by a constant times $`U_P`$, uniformly integrable by the mean-square bound.

For fixed $`p`$, summing over root residues now gives exactly the integral $`\int f(pt)F(t)\,dt`$. Each projected root window has length $`1/p`$, so each of the $`p`$ projections contributes $`1/p`$ times this integral by real stationarity and the component identification. It follows that

```math
\int f(s) F(s)\,ds
  =\lim_{P\to\infty}\frac1{L(P)}\sum_{p\le P}\frac1p
\int f(s)F(s/p)\,ds. \tag{4}
```

Take continuous $`f`$ of compact support in $`(0,\infty)`$. Put $`u(v)=\int f(s)F(s e^{-v})\,ds`$. This is bounded and uniformly continuous by changing variables and using continuity in $`L^1`$ of real dilations of $`f`$. The harmonic averages of $`u(\log p)`$ on the right of (4) are unchanged in the limit by adding any fixed constant to $`\log p`$. To see this, split the log variable into successive intervals of fixed length $`\epsilon>0`$. By the prime number theorem the sum of $`1/p`$ in a block $`[j\epsilon,(j+1)\epsilon)`$ is $`(1+o(1))/j`$, also after translating the block by a fixed constant. The initial bounded range is negligible and so is a bounded change at the upper end. Approximate $`u`$ by one value per block, then send $`\epsilon`$ to zero. Hence (4) gives the same answer with $`F(s)`$ replaced on the left by $`F(ts)`$ for any $`t>0`$.

This gives constancy almost everywhere, for instance by smoothing in the logarithmic variable. Approximate $`1_{\{a>0\}}`$ increasingly by $`\min(1,ja)`$ for positive integers $`j`$. This proves the lemma including its last assertion. The argument uses the same type of prime comparison as [normalization of agreement lines](../ratio-root/lines.md#2-the-joint-real-and-finite-shape), with (3) providing control of the additional observable.
