# What remains at zero length, including the prescribed deletion

27 December 2026. Further deductions for independent review. I use the matching shape in Wild §§15–17 (sprint9_prefix/position.md) and Front §§11–13. The pinned replacement manuscript, opening discussion (repository file archive/legacy/bounded-height/replacement.md) mentions a stronger classification of which edits give equality. It is not an input here. The issue is what **all** the isolated points can be, and how they enter the first six-term question.

## 1. A finite statement about a matched list

Take n≥3 and a positive integer D. Start at D·[1,n−1], replace distinct D(n−d) by D l_d(n−d), with l_d an integer ≥2, and suppose 0<l_d d<n/2 for each. Write S for the set of times with every distance ≥1/n, on the circle. Let

    T = { a/(Dn) mod 1 : gcd(a,n)=1 }.

Then T⊆S. If S has zero length, **every d is a nonunit modulo n, and S=T**. In fact the condition on the d's alone implies that the set of isolated points of S is exactly T, even if S also contains intervals.

2. Work first in the variable x=Dt with the integer labels after division by D. Passing back to t just takes D lifts of each point and preserves length. All labels have nonzero residue modulo n, including each insertion with residue −l_d d. Thus every primitive a/n clears. At any isolated safe time there must be two labels with phases +1/n and −1/n modulo one. Otherwise a sufficiently small move in the direction increasing all active norms would be strictly safe. Finiteness and n>2 suffice. If length is zero, every safe time is isolated since each equality for a given label occurs at only finitely many points.

3. Suppose some d is coprime to n, and choose the smallest such d. At the anchor a/n with ad≡1 mod n, a negative contact would require a label congruent to −d. The original n−d is absent, and any inserted label of that residue would have l_e e=d since both deficits are below n/2. But then e<d and e is coprime to n. Thus there is no negative contact and a strictly safe interval follows. This proves the necessary nonunit condition.

4. Conversely suppose all d are nonunits. Every unit index in [1,n−1] is retained. Hence both signs occur at every unit anchor, making it isolated. At any isolated time x the opposite contacts at labels v,w imply (v+w)x is integral, and the reduced denominator of x is a multiple of n from vx≡±1/n. Thus n divides v+w. Two insertions cannot do this because their two positive deficits sum to less than n. Two original labels then have sum n, placing x on the reduced grid. A mixed pair requires the original label to be l_d d, giving v+w=l_d n. Writing x=a/(l_d n), the original contact requires ad≡±1 mod n, impossible. This proves §1 without replacing a closed time set by its length.

5. The nonunit condition alone does not imply zero length. At n=10 replace 8 by 16. The strict length is 1/240, while the four unit anchors are the only isolated points. At n=9 replacing 7 by 14 gives a unit deficit and two isolated points beyond the anchors. At n=74 replacing 70,72 by 140,144 gives zero length and exactly the 36 reduced points. See the replay, which checks length by the project oracle and counts isolated points separately by testing both signs at equality endpoints.
