# The planar criterion

[Main results and proof index](README.md)

## 1. Theorem 1 in ranks one and two

The rank-one assertion of [Theorem 1](README.md#1-the-count-in-any-translate) follows directly. The open interval has length at least $`L>m`$ in primitive units, hence contains $`m`$ consecutive integers.

In rank two use induction on $`m`$ simultaneously at all orders, starting with [the first three counts](labels.md#3-the-first-three-colors). We may assume $`4\le m\le q`$. If the set $`C`$ in [the segment argument](labels.md#4-removing-one-segment) contains a lattice point with nonzero color, that argument proves the step. Otherwise, by the [separating slab bound](segments.md#1-separating-slabs), the total weight on columns with nonzero color is below three. The kernel columns have total above $`m+1-3\ge2`$ and retain the line cap one. Freeze all other counts at interior values. The degree-zero case of the moment theorem in the kernel lattice now gives a hit in any desired coset, by subtracting a representative of the coset from the translate. This proves the count.

## 2. A larger line cap

**Planar criterion.** Let $`\Gamma`$ have rank two, $`\chi:\Gamma\to C_q`$ be onto, and $`4\le k\le q`$. Take a finite list of nonzero lattice columns with positive weights, total $`L>k+1`$, and mass at most two on every line through zero. If some open translate has fewer than $`k`$ colors, then there is a line of mass above one whose lattice has color zero and for which the width in a primitive integral normal is at most $`k`$.

Here the width in a form $`h`$ is $`\sum_i\lambda_i|h(v_i)|`$. Call a line *heavy* if its mass exceeds one. If there are no heavy lines, Section 1 applies. For a heavy line with primitive step $`u`$ and primitive normal $`h`$, every interior integer level of $`h`$ lifts to a site of the box image. Indeed we can choose off-line counts giving that level, then adjust along the line in an open interval of primitive length above one. In the quotient of $`C_q`$ by $`\langle\chi(u)\rangle`$, the character factors through $`h`$ with generating step. Consecutive integer levels therefore give consecutive quotient labels. In particular, if a heavy line has $`\chi(u)=0`$ and width above $`k`$ in its normal, the original image already has at least $`k`$ colors.

We may thus assume that every heavy line has nonzero step color. Trimming one unit of mass on each of several heavy lines leaves every trimmed line present. The removed lengths contain closed unit segments parallel to the primitive steps. Translate the residual open box image so its sums with any subset of these steps lie in the original closed image. Every such copy is open in the plane by spanning, so lies in the original open image.

## 3. Removing one segment

For $`k\ge5`$ trim a single heavy line and apply the criterion inductively at $`k-1`$ with the same $`q`$. All remaining heavy lines still have nonzero step color. For $`k=4`$ with just one heavy line, trim that line and use Section 1 since the residual line caps are one. In either case the residual translate has at least $`k-1`$ colors. If the original has fewer than $`k`$, the two color sets agree, have size $`k-1`$ and are invariant under the removed shift.

Write $`s\ge2`$ for the order of the shift. Invariance gives $`(k-1)/s`$ quotient colors. But in a primitive normal to the original heavy line of mass $`a\le2`$, the original width is at least $`L-a>k-1`$. Thus the original image has at least

```math
\min(q/s,k-1)>(k-1)/s
```

quotient colors by the lifting observation, a contradiction.

## 4. The remaining cases at four

With exactly two heavy lines trim both. The remaining total exceeds three with line caps one. The residual site differences generate $`\Gamma`$ by degree-one evaluation and saturation, so their color differences generate $`C_q`$. A set of two or three colors with generating differences strictly grows on adjoining its translate by any nonzero shift. Indeed invariance would make the set a union of cosets of a nontrivial subgroup of order dividing its cardinality, hence a single proper subgroup coset. Applying this twice, or stopping as soon as there are four colors, proves the result.

With at least three heavy lines first choose three to trim while retaining a lattice hit.

* With exactly three, the residual total exceeds two with line caps one, so ordinary strict covering applies.
* With at least five, after any three removals there remain two untrimmed heavy directions, and their open parallelogram hits a site after freezing all other counts.
* With exactly four, two of their primitive directions have determinant of absolute value at least two. Otherwise any two would form a lattice basis, leaving only the two diagonals up to sign, which themselves have determinant of absolute value two. Write the masses of the selected pair as $`1+b_i,1+b_j`$ with $`b_i\ge b_j>0`$. Trim all except $`j`$. If all four had been trimmed the total would exceed one. The width in a primitive normal to $`j`$ loses $`b_j`$ from that total but gains at least $`b_i`$ at $`i`$. It therefore exceeds one, and this width is unchanged with $`j`$ untrimmed. Lift an interior integer level using $`j`$.

The three removed shifts now have at most three subset sums if the original image has fewer than four colors. For two nonzero shifts $`b,c`$ the four sums $`0,b,c,b+c`$ are distinct unless $`b=\pm c`$. Thus all three shifts agree up to sign, and their subset sums are a translate of $`\{0,b,2b,3b\}`$. The subgroup $`J=\langle b\rangle`$ has order two or three and is proper.

Start again from the original box. Trim only the third of these three lines, leaving the first two heavy. Their primitive steps lie in $`\chi^{-1}(J)`$ and span a full-rank sublattice $`D`$ of it. Their open parallelogram has both side lengths above one in the corresponding primitive units. After freezing all other residual counts, that translate hits every coset of $`D`$ in $`\Gamma`$ by independent rounding in the two step coordinates. In particular it hits every coset of $`\chi^{-1}(J)`$. The third shift gives at least two colors in each such coset, a total of at least four. This completes the planar proof.
