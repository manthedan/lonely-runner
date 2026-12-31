# A strict majority of translates can be blocked at every base

Chair draft, 27 December 2026. This answers the question in [Orders §11](orders.md). Even **half** of an orbit need not be safe. This gives an obstruction in the original finite races, without truncating the stationary domain. It does not obstruct ordinary clearance.

1. Put
   ~~~
   D=3·5·23·37=12765,     φ(D)=2·4·22·36=6336 < D/2.
   ~~~
   We have B_D=6336. The lower bound holds because every integer prime to D avoids every permitted divisibility. For the upper bound we construct a pattern placing each of the four primes on **every** row. The reverse construction in [Orders §6](orders.md) then gives arbitrarily large counts with only boundedly many edits for which every orbit has fewer than half its translates safe. In the sparse regime this bound is attained.

2. Use row primes in the order 2,7,11,13,17,19,29. Let A consist of all products of these primes with each exponent in [0,T−1], T=10000. For each order h define an additive homomorphism from the seven exponent coordinates into the integers mod b_h. All use coefficient one on the exponent of 2. Choose the following multiplier sets M_h of integers less than h supported on the row primes.
   ~~~
   h=3,  b=2,   M={1,2}
   h=5,  b=3,   M={1,2,4}
   h=23, b=12,  M={1,2,4,8,16,7,14,11,22,13,17,19}
   h=37, b=13,  M=M_23 ∪ {29}.
   ~~~
   For h=3,5 let all other coefficients be zero. For 23,37 use (1,5,7,9,10,11,12) reduced modulo b_h. In each case the images of M_h are exactly 0,…,b_h−1 once each.

3. For each h take the pairs (p,h) where the seven exponents of p are between 0 and T+3 inclusive and the image of p is zero for this homomorphism. These p are prime to D. For every d∈A the unique m∈M_h with image opposite that of d gives p=md among the chosen pairs. Indeed every exponent of m is ≤4. Thus d receives h. There are at most (T+4)^6 ceil((T+4)/b_h) pairs for this h, by varying the exponent of 2 last.

4. The strict counting inequality is the important part. The sum of 1/b_h is 155/156, leaving room for all boundaries. Direct integer arithmetic gives
   ~~~
   (T+4)^6 ∑_h ceil((T+4)/b_h) < T^7 = |A|.
   ~~~
   This is the required pattern. Redundant pairs may be removed. The corresponding finite race can be written symbolically without enumerating a list of this size. Take n=L max A with gcd(L,D)=1, remove the indices LA from D·[1,n], insert the pairs as in Orders §6 and pad to n−1. We can even keep the race primitive. Include d=1 in the rows (already present), take L>1, and note that D itself is retained. The inserted labels DL/h at p=1 for each of the four orders eliminate every prime of D from the common gcd.
   
5. In particular this example does not force a small fraction by emptying the safe set. Dedicate any padding to fresh multiples of D outside the grid, or use Orders §2. For an explicit witness take x=1/n and inspect its D lifts. On this row d=max A every p≤max A·(2·7·11·13·17·19·29)^4, a fixed bound relative to d. At the n-anchor a noncentral hit requires a nonzero integer of magnitude <h/L, impossible for L>37. More directly the phase is p(1+n j)/(h max A), whose nonzero distance is at least 1/(h max A)>1/n. Exactly the unit choices of 1+n j modulo D survive the inserted speeds, since p=md is present for each h there. Choose the finitely many padding speeds D(1+sn), s≥1 distinct, which keep all these lifts at distance 1/n. This gives **exactly** 6336 good translates on this orbit, with no asymptotic input for the chosen L.

6. The construction spends partly overlapping sets of multipliers. It differs from replacing each missing row with one independent blocker, which cannot meet the strict count in the pattern. It also shows why a test based on finding a second good translate at a prescribed displacement by pigeonholing more than half the orbit would need another input.
