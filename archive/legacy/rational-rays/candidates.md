# Many candidate columns in each class

[Main results and proof index](README.md)

## 1. Ordinary data and line colors

Work in the setting of [the theorem](README.md). Use uniform source time $`\theta`$ modulo $`N!`$ and the [ordinary observations at all principal levels](../progressions/bases.md#observations). In the linear lattice of a class write $`M`$ for a local real frame and $`\Gamma`$ for the finite orientation in $`\mathrm{SL}_{d+1}(\widehat{\mathbb Z})`$. For a nonzero integral column $`c`$ write

```math
Mc=(x,z),\qquad\Gamma c=(u,l).
```

Here $`x,u`$ are the real and finite horizontal positions and $`z,l`$ the real error and finite vertical integer. Use the same notation for rational columns with $`u,l`$ then in the finite adeles. On layers use extended frames including the offset columns and retain the layer $`k`$ separately. The full ordinary observation $`Z`$ is a countable inverse limit. Ordinary observations in distinct classes have product law.

Take the indicated joint limits with the horizontal selection bits for every fixed part at every rational column in countably many frame charts. More explicitly, on a primitive integral frame column retain the decisions on its rational multiples, testing only the horizontal index and layer against the part's selection. Test integrality of the original vertical integer separately using the ordinary data. This is a countable family of bits from deterministic functions of the original horizontal index at each fixed layer. We may take further subsequences throughout, retaining all fixed windows, finite residues and countably many additional rational time changes.

By [two-column incidence](../pair-incidence/README.md#2-conditional-independence), the families of bits on two different rational lines in one class are conditionally independent given $`Z`$. This is used in dimension one only for nonzero layers. Each one-line conditional law uses just the horizontal position and original finite horizontal coordinates of a primitive representative, with the layer fixed. These statements follow first for finite cylinders and finite systems. To see the assertion for the entire $`Z`$, test against increasing ordinary systems containing the bits in question. The horizontal empirical answers are unchanged and hence apply at the limit. Use bounded monotone classes and the countable charts to permit line choices from $`Z`$. All assertions remain valid on adding independent randomness to choose candidates conditionally on $`Z`$, and under subsequent changes of density using only these ordinary data and random choices.

## 2. Missing multiples

In each class of dimension $`d\ge2`$ take the bit $`r(c)`$ that **none** of the rational multiples of the original horizontal index of a primitive zero-layer column $`c`$ is selected on the zero layer in any part of this class. This is the decreasing limit of finite tests in §1. It has conditional mean $`f(x,u)`$ on horizontal positions with $`u\in\widehat{\mathbb Z}^d`$. To specify $`f`$, for each growing finite list of parts and rational multipliers take the limiting empirical density, in units of $`1/N`$ per integral horizontal index, of indices failing all these tests. The empirical variables are $`(Pj,j)`$. The densities exist along the chosen subsequence on bounded windows by domination by Lebesgue times integral Haar, using the shrinking mesh on each fixed residue. Their decreasing limit gives $`f`$ by the single-column assertion.

A finite vector $`u`$ is called primitive if some coordinate is a unit at every prime. The fraction of integral horizontal indices that are primitive can be read by this test on the limiting empirical laws. For completeness use the [reduced coordinates](../level-pairs/collapse.md#1-statement), with $`|j_i|\ll L_i`$ on each fixed physical ball, $`\min L_i\to\infty`$, $`\prod_i L_i\asymp N`$. Integral changes preserve the gcd.
The coordinate hyperplanes cost $`o(N)`$. Off them, indices of content greater than $`H`$ have count at most $`O(N\sum_{a>H}a^{-d})`$ by counting multiples in each coordinate. This proves the assertion by fixed-prime truncation, also for any bounded empirical weights.

If $`f`$ vanishes almost everywhere on $`|x|<\alpha`$ and primitive $`u`$, the theorem follows for primitive indices by decreasing limits, since the sphere boundary is null. It follows for all nonzero indices as well. For each $`1\le a\le H`$ pass from $`j`$ to $`j/a`$ on indices of content $`a`$ and divide the multipliers by $`a`$. One can use error $`\eta/(2H)`$ on the primitive indices and take $`H`$ large by the preceding bound. When the selected indices are integral and $`j`$ primitive each successful multiplier is integral by Bézout's identity. The annulus claim follows by comparing the real norms.

Suppose therefore that for every class of dimension at least two and every $`\alpha>0`$ the function $`f`$ is positive on a positive-measure subset of $`|x|<\alpha`$ with primitive $`u`$. It suffices to use positive rational radii. We will derive a contradiction.

## 3. Sampling candidates

Fix a finite list of represented classes and a small radius $`\delta>0`$. The choice is made in [the tail estimate](tails.md) before the parameters of this section. In each represented class $`i`$ with $`d\ge2`$ fix $`\kappa_i>0`$ and a positive-measure subset $`G_i`$ of

```math
\{(x,u): |x|<\delta,\quad u\ {\mathrm{primitive}},\quad
f(x,u)\ge\kappa_i\}.
```

For any fixed integer $`L\ge1`$ we can sample $`L`$ primitive zero-layer columns on distinct rational lines, called candidates, with $`(x,u)\in G_i`$ and $`0<z<V_i`$ for some fixed $`V_i`$. We allow a change of ordinary law. Each designated candidate with the underlying observations has marginal bounded by **four times** the normalized primitive incidence law on this window.

Indeed the number $`D_i`$ of such columns has mean $`m_i=V_i |G_i|`$ by the primitive Siegel formula with normalized finite orientation, where $`|G_i|`$ uses Lebesgue and integral Haar measure. Its second factorial moment is $`m_i^2`$ by [the independent rational column formula (5)](../central-rays/profile.md#2-independent-columns-at-a-marked-primitive-vector). In that formula the finite coordinates being integral with primitive horizontal component force an integral primitive column. Distinct eligible columns cannot be proportional, since the sign of $`z`$ is fixed. Thus $`\operatorname{Var}D_i=m_i`$. Take $`m_i\ge\max(2L,10)`$, condition on $`D_i\ge m_i/2`$, and choose $`L`$ entries uniformly without replacement. The conditioning event has probability at least $`1/2`$, and each candidate has the stated domination by $`1/D_i\le2/m_i`$. This sampling rule uses the real lattice and the horizontal finite coordinates only.

For every represented class of dimension one use a single dummy primitive column with $`|x|<\delta`$ and $`0<z<1`$. Given the finite set $`J`$ of positive integer multipliers in the argument below, require its finite horizontal coordinate to be a unit at the primes dividing any $`j\in J`$. Use the normalized primitive incidence law on this region. It has positive mass by the primitive formula in linear dimension two. No missing color is needed in this class. In all classes the choices only use linear data, so conditional on these data the offsets retain their ordinary laws. Sample independently across the represented classes, leaving the others unchanged.

## 4. Averaging the bits

Let $`b`$ be the number of represented classes of dimension at least two. Index the tuples of choices by $`\mathbf h\in\{1,\ldots,L\}^b`$, taking the unique dummy entry in the other represented classes. Use the normalized weights

```math
w_{\mathbf h}=\prod_{i=1}^b A_{i,h_i},\qquad
A_{i,h}=\frac{r(c_{i,h})}{f(x_{i,h},u_{i,h})},\qquad
0\le w_{\mathbf h}\le K=\prod_i\kappa_i^{-1}.
```

Here and below the empty tuple and product are allowed. Write $`\mathcal O`$ for all the ordinary observations and auxiliary random choices so far, enlarged by any further choices based on them and independent randomness. Conditional on $`\mathcal O`$, the variables $`A_{i,h}`$ have mean one and are pairwise independent for distinct $`h`$ at any fixed $`i`$.

For any $`\mathcal O`$-measurable array $`|H_{\mathbf h}|\le1`$ one has

```math
\mathbb E\left[\left|\operatorname{avg}_{\mathbf h}
  H_{\mathbf h}(w_{\mathbf h}-1)\right|
\ \middle|\ \mathcal O\right]\le bK/\sqrt L. \tag{2}
```

Expand the difference of the product and one by telescoping. For the term at $`i`$ fix the other tuple indices. The average of $`H_{\mathbf h}(A_{i,h_i}-1)`$ over $`h_i`$ has conditional second moment bounded by $`1/(L\kappa_i^2)`$. Outside this average bound the product of the remaining weights by $`\prod_{j\ne i}\kappa_j^{-1}`$, and use Cauchy–Schwarz. This proves (2) without any joint independence assumption between the different classes. It persists after ordinary changes of density, including those in [the next chapter](denominators.md).
