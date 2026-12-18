# A square-root bound for projected intervals

[Main results and proof index](README.md)

On the circle with uniform measure suppose $`Y`$ is a finite system of rows

```math
Y_i(x)=w_i\sum_{\substack{b\in\mathbb Z\\(b,q_i)=1}}
1_{\{x-b/q_i\in r_i I_i\}},
  \qquad Y=\sum_i Y_i,\qquad I_i\subset[-R,R].
```

The $`I_i`$ are intervals, $`w_i\ge0`$, $`r_i>0`$, and the denominators $`q_i`$ are positive integers. Put

```math
m_i=w_i\varphi(q_i)r_i,\qquad M=\sum_i m_i,\qquad
w=\sup_{q,s>0}\sum_{\substack{i:q_i=q\\s\le r_i<2s}}w_i.
```

Here $`q`$ varies over positive integers and $`s`$ over positive real numbers.

**Theorem.** For every $`0<\epsilon<1`$ and $`w>0`$ we have

```math
\operatorname{Var}Y
  \ll_{R,\epsilon} w M(1+M/w)^\epsilon. \tag{3}
```

There is no restriction on $`q_i r_i`$. The case $`w=0`$ is trivial.

It suffices by homogeneity to assume $`M=1`$. We prove the estimate $`O_{R,\epsilon}(w+w^{1-\epsilon})`$ in that normalization. For $`q_i r_i\le1/4`$ we keep the means when smoothing near endpoints. For $`q_i r_i>1/4`$ a direct count of pairs of reduced fractions suffices, even with arbitrary translations of the intervals within the stated bounds. We give that part in [the next chapter](long.md). Throughout the proof we count multiplicities when periodizing real intervals.

## 1. Symmetric intervals and triangles

For centered intervals of radius at most $`1/(2q)`$ at each denominator $`q`$, with total weight at most $`a`$ per center and total mean $`m`$, the count has variance

```math
\ll_\epsilon a m+a^{1-\epsilon}m^{1+\epsilon}. \tag{4}
```

This is the [symmetric weighted argument](../fixed-height/scales.md) with the exponent left free in [Koukoulopoulos, Maynard and Yang, Theorem 2](https://arxiv.org/pdf/2404.14628#page=3). For $`a>0`$ sample independently at each denominator, choosing at most one of its radii, each with probability its weight divided by $`a`$. With the remaining probability choose no radius. The realized unweighted count has mean $`Z`$ with $`\mathbb E Z=m/a`$, $`\mathbb EZ^2\le (m/a)^2+m/a`$ since each denominator adds at most one. The cited theorem gives time variance $`O_\epsilon(Z+Z^{1+\epsilon})`$. Its divergence assumption is harmless by extending the finitely many data by a divergent tail. Taking expectations, using $`Z^{1+\epsilon}`$ between first and second moments by Hölder, and applying Jensen to the centered count scaled by $`a`$, gives (4).

We can also use centered triangles $`1_{[-h,h]}*\nu_h`$ with $`4qh\le1`$, where $`\nu_h`$ is uniform probability on $`[-h,h]`$. Indeed this is the average of centered indicators with radius uniform on $`[0,2h]`$. Sample that radius as part of the same random choice.

## 2. Smoothing and differences across scales

Here $`q_i r_i\le1/4`$. Write $`s_i`$ for the dyadic number with $`s_i\le r_i<2s_i`$ and $`J_i=r_i I_i/s_i`$. Let $`\nu_h`$ be uniform probability on $`[-h,h]`$. At $`0<\delta\le1`$ use the smoothed version with physical interval $`s_i J_i`$ convolved with two copies of $`\nu_{\delta s_i}`$. This may also be done with general measurable sets $`J_i\subset[-2R-4,2R+4]`$.

If $`|J_i|\ll_R\delta`$ for every row, the smoothed count $`Z`$ satisfies, for fixed $`0<\eta<1/2`$,

```math
\operatorname{Var}Z\ll_{R,\eta}
\log(2/\delta)\big(w+w^{1-\eta}\delta^\eta\big). \tag{S}
```

Here and through the next section set $`W=w/\delta`$ and $`h_s=\delta s`$.
For each fixed $`u\in[-2R-4,2R+4]`$, retain the rows with $`u\in J_i`$. Set

```math
b_i=\frac{w_i}{2\delta}.
```

Let $`H_s`$ be the sum of the centered radius-$`h_s`$ indicators on these rows at scale $`s`$ with weights $`b_i`$ and all the reduced numerators as before. Write $`\tau_v`$ for translation by $`v`$. The smoothed sum is

```math
\int\sum_s H_s*(\tau_{su}\nu_{h_s})\,du. \tag{5}
```

Indeed $`1_{[-h_s,h_s]}`$ is $`2h_s`$ times the density of $`\nu_{h_s}`$ and the physical displacement is $`su`$. For each $`u`$ the means of the $`H_s`$ sum to

```math
m(u)=\sum_{i:u\in J_i}w_i s_i\varphi(q_i)\le1,\qquad
\int m(u)\,du\ll_R\delta.
```

When applying (4) at several scales, their means to the power $`1+\eta`$ also sum to at most $`m(u)`$.

In (5) replace $`\tau_{su}\nu_{h_s}`$ by $`\nu_{h_s}`$. At every nonzero integer frequency $`n`$ the difference of the two multipliers has absolute value

```math
\ll_R \min( |n|s,1,1/(\delta|n|s)).
```

The squared bounds sum over dyadic $`s`$ to $`O_R(\log(2/\delta))`$ since both tails are geometric. The difference has zero mean, so Cauchy–Schwarz at each frequency and Plancherel bound its squared norm before integration in $`u`$ by

```math
C_R\log(2/\delta)\sum_s\operatorname{Var} H_s
  \ll_{R,\eta}\log(2/\delta)m(u)(W+W^{1-\eta}).
```

For the last step apply (4) at each scale with $`a=W/2`$ and sum the means. Here $`4q_i h_s\le1`$ by hypothesis.

## 3. Joining the centered triangles

We still need the centered norm of $`\sum_s H_s*\nu_{h_s}`$. We cannot directly assume a bound of order $`W`$ for the weight at a denominator over all scales.

On row $`i`$ let $`j_i`$ be the last integer $`j\ge0`$ with $`4q_i 2^j h_s\le1`$. Replace the triangle by its version at radius $`2^{j_i}h_s`$ and weight $`2^{-j_i}b_i`$. This preserves the mean. At fixed $`q`$, the terminal radii lie in $`(1/(8q),1/(4q)]`$ and are all the same since they differ by powers of two. Thus at fixed $`j_i`$ only one original $`s`$ is possible there. The total resulting weight at this $`q`$ is at most

```math
\frac W2\sum_{j\ge0}2^{-j}=W.
```

By (4) the terminal sum has variance $`O_\eta(m(u)(W+W^{1-\eta}))`$.

To estimate the difference telescope in $`j`$. For each $`j\ge0`$ and $`s`$, use the rows with $`j_i>j`$ there, putting $`h=2^j h_s`$. Let $`D_{s,j}`$ count centered radius-$`h`$ intervals with weights $`2^{-j}b_i`$ on these rows. The difference of the consecutive triangle sums on them is

```math
D_{s,j}*\left(\nu_h-
  \tfrac12(\tau_h\nu_{2h}+\tau_{-h}\nu_{2h})\right).
```

This follows by tiling $`[-2h,2h]`$ by the translates of $`[-h,h]`$. The multiplier in parentheses vanishes at zero and is $`O(\min(|n|h,1/(|n|h)))`$ at $`n\ne0`$. Its squared bounds sum to $`O(1)`$ over $`s`$ at fixed $`j,n`$. The same Cauchy–Schwarz argument as before bounds the squared norm after summing in $`s`$ by

```math
O\left(\sum_s\operatorname{Var}D_{s,j}\right)
  \ll_\eta m(u)(2^{-j}W+(2^{-j}W)^{1-\eta}).
```

The means still sum to at most $`m(u)`$, and (4) applies separately at each $`s`$. Sum the square roots over $`j`$, add the terminal and translation bounds and square. The variance of the integrand in (5) is

```math
\ll_{R,\eta}\log(2/\delta)m(u)
\big(w/\delta+(w/\delta)^{1-\eta}\big).
```

By Cauchy–Schwarz in $`u`$ over the bounded range and the estimate for $`\int m(u)\,du`$, this proves (S).

## 4. Endpoint differences

Return to $`J_i=r_i I_i/s_i`$.
Write $`Z_j`$ for smoothing the original intervals with $`\delta=2^{-j}`$, $`j\ge0`$. Bound $`Z_0`$ by (S). For $`j\ge1`$, with $`h=2^{-j}s_i`$, the identity

```math
\nu_{2h}*\nu_{2h}
  =\nu_h*\nu_h*
\tfrac14(\delta_{-2h}+2\delta_0+\delta_{2h})
```

uses unit point masses on the right. Consequently $`Z_j-Z_{j-1}`$ is a bounded linear combination of smoothed counts at scale $`2^{-j}`$ as in (S). Indeed take the differences between $`1_{J_i}`$ and each translate by $`\pm 2\delta`$, separating positive and negative parts. Each part has measure at most $`2\delta`$.

Stop at the first $`J\ge0`$ with $`\delta=2^{-J}\le w`$. The absolute difference between the original count on these rows and $`Z_J`$ is bounded by the smoothed count at this $`\delta`$ using just the $`4\delta`$-neighborhoods of the endpoints of each $`J_i`$. Indeed in the scaled variable the smoothing kernel has support in $`[-2\delta,2\delta]`$. The new count has mean $`O_R(\delta)`$ and satisfies (S). Its second moment bounds the variance of the remaining difference. Now $`\delta^2\le w`$, and the number of steps is $`O(\log(2+1/w))`$. Adding the centered norms, then choosing $`\eta<\epsilon`$, proves the required estimate for these rows.
