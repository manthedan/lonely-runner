# Concentration assuming no unipotent symmetry

[Costs](cost.md) · [Stability](stability.md) · [Large primes](primes.md)

Use all selected lattice factors, or any nonempty subtuple with a dominated invariant law as in [Modules §3](modules.md#3-the-lattice-quotient).

## 1. The observation

Suppose that for every finite initial set of primes $`S`$ the stabilizer in [Profiles §2](profiles.md#2-stabilizers) almost surely contains no unipotent line. Include an independent variable $`t`$ with measure $`dt/t`$ on $`[1/2,2e]`$, normalized to a probability measure. Write $`S_t`$ for multiplication by $`t`$ on the real shear coordinates and identity elsewhere. We use observations $`B`$ of this form:

* finitely many base coordinates, together with their entire $`P`$ histories and their invariant finite prime lists,
* the profile $`(S_t)_*\nu_x`$ for an initial set $`S`$, including all matrix histories at $`S`$ in the preceding item.

The profile at $`T^j x`$, scaled by this same $`t`$, is also known given $`B`$ for every $`j`$, by (6). The finite lists are known from $`B`$. If $`q\in P`$ is a prime outside their union then

```math
(x,t)\longmapsto(D_q x,qt) \tag{8}
```

preserves $`B`$ wherever both scales are in range. Indeed all the local matrices of the step at $`S`$ are identity, and the profile at infinity scales by $`1/q`$. The same conclusion holds directly for ratios of two such primes, regardless of the intermediate scale. The partial transformations on the scale interval preserve measure between their domain and range. Thus they preserve conditional measures given $`B`$ between the corresponding sets too, simultaneously for these countably many choices.
**Lemma 3.** Fix $`c=(\log p)/2`$ and any $`\zeta>0`$. For a choice of $`B`$ as above there is a positive-probability set $`A`$ with $`1\le t\le e`$, using bounded integral representatives $`g`$ at its points. This means the real matrices and inverses are bounded, the finite ones integral invertible. In any fiber of $`B`$ the set $`A`$ can be covered for all large $`n`$ by at most $`e^{\zeta n}`$ groups. Each pair of initial representatives $`g,h`$ in the same group has, in every factor,

```math
\| (g_\infty^{-1} h_\infty)_{1,\,2:r}\|
  \le e^{-c n}. \tag{9}
```

The groups themselves need not be measurable. Auxiliary data from a lift as in [Costs §1](cost.md#1-endpoint-estimates) can be used in forming the set. One can project to a measurable set of positive probability admitting such lifts, for example by first taking a compact subset in a Polish model with continuous projection there.

## 2. Choosing times

Use a small $`\epsilon>0`$ in (4), to be fixed in terms of $`\zeta`$ and the dimensions. Choose the set $`S`$ and the first requirements for good times from [Costs §3](cost.md#3-an-eventual-form). Ensure that time zero is good on a set of probability close to one and that (4) holds there eventually for all good endpoints. We may exclude the saturation under $`T`$ of no returns to the good set, of cost at most the probability of an initial failure. Take a compact set $`\mathcal K`$ in [Stability §2](stability.md#2-two-good-samples) of sufficiently high probability, requiring membership there also for a good time. Keep time zero good on a set of probability close to one.
Choose an integer $`D`$ large. Beginning at zero use the first good time at least $`D`$ steps after the last chosen time, continuing up to $`n`$. Each gap longer than $`2D`$ contains a string of consecutive bad times of length at least half the gap. This also applies to the final distance to $`n`$ after the last chosen time. The total lengths of these long gaps are at most $`\delta n`$ on a large set for all sufficiently large $`n`$, for arbitrarily small prescribed $`\delta>0`$ and sufficiently large $`D`$. Indeed the probability of belonging to a bad run of length at least $`D`$ tends to zero on the saturation of the good set by recurrence. Apply ergodic averaging there and Markov's inequality to the limiting frequency. Here one uses the stationary lift of the law being coded. In the dominated case the lift is stationary since the density in the projected variables is invariant. The cost estimates transfer by domination from the original law, while the compact set is chosen directly for the current law.

Retain points with all the requirements just described and bounded representatives at the start, using a fixed sufficiently large bound. Restrict to $`1\le t\le e`$. We can keep a set of positive probability with a common lower cutoff on $`n`$, since (4) holds for all sufficiently late chosen times and the final chosen time is at least $`3n/4`$ for $`\delta<1/8`$ and large $`n`$. Use this set as $`A`$. Group by the chosen times. This costs

```math
\exp(O(n(\log D)/D))
```

possibilities by the binomial bound, for all sufficiently large $`n`$.

For gaps at most $`2D`$ use the assertion of Stability §2 with $`M=2D`$. The required compact range at $`S`$ follows from Lemma 1, including a bound for inverses. Choose the closeness tolerances accordingly. Include enough base coordinates in $`B`$ for the base tolerance, and all matrix histories at $`S`$. Group also by a sufficiently fine fixed mesh of $`t`$ so the profile tolerance holds at **every** chosen time within a group of the fiber. Indeed the scaled profiles agree and the unscaled ones at these times range over a compact set.
## 3. Encoding the other finite places

Choose a fixed finite $`S'\supseteq S`$ and fixed principal congruence subgroups at $`S'\setminus S`$ sufficient for the finite tolerance at the end of Stability §2. Include all matrix histories at those places in $`B`$ as well.

At each finite $`\ell\notin S`$ read the successive modules at the chosen times in the **initial rational lattice basis** of the chosen integral representative. Thus they start at $`\mathbb Z_\ell^r`$ and decrease. Record this chain separately for every index. Its total log index over all factors and places is at most $`\epsilon n`$ by (4).

Here and below the cost is bounded by

```math
\exp\{C_r(\epsilon n+n/D+1)+O_{S'}(1)\}. \tag{10}
```

Constants with subscript $`r`$ may use all the fixed dimensions, and the last constant may use the fixed congruence depths. To check this, for each time step in the chain and each factor first specify the integer product of all step indices. The product of these integers is at most $`e^{\epsilon n}`$. The number of lists is bounded by $`e^{2\epsilon n}(\sum_{d\ge1}d^{-2})^{O_r(n/D+1)}`$. Each integer specifies every local index by prime factorization. A submodule of index $`d`$ in a local lattice contains $`d`$ times that lattice, and is generated by $`r`$ vectors, so there are at most $`d^{r^2}`$ choices.

For selected time $`j`$ use the lifts given by right multiplication of the initial representatives by $`a_{p^j}`$. For points in the same chain group the relative multipliers at all $`\ell\notin S`$ are integral invertible at these times. Indeed the preimage of the integral row lattice under each lifted matrix $`g_\ell A_{\ell,p^j}`$ is the recorded module.
At $`S'\setminus S`$ require also the given congruences by further grouping. The conjugations are common in the fiber. It suffices to record initial matrices within cosets of the intersection of the transported congruence groups. At a place with total index $`d`$ the intersection contains the principal subgroup at the original depth plus $`\nu_\ell(d)`$. In fact $`A_{\ell,p^j}`$ has denominator dividing $`d`$ while the inverse is integral by nesting, so conjugating a difference from identity loses at most this many digits. This proves (10) including the extra grouping.

## 4. Propagation

Use a fixed initial partition into sufficiently small cells of the bounded real matrices and the integral matrices at $`S`$. For every pair require (7) with $`\|z\|\le a`$ and $`P_-`$ as close to identity as needed, and $`b_S\in J`$. The requirement on $`P_-`$ persists by contraction. Throughout the coding we use the same lifted orbits, so every pairwise relative real matrix evolves by the prescribed conjugation with no rational adjustments.

Across a gap of at most $`2D`$ between chosen times, Stability §2 propagates the bound $`\|z\|\le a`$ and puts $`b_S`$ inside the fixed compact bound $`B_\mathscr H`$. Split further at cost at most a fixed $`C_*`$ per gap to restore $`b_S\in J`$ within each new group. Use cosets of $`J`$ relative to one point. Importantly $`C_*`$ is independent of $`D`$.

Across a longer gap of length $`l`$ the new $`S`$-parts have entries and inverse entries bounded by $`\exp(O(l))`$ by Lemma 1. This costs $`\exp(O(l))`$ cosets, since reducing the entries to $`O(l)`$ digits suffices. For the real matrices, the new shear parameters relative to a reference point have norm $`\le a p^l`$. Group them in small cubes of side $`c_r a`$ at the same exponential cost.
Indeed the pairwise displacement is of the form $`P_1^{-1}U(z_2-z_1)P_2`$ with $`P_1,P_2`$ lower block triangular close to identity, so the shear in (7) has norm at most $`a`$ for sufficiently small fixed $`c_r`$. The constants in the long-gap exponent do not depend on $`D`$.

Choose first $`\epsilon`$ small in (10), then $`\delta`$ small for the long gaps after fixing the good sets and the constants in Lemma 1. Choose $`D`$ large for the long-gap conclusion, the cost of grouping by times, the factor $`C_*^{n/D}`$ and (10). Finally choose the fixed tolerances, mesh and initial cells. For all large $`n`$ the total number of groups in a fiber is at most $`e^{\zeta n}`$. In each group the initial shear parameters of each pair are at most $`a p^{-3n/4}`$ by the last chosen time. Formula (7) gives (9). This proves Lemma 3.
