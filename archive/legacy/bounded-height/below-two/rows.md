# Counting below twice the number of runners

[Main results and proof index](README.md)

Take the sequence and limiting density of the [main theorem](README.md). Let $`c=1/3`$, $`C=2+c`$. At a denominator of real position $`Q=2-s`$ with $`0<s<c`$ we work on $`q\in U_6`$. We suppress compact labels in inequalities on real positions. All tests on limiting labels hold almost everywhere. The speed law $`\eta`$ is the ordinary one avoiding the prime divisors of the denominator, or one of the [active laws](weights.md). In the latter case fix all denominator coordinates except the active one, with a set of available unit sums as specified there.

## 1. Geometry and limiting marks

Here we first use integer labels, with $`x=h/N`$ and $`Q=q/N`$. Assume $`\gcd(h,q)=1`$. Use the ordinary pair $`h,q-h`$ on each row $`0<x<Q/2`$. An absent speed means a positive integer outside the list, including every integer above $`CN`$.

We recall a mixed test to justify the displacements. For positive coprime $`u,v`$ with $`X=u/N`$, $`Y=v/N`$ choose integers $`a,b`$ with $`ub-va=1`$. Suppose

```math
0<R,S<1,\qquad R+S>1,\qquad YR+XS=1.
```

At time $`(a+R/N)/u=(b-S/N)/v`$, the lattice of pairs $`(w/N,N(wt-j))`$ for integers $`w,j`$ has basis $`(X,R),(Y,-S)`$. A hit at height $`C`$ needs first coordinate in $`(0,C]`$ and second coordinate of modulus at most one. Opposite nonzero signs are impossible, so the only possible speeds are

```math
iu+jv,\qquad
i,j\in\mathbb Z_{\ge0},\quad 0<iX+jY\le C,\quad |iR-jS|\le1.
\tag{1}
```

Here $`t`$ denotes the displayed time. We use the test on open regions with strict margins on the excluded terms.

The error is $`o(N^2)`$ pairs on each bounded region used below. Indeed first restrict to compact subsets away from all boundaries, with $`X,Y`$ bounded below. Strict exclusions give a fixed clearance margin on such compact sets if no listed speed is present. This follows by continuing the chosen offsets in a neighborhood and taking a finite subcover. Only boundedly many coefficient pairs can enter even with a sufficiently small enlargement of the allowed vertical interval. A failed test thus gives an interval of strict clearance of length $`\gg N^{-2}`$. The reduced fractions $`a/u`$ are separated modulo one by $`\gg N^{-2}`$, the centers differ from them by $`O(N^{-2})`$, and $`va\equiv-1\bmod u`$ leaves boundedly many choices of $`v`$. Bounded overlap gives the assertion by the almost-cover hypothesis, then one can remove the trimming. The same argument applies to a fixed nonsingular integral change of the original variables. See also [the displacements for upper denominators](../rows.md#2-three-directions-besides-the-denominator).

We need the following consequences.

* **Pure tests.** For $`0<X<1`$, at least one of $`u,2u,\ldots,ju`$ is present up to $`o(N)`$ exceptions if $`(j+1)X>C`$ or $`C+jX<j+1`$. Use a dummy $`Y>C`$ close to $`C`$. The first condition excludes all higher multiples by height. For the second condition take the intersection of $`YR+XS=1`$ with the open segment from $`(1/(j+1),j/(j+1))`$ to $`(1,1)`$. This gives $`R>1/(j+1)`$. On compact subintervals the dummy positions range over an interval of fixed positive length. For each $`u`$ it supplies $`\gg N\varphi(u)/u`$ coprime choices, by inclusion-exclusion. A positive proportion of exceptional $`u`$ would supply $`\gg N^2`$ failures by Cauchy-Schwarz and $`\sum_{u\le N}u/\varphi(u)=O(N)`$, as in the cited displacement proof. In particular $`u,2u`$ is a pure pair for $`X<c`$ and for $`7/9<X<1`$.
* **Primitive partners.** For $`0<X<1`$, $`C-X<Y<3-2X`$ and $`Y>1`$, at least one of $`u,2u,v`$ is present. The segment from $`(1/3,2/3)`$ to $`(1,1)`$ gives $`R>1/3`$. All mixed terms exceed the cap.
* **Ordinary rows.** At a missing $`q`$ at least one of $`h,q-h,q+h`$ is present. Indeed take the reduced fraction $`a/q`$ with $`ah\equiv1\bmod q`$. The only possible residues after multiplication by $`a`$ are $`0,\pm1`$. We have $`2Q>C`$ and $`2Q-x>C`$. The same compact trimming and spacing apply.

Use the [conditional mark calculation](../rows.md#4-the-limiting-tests-with-fractional-densities). Take a common subsequential joint weak limit of the required finite collections of marks and disintegrate over the base labels. The integer tests on primitive pairs then hold almost surely in this law. Primitivity can first be imposed at finitely many primes, since on bounded regions the proportion lost to larger primes is bounded in the limit by a constant times the sum of their reciprocal squares. Any three pairwise nonproportional forms have independent marks at fixed labels, with at most one composite mark, such as simultaneous absence of $`h,2h`$. Their one-position means are the corresponding values of $`F`$. Thus after conditioning on absence of $`q`$ we may use pairwise independence in distinct remaining directions, allowing the indicated grouping. No joint independence of all four directions is needed.

In particular, for the primitive-partner test, positive simultaneous absence probability at $`u,2u`$ forces $`F(v)=1`$ at almost every primitive partner. This implication uses only two directions and does not condition on an absent denominator.

## 2. Two changes to the rows

Put

```math
t=\min(s,2/3-2s),\qquad
J_s=(c+t,c+s)=(c,c+s)\cap(1-2s,\infty).
```

An interval is empty if its upper endpoint is at or below its lower endpoint. We describe the tests at ordinary integer positions. As in §1 their implications hold on the limiting labels.

**First change.** On every row in $`J_s`$ replace the extra $`q+h`$ by $`2(q-h)`$. For $`X=x`$, $`Y=Q-x`$ we have $`X+2Y=2Q-x<3`$, $`Y>1`$. Intersect $`YR+XS=1`$ with the open segment from $`(2/3,1/3)`$ to $`(1,1)`$. Perturb along the line to $`2R-S>1`$ with $`R>1/2`$. In (1) the only candidates are $`h,q-h,q,2(q-h)`$, so the new extra suffices. It is even and above two. If $`2(q-h)=q+h'`$ meets an original extra in the allowed range, then $`x'=Q-2x`$ satisfies

```math
x'>Q-2(c+s)=4/3-3s>1-2s.
```

Thus $`x'`$ itself belongs to $`J_s`$ and that original extra has been removed.

**Second change.** For $`x<c+t`$ ordinary holes at $`h,q-h`$ force $`q-2h`$ given absence of $`q`$. To see this, $`x<1-2s`$ and $`x<5/6-s`$, the latter by $`x<c+s`$ for $`s\le1/4`$ and $`x<1-2s`$ otherwise. Also $`3x<Q`$ by $`x<5/9`$. Take $`X=x,Y=Q-2x`$ and

```math
R_0=\frac{1+x}{Q+x},\qquad S_0=3R_0-1.
```

These solve the mixed line equation with $`1/2<R_0<2/3`$, $`1/2<S_0<1`$. Increase $`R`$ slightly along the line. This excludes $`3X+Y`$ and all higher first coefficients with one second copy. Multiples above one are excluded by $`R,S>1/2`$. The term $`X+2Y`$ lies above height unless $`x\ge5/9-2s/3`$, in which case $`x>1/2-3s/2`$, so $`R_0>3/5`$ and $`2S_0-R_0>1`$ exclude it vertically. Both $`2X+2Y`$ and $`X+3Y`$ are above height since $`x<5/6-s`$ and $`Y>X`$. This leaves just $`h,q-2h,q-h,q`$.

For $`x<c`$ we also have the pure pair at $`h`$. Thus a vacancy can use the two present positions in the successor row $`2h,q-2h`$. For $`c<x<c+t`$, apply this rule only when $`q+h\in U_6`$, so that $`h`$ is even and $`h\equiv0`$ or $`q\bmod3`$. On precisely these source labels raise $`F(h)`$ to one wherever the original simultaneous absence of $`h,2h`$ has positive probability. The pure-pair inequality now holds in these rows. Holes at the changed position have only shrunk. In particular the first-position density still meets any earlier incoming requirement.

Each new successor is direct, meaning that both positions exceed $`c+s`$, so even the smaller position cannot use a high extra. The smaller position either exceeds $`2c`$ or is odd. No earlier doubling from $`x<c`$ enters it. All doubled rows are distinct since $`q`$ is odd. We can order a direct successor with $`2h`$ first even when it is the larger position.

## 3. Counting the positions

Let $`\mathcal A`$ be the source labels raised in §2, and set $`C_{\mathrm{add}}=3\eta(\mathcal A)`$ with the real coordinate integrated using Lebesgue measure. This is an upper bound for three times the extra occupancy used. Define

```math
P_{\mathrm{odd}}=3M_\eta(Q,2;\ \text{odd and divisible by three}).
```

With $`D_\eta,B_\eta,E_\eta`$ as in the [main theorem](README.md), we obtain

```math
\tfrac32s+C_{\mathrm{add}}
\ \ge\ D_\eta+B_\eta(s)+E_\eta(s)+P_{\mathrm{odd}}. \tag{2}
```

Here are details of the count, including how the change of density interacts with weighting. For a row write $`l,m`$ for the two hole probabilities, after any increase of density. At an available denominator sum, if $`l,m>0`$ then the position forced on their joint absence has occupancy at least $`\max(l,m)`$. Indeed before the change their joint probability conditional on the missing denominator is the product of the two hole probabilities. The forced mark is independent of either single hole under that conditioning. Divide the resulting inequalities by each positive hole probability. The change only shrinks holes. This applies to $`q-2h`$ at a doubling step and to $`q+h`$ where the original extra is retained. For $`J_s`$, when $`l>0`$ the joint absence of $`q-h,2(q-h)`$ has probability zero. Otherwise this grouped absence and absence of $`h`$ would occur together with positive probability after conditioning. Thus $`F(2(q-h))\ge m`$.

At the unweighted level take the vacancy potential at threshold $`0<\theta<1`$ to be one if $`l,m>\theta`$ and zero otherwise. A doubling step then has both successor positions occupied at the complementary hole threshold $`1-\theta`$. An extra in a terminal row pays this potential at the test $`F>\theta`$. At an active prime, instead keep all the other labels fixed and let $`A,B`$ consist of the active coordinates of the first and second holes exceeding $`\theta`$. Use the [potential of the weighted count](weights.md#1-the-input-at-one-prime), applied to these sets. Its hypotheses hold for the following reasons.

* At the child the first hole set at $`1-\theta`$ avoids $`2A`$ by the pure-pair inequality. The second avoids the projection $`D_2`$ by the forced-position bound.
* At an original terminal row the occupied set for $`q+h`$ contains the compatible projection $`G`$. At $`J_s`$ the occupied set for the new extra contains $`2B^*`$. The active weights at $`B^*`$ and its double agree.
* If the ordered row is direct there is no compatible pair of ordinary holes of positive measure, by the ordinary test and conditional independence. The potential is therefore zero. This justifies the choice of order at a direct target.

These statements hold up to null sets by Fubini, with the projections defined by positive-measure fibers. The position $`q+h`$ above the height can be treated as identically empty.

For either law, average the potential over $`\theta`$ to obtain $`V_h`$, and let $`m_h`$ be the sum of the two ordinary position masses. We have $`m_h-1\ge -V_h`$. A doubling step from $`h`$ to $`h'`$ gives

```math
m_{h'}-1\ge V_h-V_{h'}.
```

Indeed the loss of the successor in the potential inequality integrates to $`1-m_{h'}`$. Terminal extras pay at least $`V_h`$. On inactive labels primitivity to $`q`$ is preserved by all the changes of variables, and the conditional marginals on each image are exactly the speed law there. The fold of $`2h`$ is injective, with inverse halving the even member of the pair. The real expansion by two cancels the index two on compact labels, as in the [upper count](../application.md#3-summing-without-loss-at-the-fold). Thus the potential inequalities telescope with the terminal payments. At an active prime each position uses its own weight after fixing the other labels, including any tag, as detailed in [the table proof](weights.md).

The ordinary positions cover the interval below $`Q`$ once. Extras have disjoint images and lie above two, outside $`U_6`$. All counted positions together therefore have mass at least $`Q/2=1-s/2`$ after the density increases. The uncharged mass contains the entire strip $`(Q,2)`$ and every $`U_6`$ position above two. Multiplying by three and allowing $`C_{\mathrm{add}}`$ gives (2). We next [pay for the increases from primitive partners](partners.md).
