# A common interval at the endpoints

[Statement and proof index](README.md)

Use [the displacement in (15)](edges.md#3-choosing-the-times). Write $`\tau`$ for it, $`s=b+u=1/5-b`$, $`k=\Pr(e=0,e'=1)`$ and $`\rho=s-k=b+u_0`$ for the limiting mean number of departures in $`W,P`$ combined. In particular $`0\le\rho\le1/5`$. The common count in (14) is $`H+D=H+D_0+ee'`$. We prove

```math
\Pr(H+D=0)\le
  M_*:=\min\left\{\tfrac12\rho^2(1+2k)+g\rho^2,\
\tfrac12\rho^2(1-k)+2k\rho\right\}.
\tag{17}
```

The second bound only looks up to the two endpoints. The first may look beyond the terminal time to the next time with no $`G`$-hit. No regularity assumptions on how often the $`G`$ indicator changes will be used.

## 1. An inactive starting point

Take a fixed positive integer $`J`$. Record the $`G`$ indicators $`e_j`$ at times $`\theta+j\tau/J`$ for integer $`j`$, so $`e=e_0`$ and $`e'=e_J`$. Work with joint limits on this countable collection. The binary process is stationary by translation invariance. Each use of a conditional expectation below needs only finitely many of the indicators. We say a point is inactive when its indicator is zero.

Consider the residual lists $`W,P`$. For integer $`j\ge0`$ let $`L_j`$ count all their original winning intervals that have departed by step $`j`$ and $`A_j`$ the arrivals then, meaning intervals covering step $`j`$ but absent at zero. Use separate elections as in [Setup §1](setup.md#1-lists-and-presentations). On any fixed finite range, $`L_j`$ is nondecreasing in $`j`$ since each interval can be left only once. Indeed the total shift is $`O(1/N)`$ at finite list size and a single real lift suffices.

Their common mean $`r_j`$ is nondecreasing and concave with $`r_0=0`$, $`r_J=\rho`$. At finite list size each interval contributes the smaller of the displacement and its length, and the means converge. In particular $`\delta=\max_{1\le j\le J}(r_j-r_{j-1})=r_1`$ tends to zero as $`J\to\infty`$. This follows by cutting $`N\tau v`$ at any fixed large bound using [tightness](edges.md#3-choosing-the-times), then sending $`J`$ to infinity. By [the conditional product rules](setup.md#3-displacements-and-mixed-products),

```math
\mathbb E[L_j-L_i\mid(e_l)]=(r_j-r_i),\qquad
\mathbb E[(L_j-L_i)A_v\mid(e_l)]=(r_j-r_i)r_v
  \quad (0\le i\le j,\ v\ge0).
```

The increment and arrival tests are disjoint on every interval. The rules hold for every fixed set of indices, hence also for the conditional law given the entire sequence by increasing finite observations.

Work first on $`e_0=0`$. For an event $`H+D=0`$ all original residual intervals have departed by step $`J`$, and there is at least one such interval since the origin is inactive. Let $`i_*`$ be the last inactive index in $`[0,J]`$. Partition $`[0,i_*]`$ at all inactive indices. If the last departure is in a group $`(i,j]`$ of this partition, then $`L_j-L_i\ge1`$ and $`A_j\ge1`$, by coverage at the inactive step $`j`$. Here and below every prescribed step is covered almost surely by stationarity and almost coverage. Thus these groups have total conditional cost at most

```math
\sum_{(i,j]} (r_j-r_i)r_j
  =\tfrac12 r_{i_*}^2+\tfrac12\sum_{(i,j]}(r_j-r_i)^2.
\tag{18}
```

For each group, all but its final step have active endpoints. Hence

```math
\sum_{(i,j]}(r_j-r_i)^2\le
  \rho\left(\delta+\sum_{l=1}^J e_l(r_l-r_{l-1})\right).
```

Indeed factor one copy of $`r_j-r_i`$ in each square, use the bound $`\delta`$ on its final increment and use $`r_j-r_i\le\rho`$ against the other increments. The unconditional expectation of the sum of squares, taken as zero for $`e_0=1`$, is at most $`\rho(\delta+g\rho)`$ by stationarity.

If $`i_*<J`$, let $`\nu=\rho-r_{i_*}`$. A final departure in $`(i_*,J]`$ has conditional cost at most $`\nu`$ by its first moment. Replacing $`r_{i_*}`$ by $`\rho`$ in (18), the extra cost to add is therefore at most

```math
\nu(1-\rho+\nu/2)\le\rho(1-\rho/2).
```

If $`\rho=0`$, this proves the desired zero bound for an inactive start and we can reverse when the other endpoint is inactive. Both active endpoints preclude $`H+D=0`$. Henceforth assume $`\rho>0`$.

## 2. The bound using only the two endpoints and intermediate times

For $`e_0=0`$, (18) and the extra cost give a total bound

```math
\tfrac12(1-g)\rho^2+\tfrac12\rho(\delta+g\rho)
  +k\rho(1-\rho/2).
```

For $`e_0=1,e_J=0`$ start at $`J`$, with reversed direction. Some residual interval there must depart before or at the other endpoint. Its conditional first moment bound is $`\rho`$, with total cost $`k\rho`$. Addition followed by $`J\to\infty`$ gives the second bound of (17).

## 3. Looking beyond the terminal time

Suppose $`e_0=0,e_J=1`$. Let the run of consecutive ones containing $`J`$ have length $`l`$, and put $`a=J-i_*`$, so $`1\le a\le\min(l,J)`$. Almost surely such a run with a beginning has finite length, as follows by translating the disjoint events of starting an infinite run. At step $`v=J+l-a+1`$ the indicator is again zero. A final departure in $`(i_*,J]`$ implies $`A_v\ge1`$, since all original intervals are gone and remain absent. This uses the countable intersection of the statements for fixed integer indices, all in one limiting law. Thus the cost for this final group is at most $`\nu r_v`$ by the conditional product formula. With the replacement of $`r_{i_*}`$ by $`\rho`$ in (18), the extra cost is bounded by

```math
\nu(r_v-\rho+\nu/2)\le \rho^2\, a(l+1)/J^2,
```

since concavity gives $`\nu\le\rho a/J`$ and $`r_v-\rho\le\rho(l-a+1)/J`$.

Use the identical argument in reverse starting at $`J`$ on $`e_0=1,e_J=0`$. In this case bound the sum of squares by $`\rho^2`$ before multiplying by the probability $`k`$.

Let $`\pi_l`$ be the probability that a run of length exactly $`l`$ starts at a specified index. Then $`\sum_l l\pi_l\le g`$. For each $`l`$, the probability of length $`l`$ and any particular age $`a`$ within the run at a fixed endpoint is $`\pi_l`$, by stationarity. This holds also in reverse, since the ends of runs of fixed length are translates of their beginnings. Hence the sum of both extra costs is at most

```math
\frac{\rho^2}{J^2}\sum_l\pi_l(l+1)n_l(n_l+1)
  \le \rho^2(1+1/J)^2 g,\qquad n_l=\min(l,J).
```

The inequality uses $`(l+1)n_l(n_l+1)\le l(J+1)^2`$, separately for $`l\le J`$ and $`l>J`$. Adding the terms of (18) in the two directions gives the overall upper bound

```math
\tfrac12(1-g+k)\rho^2+\tfrac12\rho(\delta+g\rho)
  +\tfrac12 k\rho^2+\rho^2(1+1/J)^2g.
```

Let $`J`$ tend to infinity to obtain the first bound in (17). Both proofs permit every fixed finite observation used in the original argument to be retained in extracting the laws for each $`J`$.
