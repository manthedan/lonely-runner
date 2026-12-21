# Independent pairing and transfer back to time

[Main results and proof index](README.md)

Continue with [the retained inputs](state.md). Constants in this proof may depend on all the fixed parameters, including $`\epsilon,\delta,T,\eta,K`$. In particular they may be large as $`\epsilon`$ decreases. We do not send $`\epsilon`$ to zero after making the choices in that chapter.

## 1. A measure on the states

At fixed $`x,y`$ take states $`s=(S,l_0,r,v)`$ as in the preceding chapter, with

```math
S\le N^{\delta/4},\quad [S]_B=S,\quad
[r]_B=1,\quad r\le W,\quad l_0\bmod\gamma,\quad |v|\le T/\eta.
```

Use the reference measure

```math
d\sigma(s)=\frac{dv}{\gamma S r\log N}
```

with summation in the discrete variables. Its mass is bounded independently of the pair. Indeed the sum of $`1/S`$ is $`O(\log N)`$, while the sum of $`1/r`$ is $`O_\epsilon(1)`$ by the Euler product over $`B<p\le N^C`$ and Mertens' estimate. All the scales involving $`W`$ are polynomially bounded.

Let $`w_i(s)/d'_i`$ be the density with respect to $`\sigma`$ of the retained score of extension $`i`$, multiplied by $`N^2`$ and integrated in time, at this pair. In particular it is zero unless $`r=r_i`$ and (8) holds in its second part. This density exists by the linear change (5) and summation over integer displacements. For each $`m`$,

```math
\sum_{i:m_i=m} w_i(s)\ll 1,\qquad
A(s):=\sum_i w_i(s)/d'_i\ll1 \tag{10}
```

almost everywhere. For the first assertion use the timewise cap on the total input scores, (5), and $`m\mid U`$, where $`U`$ has no prime factors at most $`B`$. Given the state each eligible displacement fixes the residue $`l\bmod\gamma`$. The number of $`U`$ after this divisibility restriction is

```math
O(W/(S m\log N)).
```

Here $`W/(S m)\ge N^{3\delta/4}`$ by (9) whenever the sum is nonempty. For the elementary count, a positive integer up to $`Z`$ with all prime factors above $`B`$ is either one or a prime times an integer supported on those primes. For each possible complementary integer $`v_0`$ with $`Z/v_0>B`$, use the upper bound $`O(Z/(v_0\log B))`$ on the number of primes. Sum using the same Euler product as above. The initial one is absorbed for $`Z`$ of fixed positive exponent. Apply this to both signs of $`U/m`$, allowing the constant $`2T`$. The resulting density is $`\ll r/m=1/d'_i`$ on this group. For the second assertion apply the same argument with $`r`$ in place of $`m`$ to the whole state.

Summing the retained scores and then applying Cauchy gives

```math
\sum_{x,y}\int A\,d\sigma\gg N^2,\qquad
\sum_{x,y}\int A^2\,d\sigma\gg N^2. \tag{11}
```

## 2. Pairs of extensions

Take ordered pairs $`i,j`$ at the same state with weight $`w_i w_j/(d'_i d'_j)`$. We can omit all pairs with

```math
a_i b_j-a_j b_i=0 \tag{12}
```

at cost $`O(N^{-3\delta/4+o(1)})`$ per state. Indeed for one slope write $`a=k a_0,b=k b_0`$ with $`(a_0,b_0)=1`$. Primitivity gives $`(k,c)=1`$, so $`c\mid a_0 x+b_0 y`$, a fixed nonzero integer of polynomial size. This leaves at most $`N^{o(1)}`$ choices for $`m`$. Apply (9) and the first estimate of (10) to the weight in one slope, then the second estimate of (10) to the other extension.

We compare the integral of these weighted pairs with sums on actual times where all the corresponding hits occur. We shall allow a nonnegative factor $`M_{ij}(s)`$ on each pair, defined in [Prime coincidences](collisions.md) below. The comparison is pointwise in the state and applies unchanged to such factors.

## 3. Simultaneous realization

Fix a state and pair with positive weight and not satisfying (12), and put

```math
R=\operatorname{lcm}(m_i,m_j)
  \le r d'_i d'_j\le W N^{-\delta}.
```

Use the new displacements

```math
J=S R p,\qquad \eta W/4<J<\eta W/2, \tag{13}
```

where $`p`$ is prime and does not divide any label or coefficient in these two records. There are $`\gg W/(S R\log N)`$ choices, by the prime number theorem on the fixed ratio interval. Indeed $`W/(S R)\ge N^{3\delta/4}`$, so $`p\ge N^{\delta/2}>B`$ and only boundedly many primes are excluded. Here $`\epsilon`$ was chosen smaller than $`\delta/4`$.

For each such $`J`$ take $`U=R p`$, $`l\equiv U l_0\bmod\gamma`$ and the same $`v`$. This gives one time modulo one per choice by (4)–(5). All small-part and unit conditions persist because $`(R p,xy)=1`$. The two ranks are unchanged and (8) gives both third numerators. Each positive density came from at least one displacement of magnitude at least $`\eta W`$. Therefore (4) gives all four hits at the new time. They have four distinct centers. Indeed, writing $`z_i,z_j`$ for the two additional labels and $`n_i,n_j`$ for their numerators, we have

```math
\begin{aligned}
  c_i(x n_i-z_i n_x)&=-b_i\gamma J,\\
  c_i(y n_i-z_i n_y)&=a_i\gamma J,\\
  c_i c_j(z_i n_j-z_j n_i)&=(a_i b_j-a_j b_i)\gamma J.
\end{aligned} \tag{14}
```

The first two formulas hold for $`j`$ as well. All determinants are nonzero. Different centers here also differ modulo one for large $`N`$, since all are close to the same time. In particular the labels must be different.

On these output times assign the unnormalized weight $`w_i(s)w_j(s)`$. This does not require any of the input scores to be positive at the output time. Summing the time elements (5) over (13) gives

```math
N^2\sum_{p} dt\gg \frac{dv}{\gamma S R\log N}
  \ge \frac{d\sigma(s)}{d'_i d'_j}. \tag{15}
```

Thus after summing the integrated output, with the same factors $`M_{ij}`$ if desired, we dominate the paired integral up to a fixed factor and the displayed $`N^2`$ normalization.

## 4. Pointwise cost of the transfer

At any time the total output weight before the factors $`M_{ij}`$ is

```math
\ll Z(t)^2, \tag{16}
```

where $`Z(t)`$ counts distinct centers supplied by the full list of labels at radius $`T/N`$. For a fixed pair of labels $`x,y`$, the hits uniquely fix $`J,l`$ modulo the change of common lift. Thus they fix $`S,U,l_0,v`$, and the only possible $`m_i,m_j,r`$ are divisors of $`U`$ supported on primes above $`B=N^\epsilon`$. There are boundedly many such divisors since $`|U|`$ is polynomially bounded. The prime in (13) is then fixed. For each such choice the first bound of (10) controls the sum of the products $`w_i w_j`$. Finally each of the two input centers admits at most $`K`$ choices for its original label, by preservation of the rank bound. This proves (16).

All densities can be taken zero on null sets where any pointwise conditions used here fail. The changes of time are linear with nonzero derivative for each individual choice of labels and discrete parameters.
