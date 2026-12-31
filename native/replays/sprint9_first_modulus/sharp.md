# Sharp covers and the length of an odd sum

Chair research draft, 27 December 2026. Use [the notation and common law](packing.md). This file is elementary. Only the lower bound for the entire neighborhood uses that draft.

## Rational targets

1. Fix r≥1 and a nonempty list of fixed q_j,L_j with sum of costs at least r+1. Choose r+1 slots among the pairs (j,m) with 1≤m≤L_j and gcd(m,q_j)=1, including m=1 from the first test. Choose positive integers N_j divisible by every q_j m for its selected slots, and by q_j even when it has no slot. Take them so that all selected N_j/m are distinct, and N₁ is the largest N_j. For instance work backwards, each N_j larger than every later N_i times the largest selected m. Scale all N_j by the same arbitrarily large integer. Put n=N₁ and
   ~~~
   W = [1,n] ∖ {N_j/m : selected (j,m)}.
   ~~~
   This list has n−1−r members and includes no n. The test frequencies are v_j=N_j.

2. At every x∈X either x is a unit n-anchor or some 1≤d<n has ‖dx‖<1/n. In fact if the full [1,n−1] clears, the n points 0,x,…,(n−1)x are pairwise separated by at least 1/n, hence exactly equally spaced. In the second case divide d and its nearest integer by their gcd. We have
   ~~~
   x=(a+Y/n)/d,       |Y|<1,       gcd(a,d)=1,
   ~~~
   with d missing, since it still hits strictly. The first case has the same representation with d=n and Y=0. Thus d=N_j/m for a selected slot. Since q_j divides d, gcd(ma,q_j)=1. Consequently |N_j x−ma|=m|Y|/n<L_j/n. This is a strict cover even at the endpoints. Combined with [Packing §§2–3](packing.md), the threshold for these prescribed widths and orders is exact.

3. **Half turns.** In particular if r is fixed, n grows and at most ξn labels lie outside one dilated [1,n], then for every positive integer h
   ~~~
   max_{x∈X} n‖hx−1/2‖ ≥ r+1/2−o(1).                                    (1)
   ~~~
   Indeed use v=2h,q=2,L=2r+1−ε in Packing with an arbitrarily small fixed ε>0. The closed hit has mass at most r/(r+1)+o(1) under a common law. The order of supremum and choice of h is important. This does not claim one point for all h. When r=2 this excludes a stationary set contained in the opposing region of **any** pair of odd speeds, since opposite nearest parities at i,j and ‖ix‖,‖jx‖<2/n imply
   ~~~
   ‖((i+j)/2)x−1/2‖ < 2/n.
   ~~~
   Thus one of the two lifts clears. The actual two-odd conclusion in this neighborhood also follows from Mixed §1 (sprint file not copied here). The distinction here is a sharp restriction using just the average of the odd speeds, and a law for all such averages.

4. **Extremal width.** Let m=2r+1 and take n an arbitrarily large multiple of 2 lcm(1,3,…,m). Omit n/j for all odd 1≤j≤m from [1,n]. Put D=1, h=n/2 and d=n/m. Then exactly
   ~~~
   max_{x∈X} n‖hx−1/2‖ = (m/2) · (n−d)/(n−d+1).                             (2)
   ~~~
   In §2 every reduced missing denominator e=n/j is even, so a is odd. Reflect the time to make Y≥0. For j>1 the largest w≤n with aw≡−1 mod e is odd and therefore present. It is at least n−e+1. Its clearance requires wY≤n−e. This bounds the left side by (j/2)(n−e)/(n−e+1), largest at j=m. The unit anchors contribute zero. Equality occurs for a=−1,e=d,Y=(n−d)/(n−d+1). Nonmultiples clear by the calculation in Packing §5. Multiples kd with k≥2 clear since 1≤kY≤n−1. Thus the worst possible asymptotic threshold is r+1/2. It need not be attained at a fixed count.

5. **When the unit anchor is indispensable.** Take r=1, W=[1,n−1]∖{n/3}, n a multiple of six. Every safe point off the unit n-grid hits the single ordinary mask n/3 strictly by §2. At each unit n-anchor that mask misses, and those anchors are isolated because the two ordinary contacts from inverse residues are present (neither is n/3 when n>6). Deleting the point components would change the covering answer. In the opposite direction, changing the output hit in Packing from closed to strict cannot improve the worst-case threshold, by §2.

## A length barrier to using odd sums alone

6. Take r=2 in §4. For the stationary list
   ~~~
   W=[1,n−1]∖{n/3,n/5},          30|n,           d=n/5,
   ~~~
   (2) rules out any odd number of terms at most d in X with integral sum. Indeed multiplying a putative sum by n/2 gives an integer within strictly less than 1/2 of a half-integer. Negatives and repetitions are allowed. On the other hand, if all of X is opposed by one fixed pair of odd speeds, any odd row of length at most n/4 gives a contradiction by §3. The first sufficient length for this family grows linearly. The next step computes the minimum exactly along an infinite subsequence. This obstruction concerns using the stationary set alone. Testing the actual odd speeds can reject opposition much sooner.

7. Let n=120+1950z with z≥0 integral, e=n/3. Then d≡−1 mod 5 and e≡1 mod 13. Make a list of d+1 bases with the following pairs (denominator, numerator).
   ~~~
   d−2 copies of (d,−1),    two of (d,−5),    one of (e,13).
   ~~~
   For each pair (u,a), let j=n/u, and set
   ~~~
   w=n−u+b,       b=1, (d+1)/5, (e−1)/13 respectively,
   Y*=(n−u)/w,    F=∑ jY*.
   ~~~
   These b are the least positive representatives of −1/a modulo u, so the largest inverse labels really are w. We have ∑j=n+3, ∑ja=−n−1 and F>n. Indeed
   ~~~
   n+3−F = 5(d−2)/(4d+1)
           + 10(d+1)/(20d+d+1)
           + 3(e−1)/(26e+e−1) < 3
   ~~~
   for d≥24,e≥40. Take Y=Y* n/F for each entry and x=(a+Y/n)/u modulo one. Then 1/2<Y<1, wY<n−u, and each base clears the stationary list, even strictly. Finally
   ~~~
   ∑ x ≡ (∑ja + ∑jY/n)/n = (−n−1+1)/n = −1   mod 1.
   ~~~
   Since d is even, the minimum odd length is exactly d+1. In particular n=120 first permits length 25. The calculation is consistent with the strict escape at length ≤n/4. It shows why a proof based on uniformly bounded odd rows on the stationary domain cannot be universal.

8. **Open extension.** Can the single half-turn estimate with a fixed lower bound of 2 in (1) be proved for arbitrary W of size n−3 under smaller-count ordinary clearance? Even a sufficient criterion taking into account which multipliers are fixed at the anchor would be useful. Failure of this estimate alone would not exhibit two odd speeds with opposite blocks on all of X. Both the sum and the difference of any such pair give half-turn constraints.
