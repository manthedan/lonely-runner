# Wave 34B — a parity barrier and forced concentration modulo 6

1. **Scope.** Let 2 < C ≤ 9/4. Use x for normalized position, Haar probability for marks, and zero extension.
Write f_d(x,j) for the conditional mean modulo d. For any actual weak limit with mass ≤1 and p_n→0, define
H_d as the product measure on (0,2) times uniform residues where f_d ≥ h_d.
We prove h_6=9999/10000, h_12=4999/5000 give H_6 ≥ 351/344960 and H_12 ≥ 78/2695.
Consequently the full 2,3 marginal is ≥.999 on measure ≥(9/10) H_6 by conditional Markov.
Separately we solve the necessary-inequality feasibility question.

2. **Frame audit [THM_ALL_RAYS 8–9].** Work up to signs with primitive coefficient pairs, fusing multiples before averaging.
In a strict determinant-one rectangle |X|<C, |Y|<1 the determinant of two distinct directions has
integer absolute value in [1,2C), hence in {1,2,3,4}. All strict frames of at most four rays admit
THM_FOUR_RAYS after fixing primitive inputs at 2,3. For four rays THM_TERNARY_CARRY needs just 2
exactly when no determinant is 3 (with determinant 3 fix that prime and use the ≥5 test). For fewer rows normalize via a basis pair and unary unit rescalings
over the retained product to a subset of x,y,x+y, then pad with zeros up to x,y,x+y,x−y.
A single primitive ray is certain directly. The midpoint (q,h,q-h,q+h) has determinants 1 five times and 2 once.
For q>max(1,2C/3), q<2, 0<h<q/2, shear zero, 2q-h>C, so only those four can occur.
The determinant test concerns actual rays, not arbitrary simultaneous enlargements of a moving list.

3. **Barrier [2].** Take f=t on odds and 1−t on evens throughout (0,2), zero elsewhere, 0<t<1/3 rational.
This has mass one. Use the capped sum of individual terms as the fused marginal, identical at both projections.
Any eligible double within height 2 makes that ray full. Otherwise there are at least three directions within height 2.
Indeed the rectangle at 2 contains a nonzero point of the index-two kernel of the mark parity by Minkowski
(enlarge slightly and use discreteness away from boundaries). Rescale by (X/2,Y) to the unit sup-norm square.
The lattice determinant is 1/2 and every nonzero vector has sup norm >1/2 since no double fits. A generic translate of its half-square has mean count 2.
If only one pair ±u occurs and no double, every translate has at most two points a.e., whose difference
must be ±u. The mean count of ordered pairs with difference u must then be one, but equals
2(1−|u_1|)(1−|u_2|)<1 since the sup norm exceeds 1/2. This excludes one direction.
Return to the original rectangle. If just two independent vectors occur, they form a basis by reducing coset representatives into the
centered parallelogram (strictly inside). Choose positive horizontal coordinates x≥y. Equal vertical signs
give their difference. For opposite signs U,−V one needs x+y>2 and U+V>1 to avoid a third.
Then 1=xV+yU forces y<1 and hence V>1/2 to avoid a double, giving 1≥(x+y)/2>1.
All statements ignore null boundary lines. Generic shears and horizontal inputs suffice.

4. **All lists [3].** With no double there is at least one even and at least two other entries.
Thus S≥1+t, m=1−t, S+m≥2, m>2/3. With a full ray all tests hold directly.
This proves the linear sum bound even before Q/D/L integration, and both requested nonlinear disjunctions
whenever applicable. The even-kernel argument also covers arbitrary longer lists. Strict lists at C
contain the height-2 list. Q pure, D limiting and L line rows follow by enlargement and translation
continuity on nonconstant images as in THM_BINARY_CONTACT 9. Equivalently perturb any strict C cell
off height-2 boundaries. In the Step 2 midpoint range M≥3/2 from q,h,q-h alone.
More generally every fused frame has scalar sum ≥3/2 or a full ray, so scalar equality needs just one full row.
At q=9/5, h=1/5+(C−2)/2, marks q,h odd and primitive at 3, q+h is eligible but above 2.
Here S=1+t, so t=1/3 fails and the cutoff is sharp through t≤1/2.
For t=1/4 the equality S+m=2 contradicts the THM_FOUR_RAYS inverse (neither a full row nor four 2/5 means).
This persists on an open set. THM_SCALAR_MIDPOINT Step 2’s strengthened odd price also fails there. Also the right strip is empty, contrary to THM_UNIT_PRESSURE in Case 1.
This survivor works down to 2 from above for inequalities alone. No actual cover is asserted.

5. **Branch screen [4].** For mod-6 values in quarters constant on (0,1),(1,2), call the vectors A,B.
Test pure A_i+A_{2i}, A_i+B_{2i} ≥1 and the four-ray inequalities on (A,A,B),(A,B,B)
at each primitive residue pair with sum as third index. These triples occur by Step 12 below
(e.g. positions .90,.91 and .25,1.20). For fixed A raise each B lower bound minimally for the
first triple, then branch on B under the mass budget. Exactly four pairs survive, including Step 4
and both grids. This is a search filter. Step 4 certifies its parity example over the entire continuum.

6. **Local price [2, THM_FOUR_RAYS, THM_TERNARY_CARRY].** Take three unary activations on x,y,x+y
satisfying the full-or-sum-two rule. Fix any primitive pair modulo 6. Let S,m be the sum and maximum
of the three conditional means there. Call a symbol heavy at H=.9999 and put T=1.539.
We prove S≥1 and, unless a row is heavy, S≥1.5. Further, if S<T and no row is heavy,
each row has one heavy lift modulo 12, other lift ≤.2, and mean ≤.75.
The digit argument adapts the sibling obstruction in THM_TERNARY_CARRY 9 and grouping in THM_SCALAR_MIDPOINT 3.
Use finite upper quantiles as in THM_FOUR_RAYS Step 2, including 2,3,5 and at least two digits at 2.
Pass by convergence of all the indicated means and closed alternatives. Work first at finite precision.
Integrate primes ≥5, then higher ternary digits, then higher binary digits, each from the top down.

7. **Deficit control [6].** At any stage after primes ≥5, for deficit t of one row and sum W of partners,
t≤Pr(ρ≤W)≤3W² as in THM_FOUR_RAYS Step 3. Only primes ≥5 enter ρ since lower 2,3 digits are primitive.
Higher digits preserve individual uniformity on fixing any output, by the unit determinants.
Thus a heavy deficit costs W≥10t. If S<T and m>.75 then m>H. Indeed t=1−m<.25, W<.54+t.
Use THM_ODD_TRIPLES Step 5's inverse 90th moment bound 21 beyond 23. With r,w the product and
probability for each divisibility pattern from 5 through 23, for consecutive a,b in
(1,8,355,1428,2247,2344,2500) the sum of w min(1,21((5400+b)/(10000r))^90) is <a/10000.

8. **Five [7].** With full binary and ternary inputs fixed, S≥T or a heavy row.
Otherwise m≤.75. Adjoin zero on x+2y. Before the first digit at five THM_FOUR_RAYS Steps 2–10
give sum ≥1.6 or a symbol ≥.99999. Mark symbols ≥H in the three rows. Each has at most three
marked symbols and their total B≤7. At B=0 average on an unused affine direction avoiding zero.
Otherwise round marked symbols up to one. On punctured points N missed by all marks the sum is ≥1.6.
For some integer d from 1 to 5, 1.6|N|−Σ_lines (|N∩line|−d)_+ ≥ d(7.7−B),
summing over the fifteen row lines. verify.py tests all 13575 masks. Capping multiplicities at d
forces rounded total ≥7.7, contradicting 5T+7(1−H)<7.7.

9. **Higher ternary [8].** At an unpunctured digit absorb carries. The same alternative passes to means.
Exclude a whole heavy row. With no heavy symbol average. With one, other entries u,v of that row
give total ≥H+u+v+3T−3(u+v)/2≥3T. Two parallel give ≥2H+3T−2u≥3T for remaining u.
Two transverse leave four points of multiplicities ≤2, giving ≥2H+2T. Three leave at least two
points sharing at most one symbol, giving ≥3H+2T−1. Four leave one, giving ≥4H+T. Five pay directly.

10. **Binary [7,9].** Pass the weaker threshold 1.5 or heavy through each higher digit.
With no whole heavy row, zero heavy symbols use averaging. One leaves two points sharing entry u,
giving total ≥H+3−u≥3. Two give ≥2H+1.5. Three either miss a point or are concurrent.
In the latter case each has an exclusive point, so with V the total nonheavy mass the total is ≥3+.7V
by Step 7. If a whole row is heavy, Step 7 still gives S≥1. For S≤1.656 and m≤.828 only zero or concurrent can occur,
since in the one-symbol case u≤1.656−H. At S<T concurrence gives V≤.078/.7 and the bounds of Step 6.
In particular a nonheavy parent of sum <T has m≤.75 by Step 7, so only zero or concurrence is possible.

11. **Carry [10, adapting THM_TERNARY_CARRY 9].** Suppose S<T without a heavy row and no heavy
outgoing symbols. By Step 7 m≤.75. All four children have sum ≥1.5, hence ≤1.656 by averaging.
Each individual entry is ≤ its parent plus .078 by conditioning on its digit and averaging the other two.
Thus every child has only zero or concurrent outgoing heavy symbols if another digit remains.
One concurrence forces all four since any two children share an output. This selects lifts
X_i,Y_j,Z_k of i,j,k modulo two to residues modulo four satisfying X_i+Y_j=Z_{i+j mod 2}
for all pairs after subtracting compatible fixed prefixes. Subtract the two equations in i and
sum over j to get twice an odd difference zero modulo four, impossible.
Descend to a child of no larger sum. It still has no heavy row or outgoing heavy symbol.
At exhaustion Step 9 is contradicted. This proves Step 6.

12. **Real rows [2].** P uses f(x,r)+f(2x,2r)≥1 for x in (0,3/8) or (3/4,1),
by the pure construction of THM_BINARY_CONTACT 7 at height 9/4 (denominator between 9/4+2x and 3)
for the first interval. For the second use columns (x,0),(z,−1/x) with any z>0.
Only the first ray and its double fit. Almost every input has positive-measure primitive partners. O and M both have just
X,Y,X+Y of pair determinants ±1. For O take denominator X+Y<2, shear zero, 2X+Y,X+2Y>9/4.
For M take Y>9/8, X>0, X+2Y<3. Use columns (X,R),(Y,−S') with YR+XS'=1.
Start R=(1+X)/(Y+2X), S'=2R−1, increase R slightly retaining 2/3<R<1, 0<S'<1.
Then R+S'>1 and 2R−S'>1 exclude opposite signs and two X with at most one Y.
This mixed frame is the geometry in bounded-height/height-mill/README.md §3 at the pinned commit.
All rows remain valid by zero extension at smaller heights.

13. **Unary prices [6,12].** In a mod-6 cell put D=1 if the mean exceeds .75 or both lifts exceed .2,
and zero otherwise. Write h for the heavy indicator and k for the fraction of lifts ≥.9998.
For each primitive input pair Step 6 gives
S+.539Σh ≥1.5+.013ΣD and S+.539Σk ≥1.539.
Indeed a heavy row has both lifts ≥.9998, and concurrence gives Σk≥1.5.
Average at three uniformly over the six nonzero points on the three kernels. Each form vanishes on two points and takes each nonzero value twice.
This gives the same inequalities on parity-conditioned averages. All prices are unary, so affine
line restrictions with nonconstant images follow by translation in L¹ even at cell boundaries.

14. **Packing [13].** ROWS in verify.py uses units 1/16. P i integrates uniformly on bin i,
with coefficients 1/2 on both parity means there and the even means in bins 2i,2i+1.
O,M l u v w a b integrate along linear interpolations l→u and v→w with input parities a,b.
Use the last integer divided by 542878200 as multiplier. The oracle checks exact load 1/2
per parity per bin through 2 and total triple multiplier 32/5. Divide by 16. The base price is one.
Write R_e for the triple part of the load (≤1/2), constant per bin, and bars for parity averages.
Hence mass through 2 plus .539 H_12 is ≥1+.039(2/5). Likewise mass through 2 plus .539 H_6
is ≥1+.013∫Σ_e R_e(x) D̄_e(x) dx.

15. **Doubling [12–14].** At pure x for each ternary residue j, at least one D among the two parities
at x,j and even class at 2x,2j equals one. Otherwise a lift at 2x has mean ≤.2, forcing mean ≥.8
at the corresponding parity of x by P (doubling transports that mod-6 cell uniformly to the lift).
Take I the bins of width 1/64 indexed by 3,4,5,20–23,48–63 starting at zero.
I and 2I are disjoint. The last integral is ≥∫_I min(R_0(x),R_1(x),2R_0(2x)) dx=27/640.
This yields Step 1. High-density profiles remain open. The barrier does not test the inverse or saturation.
