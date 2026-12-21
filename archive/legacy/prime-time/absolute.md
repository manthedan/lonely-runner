# A rare event at a red point

[Main results and proof index](README.md)

Use the notation of [the mark argument](marks.md). In addition to the red gate $`U`$ take a gate (3) for each $`Y_i`$ and for $`Z_g`$, all with real intervals centered at zero. Let $`\xi`$ consist of these observations at all times with their entire marks, together with $`F,J`$. Put $`P=\operatorname{Law}(\xi)`$ and

```math
\begin{aligned}
  K(h)&=\mathbb E\sum_{\substack{(t,z)\in Z_r\\t\in D,\ z\in U}}
    h(z,\theta_t\xi),\qquad D=\mathbb Z_p,\\
  R&=\tau|_U\otimes P.
\end{aligned}
```

We will show $`K\ll R`$. Here $`R`$ denotes the reference measure.

Write $`\Psi_q\xi`$ for the observation after dilation $`D_{1/q}`$ on the full sample. It is read from $`\xi`$ by first restricting the observed processes to their gates multiplied by $`q`$, then dividing by $`q`$, and using the given dilation action on $`F,J`$. It preserves $`P`$ and obeys $`\Psi_q\theta_t=\theta_{t/q}\Psi_q`$. For $`M=K,R`$ stationarity in prime time and dilation give

```math
\int_{qU} h(z/q,\Psi_q\xi)\,dM(z,\xi)
  =\gamma_\ell M(h). \tag{9}
```

For $`K`$ the transformed time ball is $`q^{-1} D`$ of measure $`\gamma_\ell`$.

## 1. A finite test and its rounding

Suppose absolute continuity fails. There exists $`\epsilon>0`$ such that for every sufficiently large fixed $`a`$ we can take a test

```math
h(z,\xi)=h_{u(s),v(C)}(\xi)\in\{0,1\},
  \qquad K(h)\ge\epsilon,\qquad R(h)\le e^{-2a}, \tag{10}
```

using a finite real interval partition $`u`$ of $`I`$ and one finite vector test $`v`$ as in [§2 of the mark argument](marks.md#2-dividing-the-outside-coordinates). The functions $`h_{u,v}`$ use finitely many counts of the observations in compact open time balls with fixed mark tests, finitely many tests of $`J`$ and finitely many tests of $`F`$ invariant under all shifts in $`p^c D`$ for some integer $`c\ge0`$. We may require the time balls also to be unions of $`p^cD`$ cosets.

Indeed approximate a positive-$`K`$, zero-$`R`$ set by the generating algebra under $`K+R`$. For $`F`$ the required tests generate its Borel field even pointwise. Take bounded Borel indicators $`f`$ in a countable separating family. The integrals of $`f(\theta_t F)`$ over all compact open time balls constitute a countable Borel family, each invariant under some $`p^cD`$. They separate values of $`F`$, since equality of all the integrals implies equality of $`\theta_t F`$ at almost every $`t`$ by uniqueness of measures, hence equality of $`F`$ by invertibility. Rational threshold tests on these integrals therefore generate by the standard Borel property.

Refine the real interval partition to bins $`j`$ of mesh at most $`\delta`$. At prime $`\ell`$ and bin $`j`$ keep a test only if the whole bin is contained in $`q I`$ and its division by $`q`$ lies in a single cell $`u'`$. Define

```math
g_{\ell,j,v}(\xi)=
\begin{cases}
  h_{u',\pi_\ell v}(\Psi_q\xi)&\text{if kept},\\
  0&\text{otherwise}.
\end{cases}
```

This may discard points near the boundaries. Whenever $`z\in qU`$ and the test is discarded, $`s/q`$ lies within $`p\delta`$ of some endpoint of the original partition including the endpoints of $`I`$. Choose $`\delta`$ sufficiently small that this band has $`K`$-mass below $`\epsilon/2`$ by the real-coordinate density of the candidate marginal $`\tau|_U`$.

## 2. Symbols and their entropies

Drop finitely many further primes so that $`k(\ell)\ge c`$. For any $`t\in D`$ we have $`t/q\in p^c D`$. Thus recentering by this amount and rounding any observed prime time to a representative of its unit ball **before** dividing by $`q`$ do not affect the test at all.

Use the following symbols on $`D`$.

* The red symbol $`W`$ records the counts $`N_{j,v}`$ in $`U`$ by real bin and vector cell, and for each red point its bits $`B_\ell(C)`$ for all the primes in use. Order points within each cell using a fixed Borel ordering of their times. Times are distinct almost surely by the Poisson law. No times are included in the symbol.
* For each $`Y_i`$ and for $`Z_g`$ record in $`C_i`$ and $`C_0`$ the counts of points in their respective gates. For each point and prime record whether its mark lies in the multiple by $`q`$ of the gate, and if so the outcomes of all the fixed mark tests in (10) for the divided mark. Store the multiset of these finite records, without times.

All $`g_{\ell,j,v}`$ are read exactly from $`\mathcal O=(C^\infty,F,J)`$ of [the information bound (5)](entropy.md#2-a-red-symbol-against-the-other-observations). In fact for the processes each observed time ball after division uses entire unit balls before division.

The entropies of these symbols are $`O_{h,\delta}(1+L)`$. The count entropies are finite by finite means. For each observation compare the ordered records given the count with a reference distribution of independent flags with probability $`1/\ell`$ per prime and point, with a uniform finite alphabet of answers on success. This bounds the entropy of the multiset by the expected negative logarithm of the reference probabilities for any ordering. The mean number of flags is at most a constant times $`1/\ell`$ for each prime by gate scaling $`\gamma_\ell\le1/\ell`$. Thus the bound follows on summing $`\sum_{\ell\le e^L}(\log\ell)/\ell=O(L)`$. For red the same estimate uses Haar domination for the chosen root. Choose each $`m_i`$ in (5) between $`L`$ and $`pL`$ to get

```math
\limsup_{L\to\infty}T^{-1}I(W;\mathcal O)\le\sum_i\nu_i. \tag{11}
```

The bound is independent of the rare event and its mesh.

## 3. Two scores

Under the true joint law the expected score obeys

```math
\mathbb E\sum_{\ell}
\sum_{\substack{(t,z)\in Z_r\\t\in D,\ z\in U}}
B_\ell(C) g_{\ell,j(s),v(C)}(\xi)
\ \ge\ (\epsilon/2)T_* -o(T). \tag{12}
```

Indeed a nonzero test requires $`s\in qI`$. Replace $`B_\ell`$ there by $`A_\ell`$ using (6), and $`\pi_\ell v(C)`$ by $`v(C/q)`$ using (8), with errors $`o(T)`$. The recentering at $`t/q`$ is exact as above. The remaining sum with no discarded bins would equal $`T_* K(h)`$ by (9). The discarded terms cost at most $`(\epsilon/2)T_*`$ by the boundary estimate and (9).

The comparison score under the same joint law is bounded by

```math
\sum_\ell\frac1\ell
\mathbb E\sum_{j,v} N_{j,v}\, g_{\ell,j,v}(\xi)
\ \le\ T_* R(h)+o(T). \tag{13}
```

First, in each summand replace $`N_{j,v}`$ by its expectation at cost $`o(1)`$ before the factor $`1/\ell`$, uniformly in the finite cells. By stationarity we can shift both observations by any $`r\in A_{\lfloor k/2\rfloor}`$. Since $`r/q\in p^{k-\lfloor k/2\rfloor}D`$, the shifted test is unchanged for all large $`\ell`$. The shifted counts average in mean square to their expectation by the independent Poisson laws on the disjoint unit balls. This proves the replacement.

Now $`\Psi_q`$ preserves $`P`$, so the resulting expression uses only the ordinary expectations of the $`h_{u',\pi_\ell v}`$. It is exactly

```math
\sum_\ell\frac1\ell\int_{\{z\in U:s\in qI\}}
\mathbb E_P g_{\ell,j(s),v(C)}\,d\tau(z).
```

Apply (7) to replace the weighting by the gate $`qU`$, and (8) for the divided vector. Restore any discarded bins for an upper bound. By (9) with $`R`$ this gives (13).

## 4. Comparing the information

Write $`N_*=(N_{j,v})`$ for the red counts. Given the counts, compare the conditional distribution of $`W`$ to the product law $`Q_{N_*}`$ of independent flags of means $`1/\ell`$ at each red point. Under the marginal Poisson law, the marks in each cell in time order are independent with the normalized cell law. In each positive-mass cell the selected outside coordinate is dominated by a constant times Haar probability by the raw intensity bound. Thus its entire bit vector has distribution dominated by a constant times the reference law independently of $`L`$. The chain rule for relative entropy gives

```math
\begin{aligned}
  \mathbb E D(\operatorname{Law}(W\mid N_*,\mathcal O)\,\|\,Q_{N_*})
  &=I(W;\mathcal O\mid N_*)+
    \mathbb E D(\operatorname{Law}(W\mid N_*)\,\|\,Q_{N_*})\\
  &\le I(W;\mathcal O)+O_{h,\delta}(1),
\end{aligned}
```

since the second term is bounded by the mean number of red points times the logarithm of a fixed domination constant.

Use the variational lower bound for relative entropy with $`a`$ times the random score in (12), conditionally on $`N_*,\mathcal O`$. Its expected score term is bounded below by $`a`$ times the right side of (12). The logarithm of its exponential moment under $`Q_{N_*}`$ is at most

```math
(e^a-1)\sum_\ell\frac1\ell\sum_{j,v}N_{j,v}\,g_{\ell,j,v}(\xi)
```

by independence and $`\log(1+x)\le x`$. Take expectations and use (13). Since $`T/p\le T_*\le T`$ we conclude

```math
\liminf_{L\to\infty}T^{-1} I(W;\mathcal O)
  \ge a\epsilon/(2p)-e^{-a}.
```

This contradicts (11) for large fixed $`a`$, proving $`K\ll R`$.
