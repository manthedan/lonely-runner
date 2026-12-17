# Two near-full stocks of different orders

[Main results and proof index](README.md)

We use the [conditional phase lemma](conditional-phases.md), the [open selection lemma](pointed.md), Theorems D, E and H, and the [mixed-order flag lemma](tools.md#2-cancellation-along-mixed-rows) and the [sparse-marks theorem](../fixed-cofactor/sparse-marks.md).

**Theorem J.** There exist $`\epsilon>0,p_0`$ such that for every prime $`p>p_0`$ a tuple of length $`4p-2`$ in $`\mathbb F_p^3\oplus C_2`$ containing at least $`(1-\epsilon)p`$ copies each of an odd term and an even term has a nonempty zero sum.

## 1. The even stock is parallel to the forced plane

Suppose otherwise along a family with $`p-o(p)`$ copies of $`(A,1)`$ and $`p-o(p)`$ copies of $`(B,0)`$. The projections are independent by the line bound of $`p-1`$ positions. Use the notation of [Theorem E](affine.md), in particular $`m=2p+2r-\eta`$ odd positions and $`H`$ in the affine plane $`L=1`$. By sparse marks $`r`$ is at least a positive fraction of $`p`$. By the $`B`$ stock, $`r\le p/2+o(p)`$. The stock $`A`$ lies in $`H`$ since at most $`r-1`$ odd positions are outside. We claim $`L(B)=0`$.

Indeed let $`\Delta=p-1-\#B=o(p)`$ be the deficit of the even stock. Pass to the rank-two quotient by the span of $`B`$ and consider the odd positions with their projections augmented by a last one. We cannot pack $`r+\Delta`$ disjoint independent triples in this augmented rank-three space. Otherwise on each triple the linear combination of the sign variables in Theorem E with coefficient sum one that cancels the quotient linear form lies in

```math
(Z_B)+I^3,\qquad Z_B=(1-g_B)/(1+g_B).
```

This follows from the odd expansion of the variables in the generators of [Theorem F](cubic.md), using a basis containing $`B`$. Complete the product with $`p-r-\Delta`$ single unused odd positions, possible since $`p+2(r+\Delta)\le m`$. The weighted product with $`F`$ has identity coefficient two. Since $`F`$ already contains $`Z_B^{p-1-\Delta}`$ up to multiplication by other factors, at most $`\Delta`$ of the indicated triples may use the $`(Z_B)`$ summand. The total order is at least $`4p-2-m+p+2r\ge3p-2`$, a contradiction.

The base packing criterion of Theorem E shows that a rank-two subspace of the quotient augmentation contains at least $`m-r-\Delta+1`$ positions. Indeed $`m\ge3(r+\Delta)`$, and a rank-one subspace contains at most $`(2-\delta)p`$ positions for some fixed $`\delta>0`$: the preimage of an atom in the quotient lies in a projected plane together with the even stock, so Theorem D applies. Thus every such rank-one subspace misses at least $`2(r+\Delta)`$ positions.

The lifted quotient hyperplane is an affine plane parallel to $`B`$. If different from $`L=1`$, the two planes share at least $`m-2r-\Delta+2=2p-o(p)`$ odd positions since $`|H|\ge m-r+1`$. They lie on an affine line in $`H`$. Those projections are ordinarily zero-sum-free and have size $`2p+o(p)`$ by the rank-two bound. Applied in their projected span, ordinary flag stability in rank two gives two projected stocks of $`p-o(p)`$ copies each. The second row is constant since the affine coordinate $`L`$ is one throughout the line, just as in the proof of Theorem I. Together with $`B`$ these contradict Theorem H. This proves the claim.

## 2. The remaining projected columns

Use coordinates $`A,B,C`$ with $`L(C)=0`$. Write the remaining list $`E`$ of $`2p+o(p)`$ positions, outside the two stocks, as

```math
a_i A+b_iB+h_iC,\qquad c_i\in\{0,1\}.
```

Thus $`a_i=L(x_i)`$. More than $`(1+\delta)p`$ of them are in $`H`$ for some $`\delta>0`$, so have $`a_i=1,c_i=1`$. A projected coset of the $`B`$ direction in $`H`$ other than the coset of $`A`$ has at most $`p+o(p)`$ positions. Otherwise use the mixed flag starting with $`(B,0)`$, followed by the odd generator for this coset of capacity $`2p-1`$, then the projected direction of $`A`$ of order $`p`$. The last row contains the odd copies of $`A`$, since the second generator supplies the mark. The capped deficit is below $`p`$. In the coset of $`A`$ itself there are at most $`(2-\delta')p`$ positions by Theorem D and the $`B`$ stock.

Apply the conditional phase lemma with exact coordinate $`h`$ and the two low coordinates $`a,b`$ and mark. We include half-coordinates when testing parity and use an even common denominator enlarged when needed. At $`h`$ sum zero the two corrections are

```math
[-a(J)]_p,\qquad[-b(J)]_p.
```

The first correction plus the exterior mark must be odd whenever both counts are interior. The projection plane through the stocks contains fewer than $`(3-\epsilon)p`$ positions by Theorem D. Thus the nonzero $`h`$ positions have mass strictly greater than one. Also neither of the two low coordinates can be proportional to $`h`$ on all but $`o(p)`$ of the residual list's $`2p+o(p)`$ positions. Otherwise the whole residual list with the other stock, apart from $`o(p)`$ terms, lies in a plane through zero.

### The non-tight case

First suppose $`h`$ admits no tight scaling. Modify $`a,b`$ by multiples of $`h`$ as in the conditional phase lemma, which does not change the corrections on the exact slice. The gradients of both new low phases are nonzero by the preceding plane observation. The first correction cannot have any interior cut. Crossing it changes the parity of the first count by the half-coordinate test of Theorem G, with exterior mark fixed by count residues. The second count is interior on generic parameters to both sides even if its own cut coincides. In particular the first coefficient has no free part. Call the new rational coefficients $`a'_i`$. Their nonzero values are all positive by taking small fractions with count residues zero. A negative sign would give a small positive even raw correction. The no-cut grid bound gives weighted mean at most one, since the centers fill the grid of the common denominator. This argument uses total mass two in the parameter boxes and works unchanged.

The $`a'_i`$ are integers. Otherwise the first correction has a center in $`(0,1/2]`$ for some count residues. Choose small generic positive fractions so that its phase is strictly between zero and $`1/2`$, since its raw slope is negative. Doubling the residues and fractions produces an even first count and even exterior mark, impossible. As before, the actual choices on both tests may be made separately with the specified residues. Generic fractions and free phases allow an interior second count. Giving a single type residue one and taking small fractions now gives $`c_i\equiv a'_i\bmod2`$. Every odd term on the types has $`a'_i\ge1`$, contrary to the mean bound and the odd mass greater than one.

### The tight case

Scale $`h`$ to integer types of gcd one. There is an open relative box of interior fractions with $`\sum h_i\theta_i`$ an integer, containing any prescribed finite list of type witnesses after enlargement. Indeed the total range exceeds one because the nonzero $`h`$ mass does. The gcd witnesses allow count residues satisfying the congruence in the conditional phase lemma.

If the low coordinate $`a`$ has a free part on the conditional model, an interior cut can be crossed in such a box. The $`b`$ gradient is nonzero on the relative domain by the plane observation, including the free directions. This gives the same forbidden parity change. Thus after adjustment by some multiple of $`h`$, the coordinate $`a`$ has rational types and no free part. In fact its original value is rational on those types. A positive mass in $`H`$ has $`h_i\ne0`$, by the nonzero $`h`$ mass and the residual $`H`$ mass, both above one. Include the bounded indicator of membership in $`H`$ among the type labels. At any occupied such type $`a_i=1`$, so the adjusting multiplier is itself a fixed rational number in the field. We henceforth use the original $`a_i`$, with the precise rational types.

The rational columns $`v_i=(h_i,a_i)`$ of the residual list span the plane. Otherwise the residual $`H`$ positions all have the same $`h_i`$, since each has $`a_i=1`$, a contradiction to either of the two coset bounds above. Put $`A_0=(0,1)`$ and let $`\Gamma`$ be the rank-two lattice generated by $`A_0`$ and the $`v_i`$. Give each $`v_i`$ its type mass $`\lambda_i`$ and $`A_0`$ mass one. The masses on the $`v_i`$ alone sum to two.

## 3. Lattice restrictions

We express the conclusions in terms of finite sets of types with strictly interior choices of their real counts. In every test with rank-two variation, if necessary include finitely many additional witnesses, assigning tiny positive fractions and compensating on two independent interior slots. This includes the integer representations of lattice points and the gcd witnesses for $`h`$.

**Pointed cone.** There is no nonzero finite nonnegative relation among $`A_0`$ and the $`v_i`$. By rationality such a relation can be made integral. Take a fixed even multiple, giving an even-mark block whose projection is in the $`B`$ direction. Reproduce it disjointly a positive fraction of $`p`$ times on actual positions. The $`B`$-coordinate list of these blocks has at least linearly many subset sums unless a block is zero, which would itself suffice. Indeed each nonzero term increases the size by one until the whole field is reached. Every nonempty block selection must require a $`B`$ count in the $`\Delta=o(p)`$ missing positions, impossible.

**Residual open selections.** No finite interior choice among the $`v_i`$ alone with two independent selected directions gives a lattice point of $`\Gamma`$. Suppose instead

```math
\sum_i\theta_i v_i=n_A A_0+\sum_i n_i v_i,\qquad n_A,n_i\in\mathbb Z.
```

Choose count residues $`p n_i\bmod M`$ with $`M`$ divisible by twice the common denominator. The integer $`h`$ constraint is compatible. The phase of $`a`$ is integral by cancellation of its centers. This is an interior cut on the $`h`$ slice, since $`a`$ is nonconstant there by the two independent directions. Enlarge the witnesses so that $`b`$ is nonconstant there as well. The first stock correction changes parity across the cut, while the exterior mark is fixed and both stocks are available on each side. This proves the assertion.

**Marked open selections.** No finite interior choice involving $`A_0`$ with weight $`\theta_A\in(0,1)`$ and a spanning set of residual columns can give a lattice point with an integer representation of even total mark, where $`A_0`$ is odd. Indeed suppose

```math
\theta_A A_0+\sum_i\theta_i v_i=n_A A_0+\sum_i n_i v_i.
```

Use the same residues. The exact $`A`$ correction count is

```math
p n_A-\sum_i a_i(k_i-pn_i),
```

where $`k_i`$ are the actual selected counts, including any auxiliary terms of residue zero. The ordinary contribution from the auxiliary terms is $`o(p)`$ by the tightened pool budget in Section 2 of the conditional phase lemma. Thus the correction divided by $`p`$ tends to $`\theta_A`$ and the correction is an integer of parity $`n_A`$. The expression is the least representative because $`\theta_A`$ is interior. Thus it produces even total mark. To ensure $`B`$ availability, vary the residual fractions within the $`h`$ slice with $`A`$ fraction automatically adjusted to preserve the point. With the preceding witnesses and any free phase we can keep $`b`$ interior, by the plane observation. This proves the restriction.

If the mark did not induce a character on $`\Gamma`$, every lattice point would admit an even representation. The full arrangement has mass three and every line through zero has mass below $`2-\delta''`$ by Theorem D after including the $`B`$ stock. We can find a point of $`\Gamma`$ with interior choices on a spanning finite sublist including all necessary witnesses. Indeed if some line has mass above one, finitely many terms along it have total length above one in primitive units. Finitely many terms off it give a projected open interval in the lattice quotient of length above one. First hit a quotient lattice point and then adjust along the line. Otherwise cap the masses of finitely many lines strictly below one while keeping finite total mass above two, possible as the full mass is three and no line exceeds one. Scale down to mass two and apply the open selection lemma. This is impossible. There is therefore a character of $`\Gamma`$ to $`C_2`$ giving exactly the prescribed marks.

## 4. A heavy residual ray

Some line carries residual mass $`\lambda\ge1`$. Otherwise apply the rank-two open selection lemma to the residual columns alone, contradicting the residual restriction. Only a finite first moment needs justification. If the sum of the weighted norms is infinite, some unit direction has infinite weight in every angular neighborhood, by compactness. We can simulate a segment of arbitrarily large fixed length in this direction by a finite set of columns in a sufficiently narrow cone, even after deleting any fixed finite set. Indeed choose fractions proportional to the capacities, with total weighted length prescribed, which approximates a chosen point of the segment to arbitrary accuracy.

For an irrational limiting direction relative to the lattice, a positive ray is dense modulo the lattice. Combine it with open fractions on two fixed independent terms to hit a lattice point. For a rational direction, finitely many terms off its line have total capacity above one. Their projected interval onto the lattice quotient in primitive units thus has length above one and hits an integer with interior fractions. Include two independent terms and choose a positive length on the ray to reach the lattice. In either case the approximation by a finite narrow cone is corrected to equality on the two independent interior terms. This too contradicts the residual restriction. This argument also explains why the lattice may be taken larger than the lattice generated by a chosen finite set.

By pointedness the heavy terms are all along one ray. The ray contains an $`H`$ type since the residual mass outside $`H`$ is below one. It is not the direction of $`A_0`$, by Theorem D with the two stocks. Write $`U`$ for its primitive positive vector in $`\Gamma`$. The $`H`$ coordinate on the ray is $`tU`$ for a positive integer $`t`$, since $`L=1`$ on those positions. The character has value one on $`U`$ and $`t`$ is odd. There is a positive mass of $`H`$ **off** the ray since the residual $`H`$ mass is above one while $`H`$ on the ray is a single coset in the $`B`$ direction with mass at most one. Let

```math
w=\sum_{v_i=d_i U}\lambda_i d_i\ge\lambda,\qquad \nu=2-\lambda>0.
```

Use integral lattice coordinates $`(x,y)`$ with $`U=(0,1)`$ and $`A_0=(a,b)`$, $`a`$ a positive integer. For a vector $`v`$ write $`v'=y-(b/a)x`$.

We claim the off-ray residual $`x_i`$ have a single sign and satisfy

```math
R=\sum_{x_i\ne0}\lambda_i |x_i|\le1. \tag{3}
```

If $`w>1`$, any interior integral horizontal coordinate of the off-ray open sums gives an interior lattice point by adjustment along the ray, contradicting the residual restriction. Thus these sums lie in an open interval between consecutive integers with zero in the closure. This proves the claim.

If $`w=1`$ then $`\lambda=1`$ and all on-ray terms equal $`U`$. Both horizontal signs would give small interior fractions on two opposite horizontal directions cancelling the horizontal coordinate. By pointedness the resulting vertical value is nonzero. Take it nonintegral and adjust by the open vertical interval of length one, using finite approximation. This gives a forbidden residual lattice point. If $`R>1`$, take off-ray interior choices of horizontal coordinate $`1`$ or $`-1`$ according to the sign. Every such choice must have integral vertical coordinate, since otherwise the same interval gives a lattice point. Therefore all off-ray columns are proportional: otherwise an interior level of the horizontal coordinate varies in vertical value. Their common ratio $`y_i/x_i`$ is integral by the same test, so their combined length in primitive units equals $`R>1`$. They have mass one. Take this other ray instead, for which the preceding $`w>1`$ argument applies. This establishes (3) with a suitable choice of heavy ray.

## 5. The layer inequality

The character of $`\Gamma`$ has the form $`y+\xi x\bmod2`$ with $`\xi=0`$ or $`1`$. Hence $`o=b+\xi a`$ is odd. An even target in layer $`x=k`$ has transformed height

```math
v'\in -o\,k/a+2\mathbb Z.
```

In these coordinates the original affine-plane functional is $`L=x/a+v'/t`$, by its values on $`A_0`$ and $`tU`$.

First take the positive sign in (3). For arbitrary finite interior fractions of the off-ray terms we can complete to layer $`x=a`$ with the $`A_0`$ stock at an interior fraction, since their horizontal sum is strictly between zero and one. The possible heights therefore include the whole open interval swept by the off-ray contributions in $`v'`$ and the vertical segment $`(0,w)`$. If $`w>1`$ this contains height one, an even target, since the remaining contributions can be arbitrarily small. Here and below strict crossings of the limiting intervals give actual finite interior choices by finite truncation, with witnesses added in tiny amounts. All resulting choices can include two independent residual directions.

For $`w=1`$, (3) and $`\nu=1`$ force $`x_i=1`$ on every off-ray type. An off-ray $`H`$ term then has $`v'=t(1-1/a)`$. If $`a>1`$ a small positive amount of it again puts height one inside the open interval. If $`a=1`$, every such $`H`$ term is in the coset of $`A`$ modulo $`B`$. Thus the odd terms of $`H`$ with positive mass are on just two projected cosets of $`B`$. Their total limiting mass is greater than two. Using $`B`$ first, $`A`$ second of order $`2p`$, and the other direction last of order $`p`$, the mixed flag has deficit below $`p`$. Here the $`A`$ coset has mass at least one and below two, and the other coset has mass at most one. The case of positive sign is impossible.

Take now $`x_i=-r_i<0`$ off the ray. Each $`v_i'>0`$, since a nonpositive one could be combined with $`A_0,U`$ to give a nonzero nonnegative relation. With

```math
P=\sum_{x_i\ne0}\lambda_i v_i'
```

the whole open height interval $`(0,w+P)`$ is realizable with interior fractions in every layer $`k=0,\ldots,a-1`$. Indeed complete the horizontal sum with the $`A_0`$ fraction $`(k+\sum r_i\theta_i)/a`$, strictly between zero and one by (3). At $`a=1`$ each off-ray height is a positive integer and every off-ray $`H`$ term has height $`t(1+r_i)>1`$. Therefore $`w+P>\lambda+\nu=2`$, meeting an even target at layer zero. We assume $`a\ge2`$.

We have $`w+P>1`$. Thus for each $`k=1,\ldots,a-1`$ the residue $`[-ok]_{2a}`$ cannot be in $`[1,a]`$. It follows that $`o\equiv1\pmod {2a}`$. To see this, $`\gcd(o,a)>1`$ would give residue $`a`$ at $`k=a/\gcd(o,a)`$ since $`o`$ is odd. Thus $`o`$ is a unit modulo $`2a`$. Its representative permutes $`1,\ldots,a-1`$ under multiplication modulo $`2a`$. A representative $`j>1`$ in that interval has a first multiple $`kj\ge a`$ strictly below $`2a`$, with $`k\le a-1`$, a contradiction.

Consequently $`b\equiv1\bmod a`$ and $`v_i'`$ is a positive number in $`\mathbb Z+r_i/a`$. Hence

```math
v_i'\ge\frac{a-r_i}{a(a-1)}.
```

For $`r_i\ge a`$ this is immediate, and otherwise $`v_i'\ge r_i/a`$. The inequality is strict on the positive mass of off-ray $`H`$ terms since $`v_i'=t(1+r_i/a)`$ there. By (3),

```math
w+P>\lambda+\frac{a\nu-1}{a(a-1)}
  =2-\nu+\frac{a\nu-1}{a(a-1)}
\ \ge\ 1+1/a,
```

where $`0<\nu\le1`$. This meets the even target of height $`1+1/a`$ at layer $`k=a-1`$. The marked open selection restriction is contradicted one last time. This proves Theorem J.

## 6. Two near-full projections

**Corollary.** For some absolute $`\epsilon>0`$ and all sufficiently large $`p`$, if a zero-sum-free tuple of the critical length has two distinct projections each occurring at least $`(1-\epsilon)p`$ times, all the marks over both projections must be odd.

Otherwise pass to a sequence with projected stocks $`A,B`$ of sizes $`p-o(p)`$ and with at least one even mark among them. They are independent by the line bound. Complete to a basis and use coordinates $`a,b,h`$ as in Section 2, now without prescribing a normal functional. Theorem D again gives nonzero $`h`$ mass strictly above one and excludes either low coordinate being a multiple of $`h`$ on all but $`o(p)`$ exterior positions.

Use the conditional phase lemma. With no tight scaling of $`h`$, both low gradients are nonzero, since adding a multiple of $`h`$ does not change the sums on the exact slice. With a tight scaling, take the interior slice of Section 2 with witnesses for gcd one. Both low gradients are nonzero on its direction space, including the free directions. Indeed in the absence of a free component, a vanishing restricted gradient would make the adjusted rational coefficient proportional to $`h_i`$ on every occupied type. The corresponding exact field relation would hold on all but $`o(p)`$ positions by finite approximation. We may include finitely many witnesses to both nonvanishings before choosing the slice and residues.

Hence choose generic parameters so both stock corrections are strictly interior, realizing an exact projected zero with at least one selected and one unused position of each stock. All its realizations must have odd total mark. Exchanging copies shows that each stock is homogeneous. If both are even, there are at most $`2p+o(p)`$ odd positions, impossible by the sparse-marks theorem. If just one is even, Theorem J applies. This proves the corollary.
