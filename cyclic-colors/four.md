# Four colors in rank three

[Main results and proof index](README.md)

Work under the hypotheses of [Theorem 1](README.md#1-the-count-in-any-translate) in rank three. Let $`L>6`$ and $`q\ge4`$. Suppose there are fewer than four colors on some translate. By the [first three counts](labels.md#3-the-first-three-colors) there are exactly three, and their differences generate $`C_q`$. We use the [geometric inputs](labels.md#1-the-geometric-inputs) throughout, in particular injective evaluation in degree three.

## 1. Even order

For $`q=4`$, apply the [separating slab bound](segments.md#1-separating-slabs) to the order-two quotient. A segment of cost at most one with an odd shift would suffice by [the shift argument](labels.md#4-removing-one-segment). Otherwise the total weight on odd columns is below four. Double those columns while halving their weights. This keeps the same box image and puts every column in the lattice of even colors. The new total exceeds four, the caps persist and the restricted character has order two. To hit any desired color, first subtract a representative of that color from the translate. The two-color result in the even lattice supplies a site of color zero after subtraction, as required.

For even $`q\ge6`$ the three colors occupy both parities of $`C_q`$ by generation. On each of the two lattice cosets the restricted coloring, after translation, has order $`q/2\ge3`$. The side with one color satisfies a nontrivial affine equation by saturation in that coset, since its differences cannot generate the full lattice of the coset. On the side with two colors use the quadratic theorem when $`q/2=3`$. For $`q/2>3`$ either the sites fail to span, or their two colors have generating difference by saturation. In the latter case relabel them by zero and one and apply the [interval consequence](labels.md#2-lifting-labels-to-an-affine-function). In all cases the product of the equations gives a nonzero polynomial of degree at most three vanishing on the original sites, impossible.

## 2. Odd order at least seven

If one of the three colors is the midpoint of the other two in $`C_q`$, the common progression step generates $`C_q`$. Relabel the colors as $`0,1,2`$. The interval consequence now contradicts degree-three evaluation since $`6<q`$.

Otherwise distinct colors occupy disjoint classes of site parities in $`\Gamma/2\Gamma`$, since an integral midpoint across colors would give the missing progression. If each color lies in a plane, the product of the three equations suffices. Suppose the sites of color $`a`$ span affinely. By saturation in that coset their differences generate $`\ker\chi`$. Since its index is odd, their parities contain an affine basis of $`\Gamma/2\Gamma`$.

Take a site of another color $`b`$, and write $`c`$ for the third color. Its parity is the sum of three distinct basis parities. Indeed after an affine change of coordinates the four basis points are zero and the three unit vectors, and their four triple sums are the remaining parities. Use the corresponding three sites of color $`a`$ and the site of color $`b`$ in the four-point transformation. At least one output is a site in the box image. Subtracting a site of color $`a`$ would give a midpoint color of $`a,b`$, impossible. Subtracting the site of color $`b`$ gives doubled color $`3a-b`$. This cannot be $`2a`$. Equality to $`2b`$ would give $`3(a-b)=0`$. The quotient by $`\langle a-b\rangle`$ would then have order $`q/3\ge3`$ and see at most two colors, violating the three-color result. Thus the output must have color $`c`$. Using $`b,c`$ in turn,

```math
3a-b=2c,\qquad 3a-c=2b,
```

impossible for distinct $`b,c`$.

## 3. The middle level at order five

Let $`q=5`$. Take the columns primitive by shrinking around the given center, preserving the failure to see four colors. In this smaller original box there are still exactly three colors. By an affine permutation of $`C_5`$ label them $`-1,0,1`$. Indeed each triple is the complement of a pair and all pairs are affinely equivalent. Write $`\chi`$ for the linear part of this labeling.

By the [segment lemma](segments.md#2-seven-witnesses-in-rank-three) take a nonzero lattice point of cost at most one and [insert a primitive segment](segments.md#5-inserting-a-primitive-segment) in direction $`e`$. We have $`\chi(e)=0`$, since otherwise the shift argument produces a fourth color. In projection along $`e`$, the residual total exceeds five and each projected line has mass at most two. Every projected site lifts into the open image of the replaced list.

Apply the [planar criterion](planar.md#2-a-larger-line-cap) at $`k=4`$. There is an exceptional line of mass $`1<a\le2`$, with primitive normal $`h`$ and width $`W\le4`$. We use $`h`$ also for its pullback to $`\Gamma`$. The character is a unit times $`h`$ modulo five. The off-line mass exceeds $`5-a\ge3`$, so $`3<W\le4`$. Exactly three integer levels occur in this open interval. Each has a lift by the line mass above one, and four consecutive levels would give four colors. The middle integer $`j`$ has label zero, the unique midpoint among the three labels. Its distance from the center of the interval is less than $`1/2`$, since both neighboring levels are present and both next ones absent.

**Two projected sites on the middle level.** Use lattice coordinates in the projected plane, with the exceptional line horizontal and $`h`$ vertical. Let $`U`$ be the mass of columns of absolute height one. The mass of higher columns is at most $`W`$ minus the off-line mass, hence below $`a-1`$. Thus

```math
U>6-2a.
```

Orient the unit-height columns upwards in centered coordinates. Freeze higher columns at their centers. In counts measured from the lower endpoints the unit-height total $`b`$ required to attain level $`j`$ satisfies $`|b-U/2|<1/2`$.

Among the unit-height columns, each horizontal coordinate carries mass at most two by the projected line cap. Form disjoint fractional pairs of distinct horizontal coordinates by grouping equal coordinates into consecutive arcs of a circle of circumference $`U`$ and pairing antipodal points. At most one arc has length above $`U/2`$. If all arcs have length at most $`U/2`$, almost every pair is usable. Otherwise the usable pairs have mass equal to the length outside the longest arc. Thus available pair mass is at least $`\min(U/2,U-2)`$. We can choose a paired mass $`t`$ with

```math
2-a<t<\min(b,U-b),
```

since $`U-2>4-2a\ge2-a`$ and $`\min(b,U-b)>U/2-1/2>2-a`$.

A pair of mass $`s`$ on each of two columns can supply total count $`s`$, split in all interior proportions. Its horizontal variation has width at least $`s`$ by integrality and distinctness of the horizontal coordinates. The remaining mass can supply $`b-t`$ with strict interior counts since $`0<b-t<U-2t`$. Including the original horizontal contribution, the open horizontal width at level $`j`$ is at least $`a+t>2`$. Thus two distinct projected sites on this level lift to sites of the replaced open image.

## 4. A constrained moment and the parity plane

Apply the [moment theorem](../lattice-trace/moments.md) in degree three to the replaced list. Its total exceeds six. The mass off each proper subspace exceeds the codimension by the line bound one and plane bound three. Each plane with mass above two has required exponent at most one in the moment theorem and contains $`e`$. Consequently, for $`V_{\mathbb Q}=\Gamma\otimes_{\mathbb Z}\mathbb Q`$, the degree-three moment space contains

```math
e\operatorname{Sym}^2 V_{\mathbb Q}.
```

Suppose an affine form vanishes on all middle-level sites of the replaced image. Multiply it by $`(h-j-1)(h-j+1)`$. This polynomial vanishes on all sites of the replaced image, so its cubic part $`h^2\ell`$, with $`\ell`$ the linear part of the affine form, annihilates the displayed moment subspace. Since $`h(e)=0`$, pairing with $`ev^2`$ for $`h(v)\ne0`$ gives $`\ell(e)=0`$. It follows that the middle-level site differences span a space containing $`e`$. By the two distinct projections they span at least one further independent direction. These sites all belong to the original open image and have label zero.

All eight parities occur in the original open image. Indeed subtract a representative of any parity and halve the box. The total still exceeds three and the caps hold, so degree-zero evaluation supplies a site. A zero label and a nonzero label cannot share a parity because their midpoint would have a forbidden label. The set $`R`$ of zero-label parities has at least three elements. Those sites span at least a plane by the preceding paragraph. By saturation in the corresponding coset of the index-five lattice, their differences generate the intersection of that lattice with their real span. Reduction modulo two thus preserves the dimension of this span, since its index in the saturated lattice of that span is odd.

The set $`R`$ is closed under sums of three elements. If the sum of three zero-label parities occurred at a nonzero label $`b`$, the four-point transformation would give a site with doubled label $`b`$ or $`-b`$, both impossible. Since all parities occur, the sum belongs to $`R`$. Hence $`R`$ is a proper affine subspace of $`\Gamma/2\Gamma`$, necessarily a plane.

The sites of this parity plane satisfy a nontrivial affine equation by saturation in the corresponding index-two lattice coset. Indeed all have label zero while $`\chi`$ is nontrivial on the index-two lattice. In the complementary coset the two labels can be relabeled as zero and one modulo five. The interval consequence gives a quadratic equation there. Multiplying the equations contradicts injective degree-three evaluation in the original box. This proves the four-color assertion at all orders.
