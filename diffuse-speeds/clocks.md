# Many dilations

[Main results and proof index](README.md)

Let $`S`$ satisfy (3) and (5), with $`|S|\le N`$. Fix a block $`P=2^j`$ with $`\mathcal P_j\ne\varnothing`$. Let $`\delta_{j,N}`$ denote the minimum deletion fraction in (5). For each $`p\in\mathcal P_j`$ choose any sublist $`S_p\subseteq S`$ and set

```math
G_p(t)=F_{S_p}(pt),\qquad \alpha_p=\exp(-m(S_p)).
```

We show that, outside an exceptional set with measure at most

```math
(P+1)^2\exp(-P^{\eta/2}/2)+o_j(1), \tag{14}
```

every consecutive interval $`J`$ in the increasing list of primes of $`\mathcal P_j`$ satisfies

```math
\sum_{p\in J}(G_p(t)-\alpha_p)
  \le P^{1-\eta/4} + |J|(2\delta_{j,N}+2/P). \tag{15}
```

Here $`o_j(1)`$ tends to zero as $`N\to\infty`$ with the block fixed. Neither the number nor the choice of sublists is required to be uniform in $`j`$.

## 1. Joint misses

On $`(\mathbb Q/\mathbb Z)\times\mathbb R`$ use counting measure in the first coordinate and Lebesgue measure in the second. Denote the product measure by $`\mu`$. For a finite list $`L`$ use the set

```math
A(L)=\{(c,u):\ \text{some }s\in L\text{ has } sc=0\bmod 1,\ |u|\le1/(Ns)\}.
```

Thus $`\mu(A(L))=m(L)`$. Put $`A_p=A(pS_p)`$, where $`pS_p=\{ps:s\in S_p\}`$. Multiplying every speed by $`p`$ lifts each center to exactly $`p`$ centers, with the corresponding widths divided by $`p`$. Consequently $`\mu(A_p)=m(S_p)`$.

Use a Poisson process of intensity $`\mu`$ on the finite union of these sets and write $`Z_p`$ for the indicator that $`A_p`$ has no points. Concretely, partition the union by membership in the sets, and take independent Poisson counts at the resulting atoms, with means their measures. We may also refine the partition by any additional finite collection of measurable sets.

For any subcollection $`J\subseteq\mathcal P_j`$, we have

```math
\mathbb E\prod_{p\in J}G_p
  =p_N\Big(\bigcup_{p\in J}pS_p\Big)
  =\exp\Big(-\mu\Big(\bigcup_{p\in J} A_p\Big)\Big)+o_j(1)
  =\mathbb E\prod_{p\in J}Z_p+o_j(1).
```

Indeed the union is diffuse with at most $`|\mathcal P_j|N`$ labels, so [the void estimate (11)](void.md#2-the-void-probability) applies. Inclusion-exclusion for the fixed finite block shows that the two random vectors differ in law by total variation $`o_j(1)`$. This remains true for events depending on $`N`$.

## 2. Limiting the number of uses of one atom

Choose $`S'\subseteq S`$ attaining the minimum in (5) and let

```math
A_*=\{(c,u):\ \text{some }s\in S\text{ has } sc=0\bmod 1,\ |u|\le1/(PNs)\},
  \qquad B_p=A(p(S_p\cap S'))\setminus A_*.
```

Then $`\mu(A_*)\le2/P`$ and $`\mu(A_p\setminus B_p)\le 2\delta_{j,N}+2/P`$. Put $`Z'_p`$ equal to the void indicator of $`B_p`$. Thus $`Z_p\le Z'_p`$ and

```math
0\le\mathbb E Z'_p-\alpha_p\le2\delta_{j,N}+2/P.
```

Suppose $`(c,u)`$ lies in $`B_{p_i}`$ for $`i=1,\ldots,a`$ with distinct primes $`p_i`$. Let $`d`$ be the order of $`c`$ and choose witnesses $`s_i\in S'\cap S_{p_i}`$. Then $`d\mid p_i s_i`$ and $`d\nmid s_i`$. In fact the latter divisibility would put the point in $`A_*`$ since $`p_i\ge P`$. Hence

```math
\nu_{p_i}(s_i)=\nu_{p_i}(d)-1,\qquad
\nu_{p_i}(s_l)\ge\nu_{p_i}(d)\quad(l\ne i).
```

In particular the witnesses are distinct, and (4) gives $`a\le P^{1-\eta}`$. Each atom count is therefore used by at most $`r=P^{1-\eta}`$ of the random variables $`Z'_p`$.

## 3. Concentration

For independent coordinates and nonnegative functions $`f_i`$ of subsets of these coordinates, if every coordinate is used by at most $`r\ge1`$ functions, then

```math
\mathbb E\prod_i f_i\le\prod_i(\mathbb E f_i^r)^{1/r}.
```

Indeed integrate one coordinate using Hölder with exponent $`r`$ on the functions using it and with a constant factor if needed. The resulting functions $`(\mathbb E_{\mathrm{coord}} f_i^r)^{1/r}`$ depend only on the remaining coordinates. Repeating gives the assertion.

A Bernoulli random variable $`X`$ satisfies $`\log\mathbb E\exp(\theta(X-\mathbb E X))\le\theta^2/2`$ since the second derivative is the variance under exponential weighting, at most one. Apply the last two bounds to the exponentials of $`\lambda(Z'_p-\mathbb E Z'_p)`$ for $`p\in J`$. Since $`|J|\le P`$ the log moment generating function of the sum is at most $`rP\lambda^2/2`$. For $`x=P^{1-\eta/4}`$ take $`\lambda=x/(rP)`$. The probability that this centered sum exceeds $`x`$ is at most

```math
\exp(-x^2/(2rP))=\exp(-P^{\eta/2}/2).
```

There are at most $`(P+1)^2`$ intervals. The comparison of means in §2 and the fixed-block law in §1 now give (14)–(15).
