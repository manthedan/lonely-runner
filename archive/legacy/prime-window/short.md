# A short opposite pair

[Main results and proof index](README.md)

Keep the ordered heights $`h_i`$, the scale $`H=h_1`$ and the prime separation of [Mixed](mixed.md), including $`Q_1\gg H/h_2`$. In the opposite pair at position $`i`$ write $`j,k`$ for the other indices. Suppose their labels are all multiples of a fixed integer $`D`$ satisfying

```math
D\ge H^{-.02}\max(h_j,h_k). \tag{1}
```

We use this when $`(v_j,v_k)=D`$ and $`\gcd(v_1,v_2,v_3)=1`$. The equation $`\sum_i\pm v_i m_i=0`$ then forces $`D\mid m_i`$. We use this one multiplier restriction at position $`i`$ in place of a prime test. The other two roles have ordinary prime windows as before. With $`P_0=D`$ regarded as a single choice in the central strip and the center $`Z_i`$ of [Decomposition §1](decomposition.md#1-linear-decomposition), the integral of the product of the three sums equals

```math
\sum_{\{a,b,c\}=\{1,2,3\},\ a<b}
\mathcal I(Z_a Z_b B_c)
  -2\mathcal I(Z_1 Z_2 Z_3)+O(\mu H^{-c_*}) \tag{2}
```

for some $`c_*>0`$. Here $`\mathcal I`$ integrates against $`NH^2\,d\theta`$. This conclusion needs no lower bound on $`\max(h_j,h_k)/D`$. Only the terms remaining in the formula will need one.

## 1. Deterministic multiplier

We can assume $`D\ll H/Q_i`$ for the nonempty sum. We have in any case

```math
D Q_i\gg H^{.98}
```

by (1), using $`Q_1\gg H/h_2`$ if $`i=1`$. Dividing by $`D`$ in the multiplier gives

```math
|B_i|+|Z_i|\lesssim\frac{\mu}{D Q_i},\qquad
\mathcal I(|B_i|^2+|Z_i|^2)\lesssim\frac{\mu H^{1+\eta}}{D Q_i}. \tag{3}
```

For $`B_i`$ use the ordinary divisor and Parseval bound at this shorter length. For $`Z_i`$ write $`q=e r`$ with $`e=(q,D)`$, so its envelope $`b_q/Q_i`$ has $`b_q=\mu_{i,r}/D`$. The extra saving in the square is from

```math
\sum_q q b_q^2
  \le D^{-2}\sum_{e\mid D} e\sum_r r\mu_{i,r}^2
  \lesssim h_i\mu/D
```

by $`r\mu_{i,r}\le h_i`$ and divisor counting.

Thus $`\mathcal I(|R_i|^3)`$ saves a fixed power relative to $`\mu`$. In the other positions use Decomposition. The product with two good remainders saves a power by Hölder. For those with a short part in at least one other position, use its bound $`H^{-1+4s+o(1)}`$ and Cauchy with (3) and either Decomposition (1) or [Alignment (2)](alignment.md#1-setup). This proves that the three-residual term can be discarded.

## 2. One center

Apply Mixed, making the following changes. Its central bounds (3) apply to $`P_0=D`$ unchanged. When the deterministic role is a residual, project after removing $`D_0=(q,D)`$. The remaining multiplier factor $`D_1=D/D_0`$ is coprime to $`q/D_0`$, including all the divisor and conductor data after this removal. Thus in each operator substitute $`n=D_1 n'`$ and permute the unit coordinate. The amplitude factor $`1/D_1`$ more than compensates the length change in every square estimate. All bounds of Mixed §3 apply with $`\beta'=0`$ in this role.

For the small-offset constant of Mixed §2, write $`d=D_0d_0`$ as before. The remaining denominator is exactly $`d_0>1`$. Thus the pointwise bound is $`\lesssim\mu_k/(QdD_1)`$ and smooth decay requires $`QdD_1\gtrsim H^{1-2\eta}`$. Here $`k`$ denotes the residual label divisor in Mixed. These two bounds imply Mixed §2 with $`\beta'=0`$.

The final shared-prime contradiction still holds. Indeed if the deterministic role is the center, exponent zero of $`B`$ in that argument forces $`[D]=0`$ since $`b_q\le1/D`$. Thus the central product $`P_0`$ always has exponent zero there. This proves the one-center saving. Expansion of $`B_a=Z_a+R_a`$ and the identity $`R_a=B_a-Z_a`$ on the terms with two centers now give (2).
