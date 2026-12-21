# Absolute continuity from many prime tests

[Main results and proof index](README.md)

Keep the [red and green processes](information.md), the window $`Y_B`$ there and the [red window $`U`$](marks.md). By a shear fixing both colors take $`B`$ centered at zero. Use a further fixed finite window $`U_g`$ of the same general kind as $`U`$ for the green process. Set

```math
\xi=(Y_B,Z_g|_{U_g}),\qquad P=\operatorname{Law}(\xi).
```

All times and full cluster marks of the indicated observations are retained. Define finite measures on $`U`$ times the observation space by

```math
\begin{aligned}
  K(h)&=\mathbb E\sum_{\substack{(s,C)\in Z_r\\0\le s<1,\ C\in U}}
    h(C,\theta_s\xi),\\
  R&=\tau_r|_U\otimes P.
\end{aligned}
```

Here $`\theta_s`$ subtracts $`s`$ from every time in the observation. We will prove

```math
K\ll R. \tag{9}
```

This is a statement for the joint observation under its true law. No independence between $`Y_B`$ and the green points is assumed.

For every prime $`q\ne p`$ define $`\Psi_q\xi`$ by restricting each process in $`\xi`$ to its mark window multiplied by $`q`$, then applying $`D_{1/q}`$. These restrictions can be read from $`\xi`$ since the scaled windows lie inside the old ones. In the first process multiplication by $`q`$ preserves the centered $`p`$-adic ball, and in both it shrinks the other finite-coordinate gates by inclusion. The operation is the observation of the full processes after $`D_{1/q}`$. It preserves $`P`$ and obeys

```math
\Psi_q\theta_s=\theta_{s/q}\Psi_q.
```

Stationarity and dilation imply, for $`M=K,R`$ and every bounded test,

```math
\int_{qU} h(C/q,\Psi_q\xi)\,dM(C,\xi)
  =q^{-1} M(h). \tag{10}
```

For $`K`$, dilate the entire point sum. After dilation the time range is $`[0,1/q)`$, so stationarity gives the factor $`1/q`$.

## 1. A rare test

Suppose (9) fails. There is $`\epsilon>0`$ such that for every sufficiently large fixed $`a>0`$ we can choose a test

```math
h(C,\xi)=h_{k(C)}(\xi)\in\{0,1\},
  \qquad K(h)\ge\epsilon,\qquad R(h)\le e^{-2a}. \tag{11}
```

Here $`k(C)`$ uses one finite mark partition in [the mark argument](marks.md#2-reading-the-divided-mark). Every $`h_k`$ uses finitely many counts of the observed processes in bounded intervals with fixed mark tests. To see this, approximate a positive $`K`$-mass, $`R`$-null set in the finite measure $`K+R`$ by the generating algebra of such tests. Choose interval endpoints from a countable dense set where neither observation has a point at the endpoint almost surely for $`K`$ or for $`R`$. This is possible since their time sets are countable on each realization. Give arbitrary unused cell names test zero.

## 2. Two finite-entropy observations

Use the prime set $`\mathcal P_L`$ of [the mark argument](marks.md), including its exclusions for the fixed partition, and write $`\sum_q`$ for sums over that set. Use two countable symbols on $`[0,1)`$.

* The red symbol $`W`$ records the counts $`N_k`$ of points in $`U`$ with cell $`k`$. In time order within each cell it also records the bits $`B_q(C)`$ for every such point and every $`q`$.
* The green symbol $`G`$ records the count of points in $`U_g`$ and, in time order, finite data for each such point. For each $`q`$ record whether its mark $`C'`$ belongs to $`qU_g`$, and if so the answers to all the fixed green mark tests of (11) for $`C'/q`$.

Neither symbol needs times inside a unit interval. The marginal Poisson laws give

```math
H(W)+H(G)=O_h(1+L).
```

Indeed the finite list of Poisson counts has finite entropy. Given these counts the ordered marks in each group have their respective normalized mark laws, independently. The probability of a flag at $`q`$ is at most a constant times $`1/q`$ in each positive-mass group by $`B_q\le A_q`$ and the exact mark scaling. A finite alphabet used only with that probability costs $`O_h((\log q)/q)`$ entropy, allowing larger constants at finitely many primes. Sum by the elementary bound $`\sum_{q\le x}(\log q)/q=O(\log x)`$ and use the finite mean number of marks.

Choose $`m=p^j`$ between $`L`$ and $`pL`$. By [the information bound](information.md#2-a-red-symbol-with-green-observations),

```math
\limsup_{L\to\infty}\frac{I(W;Y_B,G_\infty)}{T}\le\nu,
  \qquad T=\sum_q1/q. \tag{12}
```

Importantly, the right side is independent of the rare test.

From $`Y_B,G_\infty`$ compute $`h^*_{q,k}`$ by evaluating $`h_k(\Psi_q\xi)`$ with green times replaced by the midpoints of their unit intervals **before** dividing by $`q`$. All mark tests in this computation are available from the symbols.

## 3. The two expected scores

Under the true joint law,

```math
\mathbb E\sum_q
\sum_{\substack{(s,C)\in Z_r\\0\le s<1,\ C\in U}}
B_q(C)\,h^*_{q,\pi_q k(C)}
  = T K(h)+o(T). \tag{13}
```

Indeed replace $`B_q`$ by $`A_q`$ and $`\pi_q k(C)`$ by $`k(C/q)`$, at total expected cost $`o(T)`$ by (6) and (7) of [the mark argument](marks.md). Then evaluate the test at $`\Psi_q\theta_s\xi`$ with exact times. A discrepancy requires an observed point within $`2/q`$ of a fixed endpoint in that last observation. Its expected cost at prime $`q`$ is $`o(1/q)`$ by (10) for $`K`$, local finiteness and the endpoint choice. The exact recentered sum gives $`T K(h)`$ by (10).

In contrast,

```math
\sum_q\frac1q\mathbb E\sum_k N_k\, h^*_{q,\pi_q k}
  = T R(h)+o(T). \tag{14}
```

To see this, first replace every $`h^*_{q,k'}`$ by $`h_{k'}(\Psi_q\xi)`$ at cost $`o(1)`$ per prime before the factor $`1/q`$. Here $`\Psi_q`$ preserves $`P`$, the endpoints avoid atoms and each $`N_k`$ has bounded second moment. Next, for each pair of cell names,

```math
\mathbb E N_k h_{k'}(\Psi_q\xi)
  =\tau_k\,\mathbb E h_{k'}(\xi)+o(1).
```

By stationarity we may shift both arguments by any integer $`0\le i<\sqrt q`$, using $`\theta_i`$ on the original observations. The induced shift on $`\Psi_q\xi`$ has magnitude $`i/q\le1/\sqrt q`$. Removing this shift from the test costs $`o(1)`$ uniformly by the same endpoint and second moment argument. Average the shifted $`N_k`$ over these integers. They are independent Poisson variables of mean $`\tau_k`$ by the marginal law, so the average tends to $`\tau_k`$ in mean square. The claim follows. Apply [the permutation estimate (8)](marks.md#2-reading-the-divided-mark) with $`b(k)=\mathbb E h_k(\xi)`$ to obtain (14).

## 4. Entropy cost of the rare event

Set $`N_*=(N_k)_k`$ and $`\mathcal O=(Y_B,G_\infty)`$. Given the counts $`N_*`$ alone, compare the law of the remaining bits of $`W`$ to the distribution $`Q_{N_*}`$ of independent bits with success probability $`1/q`$ for each point at $`q`$. Within any fixed positive-mass cell $`k`$, the joint law of the bits on one point is bounded by a constant $`c_k`$ times this product law, uniformly in $`L`$. This follows from Haar domination of the selected root and independence of the corresponding divisibility events under Haar measure.

Write $`D`$ for relative entropy. By the chain rule and the independent conditional mark laws,

```math
\begin{aligned}
  \mathbb E D(\operatorname{Law}(W\mid N_*,\mathcal O)\,\|\,Q_{N_*})
  &= I(W;\mathcal O\mid N_*)+
    \mathbb E D(\operatorname{Law}(W\mid N_*)\,\|\,Q_{N_*})\\
  &\le I(W;\mathcal O)+\sum_{k:\tau_k>0}\tau_k\log c_k.
\end{aligned}
```

The reference law takes the indicated counts as fixed. For a lower bound use the variational inequality $`D(P'\|Q')\ge E_{P'}F-\log E_{Q'}e^F`$, with $`F`$ equal to $`a`$ times the random sum in (13). Conditional on $`N_*,\mathcal O`$, the logarithmic term under the reference law is bounded above by

```math
(e^a-1)\sum_q\frac1q\sum_k N_k\,h^*_{q,\pi_q k},
```

using independence and $`\log(1+x)\le x`$. Taking expectations and using (13), (14) proves

```math
\liminf_{L\to\infty}\frac{I(W;\mathcal O)}T
  \ge a K(h)-(e^a-1)R(h)
  \ge a\epsilon-e^{-a}.
```

This contradicts (12) for large fixed $`a`$. Hence (9) holds.
