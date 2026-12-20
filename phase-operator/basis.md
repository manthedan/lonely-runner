# Choosing the labels once

[Setup](README.md) · [Covering with selected multipliers](circle.md) · [Application](hits.md)

If signed multipliers are free, we can use the short relations directly to choose a fixed list of labels working for **all** targets. This argument also bounds the coefficient of the largest speed. It does not need a Fourier estimate.

## 1. Statement

Use (1), $`W>0`$, $`X\ge H`$ and assume also $`|a|\le H`$. Suppose every positive-weight record has the same $`u`$, and put $`\delta=D_*/W<1`$. Thus $`1/H\le\delta<1`$. Then we can choose

```math
1\le k\le 1+\frac{\log(X/H)}{\log(1/\delta)}
\tag{20}
```

positive-weight records with labels $`z_1,\ldots,z_k`$ as follows.

**Theorem 5.** Every $`v\in G\mathbb Z`$ has a representation

```math
v=p x+q y+\sum_{i=1}^k m_i z_i,\qquad
|m_i|\le |c_i|,\qquad |q|\le 3H/2,\qquad |p-v/x|\le3H/2
\tag{21}
```

with integral coefficients. The list of records is independent of $`v`$.

In particular in the refined groups of [§3 of the application](hits.md#3-representing-an-entire-subgroup) a single fixed list of $`O_B(1+(\log N)/\log H)`$ labels suffices. For $`H\ge N^\sigma`$ with fixed $`\sigma>0`$, this is bounded independently of $`N`$.

## 2. Accumulating denominators

Change signs of rows to have $`c_i>0`$. Starting at $`L=1`$, while $`L<X/H`$ choose a record with

```math
f_i/(f_i,L)\ge1/\delta,
```

then replace $`L`$ by the lcm of $`L,f_i`$. Indeed records failing this inequality have $`f_i\mid dL`$ for some integer $`1\le d<1/\delta\le H`$. Since $`dL\le X`$, the total weight of all failures is strictly less than $`W`$ by (1). Each choice multiplies $`L`$ by at least $`1/\delta`$, proving (20). If already $`X=H`$, choose any one positive-weight record. We have

```math
L=\operatorname{lcm}(f_1,\ldots,f_k)\ge X/H.
```

## 3. Lifting and rounding

Write $`z'_i=z_i/G`$ and $`jY-hX=1`$ with integers $`j,h`$. Then

```math
a_i X+b_i Y+f_i z'_i=0,\qquad
  \frac{j z'_i}{X}=\frac{t_i}{f_i}-\frac{b_i}{f_i X},
  \qquad t_i=-a_i j-b_i h.
```

Here $`(t_i,f_i)=1`$, since the coefficient rows $`(X,Y),(j,h)`$ have determinant $`-1`$ and $`(a_i,b_i,f_i)=1`$. Hence the fractions $`t_i/f_i`$ generate the grid of step $`1/L`$ modulo one.

Choose $`r`$ with $`v-r z_1=gV`$ for an integer $`V`$, possible since $`(u,z'_1)=1`$. Choose residues $`n_i\bmod f_i`$ such that, for some real $`E`$ with $`|E|\le X/(2L)\le H/2`$,

```math
j V-\frac{r b_1}{c_1}
\equiv X\sum_i \frac{n_i t_i}{f_i}+E\pmod X.
```

Here congruence for real numbers means difference in $`X\mathbb Z`$. Put $`m_i=u n_i+r\,1_{i=1}`$. Changing representatives changes $`m_i`$ independently by multiples of $`c_i`$. For every choice,

```math
j\left(V-\sum_i n_i z'_i\right)
\equiv E+\sum_i b_i m_i/c_i=:q\pmod X.
```

In particular $`q`$ is an integer, and multiplication by $`Y`$ and then $`g`$ gives $`v-\sum_i m_i z_i\equiv q y\bmod x`$. The remaining coefficient $`p`$ in (21) is therefore integral and substitution gives

```math
p-v/x=\sum_i a_i m_i/c_i-E y/x.
```

It suffices to choose representatives so both sums of the signed row coordinates are bounded by $`H`$.

We use elementary linear rounding in two coordinates. For general background on discrepancy and rounding see [Bansal, Semidefinite Optimization in Discrepancy Theory, §1.1](https://www3.math.tu-berlin.de/combi/MDS/summerschool12-material/disc-ismp-final.pdf#page=2).

Take $`\alpha_i=\{m_i/c_i\}`$. Start with $`s_i=\alpha_i`$ in the unit cube and keep $`\sum_i s_i(a_i,b_i)`$ fixed. While more than two coordinates are fractional, move along a nonzero linear dependence among the corresponding vectors until another coordinate reaches the boundary. Round the at most two remaining fractional coordinates to nearest integers. The total change from the initial vector sum has both components at most $`H`$ in modulus. Choose the representatives with $`m_i/c_i=\alpha_i-s_i`$ using the final binary values. This proves (21).
