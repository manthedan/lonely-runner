# Ordinary clearance with about half the speeds in one grid

Chair draft for independent review. The statement is uniform in the integer dilation D. It does not require a given safe time. The hard new step is [Coverage](coverage.md), which concerns what can happen inside the unions of short intervals in [Windows](windows.md). A core containing half the speeds by itself is insufficient for this argument.

## A test on the original list

1. Let V be a set of n−1 distinct positive integers. Fix D≥1. Write v/D=a/h in lowest terms and put M_D(v)=max(h,a/n). There are absolute η>0 and K<∞ such that for sufficiently large n the following conditions imply **strictly safe length at least η** at radius 1/n.

   * Between (1/2−η)n and 3n/5 speeds belong to D·[1,2n].
   * Apart from at most ηn exceptions, all remaining speeds have M_D(v)≥K.

   In particular this covers the case of an exactly half-sized block with all other speeds sufficiently fast, or all their denominators relative to D sufficiently large. Both phenomena may occur together. The threshold K is existential. None of the speeds has an upper bound. There is no requirement that any of the speeds form an interval.

2. More generally take a fixed B≥1, and let A={m: Dm∈V, m≤Bn}. Suppose at least γn distinct integers q in [γn,(1−γ)n] have no multiple m q in A with

       m ≤ B/(1−q/n−γ/2).                                                       (1)

   Then the same conclusion holds with constants depending on B,γ if at most (1/2+η)n speeds lie outside D·A, of which at most ηn have M_D(v)<K. The list can even have a larger total size provided these outside bounds hold. This is a test for low multiples at the specified dilation. There is no change of scale.

3. To prove §2 let x=q/n. For each indicated q choose Y uniformly on

       [(1−x−γ/2)/B, (1−x−γ/4)/B].

   At t=(U+Y/n)/(Dq), U a unit modulo q, an index z∈A not divisible by q has normalized initial residue zU mod q at least one from zero on either side. Its displacement zY/n is positive and ≤1−x−γ/4. The resulting distance to q times the integers is strictly greater than x. If z=mq, then mY>1 by (1), and m≤B/γ, so it too is strictly safe for large n. These statements hold on every lift and throughout every window. Removing q with β(q)<b leaves ≥γn/2 choices for a sufficiently small fixed b, by the second moment in Windows §7. The union has bounded density under the sampling rule of Windows §1. Use Coverage §1 with j=1 on the speeds of M_D(v)≥K outside the block. It leaves a fixed probability. The remaining exceptions consume at most O_{B,γ}(η) by the same density bound. Reducing η gives the claimed positive length by a second use of that bound.

4. To see §1, use B=2. For x=q/n consider the intervals

       (2/3,1),   (1/6,1/3),   (1/24,1/12),   (1/2,2/3),

   retaining **only odd q** in the last interval. Trim each end by 1/1000. In the first interval m q≤2n permits only m=1,2. In the next two, (1) permits only 1,2 for any sufficiently small fixed γ. In the last interval m q≤2n permits only 1,2,3. The resulting lists of eligible indices for different q are disjoint. Indeed in the two small intervals taking doubles gives disjoint adjoining intervals, all below 2/3. In the high interval the doubles lie above 4/3. For the last group its doubles lie between 1 and 4/3. Its singles and triples can meet only the other groups' doubles in the indicated ranges, which is impossible by parity. Orders in this same group have disjoint candidate lists by the ranges of their first three multiples. Before trimming the number of orders is

       (1/3 + 1/6 + 1/24 + 1/12)n + O(1) = 5n/8 + O(1).

   The trimming loses less than n/100 for large n. Thus at |A|≤3n/5 linearly many orders meet §2, for instance with γ=1/1000. This proves §1. Using all the low dyadic intervals instead would change the arithmetic constant. The purpose of the packing is to exhibit a regime extending across the half-count threshold.

## A version with a larger fraction in a shorter grid

5. At B=1 each missing q in the indicated range away from n/2 automatically works. If q<n/2−γn only m=1 can occur in (1), while if q>n/2+γn only m=1 is possible by size. Consequently for every fixed ρ>0 there are η,K such that

       (1/2−η)n ≤ |V∩D·[1,n]| ≤ (1−ρ)n,
       #{v outside that grid : M_D(v)<K} ≤ ηn

   imply strict length at least η. Take γ small in terms of ρ and remove the end ranges and the middle range of width 2γn. For all still larger grid populations one may instead invoke the separately reviewed near-grid orbit proof, with ρ chosen there, obtaining ordinary **closed** safety. Thus the upper population restriction in this shorter-grid version can be dropped for closed safety. Using strict length throughout would fail even for the original ladder.

6. These statements are stable under o(n) arbitrary further speeds at the same radius whenever positive length was obtained, by a union bound. In particular two arbitrary speeds outside such a stationary list do not create a two-odd-speed obstruction. The zero-length regime in §5 is different. Its treatment uses the orbit argument with the full n−1 speeds.

## Comparison and limits

7. Adelic Rays §1 (repository file native/blueprints/THM_ADELIC_RAYS.md) obtains an almost-every-order consequence at adjusted dilations from a fixed strict majority in a bounded rational region. Units §1 treats a low multiple condition via a tail count or a residue-balance hypothesis. The new application uses the full numerator sampling law at one original dilation, permits slightly more than half the labels outside the low block, and imposes an explicit exclusion on the nearby rational speeds in that complement. The arguments are different in scope. Neither earlier theorem is assumed here.

8. The exclusion matters to the proof. For instance if E contains m q at every tested order (take D=1) then at windows with mY<1 it blocks that entire order. Exact divisibility can defeat the first-moment estimate at bounded M. More decisively, take V=[1,n−1] and D=2. Its even speeds give an asymptotically half-sized block in §1, and its odd speeds all have M_D(v)=2. All ordinary safe times are reduced n-grid points by the gap argument of Consequences §2. Strict length is zero. Thus removing the arithmetic condition while retaining that conclusion is impossible. Nor do these arguments guarantee that an arbitrary minimal cover contains half its labels in a dilated linear interval. No contradiction for unrestricted lists is claimed.
## A necessary growth statement without assuming separation

9. The contrapositive holds uniformly over D and is useful even when the rest of the speeds are unknown. There are absolute κ>0 and an integer B₀ such that whenever a sufficiently large list has strict safe length below κ, then for **every** D with at least (1/2−κ)n members in D·[1,2n], one has

       | V ∩ D′·[1,B₀ n] | > (1/2+κ)n,       D′|D,      D/D′≤B₀.               (2)

   Indeed take η≤1/20 from §1 and κ<η/3. Above 3n/5 use D′=D. Otherwise there must be more than ηn additional labels with M_D(v)<K. Let J=⌈K⌉! and D′=D/gcd(D,J). For each such label its reduced denominator h divides gcd(D,J). Its quotient by D′ is at most KJn. The old grid is retained too. This proves (2) with B₀=⌈(K+2)J⌉. All constants are independent of the original step, its arithmetic and the choice of D after seeing the list.

10. In particular in a sequence with |K_n(V)|→0 there is a gap around one half **between these two grid sizes**. A fixed positive margin of majority can be recovered even from just below half in the shorter grid. This is a conditional route to the height premise of the deletion proof §3, and indeed it gives only linear normalized height on its majority. It does not show that the shorter grid exists. A scalar majority of height exp(n^(1/3)) supplied in other arguments has the wrong height and the wrong direction of implication to supply that missing step.
