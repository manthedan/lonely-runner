# Local Hall obstruction for smooth upper omissions

Addendum to sprint3_centers (“the parent”), written against commit fd415a45. Uses its Steps 1–15, including its
integer certificate. The residue matching idea is motivated by sprint3_permutation, which treats odd
holes near one half. All new arguments here are given directly.

**Step 1 [setting].** Use S,A,B,F,λ,H and either test family of centers Step 1, including its o(n)
assumptions on odd members of B and internal doubling defects. Fix s∈[16/25,67/100], r=0 or 2.
Both may vary with n. For η>0 consider y∈B with |y/n−s|≤η, y≡r mod 4.
On odd integers q/n∈I=(1+s,2) and odd v/n∈(1,2−s) draw an edge q→v when y=q−v qualifies
and gcd(q,y)=1. For η<1/100, inverting y at q leaves only q,v after y by centers Step 4:
q>n+y and q+y>H. A matching has distinct q and distinct v. The two vertex intervals are disjoint.

**Step 2 [packing criterion, uses 3–4].** There are absolute η,δ>0 such that if there is a matching
obeying either condition below, we obtain ≥|A|+δn packed rows in either family, eventually.
The rows are edges of this matching (meaning their terminal trials) and rows from one x∈A
which can be chosen after excluding o(n) low labels. The matching alone is also allowed.
* At most n/3000 right endpoints q are unmatched.
* In every subinterval J of I of length ≥7/50, in each odd class modulo four, at least
  (.99·length(J)/4−η)n matched q/n lie in J. The class refers to q.

**Step 3 [proof by contradiction].** Otherwise take η,δ→0 on counterexamples, n→∞, s converging.
The first condition implies the second up to O(1) rounding, since 1/3000<.01(7/50)/4.
Use the matching in place of the y-trials throughout centers Steps 3–13. Its full size gives
e≥.99(1−s)/2 for e=lim |A|/n. Centers Steps 5–6 are unchanged. At t=x/n≥1/4,
both the interval of length J in centers Step 8 and those of length K in Step 9 have length
≥7/50, since 2t+s−1≥7/50 and 1−s≥33/100.
Trim o(n) endpoints in each class, dominating the deviations |y−sn|. The resulting counts
are still ≥.99 times the respective scaled lengths times n/4, up to o(n).

**Step 4 [deletions].** At a first endpoint of class R or L in centers Step 7 the safe conditions
remain valid after trimming. With r=2, both contact intervals for q≡L are within o(n) of the
Step 8 intervals using common s. With r=0 the same holds for the respective Step 9 intervals.
Indeed the only contacts are q±x and q−y±x, with the sign fixed by the class of the endpoint.
Enlarge the intervals by the maximum deviation in y, still o(n). Deleting all coprime centers
there costs at most the original bound plus o(n), irrespective of the number of different y.
Thus all the price inequalities hold, including the terminal bound for low x unchanged.
Centers Steps 10–13 contradict them.

**Step 5 [Hall consequence].** Retain Step 1 including both o(n) assumptions. Take V⊆[1,H],
|V|≤n+o(n), S=[1,n]∖V and suppose only o(n) b∈B lack their
double in V. Assume o(n²) failures to block indices in one family, or measure o(1) of strictly
clear times. In the latter case o(n²) ordinary indices of the second family fail by the arc
argument of centers Step 15. Delete from the graph the o(n²) edges whose terminal trials fail:
each index recovers y and q. Outside o(n) low labels there are uniformly o(n) failed trials
per x by bounded multiplicity (centers Step 14) and Markov. Any matching from Step 2 left after
these deletions would therefore require |A|+δn−o(n) selections outside F, more than |V∖F|.
Hence some subset Q of the right vertices has >n/3000 more members than its remaining neighbors.
Indeed from all unmatched right vertices of a maximum matching follow unmatched edges then matched
edges back repeatedly. No unmatched left vertex is reached, by reversing an augmenting path.
Each reached left vertex is paired to a reached right vertex and all neighbors of reached right vertices
are reached, giving the deficiency. For an exact cover there are no deletions.

**Step 6 [arithmetic criterion].** Fix ε>0 and any odd 1≤m≤n^(1−ε). For distinct residues a mod m
assign qualifying omissions yₐ with distinct residues a−yₐ mod m and gcd(a,yₐ,m)=1.
Use λₘ(y)=∏_{p odd prime dividing y, p∤m}(1−1/p). If
    W=(1/m) Σₐ λₘ(yₐ) ≥ 99/100,
Step 2 applies, for sufficiently small fixed width η'≤η in place of η on the omissions.
Indeed for q≡a mod m use yₐ, restricting to gcd(q,yₐ)=1, q/n in I trimmed by 2η' at both ends.
This is a matching since q−yₐ are distinct and in the left interval. In one odd class mod 4 and
subinterval J, the count for a is at least n(length(J)−4η')λₘ(yₐ)/(4m)−O(2^ω(yₐ)).
Here ω counts distinct prime divisors. The error sums to o(n) since 2^ω(y)≤C_ε n^(ε/2)
by 2≤p^(ε/2) for all sufficiently large primes. Take η'<η/4.

**Step 7 [many successes].** Retain Step 1 and the size, height and pairing assumptions of Step 5,
without assuming few misses or small measure. Suppose k certificates of Step 2 or 6 use disjoint sets
of actually assigned omissions y. For Step 6 take common fixed ε>0 and fixed η'<η/4 across certificates.
The center s and class r can differ across certificates. Then there are Ω(kn) clear indices
in either family and strictly clear measure Ω(k/n). Indeed either each assigned matching has ≥δn/3
clear trials, or Ω(n) low labels each have ≥δn/3 by deletion and subsequence extraction as in centers Step 14.
In the first branch there is at most one trial per matching per denominator and no repeated indices,
so for the second (ordinary) family use b=k in centers Step 15 to obtain the measure bound, even for growing moduli. In particular exact covers allow no certificate.

**Step 8 [two prime families].** Use the common s,r,η′ of Step 6 with 101≤m=pl≤n^(1−ε) for fixed ε>0.
For distinct odd primes p,l suppose the available
y residues include ±a and ±b, gcd(a,m)=p, gcd(b,m)=l, each with λₘ≥9999/10000.
Then Step 6 holds. Scale CRT coordinates by units so the shifts are ±(0,1), ±(1,0).
On the p by l array excluding (0,0) one may move horizontally at nonzero first coordinate and
vertically at nonzero second coordinate. Here is a permutation, with every pair swapped:
* Pair (0,j), j≠0, with (−1,j) except that (0,1) uses (1,1).
* Pair (−1,0) with (−1,1). Pair consecutive columns 2,3,…,l−1,0 of row 1 in that order.
* All remaining rows move cyclically by one column.
This uses m−1 arrows, so W≥(100/101)(9999/10000)=.99. These criteria do not require an individual
high λ. For instance p=11, l=13 give λ≤12/13 for every omission used.

**Step 9 [three prime families, sharp support law].** Take m=105 and, for j=3,5,7, let Dⱼ consist of
available residues of gcd j with m and λₘ≥9999/10000, at the common scale and class of Step 6.
On two copies of the nonzero residues draw u→u−d for d∈D₃∪D₅∪D₇ and gcd(u,d,105)=1.
A perfect matching suffices since (104/105)(9999/10000)>.99. When a matching fails:
1. If D₅,D₇ contain representatives differing mod 3, then |D₃|≤7.
2. With all three groups nonempty their total size is ≤34. Equality requires all 24 possible D₃
   and every direction of gcd 5 or 7 in a single fixed nonzero class modulo 3.
3. Without all three groups the total size is ≤36.
These are sharp bounds for the residue graph only. Failure does not construct a test cover.

**Step 10 [finite argument].** Multiply by a unit taking a differing pair to 5,7 in order.
Modulo 3 the two scalings agree since the residues are opposite, and modulo 5 and 7 only one
condition each is nontrivial. For the fixed pair 5,7 the replay traverses the subsets of the 24
directions of gcd 3 by adjoining larger elements. Prune at a perfect matching, as adding edges
preserves it. Each prune has a verified bijection and each failure has a verified deficient set,
found by the alternating search of Step 5. Counts of failed subsets of sizes 0 through 7 are
1,14,48,53,44,22,7,1, with none larger. The unique largest for that normalized pair is {12,27,54,57,72,87,102}.
This proves 1. In that branch the total is ≤7+12+8. Otherwise if all groups occur, the last two
share one residue mod 3, giving ≤24+6+4. The sizes 24,12,8 give 3 immediately.

**Step 11 [sharp examples].** Take all directions of gcd 3 and those of gcd 5 or 7 congruent to 1 mod 3.
The nonzero multiples of 3 together with 35 have neighbors only among residues 2 mod 3 except 35.
Indeed from a multiple of 3 one can use only directions of gcd 5 or 7, which cannot lead to 35
by coprimality. From 35 one can use only directions of gcd 3. Thus 35 vertices have ≤34 neighbors.
With all directions of gcd 3 and 5 alone, the 36-direction example has isolated vertex 15.
The replay checks these obstructions. No assertion of sufficiency of the support bounds is made.
