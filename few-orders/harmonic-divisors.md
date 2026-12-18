# Harmonic cancellation at very large multiplicities

[Main results and proof index](README.md)

## 1. Conditions

Take two lists of at most $`N`$ distinct positive integers each, all bounded by a fixed power of $`N`$. Use a modulus $`g`$ and a graph on the lists with chosen shortest solutions as in [the factorization argument](adaptive.md#1-the-aim), in particular with all additive orders exceeding $`N`$. Assume

```math
H=N^{o(1)},\qquad \lambda=\log\log N,\qquad h=\log H,\qquad
  \frac{h}{\lambda^2}\longrightarrow\infty.
```

Use [the parameters](powers.md#1-notation) $`W=\exp(\sqrt h)`$, $`\theta=\kappa/\log h`$, $`\alpha=1-\theta`$, $`\gamma=1/2-\theta`$. We will take $`\kappa\ge100`$ sufficiently large, fixed independently of $`N`$. For $`1\le K\le W`$ let $`F(k)`$ count

```math
l(av-bw)=kg,\qquad 0<|l|\le KN/H
```

over the chosen edges and signed integer multipliers $`l`$. We may discard at most $`N^2\exp(-h^{1/3})`$ edges so that

```math
\left(\sum_{k\ne0} F(k)^2\right)^{1/2}
  \ll_A N^2 W^{-A} \qquad\text{for every fixed }A>0. \tag{1}
```

We will use that every nonzero integer $`n`$ of size $`N^{O(1)}`$ has $`O_A(H W^{-A\log h})`$ positive divisors up to $`4H`$ for every fixed $`A>0`$. Indeed take $`\delta=1-2A(\log h)h^{-1/2}`$, eventually between $`1/2`$ and one. The count is at most

```math
(4H)^\delta\prod_{p\mid n}(1-p^{-\delta})^{-1}.
```

For primes through $`\log N`$, bound $`p^{-\delta}`$ by $`(\log N)^{1-\delta}/p`$ and use the reciprocal prime sum as in [the pair estimate](powers.md#2-a-pair-estimate). There are $`O(\log N)`$ larger prime factors. Thus the logarithm of the product is

```math
O_A\!\left((1+\log\lambda)\exp(2A\lambda(\log h)h^{-1/2})\right)
  =h^{o(1)}
```

since $`\lambda=o(\sqrt h)`$. This proves the stated bound on short divisors.

## 2. Organizing one factorization

Whenever at least $`N^2\exp(-h^{1/3})`$ edges remain, take and set aside one [factored subgraph](adaptive.md#1-the-aim). To avoid confusion with the variables $`u,v`$ in the dilation estimate, write $`x,y`$ for speed labels. On the chosen subgraph

```math
(a,b)=\pm\left(\frac{A_y Q_x}{d},
  \frac{A_x Q_y}{d}\right),
```

where $`d\mid Q_x,Q_y`$. Write $`I_0,J_0,B,C,D`$ for the common lower dyadic endpoints of $`|A_x|,|A_y|,Q_x,Q_y,d`$ respectively, with

```math
J_0 B,\ I_0 C\le 4HD,\qquad M=I_0 J_0.
```

The number of edges here is at least $`N^2 W^{-O(1)} M^{-C_0/\log h}`$.

Form lists for each $`d\in[D,2D)`$ independently. At every $`i=A_x`$ use the multiset of all products

```math
Q_x x/d,\qquad d\mid Q_x.
```

Use each active first label once when the divisibility holds, even if it has no edge at this $`d`$. At each $`j=A_y`$ take the analogous products $`Q_y y/d`$. On the graph edges at $`d`$ their determinants satisfy

```math
j Q_x x/d-i Q_y y/d=\pm(ax-by).
```

It is permissible to include all pairs of products in estimating the harmonic counts from above. In the [dilation estimate](dilations.md#5-the-norm-after-signed-multipliers), both signs of $`l`$ are allowed and the nonzero outputs $`kg`$ are distinct for distinct $`k`$.

At each $`d,i`$ first split the distinct product values by the dyadic interval $`[p/2,p)`$ of their point multiplicities. The same applies at $`d,j`$ with upper endpoint $`q`$. After this split, group the indices $`i`$ by the dyadic interval of cardinality of the resulting multiset at that $`i`$, counting all repetitions. Do likewise on the other side. Fix one set of these four bands, common across the different $`d`$. There are $`O((\log N)^4)`$ choices.

Write $`u=p/H,\ v=q/H`$. For a nonempty choice we have

```math
u J_0,v I_0\ll 1,\qquad
u,v\ll_A W^{-A\log h}\quad\text{for every fixed }A>0. \tag{2}
```

Indeed a given product on the first side determines the speed $`x`$ once its integer divisor $`Q_x/d`$ is known. Also $`Q_x/d\le4H/J_0`$ because $`x`$ occurs on some selected edge at a $`d'`$ with $`d'/d\le2`$. As the labels are distinct, Section 1 gives both estimates. Apply the same argument on the second side.

For this choice of bands let $`\rho_d N,\sigma_d N`$ be the cardinalities of the two sides, each raised to at least $`N^{2/3}`$ for convenience. For each $`d`$, all the first-side multisets used are of size at most $`2\rho_d N`$ divided by the number of their indices by the common cardinality band. Similarly for the second side, giving exactly the size bounds of [the dilation estimate](dilations.md#3-determinants-at-small-slopes).

## 3. Summing across divisors

For this choice of bands,

```math
\sum_{D\le d<2D}\rho_d^{3\gamma}\le W^{O(1)}(J_0 u)^{-\gamma},\qquad
\sum_{D\le d<2D}\sigma_d^{3\gamma}\le W^{O(1)}(I_0 v)^{-\gamma}. \tag{3}
```

To prove the first bound fix $`i`$ and an undivided product $`t=Q_x x`$. Among labels with these data the $`Q_x`$ are distinct in $`[B,2B)`$. At each $`d`$ the multiplicity of $`t/d`$ arising here is exactly the number of these $`Q_x`$ divisible by $`d`$. The initial dyadic restriction on this multiplicity uses $`[p/2,p)`$. Write $`f_d(i,t)`$ for the fraction of the labels with these data that contribute at $`d`$ after the restrictions. By [the frequent divisor estimate (5)](powers.md#4-frequent-divisors),

```math
\sum_d f_d(i,t)^{3\gamma}
  \le W^{O(1)}\left(\frac{B}{Dp}\right)^\gamma
  \le W^{O(1)}(J_0 u)^{-\gamma}.
```

The further cardinality restriction can only decrease the fractions.

Before raising it to at least $`N^{-1/3}`$, the normalized cardinality $`\rho_d`$ is a weighted average of these fractions, with weights equal to the original group sizes divided by $`N`$. Add any missing weight at zero. Apply Jensen since $`3\gamma\ge1`$. Raising the normalized cardinalities costs at most $`2D N^{-\gamma}=o(1)`$ in the sum of powers since $`D\le H^{O(1)}`$. This gives the first estimate of (3) and the second follows likewise.

The [dilation estimate (6)](dilations.md#5-the-norm-after-signed-multipliers) at each $`d`$, the triangle inequality over $`d`$ and Cauchy using (3) give a total norm at most

```math
\begin{aligned}
  &\le N^2 M^{C_1/\log h} W^{O(1)}
    (Muv)^{\gamma/2}(uv)^{\theta/5}
    \sum_d(\rho_d\sigma_d)^{3\gamma/2}\\
  &\le N^2 M^{C_1/\log h} W^{O(1)} (uv)^{\theta/5}
\end{aligned}
```

for some absolute $`C_1`$ independent of $`\kappa`$. By (2), $`uv\ll1/M`$ and also $`uv\ll_A W^{-A\log h}`$ for every fixed $`A>0`$. Split the exponent $`\theta/5`$ equally between these bounds. Take $`\kappa/10>C_0+C_1`$. The norm after summing over the $`O((\log N)^4)`$ choices of bands is at most

```math
O_A(N^2 M^{-C_0/\log h} W^{-A})
  \quad\text{for every fixed }A>0.
```

Here $`W^{O(1)}`$ factors are absorbed by using a larger constant in the second saving.

By the subgraph size bound in Section 2 this is at most its number of edges times $`O_A(W^{-A})`$, again using a larger constant. Sum the norms over the disjointly extracted subgraphs and discard all edges remaining when extraction stops. This proves (1).
