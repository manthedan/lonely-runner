# Pairing at the same predicted value

[Main results and proof index](README.md)

Use the [rough version](reduction.md#1-the-rough-version) and [original notation](README.md#1-the-two-divisors). Suppose the offending event has probability bounded below by a fixed positive constant on a subsequence. Set

```math
E=0\ \text{in part 1},\qquad E=1\ \text{in part 2},\qquad
J_{\mathrm{list}}=(\log N)^{E+3\kappa}.
```

## 1. The two displacements

At $`x,y`$ use

```math
\begin{aligned}
  X&=x/g,\quad Y=y/g,\quad XQ-YP=1,\\
  J&=D_{xy},\quad n_x=P J+Xl,\quad n_y=Q J+Yl,\quad l\bmod g.
\end{aligned}
```

Here $`P,Q`$ are fixed integers for each pair. The [pair count and coordinates](../prime-gap/inputs.md#1-projection-to-a-pair) give $`0<|J|\le 2TW`$ and, with $`v=N(x t-n_x)W/J`$,

```math
N^2\,dt=\frac{|J|}{W}\frac{dv}{g W}. \tag{4}
```

The three errors $`N(w t-n_w)`$ at $`w=x,y,z`$ scale linearly with $`J`$ at fixed $`v`$ and normal, using the linear relation for the third error. For a given pair the cost in time of a nonzero displacement divisible by $`r`$ is $`O(1/(N^2 r))`$. Also, by the cross product of the two rows $`(x,y,z),(n_x,n_y,n_z)`$, with a signed nonzero integer $`d`$,

```math
J=c_* d,\qquad D_{xz}=-(b/u_b)d. \tag{5}
```

By [Prime gap (1)](../prime-gap/README.md#1-statement), $`|d|`$ is the gcd of the three absolute displacements.

Keep $`|J|\ge\lambda W`$ and at most $`K`$ individual hits at the time, for sufficiently small fixed $`\lambda>0`$ and large fixed $`K`$. This costs $`O(\lambda+1/K)`$ by the pair count and first moment. Thus $`|v|\le T/\lambda`$. Each of $`x,z`$ has rank at most $`K`$ among the list multiples, in increasing order, of the reduced denominator of its center. All earlier multiples would also hit there.

Take $`0<\epsilon_0<\min(\epsilon,\delta/10)`$ sufficiently small and use $`[n]`$ for the part of $`|n|`$ supported on primes at most $`N^{\epsilon_0}`$. We may require

```math
S=[J]\le N^{\delta/4}.
```

Indeed the expected sum of $`\log[J]`$ over all pairs with nonzero displacement is $`O(\epsilon_0\log N)`$ by the pair count and the prime power summation of [Prime gap, Corollary 2](../prime-gap/README.md#1-statement). Moreover at every pair of hits with distinct centers we can suppose the primes above $`N^{\epsilon_0}`$ dividing its displacement do not divide either label. The cost is $`o(1)`$ by the pair count since there are boundedly many such prime factors of any label. These restrictions together still allow probability bounded away from zero.

Write

```math
m=c_*/[c_*]=D L,\qquad b_*/[b_*]=B C_0,\qquad
J=S U=S\,m V.
```

Here $`L,C_0`$ are positive, $`U,V`$ signed, and all $`B,D,L,C_0,U,V`$ have no prime factors at most $`N^{\epsilon_0}`$. In particular $`|V|=|d|/[d]`$ by (5). We have

```math
\begin{gathered}
L\ge N^{3\delta/4},\qquad W/(S m)\ge N^{3\delta/4},\qquad
W B/(S D L^2)\ge N^{3\delta/4},\\
(U,xy)=1,\qquad (B C_0 V,xz)=1.
\end{gathered} \tag{6}
```

For the first bound use $`[c_*]\le S`$, and for the other two scale bounds use (1). The coprimality statements follow from (5) and the deletions. Since $`|V|\ge\lambda W/(S m)`$, the common displacement has a prime factor above $`N^{\epsilon_0}`$.

In part 2 we also require

```math
[c_*]\le\exp((\log\log N)^{10^7+1}). \tag{7}
```

This costs $`o(1)`$ by [Prime gap, Corollary 2](../prime-gap/README.md#1-statement), since $`\epsilon_0<\delta/2`$.

## 2. Earlier primes

Put

```math
H=(\log\log N)/30,\quad
\mathcal Q=\{q\text{ prime}:H\le\log\log q<2H\},
  \quad h=\sum_{q\in\mathcal Q}1/q=H+o(1).
```

Let $`\omega(n)`$ count distinct prime factors from $`\mathcal Q`$. By [Common prime factors, Theorem 1](../common-factors/README.md#1-the-estimates) we may impose

```math
\omega(d)\ge h-H^{9/10},\qquad
\omega(J)\le h+H^{9/10} \tag{8}
```

at additional cost $`o(1)`$, since the large prime in $`d`$ satisfies the later-prime condition there. Every $`q\in\mathcal Q`$ is below $`N^{\epsilon_0}`$ and exceeds every fixed power of $`\log N`$. Discard times when at some pair such a prime divides a nonzero displacement and either label or divides the displacement twice. The cost is $`o(1)`$ by the pair bound, summing over prime divisors of the two labels or using $`\sum_{q\in\mathcal Q}1/q^2=o(1)`$. Thus all $`q\in\mathcal Q`$ dividing $`d`$ divide $`S`$ and are coprime to $`xyzc`$, by (5) and $`u_c\mid x`$.

## 3. A measure on the remaining parameters

At each remaining time exhibiting a violation choose one witness, including $`B,D`$, by a fixed measurable rule. At fixed $`x,y`$ the state and extension are

```math
s=(S,l_0,D,v),\quad l_0\equiv U^{-1}l\bmod g,\qquad
i=(z_i,a_i,b_i,c_i,B_i).
```

Use subscripts on the remaining extension-dependent data, for example $`m_i=D L_i`$ and $`C_{0,i}=b_{*,i}/([b_{*,i}] B_i)`$. All discrete parameters have polynomial size by the cross product in a lift from $`[0,1)`$.

Give the states the measure

```math
d\sigma=\frac{dv}{g S D\log N}
```

with summation over the discrete variables in their indicated ranges, $`l_0`$ modulo $`g`$. Its mass per pair is bounded since $`\sum 1/S=O(\log N)`$ and the harmonic sum over all polynomially bounded $`D`$ with prime factors above $`N^{\epsilon_0}`$ is bounded by the Euler product and Mertens' estimate. Write $`w_i(s)/L_i`$ for the density against $`\sigma`$ of the selected inputs for $`i`$ at this pair, using $`N^2\,dt`$.

More explicitly let $`\mathcal V_i(s)`$ be the finite set of signed $`V`$ realizing these inputs at this state. Given $`V`$, (4) and the numerator parametrization fix a single original time modulo one. By (4),

```math
\begin{aligned}
  w_i(s)&=\frac{\log N}{W/(S m_i)}
    \sum_{V\in\mathcal V_i(s)}\frac{|S m_i V|}{W},
    \qquad
    \sum_{i:L_i=L} w_i(s)\ll 1
\end{aligned} \tag{9}
```

for each fixed $`L`$. Indeed on this group each $`V`$ supplies at most one extension by the selection rule. The number of $`V`$ is $`O(W/(S m_i\log N))`$, using (6) and the [elementary count of integers with large prime factors](../pairing/transfer.md#1-a-measure-on-the-states). This count follows by writing a nonunit as one prime times a complementary integer, summing the prime counting upper bound over the latter by the same Euler product.

Set

```math
F_B(s)=\sum_{i:B_i=B} w_i(s)/L_i.
```

The sum over $`B`$ is $`O(1)`$ by (9) and the reciprocal sum over $`L`$. Its integral summed over $`x,y`$ is $`\gg N^2`$. At most $`J_{\mathrm{list}}`$ values of $`B`$ occur per state. By Cauchy

```math
\sum_{x,y}\int\sum_B F_B^2\,d\sigma
  \gg N^2/J_{\mathrm{list}}. \tag{10}
```

## 4. New congruences

At each state and predicted $`B`$, pair extensions $`i,j`$ independently with weights $`w_i w_j/(L_i L_j)`$. Let $`M_{ij}`$ count the primes $`q\in\mathcal Q`$ such that

```math
\begin{gathered}
q\nmid S x y z_i z_j a_i a_j b_i b_j c_i c_j,\\
a_i/b_i=a_j/b_j\bmod q.
\end{gathered}
```

We can keep

```math
\Delta=a_i b_j-a_j b_i\ne0,\qquad
(L_j,z_i)=1,\qquad M_{ij}\ge h/2 \tag{11}
```

with

```math
\sum_{x,y}\int\sum_{B,i,j}
  \frac{w_i w_j M_{ij}}{L_i L_j}\,d\sigma
  \gg h N^2/J_{\mathrm{list}}. \tag{12}
```

Here are details. The excluded primes for each individual extension have reciprocal sum $`o(1)`$ by polynomial size. Thus by Cauchy on at most $`q`$ residues the paired sum before (11), at fixed state and $`B`$, is at least $`(h-o(1))F_B^2`$. Indeed for the eligible part $`F_{B,q}`$ it is at least $`\sum_q F_{B,q}^2/q`$, and $`F_B^2-F_{B,q}^2\le 2F_B(F_B-F_{B,q})`$. Omitting $`M_{ij}<h/2`$ costs at most $`hF_B^2/2`$.

For any fixed first extension, if $`\Delta=0`$ take $`(a_0,b_0)`$ primitive on this rational slope. Then $`c_j\mid a_0 x+b_0 y\ne 0`$ by primitivity of the triple. Thus only subpower many $`L_j`$ occur by divisors, and the sum of $`w_j/L_j`$ saves a fixed power by (6) and (9). The restriction $`(L_j,z_i)>1`$ also saves a fixed power. There are boundedly many prime factors of $`z_i`$ exceeding $`N^{\epsilon_0}`$, and the reciprocal sum over $`L_j`$ containing any such prime $`p`$ is $`O(1/p)`$ by the same Euler product. Since $`\#\mathcal Q=N^{o(1)}`$, both deletions together are negligible in (10), proving (12).
