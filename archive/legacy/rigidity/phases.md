# Approximating prescribed phases by one rotation

[Main results and proof index](README.md)

Let $`A\ge1`$ be fixed. Suppose $`H`$ tends to infinity through integers and $`U`$ is a nonempty finite set of positive integers such that $`\max U/\gcd U\le H^A`$. A relation on $`U`$ is an integer vector $`a\in\mathbb Z^U`$ with $`\sum_v a_v v=0`$. Its length is $`\sum_v |a_v|`$.

**Lemma.** There is a constant $`D_A\ge1`$ such that for all sufficiently large $`H`$ the following holds. Give each speed $`v`$ a phase $`\phi_v\in\mathbb R/\mathbb Z`$. Suppose

```math
\left\|\sum_v a_v\phi_v\right\|\le1/6
  \quad\text{for every relation of length at most }D_A H. \tag{1}
```

Then some real $`\theta`$ satisfies

```math
\max_{v\in U}\|v\theta-\phi_v\|\le1/H. \tag{2}
```

There is no other dependence on the size of $`U`$. This is a quantitative form of simultaneous approximation for a single rotation. In the converse direction (2) implies the estimate in (1) for all relations of length at most $`H/6`$ by the triangle inequality.

## 1. A translated kernel

Use the [common sampling lemma](../common-sample/sample.md) and its notation. Divide by the common gcd, keeping the same phases, and write $`M=\max U`$ in the divided list. We will use an integer scale $`n\ge H`$ in place of $`N`$ there, so $`M\le n^A`$. Fix $`d>8(A+1)`$ as there. For a list of test labels $`s_i\in U`$ and tolerances $`0<a_i\le n^{-1/2}`$ write

```math
R_\phi(x)^2=\sum_i\frac{\|s_i(x+\phi_M)/M-\phi_{s_i}\|^2}{a_i^2},
  \qquad
P_\phi(r)=\{x\bmod M:R_\phi(x)\le r\}.
```

Fix a real representative of $`\phi_M`$. Write $`R_0,P_0`$ for zero phases. Put $`B_i=\lceil1/a_i\rceil`$ and define

```math
\Phi_\phi(x)=\prod_i\left|\frac{1}{B_i}
\sum_{\ell=0}^{B_i-1}
e\left(\ell\left(\frac{s_i(x+\phi_M)}{M}-\phi_{s_i}\right)\right)
\right|^{2(d+1)},\qquad e(y)=\exp(2\pi i y).
```

There is a fixed $`L`$ depending only on $`A`$ such that

```math
\sum_{x\notin P_\phi(L)}\Phi_\phi(x)
  \le\frac14\sum_{x\bmod M}\Phi_0(x). \tag{3}
```

Indeed the right-hand sum before the factor $`1/4`$ is $`\gg_A |P_0(1)|`$ by (3) and (7) of the sampling proof. Every nonempty $`P_\phi(r)`$ translates inside $`P_0(2r)`$ by subtracting one of its members. Its size is therefore at most $`(1+4r)^d |P_0(1)|`$ for $`1\le r\le n^{1/8}/2`$. The individual kernel bound (7) there applies unchanged to the translated phases, giving $`\Phi_\phi\le(1+c R_\phi^2)^{-d-1}`$ with $`c=c(d)>0`$. Sum on dyadic shells up to $`n^{1/8}/2`$ and use the trivial cardinality bound $`M`$ above it. The left side of (3) is

```math
O_A(L^{-d-2}) |P_0(1)|+O_A(n^{A-(d+1)/4}).
```

This proves (3) for fixed large $`L`$ and then all large $`n`$, uniformly in the list.

Whenever

```math
2(d+1)\sum_i B_i\le D_A H, \tag{4}
```

we have $`\sum_x\Phi_\phi(x)\ge\frac12\sum_x\Phi_0(x)`$. To see this, expand the product. All coefficients before insertion of phases are nonnegative. Summation in $`x`$ leaves exactly those terms indexed by integers $`m_i`$ with $`|m_i|\le(d+1)B_i`$ and $`\sum m_i s_i=kM`$ for an integer $`k`$. Since $`|k|\le\sum |m_i|`$, this is a relation of length at most $`D_A H`$, combining repetitions. Its phase factor $`e(k\phi_M-\sum_i m_i\phi_{s_i})`$ has real part at least $`1/2`$ by (1). This proves the assertion. It follows from (3) that $`P_\phi(L)`$ is nonempty whenever (4) holds.

## 2. Testing every label

Now take $`n=\lceil(L+4)H\rceil`$. Use the test selection in §§1–2 of the sampling proof at scale $`n`$, taking the empty initial sample, $`J=\lfloor(\log_2 n)/4\rfloor`$, and with termination radius $`2L`$ there. That choice is permitted since the selection and cost argument holds for any fixed termination radius. For the resulting list we have

```math
\sum_i B_i=O_A(n),\qquad
P_0(2L)\subseteq\{y\bmod M:\ \|vy/M\|\le4a\ \ (v\in U)\},
  \qquad a=1/(100n).
```

The sum estimate follows from (6) of that proof. Take $`D_A`$ large enough that (4) holds even after adjoining one further test at tolerance $`a`$.

First choose $`x\in P_\phi(L)`$ for the original test list. For each $`v\in U`$, append just that label at tolerance $`a`$. There is $`x_v`$ in the translated ball of radius $`L`$ for this enlarged list. On the original list $`x_v-x\in P_0(2L)`$ by the triangle inequality. It follows that

```math
\left\|\frac{v(x+\phi_M)}M-\phi_v\right\|
  \le 4a+La\le 1/H.
```

Take $`\theta=(x+\phi_M)/M`$, dividing this value by the original gcd if we normalized the list. This proves the lemma.
