# Two specified directions with arbitrary exceptions

[Main results and proof index](README.md)

We improve the allowance in [the two-direction theorem](../period-two/two.md). In this chapter only, the speeds outside the two specified directions can be entirely arbitrary within the polynomial height bound.

**Theorem.** There is an absolute $`\xi>0`$ with the following property. Fix $`C\ge1`$ and let $`V\subset[1,N^C]`$ almost cover with at most $`N`$ speeds. Suppose $`X\to\infty`$ arbitrarily slowly and there are real $`\theta`$ and rationals $`r_1,r_2`$ such that all but at most $`(1/2+\xi)N`$ speeds satisfy

```math
|v(\theta-r_i)|\le1/(NX),\qquad vr_i\in\mathbb Z
  \quad\text{for some }i. \tag{1}
```

Then there is a sublist $`W`$ with $`p_N(W)\to0`$ and a choice of $`i`$ such that

```math
vr_i=\operatorname{round}(v\theta)
  \qquad(v\in W,\ \|v\theta\|\le1/(NX)). \tag{2}
```

The choice may vary with $`N`$. The conclusion applies even to near rows originally outside (1) if they are retained.

The proof uses the [uniform comparison at several times](../uniform-turnover/transfer.md#1-a-common-comparison). Let $`\kappa`$ and $`p_*`$ be its absolute constants. We work initially at any fixed allowance $`(1/2+\zeta)N`$ with $`0<\zeta<\kappa/4`$.

## 1. Preparing the groups

Suppose the conclusion fails for such an allowance. Along a subsequence, every list satisfying (2) has miss probability bounded below by a positive constant, possibly depending on the sequence. As in [the two-direction preparation](../period-two/two.md#1-preparation), decrease $`X`$ if needed so $`X=N^{o(1)}`$, which only strengthens the conclusion. Write $`U_i`$ for the speeds satisfying (1) on line $`i`$, using just the distinct nonempty lines. At least one is needed by [the common-start measure bound](../torus-lines/README.md#the-direction-that-almost-covers). With just one, [the simultaneous divisor and cutoff theorem](../uniform-turnover/README.md#1-simultaneous-restrictions) at its denominator $`s`$ and maximal core speed $`B`$ gives an almost cover with speeds at most $`LB`$ and divisible by $`s/\gcd(s,L)`$ for $`L=k!`$ tending to infinity slowly enough that $`L^2\le X`$. Then $`vr_i`$ has denominator dividing $`L`$ and is within $`(L+1)/(NX)<1/L`$ of the nearest integer to $`v\theta`$ on every retained near row. So both lines are present.

Use the preparation there, making the initial assignment on the slightly larger range

```math
\operatorname{den}(vr)\le N^{1/10},\qquad
|v(\theta-r)|\le N^{-9/10}.
```

It remains unique by spacing. As there choose $`P\to\infty`$ slowly and an integer $`H`$ between $`X^{1/2}`$ and $`X^{3/4}`$ with $`PH<X`$, deleting $`o(N)`$ labels so every assigned speed satisfies

```math
|v(\theta-r)|\le1/(NPH)
  \quad\text{or}\quad |v(\theta-r)|>P/(NH).
```

The first case is called grouped. The disjoint bands giving this choice work for the full assignment just specified. Choose $`P`$ slowly enough for the small-order averaging in [the two-core test](../period-two/two.md#7-the-two-core-events).

Write $`s_i=\operatorname{den}(r_i)`$ and $`B_i`$ for the largest grouped speed on that direction. Thus $`\operatorname{lcm}(s_1,s_2)\ge NPH\min(B_1,B_2)/2`$. With

```math
D_i(v)=\max\big(\operatorname{den}(vr_i),v/B_i\big)
```

take $`R=N^\eta`$, $`Q=N^{\eta^2}`$ as in the same preparation, with $`\eta\downarrow0`$ slowly so all required divisor bounds and $`\log N,P`$ are at most $`Q`$. Delete $`o(N)`$ labels so every $`D_i(v)`$ is at most $`Q`$ or greater than $`R`$. Then

```math
W_i=\{v:D_i(v)\le Q\},\qquad T_i=W_i\setminus U_i,\qquad
V_0=V\setminus(W_1\cup W_2)
```

refer to the resulting list. As in the cited proof $`W_1,W_2`$ are disjoint, contain the respective $`U_i`$ without loss, and each $`W_i`$ satisfies (2) by rational spacing. The use of the larger assignment does not change these deductions.

## 2. Uniform bounds for a failed conclusion

For each $`i`$ we must have, for all sufficiently large $`N`$ on this subsequence,

```math
|V\setminus W_i|>(1/2+\kappa/2)N. \tag{3}
```

Otherwise [the separated group result](individual.md#2-a-separated-group) with $`\epsilon=\kappa/2`$ would imply almost coverage by $`W_i`$ on a further subsequence. Its hypotheses hold since $`\log Q=o(\log R)`$ and the gap for $`D_i`$ holds after the stated deletions. This contradicts the lower bound for lists satisfying (2).

Two uniform bounds follow.

```math
|U_i|\ge(\kappa/4)N,\qquad p_N(W_i)\ge p_*. \tag{4}
```

Indeed the complement of $`W_j`$ is contained in $`U_i`$ and the exceptions to (1), while $`|W_i|<(1/2-\kappa/2)N`$.

## 3. A comparison on the two core misses

Put $`F(t)=\mathbf1_{\{\text{both }U_1,U_2\text{ miss at }t\}}`$, $`F_u(t)=F(t)F(t+u)`$, and let $`Z_u`$ count the widest intervals at centers of $`V_0`$ containing both times. Then, uniformly for $`0\le u\le4/N`$,

```math
\int F_u Z_u=\int F_u\int Z_u+o(1). \tag{5}
```

We give the details extending [the two-core comparison](../period-two/two.md#7-the-two-core-events) to the shortened intervals.

Translate time to center the outside intervals by putting $`z=t+u/2`$. The core test is now the product of two miss-pair indicators, one on each core, at $`z-u/2,z+u/2`$. On the outside rows with original winning masks the phase radii become $`a_v/N`$ where $`a_v=(1-Nvu/2)_+`$. Fix an integer $`J\ge2`$. Ignore zero radii and round each positive $`a_v`$ up to $`b\in\{1/J,2/J,\ldots,1\}`$. Replace the radius by $`1/N_b`$ for $`N_b=\lfloor N/b\rfloor`$. The total error in $`L^1`$ is $`O(1/J)+O_J(1/N)`$ by the interval lengths. Thus it suffices to prove (5) for each of these finitely many outside sublists at its common radius $`1/N_b`$, then let $`J`$ grow.

For such a sublist use $`z=t'+(x+m)\theta`$ with $`t',x`$ uniform on $`[0,1)`$ and $`m`$ independently uniform on the integers $`0,\dots,H-1`$. Replace the core phases at the two times by $`v(t'+xr_i\pm u/2)`$. Both core miss-pair indicators together change on measure $`O(H/X)=o(1)`$, even after integration against the outside count by Cauchy and its bounded second moment. The resulting tests are bounded by one and are functions of the two independent primitive phases $`s_i(t'+xr_i)`$. Thus the mean of $`F_u`$ is their product mean up to $`o(1)`$.

On the outside sublist use the assignment at cutoff $`N_b^{1/20}`$ and error $`N_b^{-1+1/20}`$ as in [the cyclic lemma](../period-two/cyclic.md). Every such assignment is among those in §1 for large $`N`$ at fixed $`J`$. For the grouped rows of order $`q_v=\operatorname{den}(vr)\le P`$, average using their exact rationals as in [the small-order argument](../period-two/two.md#7-the-two-core-events). Indeed each such row has error at most $`1/(NPH)`$ and the total symmetric-difference cost of the replacement is $`O(1/P)`$. At fixed $`x`$ the averaging error at each projected center has the same translated gcd test. The expected number of active projected centers is at most $`\sum_v 2q_v/N_b\le2P`$, so the $`L^1`$ error is $`O(\sqrt{P\delta_H})=o(1)`$ with the uniform $`\delta_H\to0`$ from that argument. All masks are inherited.

For the remaining rows apply the cyclic lemma with $`N_b`$ and $`Y=\sqrt P`$. Any rational of order at most $`Y`$ within $`Y/(N_bH)`$ would have been assigned and grouped in §1 and removed in the small-order step. Indeed it would also meet the $`N_b`$ assignment cutoffs. The gap in §1 gives the gap for the cyclic lemma, since

```math
1/(NPH)\le1/(N_bYH),\qquad P/(NH)\ge Y/(N_bH)
```

for large $`N`$ at fixed $`J`$. Hence the outside average in $`m`$ is approximated in $`L^1`$ by a constant and the full cyclic projections on the grouped directions.

Each projection on $`r_i`$ has only rows of order greater than $`R`$, since $`v\le B_i`$ on those grouped rows and $`D_i(v)>R`$ in $`V_0`$. Their contribution at any projected center is at most $`\tau(s_i)/R=o(1)`$. Thus [the weighted variance argument](../period-two/lift.md#3-cost-at-a-projected-center) replaces such a projection by its mean in $`L^1`$. For the other directions [the two-core Fourier estimate](../period-two/lift.md#5-testing-two-core-directions) applies unchanged to the bounded core miss-pair functions. The proof of that estimate needs only the two specified tests, the coefficient bound $`N^{-1+o(1)}`$ for each other projected count and polynomial variation. These hold also at radius $`1/N_b`$ with inherited masks by the same Ramanujan sum estimate and endpoint count. All grouped directions differ from the two core directions by $`O(1/N)`$, as used there.

This proves (5) after the two limits. The estimates hold for any sequence of $`u`$ in the indicated range and any induced partition into the finitely many radius classes, giving the asserted uniformity.

## 4. Passing to the half endpoint

Suppose no absolute $`\xi`$ as claimed exists. Take failed sequences with $`\zeta\to0`$, allowing even $`C`$ to vary between sequences. In each use the notation of [the two-direction count argument](../period-two/two.md#2-counts). Thus $`C_i,F_i,Z`$ count retained hits on $`U_i,T_i,V_0`$ respectively, with a separate widest choice within each list. Write their means as $`\mu_i,h_i,\beta`$. Let $`A_i`$ indicate a miss of $`W_i`$, let $`B_i^0`$ indicate a miss of $`U_i`$, and write

```math
p_i=\int A_i,\qquad b_i=\int B_i^0,\qquad
E_i=(C_i-1)_+,\qquad e_i=\int E_i,\qquad M_{ij}=\int A_i E_j.
```

Take one term far enough along each sequence and pass to limits of these bounded quantities, with the same notation for limits. Explicitly, require (4), errors tending to zero in almost coverage, the deleted fraction, the uniform estimate (5) and the moment estimates (4)–(6) of [the count argument](../period-two/two.md#2-counts). Those estimates hold on each individual sequence before this choice. They use separation and the grouping, with the numerical bound on the exceptions entering only the subsequent deduction. The wider assignment in §1 preserves the separation and the Fourier support conditions. For the cyclic step one can use the original cutoffs within the wider assignment, exactly as for $`b=1`$ above. Thus no uniformity in a varying polynomial exponent is required.

We have

```math
\mu_1+\mu_2+h_1+h_2+\beta\le2,\qquad h_1+h_2+\beta\le1,\qquad
p_i\ge p_*,\quad b_i=1-\mu_i+e_i.
```

If the first inequality is an equality, then $`e_1,e_2>0`$. Indeed every list has zero limiting loss from repeated centers, and the [packing bound](../torus-lines/packing.md) gives positive excess on each $`U_i`$ by the uniform size lower bound in (4).

By [the two-direction deduction (7)–(9)](../period-two/two.md#3-the-deduction), for $`i\ne j`$,

```math
\begin{aligned}
  M_{ij}&\ge (b_i-h_i)e_j,\\
  M_{ij}&\le p_i(h_j+\beta-1+\mu_j)\le p_i(1-\mu_i-h_i),\\
  p_i D_j&\le b_i e_j\beta-M_{ij},\qquad
    D_j=(1-\beta)(1-\mu_j)-h_j.
\end{aligned}\tag{6}
```

In particular $`b_i-h_i\ge e_i\ge0`$. Equality $`b_i=h_i`$ would force $`e_i=0`$ and $`\mu_i+h_i=1`$, and the second line would then give $`\mu_j+h_j+\beta\ge1`$. This makes the first mass inequality an equality, impossible since $`e_i=0`$.

Write $`d=2-\mu_1-\mu_2-h_1-h_2-\beta\ge0`$. We have

```math
D_1+D_2=\beta(1-\beta-h_1-h_2)+(1-\beta)d\ge0. \tag{7}
```

Suppose $`\beta<1`$. If some $`D_j>0`$, then (6) gives $`e_j>0`$ and $`\beta b_i>b_i-h_i`$. Thus, using the two bounds on $`M_{ij}`$,

```math
D_j\le (1-\mu_i-h_i)\left(\frac{\beta b_i}{b_i-h_i}-1\right)
  \le h_i-(1-\beta)b_i
  =-D_i-(1-\beta)e_i.
```

By (7) this would imply $`d=0`$ and $`e_i=0`$, impossible. Hence both $`D_i=0`$ by (7), again giving $`d=0`$, so $`e_1,e_2>0`$. But $`D_i=0`$ gives

```math
b_i-h_i=\beta b_i+(1-\beta)e_i>\beta b_i,
```

contradicting $`(b_i-h_i)e_j\le M_{ij}\le\beta b_i e_j`$ from (6).

## 5. The remaining equality

It remains that $`\beta=1`$. The raw mass $`2|V_0|/N`$ is at least the retained mean and at most $`1+2\zeta`$. Thus it tends to one, $`|T_1|+|T_2|=o(N)`$, and the combined core has at most $`(1/2+o(1))N`$ speeds. Its miss event $`F`$ in §3 therefore has probability at least $`p_*`$. The list $`V_0`$ covers almost all that event. Apply [the comparison lemma](../uniform-turnover/transfer.md#1-a-common-comparison) on this diagonal sequence with both events equal to $`F`$ and outside list $`V_0`$. Its raw mass is at most $`1+2\kappa`$ eventually. The common-hit indicator is bounded by $`Z_u`$, and

```math
\int Z_u\le 2|V_0|/N-\sum_{v\in V_0}\min(vu,2/N).
```

Consequently (5) supplies exactly the required upper bound, uniformly in $`u`$, a contradiction. This proves the existence of the absolute allowance.
