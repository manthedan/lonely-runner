# Which labels can still win on the horizontal test

[Main results and proof index](README.md)

## 1. From coverage to a lower bound

Use [the partition](partition.md), with the notation $`E=H\sqcup A\sqcup R`$ and weight of limiting integral $`\lambda>0`$. All statements include the unweighted case. Suppose that except on a set of probability $`o(1)`$ under the normalized weight, at least one winning interval of $`E`$ contains the time. Extract all limits used below, and let $`m_R`$ be the limit of (4) in the partition.

For $`D\ge1`$ put

```math
H_D=\{v\in H:\text{there is no }u\in V,\ 0<u<v,\
v/\gcd(u,v)\le D\},
  \qquad
\tau=\lim_{D\to\infty}\lim_N |H_D|/N. \tag{1}
```

In particular competitors outside $`E`$ count in this definition. We will prove

```math
1\le m_R+\tau,\qquad
\tau\le \tfrac12\lim_N M_V(H). \tag{2}
```

The first assertion is stronger than using the full population of $`H`$. The savings can apply even to speeds winning nearly all their centers.

For the used classes fix any presentations of the kind in [Horizontal §1](../progressions/horizontal.md#1-classes-and-rational-layers), with any finite number of initial parts integrated into a common integral system in each class. Later parts use rational indices with a bounded denominator for each fixed part. The rank of the offset space can grow through finite prefixes. Take joint limits of the observations, counts on the fixed parts, and $`X_R`$ under the normalized weight. The observations have their ordinary independent Haar laws by [relative mixing](mixing.md). For a fixed part the raw counts are uniformly integrable and have their ordinary conditional means by [the relative incidence formula](marks.md). These conclusions pass to countably many parts by using finite levels and finite cylinders. We can retain counts of the global winners as well since they are bounded by the raw counts on the respective parts.

As in [turning coverage into a conditional inequality](../progressions/README.md#2-turning-coverage-into-a-conditional-inequality), the union of the countably many fixed parts and the remainder has at least one winning hit almost surely in the limiting law. The probability of losing coverage in an omitted tail is at most twice its fraction divided by $`\int\Omega_N`$, which is sufficient by tightness. Condition on all the ordinary observations in the used classes of dimension at least two and just the linear observations with their levels in dimension one. The conditional contribution of $`R`$ is $`m_R`$ by [the external calculation](partition.md#4-the-conditional-contribution-from-the-remainder).

For every $`\epsilon>0`$ there is an event of positive probability on the linear data in dimension one where the conditional probability of any hit in $`A`$ is at most $`\epsilon`$. Indeed on a fixed finite prefix choose sufficiently short primitive vectors, and use [the short vector argument](../progressions/horizontal.md#2-independent-extra-offsets-and-dimension-one). Every relevant layer has a nonzero offset coefficient. A hit requires many points in a fixed enlarged window, whose conditional mean after integrating over offsets is bounded. For omitted parts in these classes integration over offsets gives twice their normalized unsigned population in conditional expectation. The relative law and first moment give the same bounds under our weight, even given the higher-dimensional observations. Thus by first taking a sufficiently large prefix and then a sufficiently short vector the assertion follows.

In particular if $`F_i`$ denotes the conditional **unsigned raw count** in a higher-dimensional class, then

```math
1\le m_R+\sum_i F_i\qquad\text{almost surely}. \tag{3}
```

Indeed the right side is independent of the positive-probability event just chosen. Use the union bound with $`X_R`$, let $`\epsilon`$ decrease, and note that each $`F_i`$ depends only on its own class. We may use the same argument on any subset of the higher-dimensional observations on which particular labels cannot win, omitting their counts there. We make this last point precise below.

## 2. Enlarging the integral presentation

Fix $`D`$ and a finite prefix of parts in finitely many of the higher-dimensional classes. In each such class start with their merged integral system. We arrange that for every integer $`l\le D`$ and every prefix label $`v`$ divisible by $`l`$, its original horizontal and layer indices in the new system are coordinatewise divisible by $`l`$.

Here is the construction. In the horizontal and layer space let $`\Lambda=B\times\mathbb Z^r`$ and let $`L(b,k)=a(b)+h\cdot k`$. Take $`J=\lfloor D\rfloor!`$ and replace $`\Lambda`$ by

```math
\Lambda'=\{u\in J^{-1}\Lambda:L(u)\in\mathbb Z\}.
```

Its index over $`\Lambda`$ is bounded by $`J^{d+r}`$, and it contains $`u/l`$ for each $`u\in\Lambda`$ with $`l\mid L(u)`$ and $`1\le l\le D`$. The kernel of layer projection is a horizontal lattice between $`B`$ and $`J^{-1}B`$. It has a shrinking basis by [the basis argument](../progressions/bases.md#1-presentations). The projected layer lattice lies between $`\mathbb Z^r`$ and $`J^{-1}\mathbb Z^r`$, so choose a basis and inverse from a finite list. Lift the basis vectors with shrinking horizontal components using the horizontal kernel. This splits the group into a new horizontal lattice and integral layers, with integral speed data. Rescale the horizontal space by a bounded factor bounded away from zero to restore covolume $`1/N`$.

These transformations and their inverses have bounded operator norms in physical coordinates. A bounded relation in the new system would give one in the old by multiplication by $`J`$. The horizontal base stays in the same comparability class. All the indices of interest stay bounded, and any further fixed part originally expressed with bounded denominators still has such a representation. The enlargement can be made immediately after the integral prefix and before adding subsequent offset coordinates as in [Horizontal §1](../progressions/horizontal.md#1-classes-and-rational-layers). The divisibility assertion now follows in any integral basis of $`\Lambda'`$ from $`u/l\in\Lambda'`$.

## 3. The vertical integer

Use [the horizontal change of probability](../progressions/horizontal.md#3-an-absolutely-continuous-horizontal-test-in-dimension-dge2) on each enlarged prefix, and ordinary Haar law in untested classes. Recall the two features of that calculation. The real vertical coordinate of a point in the chosen basis is

```math
z=\beta^T x+h_0 n+\theta^T k,
```

where $`h_0>1+\delta`$ and $`|\beta^T x+\theta^T k|<\delta`$ on the bounded prefix supports. In the finite coordinates the inverse orientation reads

```math
n=w^T u+\Delta s+\eta^T k,
```

where $`u`$ is the original horizontal **index** column, $`s`$ the original vertical integer in residue coordinates, and $`\Delta`$ is a unit at all primes up to a fixed cutoff $`P_0`$. These tests are absolutely continuous with respect to the original law for each fixed choice of parameters.

A prefix hit has integral coordinates in the chosen basis. Thus $`|z|\le1`$ forces $`n=0`$. Take $`P_0>D`$. For any prefix speed $`v`$ excluded from $`H_D`$, choose a witness $`u_0\in V`$ with $`u_0/v=r/l`$ reduced, $`r<l\le D`$. The coordinates $`u,k`$ of $`v`$ are divisible by $`l`$ by Section 2. The inverse orientation identity forces

```math
l\mid s.
```

But then the center of this hit is shared with $`u_0`$ since $`u_0 s/v`$ is integral. Hence this hit is not won by $`v`$.

This exclusion is valid directly in the limiting count inequality. For example split excluded labels by the finitely many pairs $`r,l`$, and retain only the counts of their points with vertical integer **not** divisible by $`l`$ when bounding winners from above. The other points cannot be winners at any finite $`N`$. The retained counts are dominated by full bounded-window counts with the same original congruences $`l\mid u,k`$ and $`l\nmid s`$. In local frames only boundedly many integral columns occur on compact sets. Any limiting hit would have these same congruences and be in the closed window. That possibility was just excluded wherever the horizontal test applies. Use a slightly enlarged horizontal support when choosing the shears so the strict shear bound holds on the closure. Thus the conditional contributions of these excluded labels vanish on the tested observations, irrespective of their original win fractions.

## 4. Integrating the inequality

Apply (3) with the excluded terms removed on the tested observations, using the preceding domination. For the prefix that remains, the horizontal test costs at most its **unsigned density** in upper limit. For the tails and untested classes the cost is at most twice their unsigned density. These are [the horizontal estimates](../progressions/horizontal.md#3-an-absolutely-continuous-horizontal-test-in-dimension-dge2) divided by two since that argument counts both signs. They apply to arbitrary selected subsets after taking limits, here the parts of $`H_D`$ in the prefix. Take the prime cutoff to infinity and the real spacing parameter down to zero in the order there. If the total unused higher-dimensional density is at most $`\kappa`$, this gives

```math
1\le m_R+\lim_N|H_D|/N+2\kappa.
```

There is no cost for using different presentations as $`\kappa`$ decreases. Take further extractions preserving the numerical limits each time. Let $`\kappa\downarrow0`$ and then $`D\to\infty`$. This proves the first inequality of (2).

We also record the **strict raw bound**. If $`\sigma=\lim|H|/N>0`$, then

```math
1<m_R+\sigma. \tag{4}
```

This uses (3) for every presentation, before excluding any labels. The unweighted rigidity proof applies to precisely this almost sure inequality. For clarity, if equality held, fix one higher-dimensional class and test all others with arbitrarily small tail cost. Independence would imply $`F_i\ge\rho_i`$ almost surely in that class for every presentation, with $`\rho_i`$ its density. On enlarging its integral prefix the tested expectation of the nonnegative $`F_i-\rho_i`$ is at most the remaining tail density in upper limit. [Equality and enlargement](../progressions/rigidity.md) contradicts this in dimensions above two and for every nonzero layer. [Removing a line](../progressions/plane.md) contradicts the remaining homogeneous plane case. These arguments use only the profile laws, the stated inequalities and invariance under the finite enlargements. All are unchanged by the weight. The same strict bound holds for any subfamily of the higher-dimensional labels if the discarded winners have total mass $`o(1)`$, recomputing $`\sigma`$ for that subfamily. Indeed only the joint coverage assertion uses those winners, the remaining profiles have the same formulas and $`R`$ is unchanged. One may keep the original presentations even for parts that lose density, or omit those with zero density.

## 5. Comparing with the original winning mass

For each fixed progression part, the total length lost by its labels in $`H_D`$ at centers won by earlier speeds tends to zero as $`D\to\infty`$ after taking the upper limit in $`N`$. To see this, use [the proof for shared centers](../progressions/coincidence.md) with the full winners of $`V`$ on one side and the rows of this part in $`H_D`$ on the other. At a lost center the two speeds have reduced ratio of height greater than $`D`$, and the common interval is the row interval. That proof bounds the measure of the union of such intervals by a quantity tending to zero. In detail one may choose the widest losing row at each center. All the estimates there for a large ratio of sizes, a large divisor in the first range and the later ranges apply unchanged to subsets of the rows. In [the first range](../progressions/coincidence.md#3-splitting-by-denominator-size) after fixing the two size comparisons, the bounded $`q`$ cutoff and a bound on $`c`$, one has $`r\asymp c`$ and denominator $`cq`$ in the notation there. These ratios have bounded height, so are absent once $`D`$ is sufficiently large. This replaces the sole use of sparsity in that proof.

The raw count on the entire fixed part is uniformly integrable by [the full-window estimate](../progressions/incidence.md#1-conditional-counts), so the expectation of the count of the lost intervals also tends to zero. This last step is needed since a union estimate alone would not control the sum of lengths. Sum first over finitely many parts and then charge the tail by twice its density. We obtain

```math
\lim_{D\to\infty}\lim_N M_V(H_D)=2\tau.
```

This proves the second inequality of (2).

In particular

```math
1\le m_R+\tfrac12\lim_N M_V(H), \tag{5}
```

**strictly if $`\lim_N M_V(H)>0`$**. In the equality case we would have $`\tau=\lim_N M_V(H)/2>0`$. Choose $`D_N\to\infty`$ slowly enough that $`|H_{D_N}|/N\to\tau`$ and $`M_V(H\setminus H_{D_N})\to0`$. Use the strict raw bound (4) for this remaining family. It gives $`1<m_R+\tau`$, contradicting equality.
