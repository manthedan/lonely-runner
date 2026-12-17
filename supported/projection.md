# Zeros on the boundary

[Theorem and proof map](README.md)

## 4. Two planar facts

We now take $`m=q=3`$. In any projection a primitive step means a generator of the lattice on a line. A *kernel line* is one whose primitive step has color zero. A heavy line has mass above one. The transverse width of a line is the length of the interval in a primitive integral normal. We use two facts about translated open sums in a rank-two lattice with an onto character to $`C_3`$.

**First fact.** Suppose the total exceeds four, all line masses are at most two and every heavy kernel line has transverse width above three. Then every open translate meets every color.

With no heavy line use the [planar cyclic count](../cyclic-colors/README.md). A heavy kernel line suffices since every interior integer level in its normal lifts to a site by a primitive length above one, and the consecutive levels give all three colors. Thus suppose all heavy lines have nonzero step color. Trimming one unit of weight on any such line supplies a nonzero shift. Indeed the trimmed lengths contain a closed segment of one primitive unit. Translate the residual open sum by its initial endpoint. For each residual site, both it and its shift lie in the original open sum because the residual columns still span. This works for several lines at once and supplies all subset sums of their shifts.

With just one heavy line trim it once. Line masses are now at most one, so we have two colors by the planar count for residual total above three. The shift provides the third color. With two heavy lines trim both, obtaining a site by strict covering and all colors by the two shifts. With at least four heavy lines trim any two, leaving an open parallelogram on two untrimmed directions of primitive lengths above one. It hits the lattice after any translation by rounding in these two independent coordinates.

With exactly three heavy lines write their masses as $`1+b_i`$. Suppose two of the primitive directions $`i,j`$ have determinant of absolute value above one, with $`b_i\ge b_j`$. Trim both lines other than $`j`$. If we had trimmed all three, the residual total would exceed one. Its transverse width to $`j`$ omits $`b_j`$ but gains at least $`b_i`$. Thus this width exceeds one, and it is unchanged with $`j`$ left untrimmed. Adjust along $`j`$ to lift an integer level.

Otherwise the three steps are equivalent up to signs and a basis change to $`e_1,e_2,e_1+e_2`$. Their nonzero colors force $`\chi(e_1)=\chi(e_2)`$, so the kernel is $`x+y\equiv0\bmod3`$. The centered closed sum of the three segments of unit length in primitive units is

```math
Z=\{(x,y): |x|,|y|,|x-y|\le1\}.
```

It tiles by the kernel lattice. Indeed its area is three by removing two triangles of area $`1/2`$ each from the square of area four. The interior of $`2Z`$ contains no nonzero kernel point, since the candidate integer coordinates are $`-1,0,1`$, and the only nonzero pairs of sum divisible by three are $`(1,-1),(-1,1)`$, excluded by the strict difference bound. Thus the translates have disjoint interiors and their area equals the covolume. They cover by periodicity and closedness. Since the three original masses are above one, the open sum contains a translate of $`Z`$ after freezing every other count. This gives every color as required.

**Second fact.** Work in a rank-two lattice $`\Delta`$ with onto character $`\psi`$ to $`C_3`$. Let $`f`$ be primitive and let an integral normal $`h`$ to $`f`$ be strictly positive on a list of nonzero lattice columns of mass $`b>3`$. Assume every line in that list has mass at most three. Adjoin an interval $`(-A,B)f`$ with $`A,B>0`$ and $`A+B\le1`$. If $`b+A+B>4`$, then the resulting sum, using open counts on the other columns, has a site of color zero.

Indeed call a line heavy when its mass exceeds one. These lines come only from the original list. Every such line provides a primitive site $`u`$ in the image by using its own columns and setting the horizontal interval and all other counts to zero. This expression may have zero counts, but the site is interior to the open image. The line contribution and horizontal interval are open and independent, so near zero the other counts can be made positive while adjusting these two contributions. Thus a heavy line of zero character suffices.

Suppose all heavy lines have nonzero step color. With a heavy line of mass above two and any other heavy line we immediately obtain zero. Indeed in positive orientations their primitive steps $`u,v`$ have $`u+v`$ or $`2u+v`$ of color zero, with open length available along each line. Freeze the interval at zero and again use openness. With just one heavy line of mass above two trim two units from it. The total still exceeds two. If this line's complement has mass above one, ordinary strict covering applies since the other lines satisfy the cap one. This yields the three colors by adding the two shifts. The complementary mass is above one because the total exceeds four and the line mass is at most three.

In the remaining cases all line masses are at most two, so off every line there is mass above two. Apply the first fact, since a heavy kernel line was already excluded.

## 5. Zeros on the boundary

Return to the minimal failure in [Section 2](minimal.md#2-a-minimal-failure), now at $`m=q=3`$. The character is onto since an interior site exists. Any plane on whose ambient lattice the character vanishes has mass at most two by ordinary selection in the plane.

No extreme ray contains a global zero. Indeed let $`e`$ be its primitive global step and let $`T`$ be the available length in its units. Project along $`e`$ into $`\Gamma/\mathbb Ze`$. The projected columns off the ray have total above four and line masses below two, since each original plane through the ray has at most two other columns. If $`\chi(e)\ne0`$ an available zero on the ray requires $`T>3`$. A projected open hit by strict covering lifts to all colors by adjustment along $`e`$, giving an interior zero. If $`\chi(e)=0`$, an available zero requires $`T>1`$ and the character descends. Every kernel line in projection corresponds to an original plane with zero character, so has transverse width above three since $`L>5`$. The first fact in Section 4 gives a projected open zero, lifting again to an interior zero.

In fact $`T\le2`$ on every ray. If $`T>2`$, its single column is a multiple of $`e`$ by an integer at least three. Reserve $`[0,2e]`$ at cost at most one, leaving positive weights of total above four. The remaining line and plane bounds one and three give an interior site by strict covering. Adding zero, one or two steps gives every color, a contradiction.

By [prime-power selection](../three-colors/prime-power.md) there is a global zero obtained with counts of common denominator a power of three. It must lie in the relative interior of some facet $`F`$, since all interior zeros are supported. In the quotient of the ambient lattice $`\Gamma\cap\operatorname{span} F`$ by the facet lattice generated by the columns on $`F`$, its class is **nonzero of order a power of three**. Indeed multiplying by that denominator gives an integral combination on $`F`$, and membership in the facet lattice would give a supported zero.

## 6. Cheap global sites in a facet

We use two rules for cheap sites in the relative interior of any facet $`F`$.

**Survival rule.** Let a site $`x`$ there have color $`a\ne0`$. Remove any counts on $`F`$ of total cost at most one containing a representation of $`x`$, retaining positive residual capacities. Then a supported site on $`F`$ survives. Indeed the residual system has total above four. Every supported site outside $`F`$ has color $`a`$, since adding $`x`$ to it gives an original interior site and hence cannot give a zero. By [Section 3](minimal.md#3-two-marks) there is also a supported site of color $`-a`$, which must lie on $`F`$. In particular if $`x`$ is cheap, $`F`$ must be heavy, meaning $`\lambda(F)>2`$. Otherwise augment the removal if needed to leave total at most one on $`F`$, making any surviving supported site cheap contrary to (2).

**Zero rule.** No global zero in the relative interior of $`F`$ is cheap. First, a global zero in that relative interior has primitive global step $`e`$ of color zero. Otherwise more than three units of $`e`$ would be available on $`F`$ by strict upper slack. Project the columns outside $`F`$ along $`e`$. They have mass above two in a rank at most two lattice, and lie in a common open half-plane. An ordinary nonempty selection there lifts by adjustment along $`e`$ to three consecutive sites. Each is interior to $`K`$ by its positive contribution on the ray of $`e`$ and the presence of an outside column. This is impossible.

Thus if a cheap zero exists, $`e`$ itself is a cheap zero. Project along it to $`\Gamma/\mathbb Z e`$, retaining at first only the columns off $`F`$. The character descends. Any zero from these projected columns alone would lift to an interior zero by the available interval $`(0,1+\epsilon)e`$ in the original facet. Each projected line has a consistent orientation on these columns because a normal to $`F`$ is strictly positive there.

No line of this projected list can have mass above two. Suppose it does, and let $`P`$ be the plane above it. Then $`P`$ meets the cone of $`F`$ in the ray $`e`$, and there must be three off-facet columns in $`P`$, leaving none on the ray $`e`$. They form a triple

```math
p,\quad r=p+z,\quad d z
```

in angular order from $`e`$, where $`p,z`$ form a basis in the plane, and $`d\ge1`$. The direction $`p`$ is strictly between $`e`$ and $`z`$, so it is interior to $`K`$. Its multiplier is one since its primitive step was eligible in [Section 2](minimal.md#2-a-minimal-failure). Let the three weights be $`a,b,c`$, all below one with each pair sum above one. In the positive primitive projected coordinate $`h`$ the weighted length contributed is

```math
h(p)(a+b)+h(z)(b+dc)>h(p)+h(z).
```

It is at most three since otherwise the level three gives a projected zero from these columns alone. Thus $`h(p)=h(z)=1`$. Consequently $`e=p-z`$ by primitivity, the basis determinant and angular order. But $`2p=r+e`$. Choose $`(1-a)/2<t<\min(b,1/2)`$ and use

```math
p=(1-2t)p+t r+t e.
```

Inserting the assumed representation of $`e`$ on $`F`$ realizes the interior site $`p`$ at cost at most one, a contradiction.

Reserve $`[0,e]`$ as follows. Let $`T`$ be the full weighted length available on the line of $`e`$ in units of $`e`$, taking $`T=0`$ when there are no such columns. Let $`c`$ be their mass, at most one. When $`T\ge1`$ take one unit from the line alone and discard any spare capacity on that line. When $`T<1`$ let $`se`$ be the original contribution from that line at cost $`r`$. We have $`r\le s`$ and $`c-r\le T-s`$ by integrality of the multiples. Increase the contribution to $`Te`$ and scale the other counts by $`(1-T)/(1-s)`$. Their cost is now at most

```math
(1-r)\frac{1-T}{1-s}
  =1-r-\frac{1-r}{1-s}(T-s)
  \le1-r-(T-s)\le 1-c.
```

Thus at most one unit of weight is consumed or discarded, with positive slack remaining on every off-line column.

The residual facet projects to an interval containing zero in its interior since columns on both sides of $`e`$ retain positive weight. Its length in primitive projected units is at least $`\lambda(F)-1`$. Trim it if necessary to length at most two while keeping this lower bound and zero interior. Combined with the outside columns we have total above four and all line masses at most two. No nonhorizontal heavy line is a kernel line since otherwise the outside columns alone yield a projected zero. If the horizontal direction is a kernel line, $`F`$ is a plane of zero character so the transverse width exceeds three. The first fact of Section 4 gives a projected zero.

This zero lifts using the reserved closed segment $`[0,e]`$. Indeed choose an open residual preimage. The residual columns before projection span the full space since the two facet directions on opposite sides of $`e`$ are independent by pointedness, and outside columns remain. Adding even an endpoint of $`[0,e]`$ gives an interior point of the original closed box image, hence a point with a representation using all open counts. This gives the forbidden interior zero and proves the rule.
