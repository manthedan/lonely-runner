# Exact ordinary cutoff at every fixed height

**Step 1 [THM_S8_CUTOFF_ALL, THM_S8_REDUCTION_BANDS].** Use the B₀ convention of THM_S8_REDUCTION_THRESHOLD. Fix real C≥1. For 0<B≤2C test every reduced a/q with 1≤q≤Bn, counting misses when all ‖av/q‖>1/n for speeds v in a subset of [1,⌊Cn⌋]. The least B at which o(n²) misses force vanishing Lebesgue measure of {t: all ‖vt‖>1/n} is

    1 ≤ C ≤ 3/2       B₀ = min(3C/2, 2)
    3/2 < C ≤ 8/5     B₀ = 5C/3
    C > 8/5           d = ⌈2C⌉,   b = ⌈d/2⌉,   R_d = db/(2b+1)
                      B₀ = d−1 if C ≤ R_d, and 2C if C > R_d.

Thus B₀=4 for 2<C≤15/7 and B₀=2C for 15/7<C≤5/2. The right-hand jumps occur just after 3/2 and every R_d for d≥4. In particular R₄=8/5. No size assumption for sufficiency. Below B₀, for **each fixed** ε>0, primitive sets of size ≤(1+ε)n exist for every sufficiently large n with all tests hit strictly (<1/n) and liminf clear measure positive. No conclusion for ε→0.

**Step 2 [1, reduction Steps 2–9].** We prove the formula directly with the P,D,M criterion. Work off finitely many comparison lines with 0<x<y/2, 0<y<2C, and L the rows ix+jy with |i|<y, 0<ix+jy<C. Below B the source order is already tested. On the sufficiency side y>B≥1, any of the following suffices.
* P, a row z<1 with all positive multiples below C in L,
* D, rows z,…,kz in L for an integer k≥1 with max(k,C+kz)<min(B,k+1),
* M, a unimodular change (T,Y) with 0<T<Y/2, 1<Y<B, all output rows in L and second row w+jT with w∈L and 0≤j≤⌈2C⌉.

For failure, including B<1, we exclude even **all nonsingular** M of the prescribed form, so the determinant marks do not enter the elimination. The passage to actual measure, strict coverage and size uses THM_S8_REDUCTION_BANDS. Full B=2C passes directly.

**Step 3 [2, OBJ_S8_CUTOFF_PROJECTION].** Write d=⌈y⌉. For Y=x or y−x with 1<Y<B, a sufficient test is

    ⌊Y⌋ y + C < d Y.                                             (1)

Complete Y=cx+ey (|c|=1) to a unimodular pair T=ax+fy,Y, reducing T modulo Y up to sign to 0<T<Y/2. For 0<v=iT+jY<C with |i|<Y its x coefficient equals ((ae−cf)iy+cv)/Y, of magnitude <d. Thus all such rows belong to L, including T since Y<2C. If Y or a positive Y−jT through j=⌊Y⌋ lies below C, this gives M. Otherwise Y−⌊Y⌋T>C because steps T<C cannot jump (0,C). All multiples through ⌊Y⌋T are then below C and give D.

**Step 4 [3, plateau upper bound].** Let d≥4 and (d−1)/2<C≤R_d. Use B=d−1, except B=5C/3 at d=4. Consider d−1<y<2C. For x<1, P works when dx>C. Otherwise D works with z=x, k=d−2 since C+(d−2)x<(2d−2)C/d<d−1 and also <B.
For x>1 both Y=x,y−x are in (1,B) since y−1<d−1 and for d=4 also 2C−1<5C/3. Put a=⌊x⌋, h=⌊y−x⌋. If a+h≤d−2, summing the two left sides of (1) gives at most (d−2)y+2C<dy. So one succeeds.
If a+h=d−1 and h≥b then hy+C<(2h+1)C≤dh<d(y−x). This leaves d odd and a=h=(d−1)/2. If (1) fails for y−x then z=y−2x satisfies dz≤2C−y<1. Hence C+hz<h+1 since hz<(2C−y)/2 and 2C<d. The first h multiples of z have x coefficients of magnitude ≤d−1 and hz<C. They give D with k=h.

**Step 5 [2–4, low upper bounds].** Use the proposed B at C≤8/5. Step 4 handles y>3. For B<y<2 necessarily C<4/3, and x<1 gives P if 2x>C, D with k=1 otherwise.
For 2<y<3 with x<1, use P if 3x>C. Otherwise C+x<4C/3 gives D at k=1 for C≤3/2, and C+2x<5C/3 gives D at k=2 for larger C.
For 2<y<3 with x>1 put z=y−2x∈(0,1). Use P if 2z>C, or D at k=1 if C+z<min(2,B). If neither works, C>4/3 and z≥2−C. Now Y=y−x∈(1,2) satisfies (1) since x+2z>1+2(2−C)>C. This proves sufficiency everywhere.

**Step 6 [2, low sharpness].** For C≤3/2 and B<min(2,3C/2), choose x slightly below min(C/2,2−C) so C+x>B, and C+x<y<2. Then L={x}. For 3/2<C≤8/5 and B<5C/3, take x just below C/3 with 2x>1, C+x>2 and C+2x>B, and take C+2x<y<3. Then L={x,2x}. These choices have y<2C. In each case P misses the next required multiple, D is excluded by the inequalities and M by rank. The same failure holds on open cells.

**Step 7 [2, high sharpness setup].** Let d≥4, b=⌈d/2⌉, R_d<c≤d/2, c≤C<c+c/d and B<2c. We show failure. Taking c=C proves sharpness in the 2C branch. For the plateau at index D≥5 take d=D−1, c=d/2 and C≤R_D<D/2. This gives the required lower bound D−1.
Adapt the shear of orders Step 2 (OBJ_S8_ORDERS_SHEAR) by choosing the **inverse index** p=d−i, with i=1 for even d and i=2 for odd d. Then p is a unit mod 2d. Its centered inverse L₀ is d−1 for even d and the odd one of (d−1)/2, −(d+1)/2 for odd d. Write A_s for the centered representative in (−d,d) of L₀s for |s|<d. In particular A_p=1, and for odd d, A₂=d−1 since pL₀≡d−2L₀≡1 mod 2d.

**Step 8 [7, list coordinates].** For small positive e take u=(c−e)/d, x=pu+e², y=2du. Then d−1<y<d and y>B. In coefficient coordinates relative to (u,e²), the entire source list is

    W_s=(s,A_s),    1≤s≤d−1.

Indeed the row jx+ly has coordinates (jp+2dl,j), |j|≤d−1. First coordinate ±d is impossible and 0 forces the zero row. The next positive index d+1 exceeds height in the limit. Every displayed row occurs and lies below C. The coordinate change is nonsingular. The projected denominator y−x=(2b+1)u−e² tends to b at c=R_d, from below. Above the switch the allowed range for this projection includes the additional indices j=±b.
All strict exclusions below hold for sufficiently small e and on a neighborhood. A nonconstant affine comparison in x,y restricts to a nonconstant polynomial in e, so finitely many exceptional roots can be avoided. All combinations considered have bounded coefficients for fixed C, including the M rows of Step 2.

**Step 9 [8, P and D].** A P row must have s≤2 since 3c/d>1. When s divides d the multiple at index d is below C by du=c−e and missing. For s=2 and odd d, 2W₂ is below C but 2A₂>d.
For D one has k+1>C+kW_s≥C+W_s (rows here evaluated). For even d, c+c/d>d/2 by c>R_d, giving k≥d/2. Hence ks≤d−1 forces s=1 and 2A₁>d. For odd d, k≥(d−1)/2 so s≤2, and k|A_s|≥d (for d=5 use A₁=−3). Thus D always fails.

**Step 10 [8, M].** Write the two output rows as (r,A_r),(m,A). Since 1<Y=mu+Ae²<B<2c and T<Y/2 we have 3≤m≤2d−1 and 2r≤m. An allowed range |j|≤J<Y is given by

    J=⌊(m−1)/2⌋, except J=(m−3)/2 for odd m>2b+1.

Indeed mc/d>J by c/d>b/(2b+1) for the smaller odd m, and by c/d>(d−1)/(2d) otherwise. The latter inequality follows from 2b>d−1. For any integers j,l with |j|≤J and |s|=|jr+lm|≤d, (j,l)≠(0,0), the combined row is nonzero by rank and its absolute value is <C by du=c−e. Up to sign it must belong to the list. Consequently s=0,±d are forbidden and

    A_s=jA_r+lA.                                                 (2)

For rigor only finitely many such j,l occur. Nonzero combinations with s=0 have nonzero e² coefficient.

**Step 11 [10, nonunits].** For g=gcd(r,m)≥3, j=m/g is allowed and yields s=0. Indeed for m≥9, J≥m/3, and among smaller m only m=6,8 can have g≥3 with 2r≤m, and both have J≥m/3. For g=2 the allowed j cover all residues modulo m/2. Thus all nonzero even s in range are represented, forcing d odd. Both j=1 and 1−m/2 represent r, so (2) gives mA_r=rA. Every even s has A_s=sA_r/r within the range of (2), impossible at 2,4.

**Step 12 [10, units with full J].** For g=1 and odd m≤2b+1 all classes occur, including d. For m=2t only class t can be missed, so d=(2a+1)t with a≥1, t≥2. At s=m and am, (2) gives A=A_m a nonzero multiple of m and a|A|<d, so |A|=m. The indices −d+i and −d+i+2am=d−m+i use the same j since t>i (for odd d also t is odd). Their second coordinates differ by magnitude 2d−m, impossible because |A_{−d+i}|=1 and d−m≥t.

**Step 13 [10, units with short J].** Let m>2b+1 be odd, ρ=2d−m<p. With g=1, the classes omitted by the chosen j range are ±r(m−1)/2, necessarily ±d since (2) must avoid both indices and d<m<2d. Hence r≡±ρ mod m. Replacing T by Y−T if necessary permits using (ρ,A_ρ) as first row in (2). This follows from j=±1 and the invariance of the allowed j range under negation, with l unrestricted. If ρ=1 then j=d−2,l=0 contradicts (2) since (d−2)|A₁|≥d.
For ρ≥3 the two indices d−i and d−i−m are represented with the same j since 0<i<ρ. Thus |A|≤d by A_{d−i}=1, and A≡L₀m≡−A_ρ mod 2d, giving A=−A_ρ. Every represented (s,A_s) therefore belongs to a lattice of determinant 2d|A_ρ| generated by (ρ,A_ρ),(m,−A_ρ).
But indices 1,2 for even d or L₀<0, and 1,3 otherwise, yield two rows of determinant magnitude 2d directly from Step 7. They are represented since the only omitted positive indices through d are m−d and d, with m−d≥3 for even d and ≥4 for odd d. Thus |A_ρ|=1. The value −1 would require ρ+p≡0 mod 2d despite 0<ρ+p<2d. The value 1 requires ρ=p, a contradiction. This exhausts M and proves Step 1.

**Step 14 [2–13, scope].** For initial bands one may therefore decide without prime enumeration. Sufficiency only needs directly tested sources, P,D, and unimodular matrices with second row x or y−x. Below threshold at least one open cell fails even allowing every nonsingular matrix of the reduction. This concerns the decision. The example construction still uses auxiliary primes in reduction Steps 6–9.
The proof is symbolic. The verifier eliminates upper-bound exceptions over real heights through d=64, solves (2) over unrestricted integer A through d=64, checks sparse sources for d=4,…,32 at and above the switches, and tests four finite sets with native exact witness counts and measures. Finite controls alone do not imply an asymptotic measure statement.
