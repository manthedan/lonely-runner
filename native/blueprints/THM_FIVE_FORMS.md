# THM_FIVE_FORMS

[THM_FIVE_FORMS](../claims.jsonl) · AI-assisted proof for independent review.

[Yi, Gill, Kim and Bu, Theorem B1.1](https://arxiv.org/pdf/2610.40694v3#page=138) classify codimension-three subtori at $`L<3/13`$. We give an independent parity argument reaching $`L<1/4`$, and include the endpoint for the value sets.

1. **Step 1 [uses OBJ_QUARTER_LIFTS].** Let five nonzero integral covectors on $`\mathbb T^2`$ span modulo two. Suppose no three are collinear. Write $`L=\max_x\min_v\|vx\|`$. Then $`L<1/4`$ precisely for the following lists up to signs and permutation:

```math
B,\quad C,\quad B+C,\quad B-C,\quad 4aB+4bC
\tag{1}
```

where $`a,b`$ are integers and $`B,C`$ independent modulo two. With $`H=|a|+|b|+\max(|a|,|b|)`$ the value is $`H/(4H+1)`$.

2. **Step 2 [uses 1].** Call a row odd if its reduction modulo two is nonzero. At $`y=2x`$ a row $`2w`$ clears the closed quarter threshold iff $`\|wy\|\ge1/4`$. Choose a lift of $`y`$ to real coordinates. At $`x=(y+\beta)/2`$, $`\beta\in\mathbb F_2^2`$, each odd row $`v`$ requires

```math
(-1)^{v\beta}\cos(\pi v y)\le0.
```

When $`vy=1/2`$ modulo one this is automatic. Two independent rows modulo two can be satisfied by the bits alone. On a circle, any two closed tests of measure $`1/2`$ intersect by connectedness. A finite circle coset avoiding $`[1/4,3/4]`$ and invariant under negation must be $`\{0\}`$ by spacing.

3. **Step 3 [uses 2].** Any three nonzero integral forms admit a quarter witness on a torus. Restrict to a circle with all three nonconstant and divide out the gcd. All odd speeds work at a half. For one odd speed, first solve the two even tests at $`y`$ and then choose the bit. For two odd speeds and $`2w`$, cut the $`y`$-circle at all half levels of the two odd speeds. At these levels both odd tests can be met by a bit. So in the absence of a witness $`wy=0`$ at all cuts by Step 2 applied to each half level set. Between the successive cuts surrounding zero both odd speeds can be met, since the cosine signs agree near zero and stay constant until a cut. The map $`wy`$ winds at least once between cuts, a contradiction.

4. **Step 4 [uses 2–3].** With two odd rows Step 3 solves the even tests. For five odd rows, take $`y`$ half-integral with nonzero residue $`2y\bmod2`$ annihilating a least frequent nonzero class of rows. At most one row needs a bit. With three odd rows of distinct classes, set $`vy=1/2`$ for one nonparallel to both even rows. On any component circle of that level both even tests have measure half. For classes $`A,A,B`$ use either $`A`$ row in the same way. If neither is available, each $`A`$ row has a parallel even partner. The two directions are independent. Solve both parallel pairs separately on circles and use a half translation preserving both $`A`$ rows and the even rows to satisfy $`B`$.

5. **Step 5 [uses 2, boundary test].** Assume $`L<1/4`$, with four odd rows and one $`2w`$. Choose an odd row $`J`$ nonparallel to $`w`$ such that the other three odd rows have rank two modulo two. Restrict to $`Jy=1/2`$. Those three rows have a unique nonempty dependence modulo two on a set $`R`$ of two or three rows. If $`vy=1/2`$ also for any $`v\in R`$, all four odd tests can be met since the remaining two are independent. Thus $`wy=0`$ on every such simultaneous level. Indeed its image under $`w`$, if nonempty, is a negation-invariant coset, necessarily missing $`[1/4,3/4]`$.

On every component circle of $`Jy=1/2`$, the equation $`vy=1/2`$ for $`v\in R`$ therefore has only finitely many solutions since $`wy`$ is nonconstant. Between these cuts the bit test succeeds iff

```math
\prod_{v\in R}\operatorname{sgn}\cos(\pi vy)=(-1)^{|R|}.
```

The product is independent of lifts by the dependence. This success is impossible on an open complementary arc because $`wy`$ runs over the circle between its endpoints, or on the whole circle if there are no cuts. Thus every cut belongs to exactly two rows of $`R`$, since each zero is simple and the product cannot change sign.

6. **Step 6 [uses 5].** On this component each row $`v`$ has $`|\det(J,v)|/\gcd(J_1,J_2)`$ cuts, a coset when nonempty. For $`R=\{u,v\}`$ the two sets coincide and are nonempty, since otherwise $`J,u,v`$ are collinear. Equal counts imply $`u\pm v`$ is parallel to $`J`$ for one fixed sign. It takes integral values throughout $`Jy=1/2`$, since every component has a common cut. Hence

```math
u\pm v=2sJ,\qquad s\text{ odd};
```

the integral multiple by $`2`$ follows by evaluating on a real solution $`Jy=1/2`$, and the oddness follows from the negative product of the two cosine signs.

7. **Step 7 [uses 6].** A class of three odd rows is impossible. Two of them $`J_1,J_2`$ are nonparallel to $`w`$ by the no-three condition. By Step 6 the third is of form $`2sJ_1\pm J_2`$ and also $`2tJ_2\pm J_1`$, with signs on the even coefficients absorbed, forcing collinearity. Two classes of size two are also impossible. One pair $`J_1,J_2`$ is nonparallel to $`w`$ in both entries. They are independent over $`\mathbb R`$, since applying Step 6 to a row of the other pair nonparallel to $`w`$ expresses it in their span. Hence both signs occur in $`u\pm v=2sJ_i`$ for the other pair. Adding gives $`u`$ even, impossible.

8. **Step 8 [uses 5–6].** In the remaining pattern write $`A_1,A_2`$ for the repeated class and $`B,C`$ for the others. Since $`B,C`$ are independent modulo two, at least one is nonparallel to $`w`$. Call it $`B`$, so Step 6 and signs give $`A_1+A_2=2sB`$, $`s\ge1`$. Apply Step 5 at $`J=A_i`$ nonparallel to $`w`$. For the other $`A`$, for $`B`$, and for $`C`$, all in $`R`$, the cut counts are $`2sM,M,N`$ respectively with $`M>0`$, by no collinear triple.

The largest cut coset must be the disjoint union of the two others, each of half its size. Indeed with no empty set, the intersections with it partition it. If both intersections are proper nonempty cosets each has at most half its size, forcing equality and then exhausting both smaller sets, since each size is a multiple of the intersection size and equal-sized circle cosets cannot partially intersect. If one intersection exhausts the largest, that identical pair leaves no cuts for the third. An empty set is impossible by $`2sM>M`$. Thus $`s=1`$, $`N=M`$.

9. **Step 9 [uses 8].** Write $`A_1=B+D,\ A_2=B-D`$. If $`C`$ is nonparallel to $`w`$, Step 6 at $`C`$ gives $`D=tC`$ up to sign and $`N=M`$ forces $`|t|=1`$. Otherwise both $`A_i`$ are nonparallel to $`w`$, since neither can be parallel to $`C`$ by no collinear triple. Hence

```math
|\det(B+D,C)|=|\det(B-D,C)|=|\det(D,B)|.
```

Since $`\det(B,C)\ne0`$, this implies $`D=\pm C`$ as well.

10. **Step 10 [uses 9].** At phases $`(Bx,Cx)=(1/4,1/2),(1/2,1/4)`$ the four odd tests succeed. For each pair of phases, the image of $`2w`$ on its fiber is a coset avoiding $`[1/4,3/4]`$. By spacing it is a singleton. Thus $`2w=a'B+b'C`$ with integral coefficients by triviality on the common kernel. At both phase pairs it must vanish, so $`4\mid a',b'`$. This gives (1).

For (1), sort the distances of $`Bx,Cx`$ as $`t\le u\le 1/2`$. The first four rows have minimum $`\min(t,u-t)`$. If this is $`1/4-\eta`$, then $`|t-1/4|\le\eta`$ and $`|u-1/2|\le2\eta`$, so the fifth row has distance at most $`4H\eta`$. Thus $`L\le H/(4H+1)`$. Equality follows by setting $`\eta=1/(16H+4)`$, $`t=1/4-\eta`$, $`u=1/2-2\eta`$, assigning $`u`$ to the larger coefficient and choosing signs so deviations add. All phases are available. See [verify_five_forms](../oracle.py).


11. **Step 11 [uses 3,10, THM_VOLUME_ANCHOR].** For any proper connected $`k`$-subtorus of $`\mathbb T^{k+3}`$ of clearance $`L<1/4`$, maximize $`|F|-a\operatorname{rank}(F)`$ on coordinate rows with $`2<a<1/(2L)`$. By [Codimension Spectrum Steps 2–3](THM_CODIMENSION_SPECTRUM.md) the sublist gives the same clearance and $`1\le s=\operatorname{rank}(F)\le3/(a-1)<3`$. It has at most $`3+s`$ rows. In rank one Step 3 forces four rows. In rank two the maximum inequality forces five. A collinear triple then requires a fourth row on its line. Otherwise clear the triple at a quarter, fixing that phase and using an intersecting pair of closed half tests on a component circle of the remaining fiber. In the four-collinear case the fifth row gives a free coordinate. In all remaining cases represent the five rows using an integral basis of their row lattice to span modulo two, and apply Step 1. The coordinates outside $`F`$ are independent modulo it by the counts, giving a direct product with free coordinates.

12. **Step 12 [uses 11].** Up to free coordinates the subtorus is therefore a four-speed circle or (1). The latter value also occurs for $`1,2,3,4H`$. Indeed at $`t=H/(4H+1)\ge2/9`$ all four distances are at least $`t`$. At any better time $`x\in[0,1/2]`$, the first two force $`2/9<x<7/18`$, and the third then gives $`x<(1-t)/3`$. Therefore $`|x-1/4|<1/4-t`$ and the last speed fails. This proves [Giri–Kravitz Problem 1.6](https://arxiv.org/pdf/2304.01462#page=4) in codimension three for all clearances $`L\le1/4`$, the endpoint coming from $`1,2,3`$ with a repeated speed. By [Contact Compression Step 6](THM_CONTACT_COMPRESSION.md), repeating that compactness and large-speed argument, the accumulation set for codimension four equals the four-speed spectrum in this range as well.
