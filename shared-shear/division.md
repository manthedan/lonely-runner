# Division by primes and refinement to a point

[Main results and proof index](README.md)

Use the [child observations](entropy.md) and notation there. Let $`U_i`$ be the red mark window in child $`B_i`$, let $`U=\bigcup_i U_i`$, and write $`\tau_r`$ for the red mark intensity per unit of time.

## 1. The measures on the children

Define finite measures

```math
\begin{aligned}
  K_i(h)&=\mathbb E\sum_{\substack{(s,C)\in Z_r\\0\le s<1,\ C\in U_i}}
    h(C,\theta_s\xi_i),\\
  R_i&=\tau_r|_{U_i}\otimes\operatorname{Law}(\xi_i).
\end{aligned}
```

Then $`K_i\ll R_i`$ by (6). Indeed under the product of the laws of the red unit observation and $`\xi_i`$, the expected sum defines precisely $`R_i`$ by stationarity of $`\xi_i`$. A null set for this latter measure is missed by every term almost surely under that product law, hence also under the actual joint law.

Use $`K,R`$ for the respective sums on the disjoint union indexed by $`i`$. Write $`f=dK/dR`$. We show that $`f=1`$ almost everywhere.

For a prime $`q\ne p`$, division by $`q`$ permutes the child balls. Write $`i'`$ for the index with $`B_{i'}=B_i/q`$. Define a map $`T_q`$ on the part with red candidate $`C\in qU`$ by

```math
(i,C,\xi_i)\mapsto(i',C/q,\Psi_{q,i}\xi_i).
```

Here $`\Psi_{q,i}`$ restricts each observed process to the $`q`$-multiple of the gate (4) and applies $`D_{1/q}`$. It uses the actual action of $`D_{1/q}`$ on $`F,J`$. The multiple of the gate lies inside the original gate and the omitted child is transported to the new omitted child. Thus the result is exactly the observation for index $`i'`$ in the dilated sample. In particular

```math
\Psi_{q,i}\theta_t=\theta_{t/q}\Psi_{q,i}.
```

Under $`M=K`$ and under $`M=R`$ one has

```math
\int_{qU} h\circ T_q\,dM = q^{-1}M(h). \tag{7}
```

For $`K`$, transform the candidate sum, with the recentering performed at the transformed candidate. Its time range becomes $`[0,1/q)`$, giving the factor by stationarity. For $`R`$, use the corresponding identity $`\tau_r(qE)=q^{-1}\tau_r(E)`$ for marks and the transport of the ordinary observation law. In both calculations we sum over the permutation of indices. The same child need not be fixed by all primes.

For primes $`q\le X`$ excluding $`p`$, write $`T=\sum_q1/q`$. Then

```math
\left\|\sum_q(\mathbf1_{qU}-1/q)\right\|_{L^1(\tau_r|_U)}
  =o(T). \tag{8}
```

In fact select measurably one root in the gate (4) at every mark in $`U`$. For some fixed power $`p^j`$ with $`j\ge0`$, the integer multiple $`d p^j a`$ of its finite coordinate is integral. Its distribution under $`\tau_r|_U`$ is bounded by a constant times Haar probability by the raw intensity bound. Divisibility of this multiple by $`q`$ implies membership in $`qU`$. The centered sum of the divisibility indicators has $`L^2`$ norm $`O(\sqrt T)`$ by independent divisibility under Haar probability. The larger indicators $`\mathbf1_{qU}`$ have integrals exactly $`\tau_r(U)/q`$, so the integral of the excess sum is also $`O(\sqrt T)`$. This proves (8) since $`T\to\infty`$.

## 2. Conditional first moment

For clarity we spell out the contraction argument on this disjoint union. From (7),

```math
\int_{qU}(f-f\circ T_q)\,b\circ T_q\,dR=0
```

for every bounded measurable $`b`$. Put $`g=f\wedge M`$ with $`M`$ fixed and positive. Apply

```math
e^{-x}-e^{-y}+e^{-y}(x-y)
  \ge \tfrac12 e^{-M}|(x\wedge M)-(y\wedge M)|^2
  \qquad(x,y\ge0)
```

at $`x=f,y=f\circ T_q`$. The inequality follows by integrating the second derivative along the portion below $`M`$. The linear term has zero integral. Summing the other terms and using (8) on the bounded function $`e^{-f}`$ averaged over ordinary observations and (7) on its composition gives

```math
\sum_q\int_{qU}|g-g\circ T_q|^2\,dR=o(T). \tag{9}
```

Write $`g_t`$ for $`g`$ with the observation shifted by $`\theta_t`$. The measure $`R`$ is shift invariant, and $`g_t\to g`$ in $`L^2(R)`$ as $`t\to0`$. This continuity holds for any measurable action as here. Indeed average the squared difference over an extra shift $`s\in[0,1]`$, leaving its integral unchanged. For each sample use translation continuity of the bounded measurable function of $`s`$ on compact intervals, then dominated convergence.

For each fixed $`t`$,

```math
\int_{qU}|g\circ T_q-(g\circ T_q)_t|^2\,dR
  =q^{-1}\int|g-g_{t/q}|^2\,dR=o(1/q).
```

Together with (9) and its translate this gives $`\sum_q\int_{qU}|g-g_t|^2dR=o(T)`$. By (8), $`\int|g-g_t|^2dR=0`$. Hence $`f=f_t`$ almost surely for each $`t`$ by increasing $`M`$.

It follows for each child $`i`$ and $`C\in U_i`$ that

```math
\mathbb E[Z_r(ds,dC)\mid \xi_i]
  =ds\,\tau_r(dC)\,f(i,C,\theta_s\xi_i)
  =ds\,\tau_r(dC)\,f(i,C,\xi_i).
```

Indeed stationarity gives the product $`ds\,K_i`$ for the expected candidate sum with its real coordinate and recentered observation. Undo the recentering and use Fubini with shift invariance of the density. For any measurable $`E\subseteq U_i`$ the red count on $`[0,n)`$ in $`E`$ divided by $`n`$ tends in mean square to $`\tau_r(E)`$ by the marginal Poisson law. Its conditional expectation given $`\xi_i`$ is the same variable $`\int_E f(i,C,\xi_i)\,d\tau_r(C)`$ for every $`n`$. Thus it equals $`\tau_r(E)`$ almost surely. Exhaust a countable generating algebra to obtain $`f=1`$ almost surely.

## 3. Removing the omitted ball

Keep the three parent windows fixed. Refine the equal subballs, letting $`m=p^k\to\infty`$. Sum the identity $`K_i=R_i`$ over $`i`$, testing the candidate and the observation as if the omitted $`Y`$ points were absent. Use bounded tests depending on the parent $`Y`$ process through bounded time windows, with arbitrary dependence on the other observations.

On the actual candidate sum no $`Y`$ point shares a candidate's $`\lambda`$. Thus for each candidate, eventually every $`Y`$ point used in the test survives the omission, since only finitely many are tested in each bounded time window. On the reference side take the independent red mark and the ordinary full parent observation and perform the same omission according to the mark. The same convergence holds. Indeed $`\lambda`$ of the red mark has no atoms under $`\tau_r|_U`$ since the raw intensity bound and $`u\ne0`$ give zero mass on each fiber $`a_p=u\lambda`$. Dominated convergence applies, using the integrable red count on the actual side.

Now exhaust parent windows and time intervals, retaining $`F,J`$. The resulting identity is

```math
\mathbb E[Z_r(ds,dC)\mid Y,Z_g,F,J]=ds\,\tau_r(dC).
```

For example first fix a smaller red window, multiply the test by its mark indicator and exhaust all the other observations. The same argument works for every $`0<\alpha<1`$. Applying [the removal of the colors](../poisson-separation/independence.md#3-removing-the-colors) with $`(Y,F,J)`$ as the joint observation now proves Theorem 1.
