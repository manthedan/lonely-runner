# The surplus inequalities for three groups

[Main results and proof index](README.md)

## 1. Hypotheses and notation

We give the probabilistic argument separately to isolate the moment requirements. There are four nonnegative integer counts $`C_1,C_2,C_3,Z`$ on a sequence of probability spaces. The probability that all four vanish tends to zero. Assume uniformly bounded second moments. We always take $`i,j,k`$ distinct among $`1,2,3`$.

Take subsequences to have limits for the single means, writing $`\mu_i`$ for the limit of $`\mathbb E C_i`$, and $`\beta`$ for that of $`\mathbb E Z`$. Suppose

```math
0\le\beta\le\tfrac12,\qquad
0\le\mu_i\le\gamma_i,\qquad
\sum_i\gamma_i+\beta\le2,\qquad
  \limsup\mathbb E[C_i(C_i-1)]\le\gamma_i^2
```

with all $`\gamma_i>0`$. The following are the required mixed moment identities, where $`F_i`$ is any bounded function of $`C_i`$. We use equalities for limiting expectations, keeping the same notation for random variables inside them.

```math
\begin{aligned}
  \mathbb E[F_i C_j] &= \mu_j\mathbb E F_i, &
  \mathbb E[F_i Z] &= \beta\mathbb E F_i,\\
  \mathbb E[F_i C_j Z] &= \mu_j\beta\mathbb E F_i, &
  \mathbb E[F_i C_j C_k] &= \mu_j\mu_k\mathbb E F_i,\\
  \mathbb E[F_i F_j C_k]&=\mu_k\mathbb E[F_i F_j].
\end{aligned} \tag{1}
```

The same convention applies to limits of products of two counts, assumed to satisfy $`\mathbb E[C_i C_j]=\mu_i\mu_j`$ and $`\mathbb E[C_i Z]=\mu_i\beta`$. These identities are already included by taking a constant test.

All arguments below only require countably many fixed tests. Limits of bounded tests and products with at most two unbounded factors can be taken along a common subsequence. We also write $`\mathbb E`$ for expectation in the limiting discrete distribution when the argument involves just one count and grows at most linearly, by uniform integrability. The limiting factorial moment in that distribution is at most $`\gamma_i^2`$ by Fatou.

Put

```math
A_i=\mathbf1_{\{C_i=0\}},\quad E_i=(C_i-1)_+,\quad
a_i=1-\mu_i,\quad z_i=\mathbb E E_i,\quad b_i=\mathbb E A_i=a_i+z_i.
```

**Lemma.** At least one $`b_i`$ vanishes, with only the following possible exception.

```math
\beta=\tfrac12,\qquad \gamma_i=\mu_i=\tfrac12\quad(1\le i\le3),
  \qquad \mathbb E[E_i E_j]=0\quad(i\ne j). \tag{2}
```

Suppose all $`b_i>0`$. On the event $`A_i=1`$ at least one other count is positive apart from an error of probability tending to zero. Using (1),

```math
b_i\le b_i(\mu_j+\mu_k+\beta),
```

so every $`\gamma_i\le1`$ and $`a_i\ge0`$. Enlarge the $`\gamma_i`$ if needed, within $`[0,1]`$, so their sum is $`2-\beta`$. Equality in $`\mu_i=\gamma_i`$ for the enlarged parameters implies the same for the old ones.

## 2. Upper and lower bounds for a joint miss

Write $`P=\mathbb E[A_1A_2A_3]`$, $`P_{ij}=\mathbb E[A_i A_j]`$. We claim

```math
\begin{aligned}
  P &\ge a_1a_2a_3+\sum_i z_i a_j a_k+\sum_i a_i\mathbb E[E_j E_k],\\
  P &\le \mathbb E[A_i A_j Z]
    \le \beta\big(a_i a_j+z_i a_j+z_j a_i+
    \min(\mu_i z_j,\mu_j z_i,\sqrt{\mu_i\mu_j d_i d_j})\big),\\
  d_i&=\mathbb E[E_i^2/C_i]\le z_i(1-z_i/\gamma_i^2),\qquad
    0\le z_i\le\gamma_i^2/2.
\end{aligned} \tag{3}
```

Here $`0/0=0`$. Each sum runs over three choices of $`i`$, with $`j,k`$ the two remaining indices.

For the lower bound take $`C_i^M=\min(C_i,M)`$ and $`E_i^M=C_i^M-1+A_i`$, for fixed integers $`M\ge1`$. Expand

```math
\mathbb E[E_1^M E_2 E_3]\ge0
```

using $`E_i=C_i-1+A_i`$. Every term with an unbounded count factor separates by (1), since $`C_1^M`$ is bounded. For $`\mathbb E[C_1^M A_2 A_3]`$ replace $`C_1^M`$ by $`C_1`$ at a cost at most $`\mathbb E[C_1-C_1^M]=O(1/M)`$ before applying (1). The same applies with just one of the two event indicators. For example $`\mathbb E[C_1^M C_2 C_3]=(\mathbb E C_1^M)\mu_2\mu_3`$. Letting $`M\to\infty`$ gives

```math
P-\sum_i a_i P_{jk}+\sum_i b_i a_j a_k-a_1a_2a_3\ge0.
```

Inserting $`P_{jk}=a_j a_k+z_j a_k+z_k a_j+\mathbb E[E_j E_k]`$, obtained the same way by expansion, proves the claim.

For the upper bound, a joint miss requires $`Z\ge1`$ up to an event of vanishing probability. The identity $`A_j=1-C_j+E_j`$ gives

```math
\mathbb E[A_i A_j Z]= b_i a_j\beta+\mathbb E[A_i E_j Z]
  \le (b_i a_j+z_j)\beta,
```

by (1). This proves the first option inside the minimum and interchanging indices gives the second.

For the third, expand the exact product

```math
A_i A_j Z=(1-C_i^M+E_i^M)(1-C_j+E_j)Z.
```

In all terms except $`E_i^M E_j Z`$ and the resulting bounded-factor terms involving $`A_j`$, one can factor out the expectation of the $`j`$ term and of $`Z`$ by (1). More directly, writing $`E_j=C_j-1+A_j`$ only in the term with the factor $`C_i^M`$, one encounters $`\mathbb E[C_i^M A_j Z]`$. This tends to $`\beta\mu_i b_j`$ as $`M\to\infty`$ since

```math
0\le\mathbb E[(C_i-C_i^M)A_j Z]
  \le\mathbb E[(C_i-C_i^M)Z]=\beta (\mu_i-\mathbb E C_i^M).
```

Thus when $`M\to\infty`$ the sum of all terms except $`E_i^M E_j Z`$ tends to $`\beta(a_i a_j+z_i a_j+z_j a_i)`$. Cauchy's inequality gives

```math
\mathbb E[E_i^M E_j Z]^2
  \le \mathbb E\!\left[\frac{(E_i^M)^2}{C_i^M} C_j Z\right]
\mathbb E\!\left[\frac{E_j^2}{C_j} C_i^M Z\right].
```

The first factor is $`\beta\mu_j\mathbb E[(E_i^M)^2/C_i^M]`$. The second is at most $`\beta\mu_i d_j`$. Indeed at fixed $`M`$ first restrict to $`C_j\le J`$ and enlarge $`C_i^M`$ to $`C_i`$ there, applying (1). On $`C_j>J`$ the cost is bounded by $`M\mathbb E[C_j\mathbf1_{\{C_j>J\}} Z]`$, tending to zero with $`J`$ by subtracting the bounded truncation at $`J`$ from the two-count identity in (1) and using the second moment bound. Sending $`M`$ to infinity proves the third option. All uses of Cauchy can first be made before taking limits at fixed clipping levels.

In the single-count limiting law, $`2E_i\le C_i(C_i-1)`$ and $`d_i=z_i-\mathbb E[E_i/C_i]`$. Since

```math
z_i^2\le\mathbb E[C_i E_i]\ \mathbb E[E_i/C_i]
  \le\gamma_i^2\mathbb E[E_i/C_i],
```

we have all the estimates in (3).

## 3. A restriction on the two largest groups

Reorder so that

```math
\gamma_1=p\ge\gamma_2=q\ge\gamma_3=r>0,\qquad p+q+r+\beta=2.
```

Then $`p\ge1/2`$. In fact $`p<1`$. If $`p=1`$, then $`q+r=1-\beta`$ and $`a_2a_3\ge (1-q)(1-r)=\beta+qr`$. The lower bound $`P\ge b_1 a_2a_3`$ contradicts $`P\le\mathbb E[A_1 Z]=b_1\beta`$.

Put

```math
\rho=1-p,\qquad \sigma=1-q,\qquad t=p+q-1.
```

In particular $`\rho,\sigma>0`$. At first suppose $`t>0`$. The bounds (3) at $`i=1,j=2`$, after dropping the terms multiplied by $`z_3`$ or by the pair products, imply

```math
t(\rho\sigma+\sigma z_1+\rho z_2)\le
  \beta \min(p z_2,q z_1,\sqrt{pq d_1 d_2}). \tag{4}
```

Indeed $`a_3-\beta\ge1-r-\beta=t`$. Thus $`\beta,z_1,z_2>0`$. We derive two consequences.

For the first, let $`y=\min(p z_2,q z_1)`$, so that $`y\le p q^2/2`$. Divide (4) by $`y`$ and use $`z_1/y\ge1/q,\ z_2/y\ge1/p`$. This gives

```math
t\big(2\rho\sigma+pq\sigma+q^2\rho\big)
  \le \beta p q^2 \le (\rho+\sigma) p q^2.
```

The left side minus the last expression factors as $`\rho\sigma(t\sigma-\rho)`$, so

```math
\rho\ge t\sigma. \tag{5}
```

For the second consequence put $`x=z_1/(p^2-z_1),\,y'=z_2/(q^2-z_2)`$. In the square-root option of (4), use (3) and multiply through by $`(1+x)(1+y')/\sqrt{xy'}`$. The right side becomes at most $`\beta(pq)^{3/2}`$. The left side becomes

```math
\frac{t}{\sqrt{xy'}}\left(
  \rho\sigma+(\rho+p^2)\sigma x+\rho(\sigma+q^2)y'
  +(\rho\sigma+p^2\sigma+\rho q^2)xy'\right).
```

Pairing the outer and inner terms separately by the arithmetic-geometric mean inequality gives

```math
\frac{2t}{(pq)^{3/2}}(\sqrt c+\sqrt{c-p^2q^2})
  \le\frac{\beta}{\sqrt{\rho\sigma}},
  \qquad c=(\rho+p^2)(\sigma+q^2). \tag{6}
```

We claim $`t<1/8`$. In the range $`1/2\le t<1`$, the right side of (6) is at most $`(1+t)/\sqrt t`$ by (5), since $`\rho\le\sigma`$ and $`\beta\le\rho+\sigma`$. The left side is at least

```math
\frac{4t}{1+t}(1+\sqrt{1-t}).
```

Indeed $`c\ge p^2 q^2`$, $`(c-p^2q^2)/(p^2q^2)\ge\rho+\sigma=1-t`$, and $`\sqrt{pq}\le(1+t)/2`$. This contradicts

```math
(1+t)^2/(4t^{3/2})<1+\sqrt{1-t}.
```

For the last strict inequality the left side is convex on $`[1/2,1]`$, the right side is concave, and they agree at $`1`$ with strict inequality at $`1/2`$.

In the range $`1/8\le t\le1/2`$ use $`\beta\le1/2`$ and (5) to bound the right side of (6) by $`(1+t)/(2(1-t)\sqrt t)`$. On the left use $`c\ge9/16`$ and $`\sqrt{pq}\le(1+t)/2`$. We obtain

```math
\frac{t^{3/2}(1-t)}{(1+t)^4}\big(3+\sqrt{9-(1+t)^4}\big)\le1/8.
```

This is impossible. On $`[1/8,1/4]`$ the two factors exceed $`0.024`$ and $`5.5`$, respectively, and on $`[1/4,1/2]`$ they exceed $`0.034`$ and $`4.9`$. These lower bounds follow at the endpoints since the derivative of the first factor has the sign of $`3-10t+3t^2`$ and the second decreases.

## 4. Finishing with the other two inequalities

We have $`t<1/8`$, without needing to assume its sign. Write

```math
D=1+\sum_i z_i/a_i,\qquad w_i=z_i/(a_i D).
```

The first option on the right of (3) with $`i=1`$ gives

```math
a_k\le\beta\big(1-w_k+(\mu_1/a_1) w_j\big)
  \qquad(\{j,k\}=\{2,3\}).
```

Indeed the lower bound there is at least $`a_1a_2a_3D`$. Summing,

```math
p+\beta\le a_2+a_3\le
  \beta\left(2+\frac{2p-1}{1-p}(w_2+w_3)\right). \tag{7}
```

If $`p>1/2`$, use $`\beta\le1/2`$ to deduce $`w_2+w_3\ge1-p`$. But

```math
w_2+w_3\le\frac{q^2}{1-q+q^2},
```

since $`z_2/a_2+z_3/a_3\le q^2/(1-q)`$ by (3) and $`r\le q`$. Now $`r=1-\beta-t>3/8`$ and $`q\le(1+t)/2<9/16`$. Throughout $`[3/8,9/16]`$,

```math
q-\frac{q^2}{1-q+q^2}>\frac18.
```

Indeed $`8q(1-q)^2-(1-q+q^2)`$ decreases there and is positive at $`9/16`$. Thus $`w_2+w_3<q-t=1-p`$, a contradiction.

The only remaining possibility is $`p=1/2`$, so all three $`\gamma_i`$ and $`\beta`$ equal $`1/2`$. Equality is necessary throughout (7), and the argument works in every order. This forces $`\mu_i=1/2`$ for every $`i`$. Moreover the nonnegative terms $`\sum_i a_i\mathbb E[E_j E_k]`$ omitted from the lower bound in (3) must vanish. This is exactly (2), proving the lemma.
