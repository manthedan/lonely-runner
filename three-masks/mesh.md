# The last change in each family

[Theorem](README.md) · [Combining the estimates](balance.md)

## 1. The two end events

Use the three families and their separate elections as in the [theorem](README.md). All intervals are viewed on the real line, with all integer translates included. A common hit means that **one interval** contains both times. Since the elections retain the largest interval at each center, the presence of any common hit in a family can equally be tested before its election.

At a displacement $`u\ge0`$ let $`X_i(u)`$ be the number of winning intervals in family $`i`$ common to $`t,t+u`$, with $`t`$ uniform modulo one. Write

```math
Q_i=\Pr(X_i(0)>0),\qquad F_i(u)=Q_i-\Pr(X_i(u)>0).
```

Then $`F_i(u)`$ is the probability that family $`i`$ has an initial hit but no common hit. It is also the probability of a hit at the later time but no common hit, by stationarity. Let $`r_i(u)`$ denote the mean number of initial winners no longer present. This is also the mean number of arrivals, meaning winners present at the later time whose intervals did not contain the earlier time. For

```math
f_i(u)=\sum_{v\in V_i}\min(vu,2/N)
```

the corresponding mean without election, increments satisfy $`0\le\Delta F_i\le\Delta r_i\le\Delta f_i`$. Indeed a new loss of all common hits in a family requires at least one departure.

Take $`\sum_i f_i(\tau)=s=2/5`$, and put $`s_i=f_i(\tau)`$. Along a subsequence use the same symbols for limits of all the parameters and probabilities at $`\tau`$. Write $`q_i=\Pr(X_i(\tau)>0)`$, $`h_i=\mathbb E X_i(\tau)`$. Let $`H_i`$ bound the limiting raw mean of common hits in family $`i`$ and assume the limiting law satisfies

```math
\mathbb E(X_i(\tau))_3\le H_i^3.
```

We use the following consequence of projection. Any bounded event of one family can be paired, up to an additive $`o(1)`$, at the product of the means with a single winner count from another family. Here the event is read in $`g_i t\bmod1`$ for the first family. The second test may use a displacement interval for losses or count arrivals, as detailed in [the projection argument](README.md#2-single-counts-and-marginal-laws). Errors are uniform for such events and displacement choices.

## 2. Charging two different families

Use the [averaged mesh](../positive-grid/basic.md#2-a-bound-on-the-probability-of-no-common-interval). Fix $`J`$ and $`0<\epsilon<1/J`$. Choose $`x_k`$ with $`\sum f_i(x_k)=ks/J`$, $`x_0=0`$, $`x_J=\tau`$, and take $`u_k`$ independently uniform on $`[x_k,(1+\epsilon)x_k]`$. These points are ordered by concavity, with

```math
\max_{i,k}\Delta f_i(u_k)\le s/J+\epsilon s.
```

Here $`\Delta`$ subtracts the value at $`u_{k-1}`$. First take probabilities at fixed mesh. The chance any mesh time misses tends to zero. If there is no common hit in any family at $`\tau`$, all initial intervals have departed by $`u_J`$. Assuming every mesh time hits, take the first step $`k`$ at which all have departed. Choose a family $`i`$ losing its last initial interval at that step and a family $`j`$ with a hit at $`u_k`$.

If $`i\ne j`$, bound the probability for this choice in two ways.

* The event of the last loss in $`i`$ has probability $`\Delta F_i(u_k)`$. At least one arrival in $`j`$ is required. By projection this costs at most $`\Delta F_i(u_k)r_j(u_k)+o(1)`$.
* At least one departure in $`i`$ in the step is required. Family $`j`$ has a hit at $`u_k`$ and no common hit there. The cost is at most $`\Delta r_i(u_k)F_j(u_k)+o(1)`$.

Average the two bounds and sum over steps and ordered pairs of different families. Interchanging indices in the second sum gives a discrete product rule. The extra terms are half the sum of $`\Delta r_j\Delta F_i`$ for $`i\ne j`$, of size $`O(1/J+\epsilon)`$. The endpoint $`u_J`$ changes all values from those at $`\tau`$ by at most $`\epsilon s`$. Since $`r_j(\tau)\le s_j`$, the total cost in the limit, sending $`\epsilon`$ to zero and then $`J`$ to infinity, is at most

```math
\frac12\sum_i (s-s_i)(Q_i-q_i). \tag{1}
```

## 3. Charging one family

For a fixed mesh let $`A_i`$ be the event that at some step an initial interval of family $`i`$ departs and an arrival from the same family is present at the end of that step. Use raw intervals in this event. It is measurable in $`g_i t\bmod1`$. The case $`i=j`$ above requires $`A_i`$.

Averaged over the mesh, its probability has upper limit at most $`s_i^2/2+O(1/J+\epsilon)`$. Indeed the product of the raw departure increment and the raw arrival count majorizes that step's event. Apply the [pair calculation on this mesh](../positive-grid/basic.md#2-a-bound-on-the-probability-of-no-common-interval) within family $`i`$. For pair height above $`CN`$ the total error is $`O(1/C)`$ per step. For the remaining $`o_C(N^2)`$ pairs including the diagonal, averaging over $`u_k`$ costs $`O(1/(\epsilon N^2))`$ per pair. First let $`N`$ tend to infinity, then $`C`$ to infinity at fixed mesh parameters. The product sum is

```math
\sum_k \Delta f_i(u_k) f_i(u_k)
  =\frac12 f_i(u_J)^2+\frac12\sum_k(\Delta f_i(u_k))^2.
```

There is one more restriction. For family zero we can require $`X_1(\tau)=0`$. The elementary inequality

```math
1_{\{n>0\}}\ge n/3-(n)_3/72,\qquad n=0,1,2,\ldots
```

gives, at fixed mesh parameters and with $`p`$ any subsequential limit of the mesh-averaged probability of $`A_0`$,

```math
\limsup\Pr(A_0,\ X_1(\tau)=0)
  \le p(1-h_1/3)+H_1^3/72 \tag{2}
```

along this subsequence. To see this take a joint limiting law including the mesh randomness. The product of the event and the first count has expectation $`p h_1`$ by projection and bounded second moments. The cubic cost uses only the marginal in the limiting law. Thus finite third moments need not converge.

Combining (1), the single-family costs and optionally (2), for $`\lambda=0,1`$ and $`h_1\le1`$ we obtain

```math
\Pr\left(\sum_i X_i(\tau)=0\right)
  \le \frac12\sum_i\left((s-s_i)(Q_i-q_i)+s_i^2\right)
  -\lambda\left(h_1s_0^2/6-H_1^3/72\right) \tag{3}
```

in the limit. This argument needs no comparison between the three speed scales.
