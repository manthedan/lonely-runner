# Keeping finitely many prime shifts

[Main results and proof index](README.md)

## 1. Removing slower labels at low valuations

Use the [hypotheses of Theorem 1](README.md#1-the-hypotheses). By tightness and $`A/B\to\infty`$ we can discard $`o(N)`$ labels of $`Y`$ to ensure $`\min Y/B\to\infty`$. This costs $`o(1)`$ in the miss probability and leaves every limit on compact fast windows unchanged by the first moment. We keep the original $`N`$.

Fix a finite set $`S\subseteq\mathcal P`$. We claim that along a further subsequence there is a sublist $`H_S\subseteq H`$ for which

```math
(b_{p,N}-\nu_p(h))_+\ \text{is tight on }H_S\quad(p\in S),\qquad
p_N(H_S\cup Y)\to0, \tag{5}
```

where $`p_N(W)`$ is the miss probability for $`W`$ in (2). Only a further subsequence for this particular $`S`$ is needed. The given marginal law of $`X`$ stays fixed.

Pass to limits of the normalized numbers of labels of $`H`$ with each fixed value of $`(b_{p,N}-\nu_p(h))_+`$ for $`p\in S`$. Choose $`R_N\to\infty`$ sufficiently slowly that through $`2R_N`$ the total absolute differences between the normalized counts and their limits tend to zero, at every indicated prime. Consequently at most $`o(N)`$ slow labels lie between $`R_N+1`$ and $`2R_N`$, and the labels with value at most $`R_N`$ have tight values. On $`Y`$ the number exceeding $`R_N`$ at any of the indicated primes is $`o(N)`$ by tightness. Discard all these intermediate slow labels and exceptional fast labels. Denote the remaining fast list temporarily by $`Y'`$.

Process the primes in $`S`$ successively. At $`p`$ remove the remaining slow labels $`L`$ with $`b_{p,N}-\nu_p(h)>2R_N`$. Put $`Q=p^{b_{p,N}-R_N}`$ when $`L`$ is nonempty. Its exponent is then positive. All remaining labels outside $`L`$, including $`Y'`$, are divisible by $`Q`$. Write their joint miss as $`E(t)`$, unchanged by any shift by $`j/Q`$.

Let $`P_Q`$ denote the average over these shifts. The [shifted Poisson criterion](../poisson-rows/shifts.md#2-a-criterion-for-two-shifted-observations) gives

```math
\|P_Q F_L-p_N(L)\|_2=o(1),
```

where $`F_L`$ denotes the miss indicator of $`L`$. Indeed the second moment of the average uses two times whose difference is uniform on the subgroup of order $`Q`$. The orders $`Q/\gcd(Q,h)`$ of the labels of $`L`$ are powers of $`p`$ exceeding $`p^{R_N}`$. The union probability in the criterion is at most $`p^{-R_N}`$. By the [Poisson law](../poisson-rows/README.md#1-the-law), $`p_N(L)\ge e^{-2C}+o(1)`$. Thus

```math
\mathbb E[E F_L]=\mathbb E[E P_Q F_L]
  =p_N(L)\mathbb E E+o(1).
```

Almost coverage persists after removing $`L`$. Iterate and restore $`Y'`$ to $`Y`$, proving (5). For $`S`$ empty take $`H_S=H`$.

## 2. Joint processes

Take a joint limit of the fast process and the slow process on $`H_S`$ at scale $`B`$, writing $`Z_S`$ for the latter. Include $`u_{h,p}=p^{-b_{p,N}}h`$ among the slow labels at $`p\in S`$. By [the conditional pair identity](../poisson-observers/process.md#1-the-observations), $`Z_S`$ is a Poisson process of clusters and

```math
\mathbb E[X\mid Z_S]=\eta,\qquad
\mathbb E[X^{[2]}\mid Z_S]=\eta\otimes\eta. \tag{6}
```

Here $`X^{[2]}`$ counts ordered pairs of different clusters. The notation denotes this coupling of the same marginal fast law for each finite $`S`$.

The joint law has three symmetries.

* Positive rational dilations act on both processes. This is the dilation of the compact quotient sample in the [root construction](../cluster-pairs/process.md#1-roots-and-clusters).
* Translating $`X`$ by any real number $`\Delta`$ and leaving $`Z_S`$ fixed preserves the joint law. On the original sample translate by $`\Delta/(NA)`$. This adds only $`(B/A)\Delta=o(1)`$ to the slow times.
* Every shear at a prime of $`S`$ acts on both processes with the same parameter $`c_p`$. Translate the finite coordinate of the quotient sample at $`p`$ by $`p^{-b_{p,N}}c_p`$. The change in the recorded coordinate is $`u_{v,p}c_p`$ at label $`v`$. To pass to the limit restrict first to $`u_p`$ in a compact open ball in $`\mathbb Q_p`$, on which the transformation is continuous and has compact inverse images on compact windows of the restricted labels. Increase this ball to exhaust the finite tags. The limiting processes have no roots tagged by infinity on the indicated primes, since on compact speed ranges this follows by the raw first moment bound and (5) or fast tightness. Exhaustion by these tag cuts therefore gives the joint invariance.

These operations all preserve the raw grouped description. In particular a dilation or shear at the finite set of primes changes marks one cluster at a time.

## 3. Vacancy forces a hit

At either scale say the process hits at zero if some root has

```math
a\in\widehat{\mathbb Z},\qquad |sx|\le1
```

with $`x`$ its speed divided by the corresponding reference speed. Then

```math
\Pr(Z_S\text{ misses at zero and }X\text{ misses at zero})=0.
\tag{7}
```

Indeed at finite $`N`$ these are exactly the original hit tests. In compact speed windows with continuity boundaries convergence follows from the [joint root construction](../poisson-separation/arithmetic.md#1-joint-limits). The first moment bound there gives zero boundary mass. Outside such windows the probability of a hit is bounded at finite $`N`$ by twice the number of omitted labels divided by $`N`$, hence tends uniformly to zero by tightness. Exhausting the compact windows proves (7) by (5).

The expected number of clusters hitting at zero is at most $`2C`$ in either limiting process. For instance at each scale the raw reference intensity is $`ds\,\sigma(d\ell)\,da`$ with $`\sigma`$ a vague limit of $`N^{-1}\sum_v x_v\delta_{\ell_v}`$ on compact speed ranges. Thus $`\int x^{-1}d\sigma\le C`$ and the raw hit integral is at most $`2C`$. The same bound applies after the above symmetries.
