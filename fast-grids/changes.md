# Charging changes of interval

[Theorem](README.md) · [Limiting counts](counts.md) · [Balance](balance.md)

## 1. The comparison

With the [preceding notation](counts.md), put $`Q=\Pr_F(X=0)`$. We show

```math
\begin{aligned}
  Q&\le s^2/2+cs^2/p,\\
  Q&\le M+\big(2ab/5+I(b,h)+cs^2\big)/p,\\
  I(b,h)&=\int_0^b\min\left(u,\frac{4u}{3+4hu}\right)\,du.
\end{aligned} \tag{4}
```

Define $`R_i=\sum_{j>i}a_j`$. The cost of changes within the sparse list is bounded by

```math
M=\tfrac12\sum_i a_i^2+\sum_i R_i\min(a_i,Q_i^*-q_i)-P_*.
\tag{5}
```

One may take $`P_*=0`$ or for any one ordered pair $`r\ne k`$ take

```math
P_*=(H_{\max(r,k)}-H_k+h_k)a_r^2/6-H_k^3/(72p).
```

In particular $`M\le a^2/2`$ with $`P_*=0`$.

For fixed mesh size $`J`$ and a list of winners, write $`r(m)`$ for the limiting mean number of its intervals present at zero but absent at site $`m\ge0`$. This is also the mean number present at site $`m`$ and absent at zero. At finite size, for winner fractions $`\alpha_v`$, the mean for individual intervals is

```math
\sum_v \alpha_v\min(m\tau v/J,2/N).
```

Thus $`r`$ is increasing in the weak sense and concave. For the lists $`W,P,W\cup P`$ its value at $`J`$ is bounded by $`a,b,s`$ respectively, keeping the separate elections. The largest single increment is bounded by $`r(1)`$, which tends to zero as $`J\to\infty`$ by velocity tightness. For $`P`$ the mean of any ordinary count is at most $`b`$, and the number of intervals common to zero and $`J`$ vanishes almost surely by (1).

On $`F`$ there is at least one initial winner of $`W\cup P`$. If $`X=0`$, take the first site $`1\le m\le J`$ at which all these initial winners are gone. At least one disappears in this step. If a winner of $`W\cup P`$ is present now, it is an arrival from zero. When both a sparse departure and a sparse arrival are available, use that pair. For a sparse departure paired to a $`P`$ arrival, this priority guarantees that no sparse winner is present at $`m`$.

For the first bound in (4), use the product rule given the path on the combined list. With $`\Delta r(m)=r(m)-r(m-1)`$, the conditional charge over all steps where there is an arrival is at most

```math
\sum_{m=1}^J \Delta r(m) r(m)
  \le \tfrac12 r(J)^2+\tfrac12 r(1)r(J).
```

If there is no arrival, then $`e_m=1`$. Use [the return to the next gap, §4](../gap-grids/mesh.md#4-a-run-of-hits-of-the-short-list) with the combined list. At the next zero $`v`$ of the path a winner must be present that was absent at $`m`$. Thus the conditional cost given the path is at most $`\Delta r(m) r(v-m)`$, using disjoint tests on one interval. Stationarity bounds the expectation of $`1_{\{e_0=0,e_m=1\}}r(v-m)`$ by $`s(1-\pi)`$, since a run of length $`l`$ contributes at most $`\min(J,l)s\max(1,l/J)=sl`$ over possible ages. This gives cost at most $`cs^2/p`$ given $`F`$, for both bounds in (4). Letting $`J\to\infty`$ proves the first one.

For the second bound, the cost with a sparse departure and sparse arrival is at most (5) after refinement by [the sparse calculation, §§2–3](../gap-grids/mesh.md#2-different-families). The last departure in the chosen sparse family is required here, as is absence of every sparse common winner. The upper bound for events within one family only uses these requirements or weaker ones. For different families use the outside estimate of [Counts §4](counts.md#4-pair-bounds), as the additional tests on the earlier family are bounded events periodic with the grid period and with $`O_J(NB)`$ boundaries for grid top $`B`$. The same estimate applies to the optional saving. Only the initial translated miss is needed in these applications.

## 2. One interval of each type

We prove the **unconditional** bound $`2ab/5`$ for the two directions combined, retaining the requirements of the charge, including $`F`$, until indicated. For a $`P`$ label put $`L_v=2/(N\tau v)`$, its length in units of the displacement. We may restrict to $`L_v\le 1+1/J`$ at each fixed $`J`$. Longer intervals have total raw mean tending to zero, since each keeps at least $`1/(J+1)`$ of its length under the shortening in (1). Partition the rest according to $`l=\lceil J L_v\rceil+1`$, so $`l\le J+2`$. All the sites used below are in a fixed finite set for this mesh.

* For a sparse departure and a $`P`$ arrival present at $`m`$, look at $`m+l`$. The selected $`P`$ interval has ended. A sparse hit there must be absent at $`m`$ by priority. The departing interval itself cannot return.
* For a $`P`$ departure and a sparse arrival, look at $`m-l`$. The departing interval covered $`m-1`$ and had length strictly less than $`l-1`$ steps except possibly equality. We may ignore equality of a site and an interval endpoint, a null event. Thus $`m-l`$ precedes its start and in particular is before zero. A sparse interval present there must be absent at $`m`$, for otherwise it would be initial and still present. In particular it is distinct from the selected sparse arrival.

Both observations use site coverage before taking a union bound over the possible pairs. A third hit is required. The available costs as multipliers on each pair of single means are as follows.

1. A $`G`$ hit costs at most $`c`$, using the product law of the pair given that binary observation.
2. A different $`P`$ winner costs at most $`b`$, by the rule with one sparse and two $`P`$ positions.
3. A sparse hit costs at most $`(1+2/J)a`$ by concavity of its loss and the rule with two sparse and one $`P`$ positions.

In each application we can drop $`F`$ and all last-departure requirements once the stated interval tests are in place. In item 3 with a sparse departure, the new test is presence later and absence at $`m`$, disjoint on a single interval from presence at $`m-1`$ and absence at $`m`$. With a sparse arrival, the two sparse tests disagree at $`m`$. The $`P`$ tests in item 2 are disjoint by the length restriction and the choice of site.

The resulting multiplier is at most $`2/5+2a/J`$ by (2). Write $`r_W,r_P`$ for the two loss sequences. Summing the products over bins and steps for both directions gives at most

```math
\sum_{m=1}^J \left(\Delta r_W(m)r_P(m)+r_W(m)\Delta r_P(m)\right)
  =r_W(J)r_P(J)+\sum_{m=1}^J\Delta r_W(m)\Delta r_P(m)
  \le ab+o_{J\to\infty}(1).
```

Refining the mesh gives the claimed cost. Dividing by $`\pi`$ for the conditional comparison costs at most a factor $`1/p`$.

## 3. Two progression intervals

Again work unconditionally. At step $`m`$, let $`D`$ count all initial $`P`$ intervals disappearing in this step and $`A`$ count $`P`$ arrivals from zero present at $`m`$. This use of $`D`$ is local to the calculation. Write $`d=\Delta r_P(m)`$ and $`u=r_P(m)`$. The charge at this step is at most

```math
\mathbb E[D\,1_{\{A>0,X=0\}}].
```

In particular no last-departure condition is imposed on the weighting count.

Work first with a fixed finite approximation to $`P`$, using its own $`D,A,d,u`$. In the limiting law, omit $`d=0`$, and weight by $`D/d`$, recording a uniformly chosen departure among the $`D`$. Denote the new probability and expectation by $`\Pr_*,\mathbb E_*`$. By the [moment rules](counts.md#3-laws-on-a-mesh),

```math
\mathbb E_* A=u,\qquad \mathbb E_* X=h,\qquad
\mathbb E_* (X-h)^2=h.
```

The variance uses the unconditional mixed identity for the ordered distinct sparse pair and one departure.

Condition in this weighted law on the profile and the identity of the chosen line, calling the joint data $`Z`$. Given the profile and for a specified choice of line, the weight on the original law is proportional to the indicator of departure on that line. The chosen line cannot supply an arrival. Each other line contributes at most one, and the remaining contributions are pairwise independent given $`Z`$ by independence on any three lines before weighting. With $`\lambda=\mathbb E_*[A\mid Z]`$,

```math
\operatorname{Var}_*(A\mid Z)\le\lambda,\qquad
\mathbb E_*[X-h\mid Z]=\mathbb E_*[(X-h)A\mid Z]=0.
```

The last two identities use the sparse first moment with the chosen line and at most one further line tested. In particular they require no conditional sparse variance given the chosen line.

Put $`\theta=(1-\lambda)_+/(1-\lambda+\lambda^2)`$ and $`Y=1+\theta(A-1)`$. Then $`Y\ge1`$ on $`A>0`$ and

```math
\mathbb E_*[Y^2\mid Z]\le (1+\theta(\lambda-1))^2+\theta^2\lambda
=\begin{cases}
  \lambda/(1-\lambda+\lambda^2)&\lambda\le1,\\
  1&\lambda>1
\end{cases}
\le 4\lambda/3.
```

With $`z=4u/3`$ we obtain

```math
(1+zh)^2\Pr_*(A>0,X=0)
  \le\mathbb E_*\big[(Y-z(X-h))^2\big]\le z+z^2h.
```

Together with $`\Pr_*(A>0)\le u`$ this bounds the original charge by $`d\min(u,4u/(3+4hu))`$. The bound passes to the full $`P`$ at fixed mesh. Indeed counts converge in probability under the finite approximation by the omission bound in the displacement rules, and the weighting counts have bounded second moments by the pair law. The same applies to the single means.

Sum over the steps. This is a right endpoint sum up to $`r_P(J)\le b`$ with largest increment tending to zero. Refinement gives the upper bound $`I(b,h)`$. Divide by $`\pi`$ as in §2. Combining all the charges proves (4).
