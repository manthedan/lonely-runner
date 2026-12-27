# When simultaneous doublings preserve equality

External sprint four draft on fd415a45. This is a separate finite statement. The audited THM_W67E_SIMULTANEOUS_EQUALITY already treats the exceptional range in the upper-odd theorem and all doubled holes above 2n/3. The statement below includes arbitrary mixtures with holes down to n/2 (open) and gives a strict witness in a specified finite interval of denominators. The extra range only adds exclusions. For prior sufficiency and exact measure see native/formalizations/replacement-rigidity/README.md §3 and THM_GRID_EDGE.

**Step 1. Theorem.** Fix n≥3. Take any D⊆(n/2,n)∩ℤ. Let V=([1,n−1]∖D)∪2D. Then

    max_t min_{v∈V} ‖vt‖ = 1/n

if and only if every y∈D has the gap property

    gcd(y,z)>1   for every integer n−y≤z<2(n−y).

If any gap fails there is a strictly clear reduced fraction with denominator in (n,2n), obtained in Step 2. A positive integer dilation of V has the same maximum, by surjectivity of multiplication on the circle. The displayed denominator interval is for the undilated set. Every undilated list has weak clearance at 1/n because none of its speeds is a multiple of n.

**Step 2. A witness immune to the other insertions.** For y∈D set d=n−y. If z∈[d,2d) is coprime to y, let q=2y+z and take b inverse to y modulo q. Then n<q<2n. The only possible blockers at b/q, using ≤1/n, have residues 0,±y modulo q. Since q−y≥n, q+y>2n and 2q−y>2n, after deleting y the only possible blocker besides q is q−y.

* For even y, a failed gap gives an odd z. Both q and q−y are odd and hence absent.
* If D contains any odd y, take the largest such y. Choose the unique power of two z in [d,2d), allowing 1. When z=1 we have q−y=n and q=2n−1, both absent. When z≥2 the label q−y is odd. For z≥4, q/2=y+z/2 is a larger odd label than y, so it is outside D. At z=2 we have d=2. If q/2=y+1 is in D, use that even label instead with its gap witness 1. Otherwise q itself is absent.

This constructs a strict witness whenever any gap fails. It also proves that every gap label is even.

**Step 3. Sufficiency.** Assume all listed gaps. Every y∈D satisfies y>2d, since otherwise d≤y−1<2d would be coprime to y. Suppose a time t is strictly clear. Among the n points jt modulo one for 0≤j<n there are two with circular distance ≤1/n by summing consecutive gaps. Their index difference must be some y∈D. Reversing the sign of t if necessary, write yt=b+h with b integral and 0≤h≤1/n. The presence of 2y forces h>1/(2n). Also b is coprime to y, since otherwise dividing y and b by their common divisor gives a blocker through n/2.

Take z₀ in [1,y) with bz₀≡−1 mod y. If z₀<d use w=z₀+y. Otherwise use w=z₀. Both choices satisfy 2d≤w<n by the gap and y>2d. The integer w is coprime to y, so it is odd and thus present. Yet

    ‖wt‖ ≤ (1−wh)/y < (1−d/n)/y = 1/n

because wh<1 and h>1/(2n). This contradiction proves the criterion.

**Step 4. Checks.** verify.py checks the witness directly on 32,764 lists for 3≤n≤28 and independently evaluates the exact maximum with native/oracle.py through n=12. At n=74 the gaps for 70 and 72 hold simultaneously, so either or both can be doubled. The proof permits any number of simultaneous replacements satisfying the stated hypotheses. No claim of priority is made.
