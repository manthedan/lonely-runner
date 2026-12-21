# Upper bounds with two sparse roles and an observed role

[Main results and proof index](README.md)

This chapter gives the mixed replacement needed for the narrow-window and conditional moment arguments. It uses [Filter](../filtered-winners/filter-transfer.md), [Local](../filtered-winners/filter-local.md), the [mixed estimates](residual.md), [the one-progression slope theorem](../slope-path/README.md), and for the entirely sparse application the [growing-height theorem](../filtered-winners/freeze-short.md).

## 1. Statement

Let $`N\to\infty`$. All speeds are positive integers bounded by $`N^{4/3+o(1)}`$, with $`O(N)`$ distinct labels per role. The lists can overlap. A role has the *progression exclusion* if for some fixed $`0<\kappa<.01`$ no centered symmetric integer progression of rank at most two and volume at most $`N^{1+\kappa}`$ contains $`N^{1-\kappa}`$ members of that role. A role $`V`$ is *sparse* if its additive energy $`E_+(V)=\#\{(a,b,c,d)\in V^4:a+b=c+d\}`$ is $`o(N^3)`$.

Use either raw hits or winning hits. For each winning role elect internally or in a fixed containing list of $`O(N)`$ labels. At any rational center $`n/v`$ modulo one the least speed giving the center wins. Retain these winner masks when taking sublists. Give label $`v`$ an interval $`I_v\subset[-K,K]`$ for the scaled error $`N(vt-n)`$ with $`K`$ fixed, allowing empty intervals. Write

```math
m_i=\frac1N\sum_{v\text{ in role }i}|I_v|\omega_v,
```

where $`\omega_v`$ is its fraction of winning centers, or one for raw hits. At uniform time $`t`$ modulo one give each ordered label triple a nonnegative measurable score at most one, supported on three allowed hits with pairwise distinct rational centers. At each time and each fixed pair of positions and labels the score summed over all completions is at most a fixed $`K_0`$.

**Proposition.** The sum of the expected scores is at most

```math
m_1m_2m_3+o(1) \tag{1}
```

in the following cases.

* All roles have the progression exclusion, with at least one sparse. In this case the third role may also use arbitrary winning masks of the stated kind.
* The first two roles have the progression exclusion and are sparse. The third is raw and selected in a single fixed progression window as in [Windows](windows.md), with the size bound on every fixed enlargement. We allow either an arbitrary selection itself having the progression exclusion, or the full window, or the complement there of such a selection. For a full window or complement use one common interval on the third role. A window can be restricted to one sign, reversing signs to take positive labels. The horizontal window can have a fixed bounded shape with Lebesgue-null boundary, using the reduced coordinates of Windows or equivalently the horizontal coordinates $`Bj`$ with the unit-column matrices convergent and invertible. The two signs can be treated separately.

For the first case the short-primitive contribution uses the growing-height theorem only if there is no designated progression role. We will apply this case to three sublists of one sparse $`W`$. The second case is independent of that theorem.

### Preliminary reductions

All $`o(1)`$ assertions below are along the given sequence, with fixed interval and pair-cap bounds. For upper bounds, the intervals may be assumed fixed in each role, except for restrictions to sublists. Indeed replace each by one of finitely many enclosing intervals at endpoint mesh $`\varepsilon`$, increasing each $`m_i`$ by $`O(\varepsilon)`$ in total. Then partition each role accordingly and finally let $`\varepsilon\downarrow0`$. For a full window or complement this refinement is used on the first two roles only. In each role with the progression exclusion take a common smaller $`\kappa`$ throughout the fixed selection. For estimates stated for lists of size $`\le N`$, one may split an ordinary role into a bounded number of sublists at the outset without changing the exclusion. The smooth role of [the mixed estimates](residual.md) permits $`O(N)`$ directly.

In the second case apply Windows §1 to the excluded selection inside the window, respecting the available sign. The selected part on unoccupied slices has size $`o(N)`$, giving $`o(1)`$ score by the fixed pair caps and distinct-center bound. For a complement we can use the whole of those slices at the cost of $`o(1)`$ on the proposed right hand side. On occupied slices the whole window has a progression exclusion, so the desired role there has the same exclusion. Thus it suffices to consider either three roles with exclusions or two such roles and the full indices within any union of slices. The full-window case uses all slices. When the third role is in a progression we keep that information in both alternatives.

For full slices we can use a nonnegative smooth weight in the horizontal variables, with a fixed common interval on that role. To justify this reduction let

```math
Y_*=\max(|v_0|,\max_i |b_i|L_i).
```

It is $`\gg N`$ since a fixed nonempty full box has $`\asymp N`$ distinct integer values, and it is at most $`N^{4/3+o(1)}`$ by the enlargement hypothesis. For fixed small $`\rho>0`$, at most $`O(\rho N)+o_\rho(N)`$ labels in the full box have $`|v(j)|\le\rho Y_*`$. Indeed unless the offset dominates all other terms by a sufficiently large fixed factor, fix all coordinates except one with $`|b_i|L_i\gg Y_*`$. The allowed fraction there is $`O(\rho+1/L_i)`$. In the offset-dominated case the set is empty. Delete the small labels at this same order of cost by the cap. The sign restriction on the remainder admits a smooth majorant supported on the same sign with $`|v|\ge \rho Y_*/2`$. A smooth outer cutoff of the horizontal window costs arbitrarily little in its normalized mean by the shrinking mesh and null boundary assumption. These statements for upper bounds use the entire box to control all errors, so hold independently of the chosen slices.

## 2. Pair omissions and cutoffs

Take $`P=N^{1/3+o(1)}`$ with $`P\ge N^{1/3}`$ and all labels bounded by $`NP`$. Any increase by a fixed factor for the majorants is harmless. Use the same $`L,Z`$ as [Filter §2](../filtered-winners/filter-transfer.md#2-the-cap-and-the-weights) and the same moment parameter $`N`$. The notation $`\lesssim`$ permits factors $`P^{o(1)}`$. Call the first two positions ordinary. A third position with the progression exclusion is also ordinary, and every remaining third position is called smooth. Use $`\mu_{i,e}`$ for the mass of multiples of $`e`$ in the $`i`$th label support, normalized by $`N`$. The scores may be restricted at cost $`o(1)`$ to triples with the following properties.

* All ordinary labels exceed $`N`$. At every pair $`v_i,v_j`$ with ordinary $`i`$ we have

```math
\frac{v_i}{N(v_i,v_j)}>P^{\kappa/8}.
```

* At every pair the gcd $`e=(v_i,v_j)`$ has $`\mu_{i,e},\mu_{j,e}\ge1/Z`$.

Indeed, the first two deletions in Filter §2 apply one ordinary position at a time by fixing the opposite label, using its divisor count and the progression exclusion. The number of pairs failing the second item is $`O(N^2L/Z)`$ since $`\sum_e\mu_{i,e}\ll L`$ in each role. At any such pair the time measure of distinct-center hits is at most $`4K^2/N^2`$ by the centered overlap comparison with radius $`K/N`$, so the pair cap suffices.

Use dyadic bands $`(NB_i/2,NB_i]`$ for ordinary positions. For a smooth role use a nonnegative smooth partition into bands of this width with bounded overlap, for instance by powers of $`3/2`$ and a fixed compactly supported partition in logarithmic coordinates. Here $`NB_i\asymp_\rho Y_*`$, so all horizontal derivatives at each fixed order are bounded uniformly after normalization by the side lengths. We write $`d=(v_1,v_2)`$, $`g=(v_1,v_2,v_3)`$ and $`h_i^0=B_i/g`$, $`H_0=\max_i h_i^0`$.
Keep the following conditions as admissibility for the upper bound. They depend only on original labels and the band data.

```math
\begin{gathered}
h_i^0\ge P^{\kappa/8}\quad\text{at every ordinary position},\qquad
h_i^0\ge (2Z)^{-1}\quad\text{at a smooth position},\\
\mu_{1,d},\mu_{2,d}\ge1/Z.
\end{gathered} \tag{2}
```

In a smooth position the pair omissions give $`\mu_{3,g}\ge1/Z`$ on contributing triples. If the mass here is computed on the whole smooth support rather than the band, use $`h_3^0\ge(c_\rho/Z)`$ in (2) with a sufficiently small fixed $`c_\rho>0`$, since the support is contained in $`[1,C_\rho NB_3]`$. We use this latter convention when needed. There are only $`P^{o(1)}`$ choices for $`d`$ and $`g\mid d`$.

Fix a positive loss tolerance $`\varepsilon`$. Use one ordinary prime window per ordinary position with the omissions and smallness conditions of Filter §2, omitting a prime if the mass of multiples in any role, including the smooth one, is at least $`\pi^{-1/2}`$. Choose disjoint prime windows with the reciprocal masses $`L_i`$ sufficiently large given $`K,K_0,\varepsilon`$ and the list size bounds. As in Filter, the upper endpoints have sufficiently small fixed exponents after the exclusion parameter is chosen. The lower endpoints may be made arbitrarily small positive powers while retaining these upper bounds. Omitting the indicated primes in finitely many roles costs $`o(1)`$ reciprocal mass by the divisor estimate, since on $`[D,2D]`$ the number omitted is $`O(D^{1/2}L)`$. Choose the real smoothing and strip exponents of the ordinary roles after those ranges are fixed.

Write $`\mathbf A^0=(\mathbf v/g)\times\mathbf n`$, using $`\mathbf n`$ now for the original hit numerators. Let

```math
\Omega=\prod_{i\text{ ordinary}}\frac{\omega_i(A_i^0)}{L_i},
  \qquad
\mathcal U=\mathbf1_{(A_1^0,A_2^0,A_3^0)<J},
  \qquad J=H_0^{1-\tau}
```

with any fixed $`0<\tau<\kappa/10^4`$. Here $`\omega_i(a)`$ counts retained primes from the $`i`$th window dividing $`a`$. As in Filter §2 the cost of positive deficits in $`\Omega`$ on the retained scores is at most $`\varepsilon+o(1)`$.
In fact every pair contains an ordinary role and thus has $`R=\max(v_i,v_j)/(N(v_i,v_j))>P^{\kappa/8}`$. The absolute nonzero displacement through $`2KR`$ dividing the relevant $`A_i^0`$ has time cost $`O_K(1/(N^2R))`$ at each value. The same first and second prime moments and the pointwise completion cap apply. The support partition in the smooth role sums to one. Thus (1) follows if the following two assertions hold.

1. For every fixed $`\tau`$, on admissible triples the sum of the expectations of **uncapped** products of the three hit indicators with pairwise distinct centers times $`\Omega\mathcal U`$ is at most $`m_1m_2m_3+o(1)`$, with the smooth majorant and partition weights included if present, and their corresponding means.
2. The retained scores with $`\mathcal U=0`$ have total expectation tending to zero when first $`N`$ grows and then $`\tau`$ decreases to zero.

The window choices can be fixed for each tolerance throughout both limits, since $`\log_P N\to3`$. We prove the two assertions in order.

## 3. Separating the third weight

Use the nonnegative truncated winner majorant of Filter §3 on any winning roles, and one on raw roles. The majorant applies to inherited elections since the set of gcds at which a label wins is closed under divisors. Write $`a_i`$ for its divisor indices, taking $`a_i=1`$ on raw roles. Replace the error intervals by fixed nonnegative smooth majorants, eventually with integrals decreasing to their lengths.

Fix $`d,g`$ and the band and divisor data. Write

```math
\begin{gathered}
v_i'=v_i/a_i,\qquad d'=(v'_1,v'_2),\qquad
g'=(v'_1,v'_2,v'_3),\qquad w_i=v'_i/g',\\
h_i=B_i/(g'a_i),\qquad H=\max h_i.
\end{gathered}
```

The choices $`d'\mid d`$ and $`g'\mid d'`$ cost subpowers. Also $`g/g'`$ divides the least common multiple of the $`a_i`$.

Crucially the two exact pair gcd tests on the first two positions can be implemented without touching the third. At $`(v_1,v_2)=d`$ require both labels divisible by $`d`$ and apply complementary random bits at every prime to the two quotients. Multiply the weight by twice the assigned bit at each prime dividing that quotient. The product has expectation exactly the coprimality test, with zero on every noncoprime pair. Do the same independently for the two modified labels and $`d'`$. The costs are subpower by the divisor bound. The remaining tests are

```math
(v_3,d)=g,\qquad (v'_3,d')=g'. \tag{3}
```

These are individual conditions on role three. Every contributing triple on the resulting support is primitive after division by $`g'`$, before any further expansion of (3).

At ordinary positions the modified labels inherit the progression exclusion by multiplication by $`a_i g'`$. At a smooth position we have $`a_3=1`$. When bounding terms with at most one center in Filter (11), expand the two tests (3) by Möbius inversion, at a cost of only subpower many terms on divisors of $`d`$ and $`d'`$. Each resulting test is $`D\mid v_3`$ with $`g'\mid D`$. Thus the smooth weight has exactly the form of Windows §2 with $`D_1=g'`$, within each of the $`N^{o(1)}`$ slices. This expansion is used **only** in estimates that do not need primitivity. In the arithmetic center calculation and in the full comparison (3) is kept exact.

As in Filter §3 the scales satisfy $`H/H_0=P^{o(1)}`$,

```math
P^{\kappa/9}\le H\le P^{1+o(1)},\quad
3\le\lim\log_H N\le 100/\kappa,
```

after subsequences. Each ordinary $`h_i`$ is at least $`P^{\kappa/9}`$ and the smooth one is at least $`H^{-o(1)}`$. The filter changes by Filter (7) exactly, since the cross product uses the modified numerator $`n_i/a_i`$ at the $`i`$th role. In detail, with $`B=g/g'`$, $`C_i=a_j a_k`$ for the opposite indices $`j,k`$, and $`\mathbf A=\mathbf w\times(n_i/a_i)_i`$, we have

```math
B A_i^0=C_i A_i,\qquad
\mathcal U=\mathbf1_{(C_1 A_1,C_2 A_2,C_3 A_3)< BJ}.
```

No prime weight changes since all $`B,C_i`$ are subpower.

## 4. The filtered approximation

Use Filter (8)–(11) unchanged, interpreting the smooth role as a single choice $`\pi_3=1`$ of reciprocal weight one. The terms with three residual factors and with one center have a power saving. This is Filter §§5–6 if all roles are ordinary, and [Mixed §§1–2](residual.md) after the indicated linear expansion if the third is smooth. In the latter case common arcs are unchanged while the smooth central strip has exponent $`\eta_0`$ chosen sufficiently small after the uniform ordinary constants, as in the proof of Mixed. Only the upper bounds on the strip exponents enter the estimates of mixed terms.

For two or three centers keep the full support with (3) exact and use Filter §7. We detail the changes.

* The large-divisor summands retain the bound there since $`\gcd(P_i w_i:1\le i\le3)`$ divides $`\mathrm{lcm}(P_1,P_2,P_3)`$ and this divides the large-divisor index times the product of all chosen primes. Omitting the third prime does not increase the cost.
* For the unrestricted terms put $`Y_i=\max(h_j,h_k)`$ and $`d_i=(w_j,w_k)`$ as in that proof. Each opposite pair contains at least one ordinary role. If $`Y_i/d_i<H^{\kappa/20}`$, fix the other label of the pair, list its divisors, and count the ordinary label by the progression exclusion. The cost in relative number of triples is $`\lesssim N^{-\kappa}`$. The crude bound [Central (7)](../prime-window/central.md#2-a-summand-at-fixed-labels-and-primes), summed over prime choices, costs at most $`\lesssim H^\eta`$ per triple with the usual normalization. The mass bounds on prime multiples still hold by the original omissions. Thus the exceptional pair and prime deletions, and the common-arc restoration, go through as in Filter §7. In Central (8) always use $`G=1,G_{ij}=d_k`$ on the remaining terms, including when $`k`$ is the smooth role. Indeed $`P_3=1`$ there and no chosen prime divides any of the labels.
* In Central (9) the strip length now lies between the bounds with the minimum and maximum of the strip exponents. The maximum is small enough for Poisson summation by the same length comparisons. The minimum is still positive for the extension by rapid decay. All comparisons using $`Y_i`$ remain strict since two heights are at least $`P^{\kappa/9}`$. After summing over primes the main term carries precisely the product of the ordinary reciprocal masses, canceling the normalization.

These are the estimates for the smooth tensor comparison Filter (9). The conditions there concerning discarded real strips at $`|y_i|\ll H^{-1}`$ use only a second-largest height of positive exponent, valid here. The compact geometric kernel argument of Filter §8 applies with the three possibly different smooth majorants. To check the horizontal smoothness in role three, a tensor weight multiplies it by a smooth function of $`x_3=v_3/(Ng'H)`$ on fixed compact support. Its normalized derivatives in the long coordinates cost at most a subpower by $`Y_*\ll_\rho NB_3\le Ng'H`$ up to a constant in the smooth case. This remains true of the subpower partition used in that argument.

The uniform error in approximating the geometric kernel is controlled as in Filter §8 by applying the same tensor comparison to a fixed nonnegative majorant and the absolute mask weights. Use (3) unexpanded for that application and average the nonnegative pair bits. The total real main terms then cost $`O(L^{12})`$, since the band weights at any label sum to one on the smooth support, and $`d,d',g,g'`$ are uniquely determined at every label triple with its divisor indices. Hence the uniform errors $`O(L^{-1000})`$ are harmless. The other errors are power savings with subpower many pieces. This procedure preserves the signed cancellations of the winner expansions in the principal term.

The full geometric integration now gives the product of the integrals of the three smooth majorants divided by $`a_1a_2a_3`$. The remaining admissibility conditions (2) concern only original label and band data. Thus the winner averages can be restored before discarding (2). Sending the three integrals to the interval lengths proves assertion 1 of §2.

## 5. Short coefficients

If assertion 2 fails, use a diagonal subsequence with $`\tau\downarrow0`$ retaining positive expected score on $`\mathcal U=0`$. All scores still have the fixed pair caps. By dividing the original nonzero determinant entries by their gcd we obtain a primitive integral relation on both labels and numerators with all coefficients nonzero and maximum $`h\le 2K H_0^\tau=N^{o(1)}`$. This relation is unique up to sign by the large height of the first pair and the cross-product bound, so it can be assigned once per label triple. All intervals and scores can be viewed periodically by using a common lift over one time period and extending.

For a designated third progression role this is impossible by [the slope theorem](../slope-path/README.md#1-statements), since both reduced entries of the first pair are at least $`N^{1+\kappa/30}`$, some role is sparse, and the window lies in a bounded-rank integer progression of volume $`O(N)`$. No exclusion on the third role is needed here.

In the other case all three roles have the progression exclusion. Bounded $`h`$ contribute negligibly by the sparse list. Indeed for any fixed equation the number of solutions is $`o(N^2)`$ by Cauchy–Schwarz on the sum of two scaled lists, one sparse, followed by Cauchy against the third list, and each score has expectation $`O_K(N^{-2})`$. We can therefore restrict to $`h\to\infty`$ uniformly. Use $`N_*=\lfloor N/(1+K)\rfloor`$, splitting the lists into boundedly many pieces of size at most $`N_*`$ and passing to exponent $`\kappa/2`$ in the exclusion and pair-height lower bound. The interval radii are within $`1/N_*`$. By [primitive congruences](../xi/test.md#2-a-fixed-slope-and-the-vector-bound), after fixed rescaling of the scores depending on $`K_0`$, their expectations times $`N_*^2`$ are at most $`1/h`$ and satisfy the opposite divisor caps. This is exactly the reduction of [the bounded-equation argument §2](../filtered-winners/README.md#2-from-the-filtered-estimate-to-normalized-weights). Thus the [small central theorem](../rescaled-triples/README.md#1-statement) excludes $`\log h\le(\log N_*)^{1/2000}`$ and the [growing-height theorem](../filtered-winners/freeze-short.md#1-weighted-statement) excludes the remaining range, contradicting positive score.

This proves assertion 2. Taking all the tolerances to zero after the large-$`N`$ limits proves (1). In particular the prime windows can change with the fixed tolerance. We make no estimate with an $`o(1)`$ error uniform for a prescribed larger speed exponent.
