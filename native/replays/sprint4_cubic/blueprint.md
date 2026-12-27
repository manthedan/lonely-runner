# Clear time as an exact cubic in the replacement choices

Sprint four external proposal on fd415a45. The theorem concerns measure, including its positive values. The graph's THM_GRID_EDGE supplies the additive formula when each multiplier divides every deleted index, including the all-even special case above 2n/3. THM_W67E_SIMULTANEOUS_EQUALITY classifies the zero case above 2n/3 for doubling. Compare also the independent proof and finite witnesses in [the equality proof](../../blueprints/sprint4_equality.md). None is an input here.

**1. Family and conclusion.** For any integer n≥3 put Q=(n/2,n)∩ℤ. Fix D⊆Q and let V(D)=([1,n−1] ∖ D) ∪ 2D. Write X_q=1 if q∈D and 0 otherwise, and X_∅=0. Let p(D) be the length on ℝ/ℤ of the set of times with ‖vt‖>1/n for all v∈V(D). The following polynomial is exact.

    p(D) = Σ_q Σ_w C(q,w) X_q (1−X_{e(q,w)})
           + Σ_{q<r, gcd(q,r)=1} X_q X_r (M(q,r)−P(q,r) X_{z(q,r)}).

The outer indices q,r run through Q. The first sum is specified in Step 3 and the second in Steps 4–5. Every term is nonnegative at every choice of D. The polynomial is multilinear of degree at most three. Only O(n²) terms need be generated even for the full set of switches. A single evaluation takes O(n |D|) arithmetic operations counting gcd as one operation.

**2. The original blockers.** Write u_s=n(st−b_s) with b_s a nearest integer. Ignore the finitely many boundary contacts and ties, which have zero length. Some s in [1,n−1] has |u_s|<1 by the smallest gap among 0,t,…,(n−1)t. At a strictly clear time for V(D), each such s is in D and 1/2<|u_s|<1. Here the lower bound follows from 2s∈V(D). Conversely in this band 2s is strictly clear, since 1<2|u_s|<2≤n−1.

There cannot be two such s of the same sign. Their difference is below n/2 and blocks, contradicting clearance. Thus either one original blocker or a pair of opposite sign has to be removed. A different replacement 2y can only interfere when yt lies within 1/(2n) of a half-integer, since y is not an original blocker. At most one y in Q can do that at any such time, again by considering differences. We identify the interfering replacement exactly below.

**3. Just one original blocker q.** By reflection take qt=b+u/n, 1/2<u<1. Then gcd(b,q)=1 since dividing by a nontrivial common factor gives a retained blocker. Put d=n−q and take the unique w∈[d,n) with bw≡−1 modulo q. For a positive s<n to block one needs |su−jn|<q, where bs≡−j modulo q. The only options are j=0, giving q, and j=1. In the latter class the largest s is w, so no other s blocks exactly when wu<d. The possible w are therefore precisely

    d ≤ w < 2d,   gcd(w,q)=1,       C(q,w) = (2d−w)/(nqw).

Each w gives a unique b modulo q. The interval 1/2<u<d/w and its reflection have the stated total length.

For any y∈Q distinct from q, an insertion 2y blocking here would have |2yu−jn|<q and 2y≡jw modulo q. Only j=0,1,2 need consideration. At j=0 the multiple of q would be ≥3q, too large. At j=2 write 2y=2w+mq. Since 2yu>2n−q=2d+q and 2wu<2d we have m≥2, giving 2y≥2n. At j=1 write 2y=w+mq. We have m≥1 since w<n, and m≤2 since w+3q≥n+2q>2n. Conversely either permitted choice gives d<2yu<d+2q=n+q, so it blocks the whole interval.

If q is even then w is odd and there is no such y. Otherwise take m=1 for w odd and 2 for w even. Define e(q,w)=(w+mq)/2 if it belongs to Q, and ∅ whenever no choice qualifies. It is distinct from q and coprime to q. This proves the first sum.

**4. Two original blockers q<r.** Reflect so qt=B+u/n, rt=C−v/n with 1/2<u,v<1. Then qC−rB=(ru+qv)/n is a positive integer below two, hence equals one. In particular q,r are coprime. Conversely for every coprime pair, solutions (B,C) are unique up to integer translation of time. The interval

    l=max(1/2,(n−q)/r),   h=min(1,(2n−q)/(2r)),    l<u<h,   v=(n−ru)/q

is nonempty since (q+r)/2<n<q+r. Its length in time, including the reflection, is M=2(h−l)/(nq).

To check for other blockers, write the speed and its nearest integer as the integral linear combination a(q,B)+b(r,C). This is possible and unique by determinant one. Then |au−bv|<1, excluding opposite nonzero signs. A single positive coefficient can only be one, and two positive coefficients imply speed ≥q+r>n. Thus the interval has exactly those two original blockers. Both of their own doubles clear.

**5. The third switch.** If a different 2z blocks on this interval, the combination has a,b≥1 (a lone nonzero coefficient must be one by the error bound, giving speed below n) and a+b≤3, since the speed is below 2n. The only possible choices giving an even speed are

    (a,b)=(1,1) for both odd, (1,2) for q even, (2,1) for r even.

Let z=(aq+br)/2. If z≥n set z=∅ and P=0. Otherwise z is in Q and distinct from the pair. The condition |au−bv|<1 becomes |2zu−bn|<q, giving

    P = 2/(nq) · [min(h,(bn+q)/(2z)) − max(l,(bn−q)/(2z))].

This is positive. For (1,1) it equals M. For (1,2), at u=1 we have 1/2<(n−r)/q<1 because q+2r<2n and q+r>n. Hence |u−2v|<1 there and on a nonempty interior interval. The (2,1) case follows by symmetry. Thus Step 1 counts all qualifying times exactly once up to null sets.

**6. Consequences.** The coefficient on three distinct switches is strictly negative exactly when they can be ordered as q,r,z with q and r coprime and 2z equal to q+r, q+2r or 2q+r. All such contributions have the same sign. Above 2n/3 only the midpoint obstruction remains. On the full Q the first example occurs at n=8 on {5,6,7} with coefficient −1/70. For the restricted interval (2n/3,n) the first is n=10 on {7,8,9}, with coefficient −2/315. For each n≥8 the last three consecutive integers of Q starting at an odd q, with q+2<n, give a negative coefficient (take q=n−3 for n even, q=n−4 for n odd). Thus the degree is exactly three for all those n. If the original indices in D are pairwise noncoprime, the first sum is additive and the second vanishes. In particular this recovers the doubled even formula and extends it below 2n/3.

**7. Controls.** formula.py uses the displayed sums. verify.py compares every subset for 3≤n≤22 with the independent exact interval oracle, checks all cubic coefficients there, checks symmetry and support through n=139, and tests larger lists. No conjectural bound on simultaneous replacements is used.
