# THM_AFFINE_FAN

[THM_AFFINE_FAN](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [THM_AFFINE_EQUALITY].** Use the setting of [Affine Equality](THM_AFFINE_EQUALITY.md). There are $`n\ge3`$ shifted nonzero integral torus characters, fewer than $`n/2`$ on every rational line. For strict clearance $`>1/n`$, merge closed forbidden intervals within each direction in its primitive phase. Assume the first harmonic test of Step 5 when equality occurs. This includes the case where on **each** direction either

* the merged intervals all have equal lengths, or
* the intervals are disjoint even at endpoints and the smallest absolute frequency on that direction occurs once.

Then equality $`L=1/n`$ holds precisely for the following merged patterns, up to translation, signs, and pullback in independent integral characters. The displayed radii are in the indicated phases modulo one. The maximum centers are at zero.

* $`A_2`$: $`x,y,x-y`$ with arbitrary positive radii summing to one.
* $`B_2`$: $`x,y`$ with radius $`a`$, optional extra center $`1/2`$ of radius $`a'<a`$ on both, and $`x\pm y`$ with radii $`b_\pm`$. Here $`2a+2a'+b_++b_-=1`$, taking $`a'=0`$ for absence. If $`a'>0`$, then $`b_+=b_-`$.
* $`G_2`$: $`x,y,z=-x-y`$ with radius $`a`$, and $`x-y,y-z,z-x`$ with radius $`b`$, where $`a+b=1/3`$. Alternatively add a second center $`1/2`$ on each short direction $`x,y,z`$ of radius $`a'`$ with $`0<a'<a=1/6`$ and $`b=a-a'`$.

In particular for rows distinct up to sign, any equality with parallels requires a touching pair in one direction. If all shifts have common denominator coprime to $`n`$, distinct rows up to sign therefore force the unshifted root classification up to translation.

**Step 2 [1, THM_AFFINE_EQUALITY].** Assume equality. Work on the plane in the balanced metric of Affine Equality Steps 2–7, retaining its normalization $`b_i=g_i u_i`$ of the $`m\ge3`$ directions. Consecutive $`b_i`$ have determinant one in their common lattice, $`b_{i+m}=-b_i`$, and

```math
b_{i-1}+b_{i+1}=k_i b_i,\qquad k_i\in\mathbb Z_{>0}.
```

At a full maximum crossing, translated to zero, let $`R`$ be the vertex radius, $`h_i`$ the maximum Euclidean strip half-width, and $`\phi_i=\arcsin(h_i/R)`$. Consecutive angles are $`\phi_i+\phi_{i+1}`$ and $`\sum_{i=1}^m\phi_i=\pi/2`$. In the phase $`b_i`$, widest centers $`F_i`$ have period group $`\mathbb Z`$, with $`F_{i+2}=-F_i`$ and $`k_iF_i\subseteq\mathbb Z`$.

**Step 3 [2].** If any $`F_i\ne\mathbb Z`$ then $`m`$ is even since some $`k_j=1`$ by the longest-vector argument. All $`k_i`$ on the exceptional parity are divisible by a common denominator $`q\ge3`$, since the full pair of residues modulo two would give period $`1/2`$. If $`q\ge4`$, multiply $`b_i`$ on that parity by two, obtaining a positive recurrence with all coefficients at least two. This contradicts the longest-vector argument again. Thus $`q=3`$ and the exceptional $`F_i`$ have precisely two residues modulo one. In particular the sum of first Fourier phases over any $`F_i\bmod1`$ is nonzero.

**Step 4 [OBJ_WALL_TORQUE, 2].** On a wall $`b_i=t`$ orient any transverse $`b_j`$ to have positive determinant against $`b_i`$. At every crossing on this wall,

```math
\sum_{j\ne i\ {\mathrm{present}}} h_j(s_j)\cos\theta_{ij}=0,
```

where $`s_j`$ is its phase there, $`h_j(s_j)`$ its actual Euclidean half-width and $`\theta_{ij}\in(0,\pi)`$ the oriented angle. Indeed in the centered cyclic polygon from [Root Equality](THM_ROOT_EQUALITY.md) Steps 7–8, take the boundary path between the midpoints of the two edges cut by wall $`i`$. Its displacement is along the wall. The two half-edges cancel and every other direction present contributes once, with displacement $`2 h_j(s_j)b_j/|b_j|`$ up to a common sign. Project normally.

**Step 5 [2–4].** In each $`b_j`$-phase put $`\mu_j=\sum_s h_j(s)\delta_s`$ over lifted centers, periodic of integral period $`g_j`$. Use Fourier coefficients per unit length. Our test asks that

* all positive frequencies below one vanish,
* at frequency one the coefficient equals that of the widest centers alone, multiplied by a nonzero real constant common to each parity (one constant if $`m`$ is odd).

Under either sufficient hypothesis of Step 1 both constants are one. Indeed the first alternative gives only widest centers, periodic with period one. In the second, writing $`a`$ for the least frequency on the primitive character, we have $`g_j=a`$ since its centers are the sole widest ones. Every other frequency $`a'>a`$ contributes a grid of spacing $`a/a'<1`$.

**Step 6 [5].** At $`k_i=1`$ put $`a=b_i=b+c`$, $`b=b_{i-1}`$, $`c=b_{i+1}`$. On $`b_i=0`$ use a real coordinate $`t`$ with $`c=t`$ and $`b=-t`$. Other phases have slope $`d=|\det(b_i,b_j)|\ge2`$ after orientation since in the basis $`b,c`$ their coefficients have opposite strict signs. Summing Step 4 as a point measure in $`t`$ and taking its first coefficient, such a phase contributes zero since it reads frequency $`1/d`$ of $`\mu_j`$. For the two neighbors the widest patterns agree as sets of $`t`$ by Step 2. Their common harmonic factor cancels by Steps 3 and 5, giving

```math
\sin\phi_{i-1}\cos(\phi_i+\phi_{i-1})
  =\sin\phi_{i+1}\cos(\phi_i+\phi_{i+1}).
```

For $`m>3`$ this forces $`\phi_{i-1}=\phi_{i+1}`$ by the sine addition formula since the three angles sum to less than $`\pi/2`$. Thus $`a`$ bisects the angle of $`b,c`$, and $`|b|=|c|`$.

**Step 7 [6].** Suppose $`m>3`$. Choose $`i`$ with $`k_i=1`$. The remaining arc from $`b`$ to $`-c`$ contains $`b-c`$, since an integral unimodular subdivision of this cone containing an interior row must contain the sum of its basis rays. Indeed otherwise consecutive primitive rays straddling the diagonal strictly would have determinant at least two unless they are the two original axes. The two resulting cones are acute by $`|b|=|c|`$. In either, recursive subdivision by sums stops after at most one further insertion. Otherwise a deepest inserted ray has $`k=1`$, and of its two parents one is a sum involving the other and a nonzero vector in this acute cone, so their lengths differ. This contradicts Step 6.

**Step 8 [7].** With no further insertion, $`b+c,b-c`$ bisect the two angles of $`b,c`$. This is the $`B_2`$ fan, with the two diagonals perpendicular. If a further insertion occurs, Step 6 gives $`|b|=|c|=|b-c|`$, hence the three short rays modulo sign have gaps $`\pi/3`$. Two gaps are bisected by longer rays already, so all three short $`\phi`$ are equal by Step 6. No gap can remain unbisected since this would make every short $`\phi=\pi/6`$, leaving zero for a long one. This gives $`G_2`$, equally spaced rays and constant lengths and widths within each parity.


**Step 9 [2,8].** At any crossing of $`r`$ walls the successive angles are sums of neighboring positive half-angles with total $`\pi/2`$, by the radius formula applied there. Thus $`r=2`$ requires perpendicularity and $`r\ge3`$ requires every gap strictly acute. For $`m=3`$ any two directions therefore meet with the third, since the full crossing has no perpendicular pair. Angle sums uniquely determine the three half-angles, so the widths at any crossing are proportional to their maxima. Meeting a widest wall forces all widest, hence only widest walls exist. This gives $`A_2`$ by the unimodular basis property and Step 3.

**Step 10 [2,8–9].** For $`B_2`$, Step 3 gives $`F_i=\mathbb Z`$. Write $`x=b,y=c`$. Where an axial and a diagonal wall meet, both axial walls are present: two diagonals without the second axis would give a triple with a perpendicular pair. Axial widths agree there since the present diagonal bisects their directions, yielding equal half-angles. Taking $`x=0`$ shows each diagonal center integral. Any center $`x=t`$ meets the two zero diagonal walls separately if $`2t`$ is nonintegral, producing triples with each of the two complementary angles of the axes unsplit in turn. Both cannot be acute. Hence any other axial center is half-integral and forces the other axis's matching center with equal width.

**Step 11 [8–9].** For $`G_2`$ use short directions $`x=b,y=-c,z=c-b`$, and long directions $`x-y,y-z,z-x`$. In units $`\pi/6`$ the gaps at a crossing of at least three walls are ones and twos. Five walls are impossible: equations for gaps $`1,1,1,1,2`$ force a zero half-angle. Four alternating gaps $`1,2,1,2`$ violate equality of the alternating sums. Thus we have three equally spaced rays modulo sign, six, or four in positions $`0,1,2,4`$ up to rotation. In this last case the half-angles at $`0,2`$ agree and are strictly smaller than at $`4`$. In particular two walls of a parity always complete the triple of that parity. For any such triple the widths are equal or the two smaller agree.

**Step 12 [11].** For each parity, the oriented sets of lifted centers form a single additive subgroup, also true of the widest centers. Indeed any two prescribed levels give a crossing and force the negative sum on the third, also widest if the first two are widest since maximum widths agree within each parity. Using zero and permuting gives equality and sign symmetry of all three sets, then closure. Widest groups are therefore $`\mathbb Z`$ by Step 2. Denote the full groups by $`A,B`$ for short and long. At $`(x,y,z)=(0,t,-t)`$ with $`t\in A\setminus\mathbb Z`$ there are exactly four walls and only the perpendicular long one opposite the widest short occurs. Hence $`2t\in B`$ but $`t\notin B`$. If $`B`$ had a nonintegral $`s`$, prescribe long phases $`(0,s,-s)`$ and reverse the argument. The perpendicular short phase $`z`$ occurs for **every** lift, with $`3z=-2s`$ after fixing these real long phases. Vary those phases to $`(0,s+j,-s-j)`$ for integral $`j`$. This gives $`1/3\in A`$, hence $`2/3\in B`$ and $`2/3\in A`$, impossible. Thus $`B=\mathbb Z`$ and $`A`$ is integral or half-integral.

**Step 13 [9–12].** All extra half-integral centers, if any, have the same phase radius within their family: in Step 10 vary the diagonal integer freely, or in Step 12 take $`(j,t,-j-t)`$ for any integer $`j`$. For $`G_2`$ with these centers, write the four half-angles in Step 11 as $`u,\pi/6-u,u,\pi/3-u`$ in radians. Then $`\sin(\pi/3-u)=\sin u+\sqrt3\sin(\pi/6-u)`$. The long covectors have $`\sqrt3`$ times the short length, giving $`a=a'+b`$ in phase radii. Total forbidden length over directions equals two by Affine Equality Step 2. This gives the displayed sums and $`a=1/6`$ in this case.

**Step 14 [10,13].** If $`B_2`$ has an extra center and $`b_+>b_-`$, choose $`x,y\in(a,1/2-a')`$ with $`x-y>b_-`$. The possible sums form $`(2a+b_-,1-2a'-b_-)`$, which meets $`(b_+,1-b_+)`$ by Step 13 and $`b_\pm<1/2`$. This gives strict clearance. Swapping signs handles the reverse inequality.

**Step 15 [1,13–14, converses].** Every listed pattern prevents strict clearance. For $`A_2`$ the three cyclic gaps of $`0,x,y`$ would exceed the three radii. For $`B_2`$ without extra centers take representatives of $`x,y`$ in $`(a,1-a)`$; a difference larger than $`b_-`$ in absolute value forces their sum strictly between $`1-b_+`$ and $`1+b_+`$. With extra centers the absolute distances lie in $`(a,1/2-a')`$ so some diagonal is too close. For $`G_2`$ without extra centers, order the short representatives, changing all signs to make their sum one. The least exceeds $`a`$ and successive gaps exceed $`b`$, impossible. With extra centers each short representative lies in $`(1/6,1/3+b)`$ or its reflection. If all are in the first interval their sum is one and the largest exceeds $`1/3+b`$. If just two are there their difference exceeds $`b`$, so their sum exceeds $`1/3+b`$, also impossible. Common negation covers the remaining cases.

**Step 16 [1,5,13].** If rows are distinct up to sign and parallel forbidden intervals do not touch, each direction satisfies the second sufficient condition of Step 1. A second frequency on any direction contributes a grid of spacing strictly less than one in its $`b_i`$-phase, disjoint from the integer centers and confined to half-integers, impossible. Affine Equality then applies with no parallels.

For a touching pair of frequencies $`a,b`$ with coprime-to-$`n`$ shift denominator, eliminate the primitive phase from the two endpoint equations at opposite signs. With $`g=\gcd(a,b)`$ this gives $`n\mid(a+b)/g`$. Yet $`(a+b)/g\le n/2`$ by Affine Equality Step 8.

**Step 17 [checks].** The exact replay tests normalized linear wall balance on the three root patterns, the cone subdivision obstruction on finite fans, and shifted equality including the two alternating patterns.
