# Almost no clear time can still require many additions

1. **Statement [THM_S8_SPARSE_COST].** Fix real 2≤C<3 and H=⌊Cn⌋. For all large n there are positive integer speed sets through H with |V|=n+o(n), differing from [1,n] in o(n) places, such that

       least additions for L≤1/n = least additions for L<1/n = r,
       pₙ(V) ≍_C r/n²,                  r≥n exp(−O_C(√log n)).

   Additions must be through H. Denote this large r by Rₙ. For each integer 1≤r≤Rₙ both repair counts equal r in a corresponding example and pₙ≍_C r/n². A single o(n) bound on distance to [1,n] works for every such r. In particular no fixed positive power of pₙ can bound the repair fraction up to a constant even at height 9/4 under the asymptotic cap. This does not give examples at size exactly n. We use THM_S8_FAREY_LINEAR and the thinning idea of reduction Step 8, reproduced here. No removal result is needed.

2. **Three short intervals.** Choose u<v<1 sufficiently close to 1 that 2u+v>C and u+v>2C/3. Put w=u+v. We have u>1/2 since v<1 and 2u+v>C≥2, hence v<1<2u<w<2v<2. Take disjoint fixed small open intervals U,V′,W about u,v,w with closures inside (0,C), the first two below 1. Require W above 2C/3 and below 2. Within their union a sum of two points can belong to the union only in U+V′→W, by shrinking around the centers. Require the strict bounds also on the closures. Also min W+min U>C (here min denotes infimum), and the diameter of W is below inf U.

   First take all speeds through H except r triples

       a_x=A+Dx,        b_x=B+Dx,        c_x=A+B+2Dx

   in nU,nV′,nW respectively. Here D≥1, (a_x,b_x)=1 and the integer index set has no nonconstant three-term arithmetic progression. The only sums within the holes are a_x+b_x=c_x, since i+j=2k forces i=j=k. All triples are disjoint.

3. **Exactly r additions.** At order c_x take the reduced numerator inverse to a_x. All possible weak hits are precisely a_x,b_x,c_x since n<c_x<2n and adding c_x to any of the three exceeds H. These r disjoint tests require ≥r additions. All distances for remaining speeds are ≥2/c_x, giving a uniform margin ≫_C1/n. By the slope bound H and reduced-fraction spacing these times contribute disjoint clear intervals of length ≫_C1/n² each. Use open arcs of radius min((2/sup W−1)/(nH),1/(8n²)).

4. **All other misses.** At any reduced fraction of order q≤2H without a strict hit, q>n. Indeed q≤n requires q and 2q omitted. Write h<q/2 for the smaller unsigned inverse of the numerator. It is a hole. If q≤H then q−h and q are also holes, giving one of the displayed sums. If q>H, then q>2n, so 2h must exceed H since no doubled hole is a hole. Thus h∈nW. If q−h≤H it too is a hole in nW, whereas q−2h is a positive strict hit below every hole, impossible. Consequently

       q>H+h,          q>3n,          q<3h

   for large n, by W>2C/3 and C≥2. Both q−2h and 3h−q are positive and below h, and give strict hits if selected. They must be holes and add to h. Each triple therefore accounts for at most six fractions in total, allowing both choices of summand and both signs. Restoring every a_x now hits all these fractions strictly. The same reasoning applies to the remaining two sets of holes, which have no sums. A maximum of the minimum distance occurs at a fraction of order ≤2H by the affine intersections, giving strict hits everywhere. Before repair THM_S8_FAREY_LINEAR gives pₙ≤72r/(nH).

5. **Preserving all hit times.** Use two coprime squarefree products P,Q of primes >4 with D=PQ≤log n, both tending to infinity, and both φ(P)/P,φ(Q)/Q tending to zero. For example take successive disjoint finite blocks of primes, each with reciprocal sum ≥1, assigning them alternately to the two products until the next whole block would cross log n. Such blocks exist by the divergence of the harmonic series and its Euler product upper bounds. Arrange A≡0,B≡1 modulo P, and A≡1,B≡0 modulo Q.

   Thin the set of Step 2 by retaining every selected speed through n and retaining a higher selected speed z if, for at least one R∈{P,Q}, it is coprime to R or divisible by R. This retains only o(n) high speeds by periodic counting with endpoint error O(P+Q). At any time choose the smallest positive v≤n with ‖vt‖<1/n, available by pigeonhole on 0,t,…,nt. The nearest integer l to vt is coprime to v by minimality. In particular l=0 forces v=1 and this speed is retained for large n. If v is omitted then R|v for P or Q. For any weak hit z of the original set with nearest integer j,

       |zl−vj|<C+1<4.

   A zero determinant forces v|z, otherwise z is coprime to R. In both cases z survives, so the sets of times with a strict hit and with a weak hit are each preserved. The same proof works after restoring every a_x. The lower and upper repair counts are unchanged.

6. **Indices and offsets.** Put m=⌊δn/D⌋ with δ>0 sufficiently small depending only on the intervals. Choose A,B independently in their CRT classes, each uniformly from m consecutive representatives spaced D starting at or just above un,vn. For any indices 0≤x<m the interval requirements hold. For fixed x, no prime dividing D divides both labels. For any other prime p≤n the chance of a common factor p is at most (1/p+1/m)². Their sum is ≤3/4+O((1+log n)/m+n/m²)<4/5 for large n by comparison with ∑_{j≥2}j⁻²≤1/4+1/2. Thus some offsets retain at least a fifth of any chosen indices as coprime pairs.

7. **Digit construction.** Put d=⌊√log m⌋ and b=⌊m^(1/d)/2⌋. In base 2b use d digits in [0,b−1]. Take the most populated level of the sum of squared digits. This has ≥b^d/(1+d b²)≥m exp(−O(√log m)) elements by b≥m^(1/d)/4. A three-term progression would hold coordinatewise without carries, and equal squared norms force all three equal by strict convexity. Step 6 gives the required lower bound. The retained size is o(n) since D→∞. Taking a subset gives every smaller r. For r=Rₙ, r/n≥exp(−O_C(√log n)) and pₙ=O_C(1/n), so pₙ^α=o(r/n) for every fixed α>0.
