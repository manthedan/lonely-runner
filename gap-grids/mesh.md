# Following a departure to the next gap

[Statement](README.md) · [Pair estimates](pairs.md) · [Final inequality](balance.md)

## 1. The bound

Use the [stationary binary path](laws.md#2-conditioning-on-a-path), the [marginal upper bounds](pairs.md#1-conditional-probabilities), and $`R_i=\sum_{j>i}s_j`$. We prove

```math
\Pr_F\left(\sum_i X_i=0\right)
  \le \frac12\sum_i s_i^2+\sum_i R_i\min(s_i,Q_i^*-q_i)
  -P+s^2(1-p)/p.
\tag{10}
```

One may take $`P=0`$ or for any one ordered pair $`r\ne k`$ take

```math
P=\big(H_{\max(r,k)}-H_k+h_k\big)s_r^2/6-H_k^3/(72p).
\tag{11}
```

For the mesh of size $`J`$ and integer $`m\ge0`$ let $`r_i(m)`$ be the limiting unconditional mean number of initial winners of $`W_i`$ gone by site $`m`$. This is also the mean number of arrivals from site zero to site $`m`$, or across any $`m`$ steps. In finite lists it is

```math
\sum_{v\in W_i}\alpha_v\min(vm\tau/J,2/N)
```

with $`\alpha_v`$ the fraction won at that speed in its family. The sums $`r(m)=\sum_i r_i(m)`$ are increasing and concave in $`m`$, with $`r(0)=0`$ and $`r(J)\le s`$, $`r_i(J)\le s_i`$. Write $`\Delta`$ for the increment from $`m-1`$ to $`m`$. The largest increment is at most $`r(1)`$, which tends to zero as $`J\to\infty`$ by [velocity tightness](README.md#3-the-loss-scale-and-the-order), splitting at $`N\tau v=A`$ and then letting $`A`$ grow. The conditional count means given the binary path equal the unconditional ones by [the path calculation](laws.md#2-conditioning-on-a-path).

On $`F`$ there is a sparse hit initially. If $`\sum_i X_i=0`$, take the first step $`m\le J`$ at which every initial winning interval is gone. At least one family loses its last initial winner in this step. We first charge the case when an arrival from site zero is present at $`m`$.

## 2. Different families

For each $`i`$ put $`q_i(m)=\Pr_F(X_i(m)>0)`$ and $`B_i(m)=Q_i^*-q_i(m)`$. The last loss in this family has probability $`\Delta B_i(m)`$ given $`F`$. We have $`0\le\Delta B_i(m)\le\Delta r_i(m)`$. An ordinary hit at $`m`$ but no common hit with the initial time has probability at most $`B_i(m)`$ given $`F`$, by (6) of [the pair estimates](pairs.md#1-conditional-probabilities).

For $`i<j`$, if the last departure is in $`i`$ and an arrival is in $`j`$, use the last loss event in $`i`$ against the arrival count in $`j`$. For the reverse transition use the departure increment in $`j`$ against the ordinary hit with no common hit in $`i`$. In both cases [the outside estimate](projection.md#3-application-to-an-enlarged-grid) applies in the forward direction with $`F`$ included. Together the costs are at most

```math
\Delta B_i(m)r_j(m)+\Delta r_j(m)B_i(m).
```

Summing gives at most $`s_j(Q_i^*-q_i)+o_{J\to\infty}(1)`$ by the product rule, since the sum of products of increments is at most $`s r(1)`$. Alternatively charge each direction by a departure count times an arrival count. By the conditional pair law this gives the same sum with $`B_i`$ replaced by $`r_i`$, hence at most $`s_i s_j+o_{J\to\infty}(1)`$.

## 3. One family

Let $`A_i`$ be the event that at some $`1\le m\le J`$ a step departure of an initial winner of family $`i`$ occurs and an arrival from zero in the same family is present at $`m`$. The path pair law gives

```math
\Pr_F(A_i)\le\sum_{m=1}^J \Delta r_i(m) r_i(m)
  \le s_i^2/2+s r(1)/2.
```

For the optional saving at $`r`$, the event we are bounding also requires $`X_k=0`$. Let $`Z_k`$ count the common winners of family $`k`$ outside $`C_r`$, with its original family masks. Its mean is at least $`H_{\max(r,k)}-H_k+h_k`$ by [the greedy bound (4)](README.md#3-the-loss-scale-and-the-order) for $`k<r`$, and equals $`h_k`$ for $`k>r`$. At fixed mesh $`A_r`$ is an inside event with $`O_J(NB)`$ boundaries. Thus $`\mathbb E_F[1_{A_r} Z_k]=\Pr_F(A_r)\mathbb E Z_k`$ by the outside estimate. Use

```math
1_{\{n>0\}}\ge n/3-(n)_3/72
  \qquad (n=0,1,2,\ldots).
```

The subtracted cubic costs at most $`H_k^3/(72p)`$ by [the cubic estimate](laws.md#3-unconditional-cubic-costs). Consequently the cost for family $`r`$ is at most

```math
\big(1-(H_{\max(r,k)}-H_k+h_k)/3\big)
(s_r^2/2+s r(1)/2)+H_k^3/(72p),
```

which gives (11) after mesh refinement.

## 4. A run of hits of the short list

It remains possible that no sparse winner is present at the last departure site $`m`$. Then $`e_m=1`$. Starting at a zero of the stationary binary path we return to zero almost surely. Indeed the events that a given site is the last zero are disjoint with equal probabilities. Let $`v>m`$ be the next zero after $`m`$. There must be an arrival from $`m`$ to $`v`$, since the sparse list hits at $`v`$.

Given the path, the cost at site $`m`$ is bounded by

```math
\Delta r(m)\, r(v-m)
```

on $`e_0=0,e_m=1`$. This uses the product law for a departure and an arrival, summed over all families. Apply it on each event specifying $`v`$ and sum by nonnegativity. There is no claim of independence of the sparse hit events themselves.

Write $`\pi_L=\Pr(e_0=0,e_1=\cdots=e_L=1,e_{L+1}=0)`$ for $`L\ge1`$. A site inside such a run can have any of $`L`$ ages, each of unconditional probability $`\pi_L`$ by stationarity. Thus $`\sum_L L\pi_L\le1-\pi`$. With the restriction $`e_0=0`$, site $`m`$ can have age $`a`$ only for $`1\le a\le\min(m,L)`$, and $`v-m=L-a+1`$. Since $`m\le J`$, monotonicity and concavity give

```math
\sum_{a=1}^{\min(m,L)} r(L-a+1)
  \le \min(J,L)\,s\max(1,L/J)=sL.
```

The unconditional expectation of $`1_{\{e_0=0,e_m=1\}}r(v-m)`$, taking the product as zero off this event, is therefore at most $`s(1-\pi)`$. Multiply by $`\Delta r(m)`$, sum over $`m`$ and divide by $`\pi`$. This costs at most $`s^2(1-\pi)/\pi\le s^2(1-p)/p`$. Combining the cases and taking $`J\to\infty`$ proves (10).
