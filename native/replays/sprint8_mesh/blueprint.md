# A single integer scale tests a whole interval mask

1. **Setting [THM_S8_MESH_UNIVERSAL].** Fix integers A,M,D≥1. At each residue modulo M choose any union of mesh bins ((j−1)/D,j/D] for 1≤j≤AD, with no count bound. For real T>1 select the positive integers v with v/T in the union for v mod M. The closed reading also allows every mesh endpoint in (0,A], even isolated ones. Write p_T for the measure where all selected distances exceed 1/T, including measure one for an empty selection. Put

       R=4(A+1),   r=1/(32R³),   B=8192 AMD/r,   N₀=B(1+⌈log₂ B⌉).

   Exactly one of the following holds.

   * The right-closed bins alone hit **strictly** at every time, for **every real T>1**.
   * At **every integer n≥N₀** even the closed reading has pₙ≥r³/(128 A² D³ M²).

   Thus checking zero measure once at any such n suffices, with any rule between these two endpoint conventions. If right endpoints are dropped arbitrarily, coverage can fail even when the underlying bins give strict coverage. A zero-measure test in that smaller selection still suffices for the underlying right-closed bins. For instance deleting the top endpoint from (0,1] keeps pₙ=0 at all integer n≥2 while losing strictness at 1/n. There is no claim of an optimal N₀.

2. **A missed cell.** If the first alternative fails, take a time with all distances ≥1/T at a reduced fraction of order q≤2⌊AT⌋. Such a fraction exists by maximizing the piecewise affine minimum, since every possible slope switch is at such a fraction. In the empty case use order one. For q≤T a strict hit means exactly a selected multiple of q. Replace q by a multiple in (T/2,T] if needed and take any reduced numerator. At q>1 choose the smaller unsigned inverse h (allow equality at q=2). At q=1 set h=0. Set x=h/T, y=q/T. The eligible positive rows of a strict hit through AT are exactly

       ix+jy,      |i|<y,      0<ix+jy≤A,                   (i,j) integral,

   interpreted in residue ih+jq modulo M. This follows by taking the numerator times the speed modulo q. One needs |i|≤2A and |j|≤3A from y>1/2 and x≤y/2.

   In 1/2<y<2A, 0<x<y/2 cut by all horizontal integer y lines and the nontrivial lines ix+jy=l/D for these coefficient bounds and 0≤l≤AD. Keep the mark (h,q) modulo M fixed. There is an open cell with no selected eligible row. To see this, first contract both coordinates slightly, then move a much smaller amount into general position inside the triangle. Equality |i|=y is excluded, and rows exactly on positive endpoints move into the bin on their left. No nonzero row with |i|<y at the original point can be zero since q|i would be required and |i|<q/T. Thus no new eligible selection appears. Interior points of this cell miss even with every endpoint selected.

3. **Uniform square.** Scale by D. Every line now has integral intercept and integer normal of sup norm ≤R, allowing the line 2Dy=D. Choose three noncollinear vertices of the closed cell. Each has common coordinate denominator ≤2R² by Cramer's rule. For each defining inequality at least one vertex has slack ≥1/(2R²), hence the barycenter has slack ≥1/(6R²). Its open square of radius r in sup norm is inside the cell. In the original variables its points stay at least r/D from every integer y line.

4. **Primitive representatives.** In this square scaled back by 1/D and then by n take L=⌊rn/(DM)⌋ consecutive representatives in each coordinate of the prescribed mark (two intervals of length 2rn/D). For n≥N₀ we have L≥1024 log₂(2An). Indeed 2AN₀≤B³ and n/log₂(2An) increases in this range. The mark is primitive modulo M by construction. Each prime p≤L outside M rules out ≤(L/p+1)² pairs by common divisibility. Their sum is bounded above by

       3L²/4 + 2L(1+log L)+L

   using ∑_{m≥2}1/m²≤3/4. Larger primes outside M rule out at most L log₂(2An) pairs since each positive first coordinate has at most log₂(2An) distinct prime divisors, and each such prime forbids at most one second coordinate. Thus at least L²/8 primitive pairs survive.

5. **Measure.** For each surviving pair take the reduced fraction with that inverse. They are distinct, with circular spacing ≥1/(4A²n²). Since the scaled order y stays away from integers, all distances exceed 1/n by at least r/(2ADn), by integrality. Arcs of radius r/(8A²Dn²) about them stay clear even with all endpoints and are disjoint. Now L≥rn/(2DM), giving Step 1.

6. **All frames [THM_S8_MESH_FRAMES].** The first alternative is equivalent to the following universal property. For every real matrix with rows X,Y of determinant one, and every primitive row J modulo M, some nonzero integer column a satisfies |Ya|<1 and either Xa=0 or Xa>0 in a chosen bin of residue Ja. It is also equivalent to this property with |Ya|≤1 and all endpoints allowed. Indeed the strict frame property implies Step 1 by the matrix with rows (1/T,0),(Tt,T), J=(1,0). Zero horizontal cannot contribute there. The weak frame property implies the strict one by applying it with rows (λX,Y/λ) as λ increases to 1 from below. Only finitely many columns can contribute near the limit, so a recurring one has |Ya|<1 and if Xa>0, its horizontal values approach from below inside selected bins.

   Conversely a frame failing even weakly is in an open set of such frames at the fixed mark. Use both signs of the columns, include zero horizontal, and use local boundedness of inverse matrices and closedness of the signed horizontal sets. After an integral determinant-one basis change use X=(x,y), y>0 and x>0, adding a sufficiently large multiple of the second column to the first if necessary. Write Y=((xb−1)/y,b). Approximate (x,y) by (h/n,q/n) with coprime integers in the prescribed residues J, q>0. Step 4 works in any fixed small box with first coordinate bounded away from zero, using absolute values and bounds O(n) for the coordinates. Take l with hl≡−1 mod q and t=l/q+b/(nq). A selected speed v giving a strict hit satisfies

       i=−lv+q·round(vt),    j=(v−ih)/q integral,
       X(i,j)=v/n,          Y(i,j)=n(vt−round(vt))

   at the approximating frame with b fixed. This contradicts the open failure, proving the equivalence. It also shows that finite closed rational interval masks with vanishing clear measure on a subsequence may use the right-closed reading universally, without increasing the height.

7. **Sharp powers [THM_S8_MESH_SHARP].** For D≥40 divisible by four and any M, take all bins through 9/4 except

       U=(1−5/D,1−4/D] mod 0,    V=(1−2/D,1−1/D] mod 1,
       W=(2−7/D,2−5/D] mod 1,

   where the three residue labels mean 0,1,1 modulo M. Use A=3, so bins higher than 9/4 are empty. For all n≥N₀ the clear measure for either reading is comparable to 1/(D³M²) with absolute constants. This sharpness has no speed-count restriction. For the right-closed reading only, a coprime a,b in nU,nV with the indicated marks has a+b omitted, and the inverse of a at that order misses strictly, since a+b<2n and 2a+b>9n/4. Such pairs exist by the counting in Step 4 (use interior points). Step 1 with A=3 now supplies the lower bound even after filling all endpoints. The particular sum a+b might itself lie on an internal mesh endpoint and need not remain omitted.

8. **Upper bound.** Work with the right-closed reading, H=⌊9n/4⌋. The only sums inside the three hole intervals are U+V→W, so there is no doubled hole. Each clear component contains a local maximum at a reduced fraction of order q≤2H. We have q>n since otherwise q or 2q is selected. Write h<q/2 for the smaller inverse. Then h is a hole. If q>H then 2h must exceed H, so h∈nW. If q−h≤H it too is in nW, giving a selected q−2h below every hole. Otherwise 0<q−2h<H since 2h>H, so q−2h must be a hole, which is impossible since q≥2h+n(1−5/D)>(5−19/D)n>2H.

   Thus h,q−h,q are holes, a triple a,b,a+b as in Step 7. There are O((n/(DM))²) such pairs, and at most two fractions per pair. Both 2a and 2b are selected, and their phases at this maximum are ±2/q in opposite order. Moving left or right one of these two reaches distance 1/n within O(1/(Dn²)), since 2/q−1/n≤7/(Dq) and both speeds exceed n. Each component therefore has length O(1/(Dn²)), proving Step 7.
