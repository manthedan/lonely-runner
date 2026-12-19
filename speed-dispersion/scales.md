# Allowing arbitrary faster speeds

[Main results and proof index](README.md)

We prove [Theorem 1](README.md#1-removing-a-part-in-a-fixed-valuation-range) by combining the [prime-time theorem](../prime-time/README.md#2-a-process-with-prime-time) with the dispersed speed estimate.

## 1. Cutting into scales

We can work along subsequences with deletions costing at most $`O(\epsilon N)`$ labels for each fixed $`\epsilon>0`$, with an absolute implied constant. Indeed each omission changes any of the relevant miss probabilities and elected lengths by at most $`2/N`$, including the original-winner miss when the election is recomputed after deletion. This follows by containment in the deleted intervals as in [the compact cut argument](../prime-time/arithmetic.md#1-compact-cuts-and-joint-observations).

First truncate the two tails of $`e_v`$ on $`H`$ and the lower tail on $`V`$. On the remaining labels pass to a limiting distribution with mass $`1/N`$ per label on the integers with the upper endpoint $`+\infty`$ adjoined. Choose a threshold tending to infinity sufficiently slowly to isolate the atom there as $`U`$, namely take all labels above that threshold. The mass between a sufficiently large fixed cutoff and the moving threshold is less than $`2\epsilon`$ for large $`N`$. Discard these intermediate labels. Thus on all lists other than $`U`$ we may take

```math
0\le \nu_p(v)-a\le K_0,\qquad
\inf_{v\in U}(\nu_p(v)-a)\to+\infty \tag{10}
```

for some $`a=a_N'\ge0`$ and fixed $`K_0`$. Here one can shift the old reference to the least possible nonnegative valuation in the retained finite range. If there are no labels of $`H`$ remaining the conclusion is immediate.

Pass to limits of the speed coordinate $`v/B`$ on $`[0,\infty]`$ for the remaining lists outside $`U`$, keeping their types. Isolate the atoms at $`0,+\infty`$ using a sufficiently slowly expanding interval as before. We obtain a list $`S`$ with $`\sup S/B\to0`$, the lists $`H,L`$ in a fixed compact range of $`v/B`$ inside $`(0,\infty)`$, and a fast remainder $`T_0`$ with $`\min T_0/B\to\infty`$. Here we used tightness on $`H`$ and discarded at most $`O(\epsilon N)`$ more labels. Empty lists and their comparisons may be omitted.

Partition $`T_0`$ into dyadic intervals and order the occupied intervals by decreasing size of population, breaking ties arbitrarily. Pass to limits $`\alpha_j`$ of the ranked populations divided by $`N`$, padding with zeros. Keep the first $`J`$ with positive limiting mass so that $`\sum_{j>J}\alpha_j<\epsilon`$. There can be no such kept bins if all $`\alpha_j`$ vanish. By diagonalization discard the bins with ranks $`J<j\le J_N`$ for some $`J_N\to\infty`$ sufficiently slow, at a cost at most $`2\epsilon N`$ for large $`N`$. Each remaining bin of rank above $`J_N`$ has population at most $`N/(J_N+1)`$. Discard these small bins within $`\lfloor\sqrt{J_N}\rfloor`$ dyadic steps of any kept bin, at cost $`o(N)`$ for fixed $`J`$.

After further extraction, dyadic offsets of the kept bins are fixed integers or tend to signed infinity. Group those at fixed offsets. Each resulting group lies at a scale $`B_i`$ with $`v/B_i`$ in a fixed compact subinterval of $`(0,\infty)`$. Between consecutive groups, and at either end, put the remaining small bins in a single list per gap. Each such list is dispersed since $`(A,2A]`$ meets at most two dyadic bins of the relevant form. If no bins were kept, use one dispersed list.

Thus the fast remainder is a fixed finite ordered collection of compact groups and dispersed lists. In increasing order of speed the maximum of each part divided by the minimum of the next tends to zero.

## 2. Tables for the dispersed lists

Use the [joint observations of the prime-time proof](../prime-time/arithmetic.md#1-compact-cuts-and-joint-observations) for $`H,L,S,U`$ and each compact fast group, with the valuation reference $`a`$ of (10). To recall the conventions, write $`(t_0,\beta)`$ for the common compact quotient sample. At scale $`B'`$ record the groups of roots at equal real times

```math
s=NB'(t_0-z),\qquad
x=v/B',\quad u=p^{-a}v,\quad a^{\mathrm{full}}=v(\beta-z),
  \qquad z\in\mathbb Q.
```

Use the actions of positive rational dilation $`D_r`$ and subtraction $`\theta_c`$ of $`c p^{-a}`$ in the $`p`$ coordinate of the sample. The slow list $`S`$ is observed through its ordinary miss table $`Q_S`$ after $`\theta_cD_r`$ for all $`r\in\mathbb Q_{>0}`$ and $`c\in\mathbb Q_p/\mathbb Z_p`$. The upper list $`U`$ gives a table $`J`$ with just $`c=0`$. Supply **each dispersed list $`D`$** with its own table $`Q_D`$ of exactly the same form as $`Q_S`$. By (10) all the indicated cosets suffice. Take joint subsequential limits in the product of these observations. In particular $`\theta_h`$ replaces $`c`$ by $`c+rh`$ in each table $`Q`$, and it fixes $`J`$ in the limit.

We claim that in this limit $`Q_D`$ is independent of the joint observation of

* all the compact groups below $`D`$ in speed, including $`H,L`$,
* $`Q_S`$ and all dispersed tables below $`D`$ in speed,
* the entire table $`J`$.

To prove the claim it suffices to use finite tests on these observations. Require any finite collection of entries of $`Q_D`$ to be one, namely all the corresponding transformed lists miss. Use a common positive integer $`d`$ so the finite root tests and all the transformed ordinary hits on the lists are read with

```math
a^{\mathrm{full}}\in d^{-1}\widehat{\mathbb Z},\qquad
d a^{\mathrm{full}}\bmod d^2.
```

Indeed a transformed hit requires $`r a^{\mathrm{full}}-c u\,\mathbf e_p`$ integral, where $`\mathbf e_p`$ has one at $`p`$ and zero elsewhere. For the finitely many $`r,c`$, this is a condition on bounded residue windows independent of $`N`$ since $`u`$ is integral at $`p`$. At $`U`$ only $`c=0`$ is needed. The real condition is $`Nr v|t_0-z|\le1`$.

Use [the finite period reading](../shared-shear/enrichment.md#2-joint-root-limits) with $`T`$ uniform modulo $`M=d^2`$, giving

```math
d a^{\mathrm{full}}\equiv-n\pmod M,\qquad
Nv(t_0-z)=N(vT-n)/d. \tag{11}
```

Thus the selected entries of $`Q_D`$ all equal one precisely on the event of (3) having no hit, using the maximum of the allowed radii $`d/r`$ at each label and residue $`n\bmod M`$. The finite tests of all the slower observations are step functions $`B_0`$ with at most $`O(M\sum_{\mathrm{slower}}v)`$ jumps, with a constant depending on the tests. This follows from (11) for tables and from $`s=NB'(T-n/v)/d`$ for finite-window counts of the compact groups. The bounds for any finite Boolean combination follow by taking the union of the endpoints. Since the speeds are separated, this is $`o(N\min D)`$. Each finite test on $`J`$ gives a function $`A`$ invariant under $`T\mapsto T+M/p^{b_N}`$ with $`b_N=\min_{v\in U}\nu_p(v)`$, since all those numerators shift by multiples of $`M`$ with the phase unchanged. Take $`A=1`$ if $`U`$ is empty.

Apply [Theorem 2](README.md#2-the-dispersed-part), first with $`A B_0`$ and then with multiplier one. This proves factorization up to $`o(1)`$ for the finite tests. Pass to the joint limit with continuity cuts on the label and time bins. Inclusion-exclusion on table entries and exhaustion on the process windows prove the claim.

## 3. Induction in increasing real speed

At scale $`B`$ put all real times carrying $`H`$ roots into $`Z`$ with their entire marks, and the remaining times into $`Y_0`$. Use $`t=a_p^{\mathrm{full}}/u`$ as prime time and $`s`$ as the real mark in each compact group, including $`Z,Y_0`$. This is the measurable change of variables from [the prime-time construction](../prime-time/arithmetic.md#2-reading-the-prime-time-process). The resulting processes have the raw reference bounds there. By that construction $`Z`$ is marginally Poisson, stationary also in the real mark, and independent of $`F=(Y_0,Q_S)`$. The [prime-time theorem](../prime-time/README.md#2-a-process-with-prime-time) with no faster group yet gives independence from $`(F,J)`$.

Now add the fast remainder in order of increasing speed, always appending its observation to $`F`$ and leaving $`J`$ separate. Maintain independence of $`Z`$ from $`(F,J)`$.

* For a dispersed list $`D`$, §2 says $`Q_D`$ is independent of $`(Z,F,J)`$, so the assertion persists.
* For a compact group at scale $`B_i`$ use its prime-time process $`Y_i`$. The joint law of $`(Y_i,Z,F)`$ is invariant under real translation by $`\Delta`$ in $`Y_i`$ alone. Indeed translate the sample by $`\Delta/(NB_i)`$ in its real coordinate. All previously added compact groups have real coordinate changes tending to zero. Each fixed entry $`(r,c)`$ of a previous table on a list $`D'`$ changes with probability at most

```math
\frac{2|r\Delta|}{NB_i}\sum_{v\in D'}v=o(1)
```

by speed separation, as for $`Q_S`$. This proves the symmetry, with no requirement on $`J`$. Apply the prime-time theorem with the one additional observation $`Y_i`$ to obtain the required joint independence.

The resulting $`Z`$ is independent of all the remaining processes and tables. Apply [the length and miss argument](../prime-time/arithmetic.md#3-avoidance-and-the-length-gain) with each dispersed table's ordinary miss read at $`(1,0)`$, in addition to the misses there. In detail let $`w`$ be the probability that all observations outside $`Z`$ miss, including $`Y_0`$. Write $`z,z_0`$ for the mean counts of ordinary hit centers in $`Z`$ using both types or just $`L`$ respectively. The limiting miss probabilities with and without $`H`$ are $`w e^{-z}`$ and $`w e^{-z_0}`$ by independence, and $`z\le2`$. The difference of elected lengths on $`H\cup L`$ and $`L`$ tends to $`z-z_0`$ by convergence of the grouped counts at that scale.

The shorter-length comparisons in (17) of the cited proof remain valid. In particular the sum of the shorter lengths at centers shared by $`H`$ with the entire faster remainder is at most $`2\sup H/\inf T_0=o(1)`$. The corresponding bound for $`S`$ uses $`2\sup S/\inf H`$, and for $`U`$ it tends to zero by the valuation gap. Thus adding all these lists to the base of the length comparison costs $`o(1)`$. A miss by all original winners outside $`H`$ forces these other lists to miss except on the same shared intervals, and forces every $`L`$ hit to be accompanied by an $`H`$ hit at the same center. In the limit this excludes every hit of $`Y_0`$. Hence the upper limit of the original-winner miss is at most $`w`$. This proves (2) after taking the initial deletion fraction to zero.
