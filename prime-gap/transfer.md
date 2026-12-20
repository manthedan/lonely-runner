# Two independent extensions at the same pair

[Main results and proof index](README.md)

Use [the prepared hits and scales](inputs.md). At fixed $`x,y`$ take the state

```math
s=(S,l_0,v),\qquad l_0\equiv U^{-1}l\bmod\gamma.
```

The extension index is $`i=(z_i,a_i,b_i,c_i,p_i)`$, including the selected prime. Both $`p_i`$ and the extension can depend on the original time.

## 1. Admissibility and densities

For every input

```math
\begin{aligned}
  n_x&\equiv U(P_0 S+X l_0)\pmod x,\\
  n_y&\equiv U(Q_0 S+Y_0 l_0)\pmod y.
\end{aligned}
```

As $`U`$ is a unit at both labels, the state preserves their ranks. Put

```math
A_i=a_i P_0+b_i Q_0,\qquad D_i=a_i X+b_i Y_0.
```

Then $`D_i\gamma=-c_i z_i`$. Integrality of the third numerator means $`c_i\mid A_i J+D_i l`$. This last expression is congruent to $`U(A_i S+D_i l_0)`$ modulo $`c_i`$. Thus (7) gives

```math
c_i/p_i\mid A_i S+D_i l_0. \tag{8}
```

The integrality test holds with **any** new integer $`U`$ divisible by $`p_i`$, taking $`J=S U`$ and $`l\equiv U l_0\bmod\gamma`$.

Take the measure

```math
d\sigma=\frac{dv}{\gamma S\log Y}
```

with summation over $`l_0\bmod\gamma`$ and positive integers $`S`$, using

```math
1\le W/S\le Y^4/\lambda,\qquad |v|\le T/\lambda.
```

This covers all retained data by (6), $`|J|\asymp W`$ and $`|U|=p R\le Y^4`$. Its mass is $`O(1)`$ per pair by the harmonic sum over $`S`$ in this range.

Write $`w_i(s)/p_i`$ for the density against $`\sigma`$ of the selected inputs of type $`i`$ at this pair, using the normalization $`N^2\,dt`$. It exists by (4), summing over the discrete choices of $`U`$. For each selected prime $`p_0`$,

```math
\sum_{i:p_i=p_0}w_i(s)\ll H^6,\qquad
F(s):=\sum_i w_i(s)/p_i\ll H^6. \tag{9}
```

Indeed each $`U=\pm p_0 R`$ fixes $`l`$ modulo $`\gamma`$ and the input was selected only once per time. The number of possible $`R`$ is at most the number of integers up to $`Z=2TW/(S p_0)`$ with no prime factor at most $`B`$. In a nonempty group we have $`Z\ge R\ge Y^{3\delta/4}`$ and $`Z\ll Y^4`$. This count is at most

```math
1+\sum_{\substack{m\le Z/B\\ [m]_B=1}}
O\left(\frac{Z}{m\log B}\right)
  \ll H^6 Z/\log Y.
```

Write a nonunit as a prime times $`m`$, use the prime counting upper bound, and bound the harmonic sum over $`m`$ by the Euler product over $`B<q\le Z`$, which is $`O(\log Z/\log B)`$ by Mertens' estimate. Then (4) proves the first bound in (9). Sum against $`1/p_0`$ on $`[P,P^2]`$ for the second.

By the retained probability and Cauchy,

```math
\sum_{x,y}\int F\,d\sigma\gg N^2 H^{-2},\qquad
\sum_{x,y}\int F^2\,d\sigma\gg N^2 H^{-4}. \tag{10}
```

## 2. Realizing the extensions simultaneously

For extensions $`i,j`$ at the same state with positive densities require

```math
a_i b_j-a_j b_i\ne0. \tag{11}
```

Equation (6) for each of $`i,j`$ gives

```math
W/(S p_i p_j)\ge Y^{3\delta/4}/(2T)
```

by taking the geometric mean of the two bounds for $`W/(S p_i^2)`$ and $`W/(S p_j^2)`$. Use new displacements

```math
J'=S p_i p_j r,\qquad
\lambda W/4<J'<\lambda W/2,\qquad r\ {\mathrm{prime}},
```

omitting prime factors of $`xy`$. There are $`\gg W/(S p_i p_j\log Y)`$ choices by the prime number theorem and the bounds on $`W/S`$. The $`O(\log N)`$ exclusions are negligible. In particular $`r>\exp(H^{10^7-3})`$. Equal selected primes $`p_i=p_j`$ are permitted.

Take $`U'=p_i p_j r,\ l'\equiv U'l_0\bmod\gamma`$ and the same $`v`$ as before. The original ranks at $`x,y`$ persist since $`(U',xy)=1`$. Both third numerators are integral by (8). For each extension at least one input with $`|J|\ge\lambda W`$ was available at this state, so (4) yields four hits. The new centers are all distinct. For $`i`$ and likewise for $`j`$ the determinants satisfy

```math
\begin{aligned}
  c_i(x n_i'-z_i n_x')&=-b_i\gamma J',\\
  c_i(y n_i'-z_i n_y')&=a_i\gamma J',\\
  c_i c_j(z_i n_j'-z_j n_i')&=(a_i b_j-a_j b_i)\gamma J'.
\end{aligned} \tag{12}
```

Here $`n_i'`$ denotes the numerator at $`z_i`$. The identities follow by substitution and all determinants are nonzero by (11) and the original distinctness. This implies distinctness modulo one as well, since the centers are near the same lift.

At every new time $`t'`$ so obtained assign weight $`w_i(s)w_j(s)`$, adding all contributions. For each fixed pair of extensions, (4) gives

```math
N^2\sum_r dt'\gg d\sigma/(p_i p_j). \tag{13}
```

Thus the integrated weights dominate the independently paired measure up to the displayed normalization and a fixed constant. We can include any nonnegative factor depending on the state and the extension indices. Densities may be set to zero on null sets where any pointwise condition fails. All changes in the remaining continuous variable are linear with nonzero derivative for fixed discrete parameters.
