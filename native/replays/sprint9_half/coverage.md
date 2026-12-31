# A positive gap at the covering threshold on selected grids

Chair draft of 27 December 2026. The claim is new to this investigation and needs independent checking. It uses the small-ratio and endpoint arguments in One Hit §§2–10. These were for uniform time. Here a coverage assumption concerns only a chosen union of short intervals, which may have small fixed positive measure. Uniform-time failure alone cannot settle this. [Windows](windows.md) supplies the two replacements for uniformity. The necessary arguments are given below.

## Statement

1. Fix an integer j≥1 and positive constants b,c,C. Use any of the probability laws ν in Windows §1. In particular there are at least cn selected orders and the displacements use intervals of uniformly positive length inside [c,C]. There exist δ>0 and K<∞ depending only on these fixed data with the following property for sufficiently large n. Suppose E is a set of distinct positive integers with

       |E|≤(j/2+δ)n,
       M(v)=max(h,a/n)≥K for each v∈E, where v/D=a/h in lowest terms.

   Then with probability at least δ there are **fewer than j** tests ‖vt‖≤1/n from E. The result is uniform in D. Removing an additional δ′n arbitrary tests from the favorable event, including tests with prescribed centers, loses at most O_{b,c,C}(δ′) by bounded density. For j=1 this yields strict avoidance with positive probability. Both the allowable excess beyond half and the single common bound K are important. See [the ordinary application](majority.md).

2. If the assertion fails, take n→∞, minimum M→∞, |E|≤(j/2+o(1))n and ν{N<j}→0, where N is the number of hits. Write R(v) as in Windows §8. By (1) there,

       ∫N dν = (2/n) Σ_{v∈E} R(v) + o(1) ≤ j+o(1).

   Thus |E|∼jn/2, Σ(1−R(v))=o(n) and ∫|N−j|dν=o(1). The same conclusions hold on replacing all intervals I_q by their middle halves, with law ν′, by either bounded domination or the same formula. Note that R(v) depends on Q but not on the displacement intervals.

3. We also prove and use the uniform-circle version of the impossibility in §2. There is then no restriction on heights or denominators. In that version ν′=ν is uniform and one simply puts R(v)=1. We prove that case by §§4–10 before using it in §11. This avoids assuming any prior covering theorem.

## Short rational ratios at saturation

4. In both cases, for every fixed B<∞ only o(n²) ordered pairs in E have

       H(v,w)=max(v,w)/gcd(v,w) ≤ Bn.                                         (1)

   We give details since an unrestricted assertion of sparsity at this scale would be false. The first step is arithmetic. Consider integer sets X,Y in [U,2U] and [W,2W] with fraction p>0 of edges of gcd at least T>0. Put

       F=p^(5/2) |X||Y| T²/(UW).

   Then F≪1. If F≥η>0 then ≫_η|Y| members of Y belong to some fixed positive rational multiple of {a/b: 1≤a≤P, 1≤b≤Q₀} with PQ₀≪_η|Y|. We use the valuation argument of One Hit §§2–5. Here are the details.

5. For a prime l dividing some current integer restrict the two sets to valuation classes i,k with a positive share μ_{ik} of the edges. Divide the speeds and band endpoints by the corresponding powers. Divide T by l^min(i,k). Keep just the restricted edges. No prime enters and l disappears. Over all reachable states including the starting state, maximize

       F z^(1/20) 1000^(−r),

   where z is the retained vertex-count product divided by the original one, and r counts remaining primes at most a large fixed L. The possible states are finite. At a maximizing state let α_i,β_k denote the proportions on each side in these classes. Comparison with the next move gives, for s=29/50, λ=l^(−2/5),

       μ_{ik} ≤ C_l λ^|i−k| (α_i β_k)^s,

   where C_l=1000^(−2/5) for l≤L and 1 otherwise. The sum of (α_i β_k)^s on any fixed diagonal is ≤1 by Cauchy–Schwarz. Hence no prime ≤L remains, since 1000^(−2/5)(1+2^(−2/5))/(1−2^(−2/5))<1.

6. At a remaining prime maximize α_mβ_m and put x=1−√(α_mβ_m). Each marginal has mass ≤2x outside m. The full diagonal has sum ≤(1−x)^(2s−1) by extracting its largest factor from each summand. Every noncentral diagonal i−k≠0 has sum O(x^s), splitting according to which side differs from m and applying Cauchy–Schwarz after normalizing that side. Thus x≪λ x^s and x≪l^(−20/21). Edges with both indices away from m have total mass O(x^(2s)) by the same bound on both normalized sides, summed with the geometric weights. Edges with one at m and the other at distance ≥2 have mass O(λ²x^s). The loss to |i−m|+|k−m|≥2 is therefore O(l^(−116/105)). Choosing L absolutely large leaves at least half of all edges after removing these losses simultaneously.

7. Use the product J of l^m over remaining primes. For v/J=a/b reduced write v*=ab. On a surviving edge v* w*=vw/gcd(v,w)²≤4UW/T², now in the maximizing state. There are ≤2R vertices on the first side with v*≤R, since a²≤2UR/J and b²≤JR/U. At least p|X|/4 vertices have remaining degree ≥p|Y|/4, so one of them has v*>p|X|/16. Its neighbors have w*≤64UW/(T²p|X|). The analogous rectangle on the second side yields

       p² |X||Y| T²/(UW) ≤512.

   This bounds the maximal objective by 512 p^(1/2) z^(1/20). Comparison to the initial value (losing at most a fixed factor for the small primes) proves the absolute bound on F. If the initial F≥η, then p,z and the current F are bounded below in terms of η. The neighbor rectangle has area O_η(|Y|) and contains ≫_η|Y| members. Reversing the uniform divisions proves §4's arithmetic statement.

8. Apply the bound to dyadic bands of E with counts n a_i, using T=max(2^i,2^k)/(Bn) for the marked pairs in (1). The fraction out of n² from bands i,k is at most

       O_B(2^(−2|i−k|/5) (a_i a_k)^(3/5)).

   Summing pairs where one a_i is small gives an arbitrarily small result by extracting a power 1/10 and summing √(a_i a_k) on each diagonal. Thus violation of (1) gives two bands each of size ≫n with ≫n² edges. Their F is bounded below, so ≫n labels lie in the rational rectangle of §4 with area O(n).

   Remove all powers of a fixed finite initial set of primes from both coordinates of each reduced pair in the rectangle and group by the remaining pair. By choosing this prime set large the number of groups is at most 1/(4(j+1)) times the label count. Indeed the longer coordinate tends to infinity and the proportion coprime to the selected primes can be made arbitrarily small by periodic counting and the harmonic Euler product. Discard pairs where either removed part exceeds a large fixed S. The loss is ≤2PQ₀ times the convergent tail of the reciprocal sum of integers supported on these primes, so at least half the labels remain. This produces ≫n disjoint groups of j+1 with each pair ratio of height ≤S². Inside each group the integers have a common divisor w with all quotients bounded by a fixed L₁. One may divide the first label by the lcm of the denominators of the other ratios to the first, all of which divide it.

   Now ‖wt‖<1/(L₁n) forces j+1 hits. These events have summed ν-probability bounded below. In the sampled case this follows from Windows §§2,8 and Σ(1−R(v))=o(n), since the first labels are distinct. In the uniform case it is immediate. The pointwise count of triggered disjoint groups is ≤(N−j)₊, a contradiction. This proves (1).

## Leaving a hit through its right endpoint

9. Suppose a positive fraction of n labels satisfy v≥σ D n for some fixed σ>0, or work in the uniform case without this requirement. Take the largest ⌊αn⌋ labels for a sufficiently small fixed α>0. Mark the portions of their hits with vt mod 1 in ((1−ε)/n,1/n), for small fixed ε>0. Their total ν′-mass with multiplicity is αε+o(1) by Windows §2 and §2 above, or by uniformity. Discard marked portions from intervals other than the j widest at a common center, counting full intervals of **all** labels in E. The discarded mass is ≤∫(N−j)₊dν′=o(1), since every discarded occurrence has j retained occurrences at the same point. Also remove initial points with N>j or N<j, at a summed cost o(1) by §2.

   Translate each remaining portion of label v to the right by δ_v=ε/(nv), retaining its original mass. For the sampled case choose ε<σc/4. Then the translate stays inside the original sampled union because the middle-half restriction leaves a buffer ≥c/(4Dqn) in time. The density of the total translated mass has bounded L² norm. Indeed it is bounded by a fixed constant times the sum of indicators of retained intervals doubled about their centers. At each identical center at most j survived, so equal-center terms in the squared integral are bounded. Distinct centers from v,w can be within 2/(nv)+2/(nw) in only O((v+w)/n) ordered ways. Their differences are nonzero multiples of gcd(v,w)/(vw) with gcd(v,w) representations each. The length of intersection per pair is O(1/(n max(v,w))). Summing gives O(1). Consequently translated mass on N<j is o(1) by Cauchy–Schwarz, using the lower density in Windows §1 on the original union.

10. The old label has exited, so on mass at least αε−o(1) a new label w enters. For an original position z to the right of the old center, the distance to the new center measured from the old one lies in

       [ z+max(1/(nw), δ_v−1/(nw)), z+δ_v+1/(nw) ].

   Its range has length at most l=δ_v+min(δ_v,2/(nw)). A pair of centers costs at most m=min(δ_v,2/(nw)) of length. The distance is positive and at most 2/(nv)+1/(nw), forcing H(v,w)≥n/3. The number of pairs of centers is at most gcd(v,w)+vw l. After multiplication by m, the gcd part is ≤2/(nH(v,w)). Its sum through Bn is o(1) by (1), and above Bn is O_j(1/B). Send B to infinity. For w≤v the other term vw l m is at most 2ε²/n². For w>v it is at most 4ε/n² and both labels are in the top group. Thus, with a fixed density bound C₃,

       αε ≤ C₃ (O_j(αε²) + 4α²ε).

   Choose α and then ε sufficiently small. This contradiction proves the uniform case as well as the case with a positive fraction of speeds above σDn. The constants in this step do not deteriorate when reducing α or ε.

## What if large denominators come from slow speeds?

11. In the remaining case we may discard o(n) labels to have max v=o(Dn). Indeed for each fixed σ the count above σDn is o(n), so take σ→0 sufficiently slowly. The discarded union has ν-measure o(1) by bounded density. Choose L→∞ with L=o(n) and L max v=o(Dn). On adding an independent uniform shift in [0,L/(Dn²)] to t, the expected number of changed hits among the remaining labels is

       O(Σ_v v L/(Dn²)) = o(1),

   by bounded density and the symmetric differences of intervals. Thus N<j for the remaining labels still has probability o(1) after smoothing. By Windows (3) this now holds for uniform time, contradicting the uniform case already proved. This finishes §1.

12. In this argument one cannot simply apply the uniform result inside a short interval. The sampled fractions supply both the exact leading hit coefficient and enough neighboring times, with separate proofs depending on the actual scale of v. The argument has no smaller-count, ordinary-safety, polynomial-height or external analytic theorem hypothesis.
