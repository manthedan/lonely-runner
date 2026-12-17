# A quadratic obstruction for three colors

[Main results and proof index](README.md)

Let $`\Gamma`$ have rank $`1\le r\le3`$ and let $`\chi:\Gamma\to C_3=\mathbb Z/3\mathbb Z`$ be onto. The color of a site $`x\in\Gamma`$ is $`\chi(x)`$. We work in $`\Gamma\otimes_{\mathbb Z}\mathbb R`$ and take polynomial coefficients in lattice coordinates.

**Theorem.** For a closed zonoid $`Z`$ let $`S`$ consist of all sites in $`Z`$, or all sites in its relative interior. If $`\chi(S)`$ misses a color, a nonzero polynomial over the rationals of total degree at most two vanishes on $`S`$.

**Corollary.** Give a finite list of nonzero lattice columns $`v_i`$ positive capacities $`\lambda_i`$ with

```math
\sum_i\lambda_i>r+2,\qquad
\sum_{v_i\in U}\lambda_i\le\dim U
  \quad\text{for every proper linear subspace }U.
```

Every real translate of $`\sum_i(0,\lambda_i)v_i`$ contains sites of all three colors. If the columns generate $`\Gamma`$, then for arbitrary marks $`c_i\in C_3`$ there is a [supported selection](three.md#2-supported-selection-in-ranks-one-and-two) of mark zero with all real counts positive.

**Deduction.** The caps and total force the columns to span. The open sum is exactly the interior of the closed zonotope. It is open by spanning, and any interior point can first be moved slightly farther from the center and then mixed back with the midpoint counts. By [degree two of the moment theorem](../lattice-trace/moments.md), evaluation on its sites in every translate is injective on polynomials of degree at most two. The theorem gives all three colors.

For the mark statement take the original open sum. Each site has an integer representation on the full list because the columns generate $`\Gamma`$. If an integral relation has nonzero mark, a multiple of it adjusts the representation of any site to mark zero. Otherwise the marks induce a character on $`\Gamma`$. If trivial, any site works. If onto, use the color-zero site just obtained.

**Proof of the theorem.** We use [saturation of differences](saturation.md), the [planar lemma](three.md#1-two-surviving-colors-in-a-planar-zonoid) and a [five-output inequality](five.md) for one configuration in Section 4. We do not assume a rational center or rational directions for the zonoid.

## 1. Parities and two transformations

In rank one the sites are consecutive, so at most two occur if a color is missing. Take a product of their linear factors, with the empty product equal to one. Rank two follows from the planar lemma. In rank three write $`A,B`$ for the two possible color sets. If each lies in a plane, take a product of two affine equations. The planes can be chosen rational by elimination. Renaming the colors if necessary, assume $`A`$ spans affinely. Let $`R_A,R_B`$ be their sets of parities in $`V=\Gamma/2\Gamma`$. These are disjoint because a midpoint across two colors would have the missing color. By saturation in $`\Gamma`$, $`B`$ is nonempty. By saturation in a translate of $`\ker\chi`$, $`R_A`$ spans $`V`$ affinely, since $`\ker\chi`$ has odd index.

More generally, the affine dimension of a nonempty color set over the reals equals the affine dimension of its parities over $`\mathbb F_2`$. Indeed, if $`W`$ is the real span of its differences, saturation in the color coset gives difference lattice $`W\cap\ker\chi`$. This has index one or three in $`W\cap\Gamma`$. Both therefore have the same image in $`V`$, of dimension $`\dim W`$ by primitivity of $`W\cap\Gamma`$. Write $`m=|R_A|`$, $`n=|R_B|`$, so $`m\ge4`$ and $`1\le n\le4`$.

If $`a_1,a_2,a_3\in A`$ and $`b\in B`$ with even total, then

```math
(a_1+a_2+a_3-b)/2\in B. \tag{1}
```

Apply [the four-point inequality](saturation.md#1-a-four-point-transformation) with $`T=\mathbf1\mathbf1^{\mathsf T}/2-I`$. All outputs are integral. Since $`-1/2=1`$ in $`C_3`$, the indicated output has the color of $`b`$. The other three have the missing color. The rule holds also with $`A,B`$ interchanged.

A second transformation will be useful. In coordinates translated to make $`p=0`$, suppose $`Z`$ contains $`0,\pm d,\pm e,c`$ and all four points $`(-c\pm d\pm e)/2`$. Then at least one of

```math
-c,\qquad(c\pm d\pm e)/2 \tag{2}
```

belongs to $`Z`$, with the same interior convention. See the [five-output inequality](five.md). The proof first constrains the signs of dependencies between separating forms, then uses a scalar inequality combining two such dependencies.

## 2. Parity classes with several points

A *fiber* here consists of all sites of one parity in $`V`$. The disjointness of $`R_A,R_B`$ assigns a single color to each. Such a fiber is the full set of sites of a translate of $`2\Gamma`$ in the given zonoid. If a fiber of parity $`i`$ is noncollinear, saturation in that translate gives three of its points $`a,a+2u,a+2v`$ with $`u,v`$ independent modulo two. Indeed take a basis modulo two of the saturated difference lattice after division by two. The three pairwise midpoints then occupy the other three parities of an affine plane through $`i`$, all of the same color since two is invertible in $`C_3`$. Thus if a color's parities contain no affine plane, all its fibers are collinear.

Call a fiber *multiple* if it contains at least two points. A multiple collinear fiber has two consecutive points $`a,a+2d`$ with $`d`$ primitive in $`\Gamma`$. The midpoint is in the same color, with a distinct parity $`i+\bar d`$, where bars denote reduction modulo two. All points of the fiber are consecutive in the step $`2d`$. If all such fibers in a given color have the same step parity $`\delta`$, then within each pair of parities $`\{i,i+\delta\}`$ the sites lie on a line. Indeed if only one fiber is multiple, its midpoint belongs to the partner parity and gives its unique site. If both are multiple, their two lines share a midpoint belonging to each fiber in turn, two distinct points. If neither is multiple the claim is automatic.

We will repeatedly vary two inputs of (1) by $`2d,2e`$ within their respective fibers. If the step parities are distinct nonzero elements, the four outputs occupy an entire affine parity plane.

## 3. One or two parities in the second color

If $`n=1`$, $`B`$ is a singleton $`b`$. Translate parities so that its parity is zero. Every triple of distinct parities of $`A`$ summing to zero forces the corresponding three fibers to be singletons by (1). For $`m\ge5`$, every parity of $`A`$ occurs in such a triple. Indeed the six other nonzero parities besides a fixed one are paired by translation by that one, and at least four of the six are available. Thus there are at most eight sites. Any set of at most nine sites admits a quadratic equation by dimension. For $`m=4`$, affine independence gives one triple summing to zero. To see this, the four distinct sums of three lie outside the four-element set and exhaust its complement. The remaining fiber is collinear by Section 2. The other four points lie in a plane since $`b`$ is the centroid of the three singleton sites by (1). This gives two planes as required.

If $`n=2`$, $`B`$ is collinear. Let its primitive line direction be $`d`$. Its two parities form a coset of $`\langle\bar d\rangle`$. Under the quotient by this subgroup the parities of $`A`$ occupy the other three classes since they span affinely. Taking any three sites of $`A`$ over those three classes, their total parity is one of the two parities of $`B`$. In the real quotient by the line $`\mathbb R d`$, equation (1) fixes the sum of their images as three times the common image of $`B`$. Holding two of the sites fixed shows that the third has constant image as it varies within its class. All sites lie on at most four parallel lines and therefore in two planes.

## 4. Three parities in the second color

Here $`B`$ spans a plane and occupies three parities of the corresponding parity plane. Let $`h`$ be a primitive integral normal, and write $`h(B)`$ for its constant value on $`B`$. The fourth parity in this plane must occur in $`A`$ since $`R_A`$ spans affinely. Denote that fiber by $`C`$, the remaining part of $`A`$ by $`X`$. In the opposite parity plane, $`X`$ occupies three or four parities. For any $`c\in C`$ and $`x,x'\in X`$ of distinct parities there is a matching parity of $`b\in B`$ for (1), since $`\bar c+\bar x+\bar x'`$ belongs to the first plane and differs from $`\bar c`$. Consequently

```math
h(c)+h(x)+h(x')=3h(B).
```

Holding $`x,x'`$ fixed shows that $`h`$ is constant on $`C`$. Given two sites in $`X`$, choose a third site of parity different from both. Comparing the two equations with this third site shows that $`h`$ is constant on $`X`$ too. Now $`h(X)-h(B)`$ is odd and $`h(C)-h(B)=-2(h(X)-h(B))`$, so all three levels are distinct. At its level $`C`$ is the only possible fiber, so is a singleton $`c`$ by convexity along lattice lines. The three levels are those of $`X,B,c`$ in that order up to reversal.

We use the two rules

```math
(c+x+x'-b)/2\in B,\qquad
(b_1+b_2+b_3-c)/2\in X, \tag{3}
```

the first for the matching parity above, the second taking one site in each of the three parities of $`B`$. The second follows from (1) with the colors reversed and the level identity.

### Excluding a noncollinear fiber

Suppose a fiber $`i`$ of $`X`$ is noncollinear. Choose $`a,a+2u,a+2v`$ in that fiber as in Section 2. Their three midpoints show that all four parities at its level occur. For any $`b\in B`$ choose $`x'`$ at the unique parity making the first rule in (3) apply with $`x`$ of parity $`i`$. The outputs at those three inputs exhaust the three parities in $`B`$. Changing $`b`$ by $`2w`$ within its fiber translates all three output parities by $`\bar w`$. A three-element set has no nonzero translation period in $`V`$, so $`w`$ must be even. Thus $`b`$ is unique in its fiber, since otherwise there would be two sites differing by twice a primitive vector by convexity. The same reasoning gives uniqueness for each $`x'`$ in any of the other three fibers of $`X`$.

Let $`b_k`$ be the three sites of $`B`$ and $`x'_k`$ the corresponding three singleton sites of $`X`$. The whole fiber $`X_i`$ has size three by injectivity of the first map in (3). For each $`k`$ we have

```math
c+X_i+x'_k-b_k=2B
```

as finite sets, where $`2B`$ denotes the dilation of $`B`$ by two. A nonempty finite subset of a real vector space has no nonzero translation period. Hence $`x'_k=b_k+t`$ with fixed $`t`$, and $`X_i=2B-c-t`$. For three distinct indices $`j,k,l`$, the midpoint $`b_j+b_l-c-t`$ from $`X_i`$ has the parity of $`x'_k`$ because $`\sum b_i\equiv c\pmod{2\Gamma}`$. Thus it equals $`b_k+t`$. This makes $`2b_k`$ independent of $`k`$, impossible.

### The directions of multiple fibers

All fibers in $`X,B`$ are now collinear. Within $`X`$ every multiple fiber has the same step parity if any are multiple. Indeed any two different fibers can be used together in the first rule of (3), and distinct step parities would yield four parities in $`B`$.

If $`X`$ occupies only three parities, all multiple fibers in $`B`$ likewise have the same step parity by the second rule of (3). Each of $`X`$ and $`B`$ is consequently contained in a line together with at most one further point, using Section 2 and the three available parities. A set of three singletons may be treated in the same way.

If $`X`$ occupies four parities and has a multiple fiber, every multiple fiber of $`B`$ has the same step parity as that of $`X`$. Indeed use them together in the first rule of (3), since the required other parity in $`X`$ is always available. Thus $`X`$ lies in two lines, one for each pair as in Section 2. Moreover $`B`$ lies in a line parallel to at least one of these and at most one further point. To check the parallelism, vary a multiple fiber of $`X`$ in the first rule by twice its primitive step. This gives a pair in $`B`$ separated by that step, in the unique pair of its occupied parities with that difference. Any multiple fiber of $`B`$ must belong to that pair.

It remains to treat four singleton fibers of $`X`$. If the multiple fibers of $`B`$ all have the same step parity, then again all but at most one point of $`B`$ lie on a line. If there is a multiple fiber, (3) gives two points in $`X`$ on a parallel line, leaving at most two other points. If none is multiple there are fewer than ten sites in all.

Suppose instead two fibers of $`B`$ have primitive steps $`d,e`$ with distinct nonzero parities. Vary both in the second rule of (3). The four outputs fill $`X`$. Each of the two fibers has size exactly two and the third is a singleton. Indeed any additional point in the third fiber would translate these four distinct points nontrivially into $`X`$, and a third consecutive point in either selected fiber would give six distinct outputs since $`d,e`$ are independent. The midpoints of the two pairs either both equal the singleton or one lies in the other pair and the second equals the singleton. They cannot lie in each other's pair since that would put two distinct points on both lines.

If one midpoint lies in the other pair, label the fibers and orient their steps so that the fibers are $`p\pm d`$, the pair $`p,p+2e`$, and $`p+e`$. Then

```math
X=\{(3p\pm d+e-c)/2+je:j=0,1\}
```

by the second rule. In the first rule use the two points of $`X`$ corresponding to $`+d`$ and take $`b=p-d`$. The parity matches, and the output is $`p+d+e`$, absent from $`B`$.

If both midpoints equal the singleton $`p`$, translate $`p`$ to zero and relabel the colors accordingly. We now have $`B=\{0,\pm d,\pm e\}`$. The three parities of $`B`$ sum to $`\bar c`$, so the four integral points $`(-c\pm d\pm e)/2`$ are precisely the outputs in $`X`$ obtained from the second rule. Now (2) produces a prohibited site, since $`-c`$ and all four integral points $`(c\pm d\pm e)/2`$ have the missing color. Indeed $`\chi(d)=\chi(e)=0`$ in these translated coordinates, while $`\chi(c)`$ is the nonzero color of $`A`$.

### Producing the quadratic

In every remaining case each of the two levels $`X,B`$ lies in a union of two lines, with the same pair of directions available at both levels. For the case of a line and one further point in each plane, use the two given line directions, drawing a line through the extra point parallel to the other level's line. When one parallel pair has already been established, draw a line through the remaining single point parallel to the second line at the other level.

Choose rational coordinates $`(u,v,h)`$ using the common normal $`h`$. At each level take the product of two rational line equations with matching linear coefficients in $`u,v`$. Write the two products as $`Q(u,v)+L_X(u,v)`$ and $`Q(u,v)+L_B(u,v)`$, with a common nonzero homogeneous quadratic $`Q`$ and affine $`L_X,L_B`$. Set $`h_X=h(X)`$ and $`h_B=h(B)`$. The polynomial

```math
Q(u,v)+\frac{h-h_B}{h_X-h_B}L_X(u,v)
  +\frac{h-h_X}{h_B-h_X}L_B(u,v)
```

has total degree at most two and vanishes on both sets. Since $`h(c)`$ differs from $`h_X,h_B`$, adding a rational multiple of $`(h-h_X)(h-h_B)`$ makes the polynomial vanish also at $`c`$ without changing $`Q`$.

## 5. Four parities in each color

The parities of $`A`$ form an affine basis $`r_1,\ldots,r_4`$ of $`V`$. Write $`T=\sum r_i`$. The complementary four parities are $`r_i+T`$ and also form an affine basis. Label the respective fibers by $`A_i,B_i`$. Any use in (1) of three distinct fibers of $`A`$ takes its opposite input in $`B_i`$ for the omitted index $`i`$, and similarly with colors reversed.

All fibers are collinear by Section 2. Within either color all multiple fibers have the same step parity. Otherwise use two such fibers in (1) with any third different fiber of that color. The four output parities would contain a plane. In an affine basis each nonzero difference occurs for at most one unordered pair. Thus a color with a multiple fiber is contained in one line through that pair and two additional singleton sites.

If neither color has a multiple fiber there are only eight sites. Otherwise interchange the colors if needed so some $`A_i`$ is multiple. Write its consecutive step as $`2d`$ with $`d`$ primitive in $`\Gamma`$ and let $`j`$ be its partner. The pair $`B_i,B_j`$ contains two sites differing by $`d`$, by (1) using $`A_i`$ and varying its input by $`2d`$. Indeed those are the unique two parities in $`B`$ with that difference. If $`B`$ has no multiple fiber, or has the same step parity as $`A`$, we therefore have two parallel lines and at most four further points. On polynomials of degree at most two, restriction to two parallel lines imposes at most five linear conditions for vanishing. The leading quadratic coefficient along the lines is shared. Four further sites impose at most four more conditions, giving the required nonzero polynomial in the ten-dimensional space.

Finally suppose the two step parities differ. Any multiple fibers on opposite sides must carry the same index. Two distinct indices would allow both in one use of (1) and force a parity plane. Thus there is a single multiple fiber on each side, with a common index $`i`$. The partners $`j,k`$ on the two sides differ. Each multiple fiber has exactly two sites since its consecutive midpoints belong to the singleton partner. Translate the singleton $`A_j`$ to zero, relabeling the colors accordingly. Denote the remaining index by $`l`$ and write

```math
\begin{array}{c|rrrr}
  &i&j&k&l\\\hline
  A &\pm d&0&x&y\\
  B &b\pm e&u&b&v.
\end{array}
```

Here $`d,e`$ are independent by their parities. Any use of (1) varying $`A_i`$ gives a pair in $`B_i,B_j`$ differing by $`d`$. It must be the same pair, say $`u,u+D`$ with $`D=\pm d`$, because $`u`$ cannot pair with both sites of $`B_i`$ by independence. With colors reversed the fixed pair is $`x,x+E`$ with $`E=\pm e`$. Summing the two outputs in each use, omitting index $`j,k,l`$ in turn on the first side, gives

```math
x+y-u=y-b=x-v=2u+D.
```

Thus $`u=x+b`$, $`v=x-y+b`$ and $`D=y-2x-3b`$. On the reversed side omit $`j`$ to get $`2b+v=2x+E`$, so $`E=3b-x-y`$. Since $`u+D\in B_i`$, we have

```math
x+D=\pm E.
```

For the plus sign this gives $`y=3b`$, whence $`D=-2x`$, impossible for a primitive step. The minus sign gives $`x=0`$, impossible for distinct fibers. This proves the theorem.
