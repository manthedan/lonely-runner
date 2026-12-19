# Moving circuits to broad windows

[Main theorem](README.md) · [Multipliers](multipliers.md) · [Two edges together](wedges.md)

Write $`R=2sK`$ for a dyadic range $`K\le k<2K`$. We use $`t`$ for time again. Take an admissible source $`A,B,k`$ of [§4](multipliers.md#4-total-mass), with representatives $`(v_i,n_i)`$, $`1\le i\le4`$. At each $`p\mid k`$, let $`e_p`$ be the minimum valuation of these speeds. By construction both pairs have a speed at that level. For $`d\mid k`$ put $`Q_d=\prod_{p\mid d}p^{e_p}`$.

## 1. The dilation

Average over $`j`$ modulo $`Q_k`$, sending

```math
t'=kt+j/Q_k,\qquad n_i'=kn_i+j v_i/Q_k. \tag{8}
```

Reduce $`t'`$ modulo one by simultaneous integer translation if needed. All these numerators are integral. Errors and pair displacements multiply by $`k`$, with distinct centers remaining distinct.

At $`p\mid k`$ impose two extra conditions.

* For $`\nu_p(v_i)=e_p>0`$, require $`p\nmid n_i'`$.
* For $`\nu_p(v_i)>e_p`$, require $`\gcd(n_i',v_i)`$ to have $`p`$-valuation exactly one.

When $`e_p>0`$, the first test excludes zero modulo $`p`$ for $`j`$. In the second, the new numerator is divisible by $`p`$, and an additional power in its gcd is impossible when $`\nu_p(v_i)\ge e_p+2`$, since the source numerator was a unit there. For $`\nu_p(v_i)=e_p+1\ge2`$ it costs at most one residue class to avoid the additional power. The second test is automatic at $`\nu_p(v_i)=1>e_p`$. Thus the total discarded probability is at most $`5\sum_{p\mid k}1/p=o(1)`$ uniformly by the block bound on $`\omega(k)`$. Call the retained branches clean.

For each target center let $`q_i`$ denote its reduced denominator. At $`p\mid k`$ we have $`\nu_p(q_i)\ge e_p`$, with equality at every speed of minimum valuation. Consequently **each target pair determines $`e_p`$** by the lesser of its two denominator valuations. At an endpoint of actual minimum level, its inverse digit is fixed by the center. Explicitly write $`Q_d=p^{e_p}U`$ with $`p\nmid U`$. The digit $`b\bmod p`$ for the inverse

```math
t''=(t'+b/Q_d)/d
```

is specified by $`n_i'+b v_i/Q_d\equiv0\bmod p`$, or equivalently by $`b\equiv-Q_d(n_i'/v_i)\bmod p`$. The latter rational has denominator prime to $`p`$ and is independent of the representative. These denominator and digit tests can be read from the two representative lists, their level comparisons and residues. For example one can guess which endpoint was minimum and check its representative's level, unit and numerator. Only designated levels from the finite lists in the source tests are used.

## 2. Undoing part of the multiplier

Fix a clean transport and $`d\mid k`$. At every prime dividing $`d`$ take the inverse digit of §1, the same for all four representatives. It is $`-j/Q_{k/d}\bmod p`$ in the lift (8). The compatible values of $`b\bmod dQ_d`$ form one residue class modulo $`d`$. For each of them the child numerators

```math
n_i''=(n_i'+b v_i/Q_d)/d \tag{9}
```

are integral. There are $`Q_d`$ such branches. Away from primes of $`d`$ the numerator gcds with $`v_i`$ are unchanged from the target. At a prime $`p\mid d`$ and an endpoint above the minimum, (8) and the inverse digit show $`n_i''`$ is a unit at $`p`$. Indeed $`n_i''=(k/d)n_i+(v_i/Q_d)(j/Q_{k/d}+b)/d`$ and the second term is zero modulo $`p`$ there. At a positive minimum the free digit in $`b`$ at the next power gives a unit except on a fraction $`1/p`$. Thus at least half of the $`Q_d`$ branches, for large $`h`$ in the pool construction, give unit numerators at every speed divisible by a prime in $`d`$.

If $`k/d`$ is confined to one band of the stability test in [Multipliers §3](multipliers.md#3-reconstructing-labels-after-a-short-part-of-a-multiplication), all four labels are elected at their centers in those branches. Indeed the new gcd divides $`\gcd((k/d)n_i,v_i)`$ by cleanliness and the unit conditions. Here and below when $`d=k`$ no band condition is needed.

This yields a useful uniqueness statement. Given just the target center, the levels $`e_p`$ and inverse digits at primes of $`d`$, choose the **least** label among the target representatives that is divisible by $`Q_d`$ and gives integral (9). The test is independent of the choice of $`b`$ in its class modulo $`d`$. If $`k/d`$ is confined to one band or equals one, this recovers the transported source label. Indeed it is eligible and, on a branch just proved to preserve its election, any smaller eligible label would give the same inverse center. Conversely the visibility of that smaller label in the target list is assured by its smaller speed. Only the target representative list and the specified data enter this choice.

## 3. The transport graph

At each target time in radius $`R`$ take as a left vertex $`A`$ a pair of raw representatives at different centers, and as a right vertex $`B`$ a pair of different **centers**. Use unordered pairs. An edge joins them when the four centers are all different and arise from a clean admissible transport, with the first pair using the specified labels. We first view the graph with its multiplier $`k`$ attached.

There is at most one such multiplier at given $`A,B`$. In fact suppose a second multiplier $`l`$ uses a prime $`p\nmid k`$. The $`l`$-transport gives the same minimum level in the two pairs at $`p`$, and one center of $`B`$ has a label attaining that minimum. At this center every other representative still has level at least this large by §1. It still passes the same inverse-digit test, by proportionality of the two pairs $`(v,n')`$ with the ratio integral at $`p`$. Use the $`k`$-representative at this center. It follows that this representative and the two specified members of $`A`$ have all three pair displacements divisible by $`p`$. Indeed a common digit at one cut implies this for every pair, including when both are above the cut, since then both numerators are divisible by $`p`$. The three labels have their minimum at the designated level. Dividing the displacements by $`k`$ gives the forbidden source triple from [Multipliers §2](multipliers.md#2-product-weights-at-a-source-circuit). Thus $`l\mid k`$ and the converse follows in the same way.

For each $`k`$, push the source measure with its normalized shear average to the edges, keeping the clean part only. Write $`\theta_{AB}`$ for $`k`$ times its density relative to the time integral and counting on the edges. Then

```math
0\le\theta_{AB}\le4.
```

Indeed the labels of $`A`$ prescribe all minimum levels. The inverse branches for the time integral are indexed by $`b\bmod kQ_k`$ with density $`1/(kQ_k)`$ each, including the normalized shear weight. The minimum test from $`A`$ allows at most $`Q_k`$ of them. On each branch the four source centers are specified and at most four ordered tuples are possible by the two pair orders and the source election.

We may discard edges at times when the total raw count at radius $`R`$ exceeds a fixed sufficiently large cutoff, or when the rank and representative tests of [Preliminaries §1](preliminaries.md#1-records) fail on the bounded record. For each fixed pool this loses arbitrarily little source mass in upper limit, separately for every multiplier. To see it, bound the number of source tuples by $`L^4`$ and sum over the finitely many choices of the designated levels. For each such choice (8) with independent uniform $`j`$ has uniform output time before restrictions, also when $`Q_k`$ varies with $`N`$. Use tightness of raw counts and the limiting rank law. All fixed target cutoffs below can be chosen after the pool. We take them large enough for the lower estimate below, then hold them fixed while sending $`N`$ to infinity.

Put $`w_{AB}=z^{\omega(k)}\theta_{AB}`$, set to zero off the retained graph. On left vertices use $`F_A=z^{\Omega(D_A)}`$ with the **target** displacement. With sums over the dyadic ranges of [Multipliers §4](multipliers.md#4-total-mass) and expectations over target times,

```math
\begin{aligned}
  \sum_K R^{-2}\mathbb E\sum_{A,B} w_{AB}^2
  &\ll_s E_h,\\
  \sum_K R^{-2}\mathbb E\sum_{A,B} F_A w_{AB}
  &\gg_s z^{(1-\eta)H} E_h.
\end{aligned}\tag{10}
```

These bounds hold for sufficiently large $`h`$ and then $`N`$. For the first bound use $`\theta^2\le4\theta`$ and $`k/R^2\asymp_s1/k`$ in integrating the pushforward. For the second, the displacement has multiplied by $`k`$, so the additional factor is at least $`z^{(1-\eta)H}z^{\omega(k)}`$. The same comparison and the clean branch lower bound give (10) after the arbitrarily small fixed-pool discards. In particular we use no upper bound on the number of possible representatives per center independent of the cutoff.
