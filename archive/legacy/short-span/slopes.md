# Class and slope estimates

[Main results and proof index](README.md)

## 2. Classes and slopes

Use natural logarithms. For a positive rational $`t=b/d`$ in lowest terms put

```math
F(t)=\log b+2\log d.
```

Partition the speeds into classes $`I`$ and choose a positive rational center $`u_I`$ for each. Put $`m_I=|I|`$. For $`v\in I`$ write $`u_I=\lambda_v v`$. Maximize

```math
\sum_{I}\sum_{v\in I}\big(\log m_I-\theta F(\lambda_v)\big),
  \qquad \theta=255/256. \tag{2}
```

The all-singleton choice with centers equal to their speeds gives zero. Only finitely many centers for each nonempty class can occur at a nonnegative value, since $`F`$ has finite sublevel sets. The maximizing centers are distinct, by merging equal centers.

Write $`q_v=\log m_I-\theta F(\lambda_v)`$ for each $`v\in I`$. For any nonempty subset $`S`$ of the speeds and any positive rational $`u`$,

```math
\sum_{v\in S}(q_v+1)\ \ge\ |S|\log |S|-\theta\sum_{v\in S}F(u/v). \tag{3}
```

Indeed taking $`S`$ out of its old classes costs at most the left side, by the derivative of $`x\log x`$ and the convention $`0\log 0=0`$. Give $`S`$ its own class centered at $`u`$. In particular $`F(\lambda_v)\le4(1+\log m_I)`$ by using $`S=\{v\}`$ and $`u=v`$. Thus every speed differs from its center by a rational factor of polynomial height. Also

```math
\#\{t>0:\ F(t)\le s\}\le 2e^s \tag{4}
```

for rationals $`t`$, by summing $`e^s/d^2`$.

Keep the ordered family after §1 and take one choice of sign per label. For either capped pair of positions, the total weight at each fixed ordered pair of speeds is at most one. In a triple denote the class of $`v_i`$ by $`I_i`$, its size by $`m_i`$, and its label by $`\lambda_i`$. The center relation and its slopes are

```math
\sum_i \rho_i u_{I_i}=0,\qquad \rho_i=a_i/\lambda_i,
  \qquad \beta_i=\rho_j/\rho_k\quad(\{i,j,k\}=\{1,2,3\}). \tag{5}
```

Fix an order of $`j,k`$ for each $`i`$. Reversing that order replaces the slope by its reciprocal. Define $`p_i(I,J,\beta)`$ to be the total weight on $`I_j=I,I_k=J,\beta_i=\beta`$ divided by $`m_I m_J`$. Then $`\sum_\beta p_i(I,J,\beta)\le1`$ for a capped pair $`j,k`$, even when $`I=J`$. On each relation put

```math
L=\max_i\big(-\log p_i(I_j,I_k,\beta_i)\big).
```

This maximum is nonnegative since either capped pair gives a load at most one. The remaining pair may give a load larger than one. Always use the loads from this full ordered family, including when restricting the edges or renaming the positions. For **each** $`i`$,

```math
\sum_{I,J,\beta}m_I m_J p_i(I,J,\beta)
  =\text{total weight of the family}\le n^2.
```

**Lemma 2.** On any nonempty subfamily of ordered relations of total weight $`n^2 e^{-D}`$ use the probability law proportional to its weights. One may also reduce the weights, with $`D`$ defined by the resulting total and $`L`$ still using the full loads. Then $`D\ge0`$ and

```math
\mathbb E\sum_{i=1}^3\big(\log H(\beta_i)+|\log m_i-\log h|\big)
  \ll 1+D+\mathbb E L. \tag{6}
```

The constant is absolute.

This estimate is useful even when $`h`$ is close to $`n`$ and some class sizes tend to infinity. The scale of the effective coefficients is controlled by the slope loads.

## 3. Proof of Lemma 2, the original coefficients

Write $`\Delta=1+D+\mathbb E L`$. Each ordered pair of actual speeds in a capped pair of positions has probability at most $`e^D/n^2`$ and each individual speed at any position has probability at most $`e^D/n`$, since every position occurs in a capped pair. Put

```math
g_i=\gcd(|a_j|,|a_k|),\qquad M_i=\max(|a_j|,|a_k|),\qquad
G_i=\mathbb E\log g_i,\qquad R_i=\mathbb E\log(h/|a_i|).
```

Our first goal is

```math
\sum_i (G_i+R_i)\ll\Delta. \tag{7}
```

Fix an index $`i`$. In this section a fiber means all the edges with given $`v_j,v_k,\beta_i`$. In particular $`a_j/a_k=\beta_i\lambda_j/\lambda_k`$ is fixed. On specifying $`g_i`$ and a joint sign, both $`a_j`$ and $`a_k`$ are determined. For each remaining choice of signed $`a_i`$ there is at most one edge, since $`v_i`$ is then determined.

Consider any positive function $`Q`$ of an edge such that, uniformly on every fiber,

```math
\sum_{\mathrm{fiber}} w\,
g_i^{-17/16}(M_i/h)^{1/16} Q\ll 1. \tag{8}
```

Then

```math
\mathbb E\log Q
  \le \tfrac{17}{16}G_i+\tfrac1{16}(R_j+R_k)+O(\Delta). \tag{9}
```

Indeed multiply the summands by $`e^{-L}\le p_i(I_j,I_k,\beta_i)`$. The latter bounds sum to at most $`n^2`$ over the possible fibers by the total weight identity in §2, since for given $`I,J,\beta`$ there are at most $`m_I m_J`$ such fibers. This needs no cap at $`j,k`$. After normalizing the weights the expectation of this product without $`w`$ is $`O(e^D)`$. Take logarithms using Jensen and note that $`\log(h/M_i)\le\log(h/|a_j|)+\log(h/|a_k|)`$.

For positive integers $`b`$ use the divisor sum $`S(b)=\sum_{d\mid b}d^{-1/16}`$. We have

```math
\sum_{b\le B} S(b)^4\ll B. \tag{10}
```

Expanding the fourth power and bounding the proportion of multiples by the reciprocal of the least common multiple gives an Euler product for the upper bound on the average. The nonconstant part of a factor is at most $`\sum_{j\ge1}(j+1)^4p^{-17j/16}`$ by grouping exponent vectors by their maximum. This proves convergence.

The first function satisfying (8) is

```math
Q=(h/|a_i|)^{1/2} S(|a_i|)^4. \tag{11}
```

Fix $`g_i`$ and sign in the fiber, hence $`M_i`$ as well. For $`|a_i|\le M_i`$ use $`w\le1/M_i`$. On $`2^{-l-1}M_i<|a_i|\le2^{-l}M_i`$, $`l\ge0`$, (10) bounds the sum with $`g_i^{-17/16}`$ omitted by $`O(2^{-l/2})`$. For $`2^lM_i<|a_i|\le2^{l+1}M_i`$ the factor $`(M_i/h)^{1/16}`$ and $`w\le1/|a_i|`$ give $`O(2^{-l/16})`$. Finally sum $`g_i^{-17/16}`$ and the two signs.

The second function is

```math
Q=\frac{(g_jg_k)^{15/16}}{S(|a_j|)S(|a_k|)}. \tag{12}
```

Again fix $`g_i`$ and sign. Now $`g_j\mid a_k`$ and $`g_k\mid a_j`$. Primitivity makes $`g_j,g_k`$ coprime, so $`g_jg_k\mid a_i`$. For prescribed $`g_j,g_k`$ one has

```math
\sum_{a_i:\ g_jg_k\mid a_i,\ a_i\ne0}
  \frac1h (M_i/h)^{1/16}\ll\frac1{g_jg_k},
  \qquad h=\max(|a_i|,M_i).
```

Count at most $`2B/(g_jg_k)`$ nonzero multiples of magnitude at most $`B`$, first up to $`M_i`$ and then in the dyadic intervals above it. Multiply by (12) and sum over the two choices of divisors. The divisor sums in the denominator cancel exactly in this upper bound. Summing $`g_i^{-17/16}`$ and the two signs proves (8).

Write $`G=\sum_i G_i`$, $`R=\sum_i R_i`$, $`T=\sum_i\mathbb E\log S(|a_i|)`$. Summing (9) for the two tests separately gives

```math
\begin{split}
\tfrac38 R+4T&\le \tfrac{17}{16}G+O(\Delta),\\
\tfrac{13}{16}G&\le \tfrac18 R+2T+O(\Delta).
\end{split} \tag{13}
```

The variable part on the right in the second line is at most half the left side of the first. Since $`13/16>17/32`$, this proves (7).

## 4. Proof of Lemma 2, comparing the class sizes with the original heights

We aim to show

```math
\mathbb E\big(|\log m_i-\log h|+|F(\lambda_i)-\log m_i|\big)
  \ll\Delta. \tag{14}
```

The upper bound for $`\log m_i-\log h`$ will follow together with the slope bound in §5.

Use one more test in (8). Put $`U=((1-\theta)\log h-q_{v_i})_+`$ and $`Q=\exp(U/2)`$. In a fiber fix $`g_i`$ and sign as before and then $`l=\lfloor\log h\rfloor`$. The number $`u=|a_jv_j+a_kv_k|`$ is fixed and $`u/v_i=|a_i|\le e^{l+1}`$. Each possible $`v_i`$ occurs at most once since the signed $`a_i`$ is determined by that speed. The sum of the weights in this bin is $`O(1)`$, by counting $`a_i`$ and using $`w\le e^{-l}`$.

For $`t\ge0`$ apply (3) to the speeds in this bin with $`U>t`$. They satisfy $`q_{v_i}<(1-\theta)(l+1)-t`$ and $`F(u/v_i)\le l+1`$. Hence there are at most $`e^{l+2-t}`$ such speeds. Their total weight is at most $`e^{2-t}`$. Integrating the tail gives $`\sum w\exp(U/2)\ll1`$ in this bin. Sum first over $`l\ge\lfloor\log M_i\rfloor`$ with the geometric factor $`(M_i/h)^{1/16}`$, then over $`g_i`$ with $`g_i^{-17/16}`$ and the two signs. This proves (8). Thus (9) and (7) yield

```math
\mathbb E\big((1-\theta)\log h-q_{v_i}\big)_+\ll\Delta.
\tag{15}
```

By (4) and the marginal bound, $`\Pr(\log m_i-F(\lambda_i)>t)\le 2e^{D-t}`$. Indeed each class has distinct labels. Consequently $`\mathbb E(\log m_i-F(\lambda_i))_+\ll\Delta`$. Using

```math
(1-\theta)\log h-q_{v_i}
  =(1-\theta)(\log h-\log m_i)+\theta(F(\lambda_i)-\log m_i)
```

in (15) now gives

```math
\mathbb E(\log h-\log m_i)_+\ll\Delta. \tag{16}
```

Define $`A_i=\mathbb E(\log m_i-\log h)_+`$ and $`E_i=\mathbb E(F(\lambda_i)-\log m_i)_+`$. The same identity and (15) give

```math
E_i\le \frac{1-\theta}{\theta}A_i+O(\Delta)
  =\frac{A_i}{255}+O(\Delta). \tag{17}
```

This is the reason for choosing $`\theta`$ close to one.

## 5. Proof of Lemma 2, canceling factors

In this section restrict $`j,k`$ to a capped pair. For any nonnegative function $`f(v_j,v_k,\beta_i)`$,

```math
\mathbb E[e^{-L}f]\le
  \frac{e^D}{n^2}\sum_{I,J}\sum_{\beta}p_i(I,J,\beta)
\sum_{y\in I,z\in J}f(y,z,\beta). \tag{18}
```

Indeed $`e^{-L}\le p_i`$ and the weights at each actual pair sum to at most one. For a real function $`B`$ of the same data with $`\exp(B)`$ averaging at most $`C`$ over the uniform actual pairs in each fixed pair of classes at each fixed slope, Jensen gives

```math
\mathbb E B\le \mathbb E L+\log\mathbb E \exp(B-L)
  \le \mathbb E L+D+\log C.
```

Write the reduced labels as $`\lambda_j=b_j/d_j`$ with positive integer numerator and denominator. We have

```math
\begin{split}
\mathbb E\log d_j&\le 2E_j+O(\Delta),\\
\mathbb E(\log b_j-\log m_j)_+&\le E_j,\\
\mathbb E(\log m_j-\log b_j)_+&\le 4E_j+O(\Delta).
\end{split} \tag{19}
```

In fact, within one class of size $`m`$, there are $`O(me^{-t})`$ labels with $`F(\lambda)\le \log m+t`$ and $`d>e^{2t}`$, by summing $`me^t/d^2`$. Thus

```math
\Pr(\log d_j>2t)\le\Pr(F(\lambda_j)-\log m_j>t)+O(e^{D-t}).
```

Integrate the first probability and the minimum of one and the error bound for $`t\ge0`$. This gives the first assertion. The others follow from $`F=\log b+2\log d`$ and the estimate just before (16).

Fix $`i`$ and put $`\beta_i=P/Q`$ in lowest terms, $`Q>0`$. Define the total cancellation bound

```math
W_*=\log\gcd(b_j,b_k)+\log\gcd(|P|,b_k)+\log\gcd(Q,b_j).
```

We claim

```math
\mathbb E W_*\le \tfrac14\mathbb E\log H(\beta_i)
  +54(E_j+E_k)+O(\Delta). \tag{20}
```

Here are the counting details to allow for a slope that depends on the pair. For a uniform pair in fixed classes at fixed slope set

```math
J_* = \max\{0,\log d_j,\log d_k,\log(b_j/m_j),\log(b_k/m_k)\}.
```

With $`J_*\le t`$, the proportion of pairs with $`\gcd(b_j,b_k)\ge e^s`$ is at most

```math
e^{4t}\sum_{d\ge e^s}d^{-2}\ll e^{4t-s},
```

by counting numerator multiples and denominator choices. With the same restriction, for fixed $`P`$ the proportion with $`\gcd(|P|,b_k)\ge e^s`$ is at most

```math
e^{2t}\sum_{d\mid |P|,\ d\ge e^s}d^{-1}
  \ll e^{2t-s}H(\beta_i)^{1/8}.
```

We used $`\tau(m)\ll m^{1/8}`$, immediate from the product formula by absorbing $`e+1`$ into $`p^{e/8}`$ at all sufficiently large primes. The same estimate holds for $`Q,b_j`$. Put $`t`$ equal to consecutive nonnegative integers and sum the bounds over $`t-1<J_*\le t`$ (including zero). They give tails $`O(e^{-u})`$ above $`u\ge0`$, uniformly in the classes and slope, for

```math
\log\gcd(b_j,b_k)-6J_*,
  \qquad \log\gcd(|P|,b_k)-\tfrac18\log H(\beta_i)-6J_*
```

and for the analogous expression using $`Q`$. For example the first tail is bounded by a constant times $`\sum_{t\ge0}\exp(4t-u-6(t-1))`$. If $`B`$ is any of these expressions, apply (18) to $`\exp(B/2)`$ followed by Jensen. Adding the three estimates and using $`\mathbb E J_*\le 3(E_j+E_k)+O(\Delta)`$ from (19) proves (20).

Finally $`H(a_j/a_k)=H(\beta_i b_jd_k/(b_kd_j))\le h`$. The gcd of $`P b_j`$ and $`Q b_k`$ is at most $`\exp(W_*)`$ by coprimality of $`P,Q`$. Multiplication by $`d_k/d_j`$ lowers height by a factor at most $`d_jd_k`$. Using the geometric mean to keep both class sizes gives

```math
h\ge\frac{\max(|P|b_j,Qb_k)}{d_jd_k\exp(W_*)}
  \ge\frac{\sqrt{H(\beta_i)b_j b_k}}{d_jd_k\exp(W_*)}.
```

Take logarithms and expectations. Equations (19) and (20) give

```math
\tfrac14\mathbb E\log H(\beta_i)
  +\tfrac12\mathbb E(\log m_j+\log m_k-2\log h)
  \le 58(E_j+E_k)+O(\Delta).
```

Here $`54`$ comes from (20), two from the denominators, and two from replacing the numerator logarithms by the class logarithms. Write $`H_i=\mathbb E\log H(\beta_i)`$. By (16) and (17) we get

```math
\tfrac14 H_i+\tfrac12(A_j+A_k)
  \le \frac{58}{255}(A_j+A_k)+O(\Delta)
```

on either capped pair. Since $`58/255<1/2`$ and all three positions occur, this proves $`A_j,E_j\ll\Delta`$ for all positions and bounds the two $`H_i`$. The last slope is a product of the other two or their inverses, so its logarithmic height is bounded in expectation as well. This proves (14) and Lemma 2. $`\square`$
