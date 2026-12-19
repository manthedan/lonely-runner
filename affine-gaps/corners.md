# Independent translations on a rectangle of four times

[Main result](README.md) · [A weighted first moment](outside.md)

## 1. Affine observations

Use finitely many one-dimensional horizontal systems of [Bases §1](../progressions/bases.md#1-presentations), with mutually escaping reduced step ratios. One such system has step $`a`$, integer offset row $`h`$ on $`r`$ layer variables, and the observation

```math
(j/N,\ N((aj+h\cdot k)t+n),\ k),\qquad
(j,n,k)\in\mathbb Z\times\mathbb Z\times\mathbb Z^r.
```

Assume that for every fixed bound on $`|j|/N+|k|`$ the only solution of $`aj+h\cdot k=0`$ is eventually zero. An empty offset row is allowed. Take uniform time modulo $`N!`$. Include any fixed principal levels and the coefficient observations of [the limiting measure lemma](../nil-marks/coefficients.md#3-the-limiting-measure), with the independent scalar condition there. We use fixed bounded continuous tests of these data. In particular the actual polynomial coefficients in physical coordinates use the horizontal coordinate only. Call the invariant probability at any such system its Haar law.

Consider positive integer periods in the form of steps $`d,e`$, and positive real speed bounds $`B,C\ge1`$. For the pair $`(d,B)`$ call a factor aligned if

```math
d/\gcd(d,a)=O(1),\qquad Na/B=O(1).
\tag{1}
```

Use the analogous definition for $`(e,C)`$. Pass to subsequences throughout so each boundedness decision has the alternative of tending to infinity. Assume no factor is aligned with both pairs. This holds in particular if

```math
N\operatorname{lcm}(d,e)/\min(B,C)\to\infty,
\tag{2}
```

since for a doubly aligned step the lcm would divide a bounded multiple of $`a`$.

In a factor aligned with $`(d,B)`$, a layer $`k`$ is internal if

```math
d/\gcd(d,h\cdot k)=O(1),\qquad |h\cdot k|/B=O(1).
\tag{3}
```

Use simultaneous subsequences on this countable set. The internal layers are a saturated subgroup of $`\mathbb Z^r`$, by the triangle inequality and clearing bounded denominators, so choose a fixed integral basis in which they form the first coordinate block. The remaining coordinates are called free. In particular every fixed nonzero combination on the free block fails (3). Treat $`(e,C)`$ in the same way. Restriction to the internal data means keeping the linear lattice and the internal offsets at the given level, and restricting polynomial coefficients to these same variables. It is a factor map of the homogeneous systems.

## 2. The estimate

Let $`f_N,g_N`$ be functions bounded by one with periods $`1/d,1/e`$ respectively. Assume

```math
\|f_N(\cdot+u)-f_N\|_1=o(1)\quad
\text{whenever } NB|u|=o(1)
```

and similarly with $`C`$ for $`g_N`$. All time norms are normalized. Write $`H_N(t)`$ for a product of tests from §1, one per factor. If at one aligned factor the test has Haar conditional mean zero given its internal restriction, then

```math
\mathbb E f_N(t)g_N(t)H_N(t)\to0.
\tag{4}
```

Consequently, inside this average we can replace **every** aligned test by its conditional mean given the internal restriction. The conditional mean of a continuous compactly supported test can be taken continuous, using local trivializations of the compact fibers and their invariant probabilities. Equivalently one can approximate in $`L^2`$ at each fixed level. The same statements hold for $`L^2`$ approximations by uniformly bounded tests with null discontinuity sets under Haar measure, using single-time convergence.

Take $`m`$ fixed and sufficiently divisible to absorb the levels and the bounded denominators in (1),(3) for the chosen bases. Use independent shifts

```math
S=mj/d+\epsilon u/(NB),\qquad
T=ml/e+\epsilon v/(NC)
```

with $`j,l`$ uniform modulo $`d,e`$ respectively and $`u,v`$ independently uniform on $`[0,1]`$. Let $`\epsilon\downarrow0`$ sufficiently slowly that every divergent real ratio in (1),(3) and their alternatives for fixed combinations still diverges after multiplication by $`\epsilon`$, by diagonalization.

Translation of time gives the left side of (4) up to $`o(1)`$ as

```math
\mathbb E_{t,S,T} f_N(t+T)g_N(t+S)H_N(t+S+T).
```

Two applications of Cauchy–Schwarz and averaging in time bound its fourth power in absolute value by

```math
\mathbb E\prod_{i,j\in\{0,1\}}
\mathcal C^{i+j} H_N(t+S_i+T_j),
\tag{5}
```

with independent copies of the shifts and complex conjugation $`\mathcal C`$. Indeed one can first apply the rectangle inequality at each fixed $`t`$, then Jensen. We compute this unweighted expression.

## 3. What is common to two corners

For an unaligned direction, say $`(e,C)`$, and any fixed $`l\ge1,K>0`$,

```math
\Pr\big(N^2\|la(T_1-T_0)+\beta\|\le K\big)=o(1)
\tag{6}
```

uniformly in the real number $`\beta`$. In the unbounded-denominator case the bound is $`2K/N^2+lm\gcd(e,a)/e`$ by counting a translated cyclic subgroup. In the unbounded-speed case the triangular density for the real difference gives $`O(K/N^2+KC/(l\epsilon Na))`$. The same holds with $`S,d,B`$ interchanged for $`T,e,C`$. Thus for a factor aligned with neither, the four linear lattices have pairwise separated phases in the sense of [the shifted product theorem](../grid-independence/separate.md#1-phases-and-observations), in probability. On diagonally opposite corners one can condition on the other shift.

Suppose the factor is aligned with $`(d,B)`$. The linear bases for $`j=0,1`$ in (5) separate by (6). For a fixed $`j`$ take the time $`t+S_0+T_j`$ and add one new offset slot for each free coordinate, at the constant physical vertical vector

```math
(0,N\Delta_b),\qquad \Delta_b=h_b(S_1-S_0).
```

Here $`b`$ indexes the free coordinates. The speed of each added slot is zero. Read the first corner on the original offsets, and the second by adding the corresponding new slots to the free offsets. This gives the second observation up to an error tending to zero. Indeed in the aligned step and the internal offsets the discrete shift changes the phase by multiples of the fixed levels. The remaining real perturbation gives a linear shear of size $`O(\epsilon Na/B)`$ and translations in the internal slots of size $`O(\epsilon |h_b|/B)`$ for internal $`b`$. These vanish. The shear fixes the actual horizontal polynomials. This calculation holds for the principal congruences as well. Interchanging $`S,T`$ gives the description for the other alignment.

For every nonzero fixed integral vector $`k`$ on the new slots and every deterministic real $`\beta_N`$,

```math
N\|k\cdot\Delta+\beta_N\|\longrightarrow\infty
  \quad\text{in probability}. \tag{7}
```

Use the same two estimates as in (6), at threshold $`K/N`$ with $`h\cdot k`$ in place of $`a`$. They give $`2K/N+m\gcd(d,h\cdot k)/d`$ or $`O(K/N+KB/(\epsilon|h\cdot k|))`$. At least one tends to zero. The freedom in $`\beta_N`$ is important for the coefficient data below.

## 4. Haar law with the extra slots

For the observations just constructed the joint limit is product Haar over all distinct linear bases in §3, with all the offsets including the extra slots and all the indicated polynomial coefficients in each. We give details of the extension of [the coefficient argument](../nil-marks/coefficients.md#3-the-limiting-measure), since the extra slots have zero speed.

Take deterministic shifts satisfying the required separations and (7) for the countably many sequences used below. The linear marginals are tight, and the remaining fibers over compact sets are compact. The linear projections have their ordinary Haar laws. Work in the product of the extended frame and coefficient spaces used in that argument. Time acts by the simultaneous vertical shears including the original offset velocities. The added vertical vectors are fixed under the linear shear. In orbit frames the time-one matrices are still integral, as the original vertical integer changes by the original speed row and the new entries of that row are zero. The horizontal polynomials are also fixed by the physical shear.

Apply the [periodic-orbit and tail Lie algebra argument](../nil-marks/coefficients.md#3-the-limiting-measure) at a support point satisfying the exclusions for the **linear** projections. Thus the limit is invariant by the algebra generated by the sufficiently late conjugated flows. In reference coordinates this algebra is rational by the integral time-one matrices. Its projection to the product of the special linear Lie algebras is full. For each individual projection use [the linear exclusion argument](../progressions/bases.md#linear-projection-onto-one-factor), and for each pair use [the phase comparison](../grid-independence/separate.md#2-the-structured-case). These arguments use no offsets. We still need to prove fullness in the translation directions.

Abelianize the coefficient group and take the polynomial restrictions to the linear variables. A missing translation would give a rational fixed point for a nonzero integral combination of equivalent irreducible modules, by [the fixed point argument](../polynomial-marks/polynomial.md#detecting-missing-translations). Here the combination is allowed to involve only offset slots. A pure polynomial combination is excluded by [transport on horizontal columns](../polynomial-marks/polynomial.md#transport-of-the-fixed-point) as there, because the shifted frames have the same horizontal coordinates and the same scalar independence.

In the remaining case include a nonzero offset combination, possibly mixed with degree-one coefficients by the determinant identification. Denote the old and extra offset multipliers by $`k_0,k_1`$. At the support-approximating times the transported point is bounded in physical coordinates and fixed by the shear. In the actual orbit representative its ordinary column part has coordinates $`(j,n)`$ with bounded common denominator, since the intervening frame change is integral and the reference fixed point is rational. The offsets are vertical, as are the determinant images of the horizontal linear coefficient covectors. Thus $`j/N`$ is bounded and invariance forces

```math
aj+h\cdot k_0=0.
```

After clearing denominators the original relation exclusion gives $`j=0,k_0=0`$. In particular $`k_1\ne0`$. The vertical coordinate of the transported point now has form

```math
N(n+k_1\cdot\Delta+\beta_N),
```

where $`\beta_N`$ depends only on the fixed combination of actual degree-one coefficients, up to a fixed rational scaling. In fact their physical covectors have horizontal coefficient $`N`$ times their original coefficient on $`j`$, independent of the time shifts. Boundedness contradicts (7) after clearing the denominator of $`n`$. The required sequences of $`\beta_N`$ and their denominator multiples form a countable list.

This proves fullness in the quotient. Recover the remaining monomials in the abelianization by [brackets with the offset translations](../polynomial-marks/polynomial.md#recovering-all-polynomial-translations), now including the new ones. Then apply [the lower central lifting argument](../nil-marks/coefficients.md#lifting-the-lie-algebra). The full invariant law is the claimed product. Since the argument holds on every deterministic sequence satisfying the countably many separation tests, it holds after averaging in (5) by the same diagonal selection as in [the relative Haar law](../relative-lattices/mixing.md#2-proof).

## 5. Restricting the Haar law

In the factor with extra slots use the integral change of layer variables taking two free blocks $`(k_0,k_1)`$ to $`(k_0+k_1,k_1)`$ in the old free and extra slots. It preserves the scaled coefficient lattices by integral substitution in both directions. The two corner systems now use disjoint free blocks and the same internal variables.

Their joint Haar image is the product of their conditional Haar laws given the internal restriction. Indeed restriction gives a homomorphism onto the group of pairs agreeing on the internal system. This is immediate on ordinary frames. On Lie polynomials a compatible pair $`P,Q`$ with common restriction $`R`$ extends by $`P+Q-R`$ in the combined variables. This works in each homogeneous degree and bracket space in [the coefficient description](../nil-marks/coefficients.md#1-the-coefficient-group-and-its-lattice), and also in the scaled integral logarithm coordinates. Exponentiation gives surjectivity. Each restriction maps its level subgroup onto the internal level subgroup by extending independently of the unused variables.

Thus two points in the quotients with the same internal image have representatives with equal internal restrictions, by adjusting one on the right at the level subgroup. The group of compatible pairs acts transitively on these pairs of points. The product of the conditional measures over the internal image is invariant under this action by disintegration. By uniqueness it is the pushforward of Haar probability from the enlarged system.

Finally in (5) for the aligned factor with zero conditional mean the two readings at each common linear base are conditionally independent by this result. Their product with one conjugate has mean zero. The other bases are independent by §4. Thus (5) tends to zero, giving (4).
