# An affine discrepancy estimate at many primes

[Overview](README.md) · [The moving windows](transport.md) · [Application](conclusion.md)

All affine spaces here are finite over $`\mathbb F_2`$. Within one such space $`P`$ use normalized counting, writing $`|E|_P`$ or simply $`|E|`$ for a proportion. Differences $`h`$ lie in the direction space, also with uniform measure. The brackets $`[\cdot]_Y`$ and $`H_Y`$ are the prime averages of [the transport argument](transport.md#1-statement). Write $`\gamma=10^{-3}`$ for the separation from powers of two.

## 1. Transferring an $`L^2`$ bound

At each $`p`$ take disjoint subsets $`E_{p,c}\subseteq A\subseteq P`$ for $`0\le c<p`$. Allow them all to be empty. Assume that for each point of $`A`$ there is a digit $`\lambda_p\in\mathbb F_p`$ such that membership in the same $`E_{p,c}`$ implies equality of digits. Choose arbitrary affine subspaces $`L_{p,c}\subset P`$, with empty choices allowed. Write $`U_{p,c}=E_{p,c}\cap L_{p,c}`$. For a set $`U`$ put

```math
r_U(h)=\int\mathbf1_U(x)\mathbf1_U(x+h)\,dx.
```

Use the two functions

```math
W_p(x)=p\sum_c\frac{|U_{p,c}|^2}{|L_{p,c}|}\mathbf1_{L_{p,c}}(x),
  \qquad B_p(h)=p\sum_c r_{U_{p,c}}(h)
```

with a zero term for an empty subspace. Then

```math
\big\|[W_p]_Y\big\|_2^2
  \le\big\|[B_p]_Y\big\|_2^2
  \le\int_{A\times A}\left(\frac1{H_Y}
  \sum_{p\le Y}\mathbf1_{\lambda_p(x)=\lambda_p(y)}\right)^2
\,dx\,dy. \tag{1}
```

In particular no regularity, independence or compatibility of the chosen affine subspaces is needed.

To prove the first bound take two sets $`U\subset L`$ and $`U'\subset L'`$ from the construction. Write $`J`$ for the intersection of the two direction subspaces. Both correlation functions have nonnegative Fourier coefficients on $`J`$, by restriction from the whole space. Indeed on the whole direction space the coefficients are squared moduli, and on restriction one sums the coefficients of extending characters. Thus

```math
\int r_U r_{U'}
  \ge |J|\,\mathbb E_J r_U\,\mathbb E_J r_{U'}
  \ge |L\cap L'|\,
  \frac{|U|^2}{|L|}\frac{|U'|^2}{|L'|}.
```

For the second step, the mean of $`r_U`$ on $`J`$ equals the integral over $`P`$ of the squared mean density of $`U`$ on each $`J`$-coset. This density vanishes outside $`L`$. Use Cauchy–Schwarz, and similarly for $`U'`$. Also $`|L\cap L'|\le |J|`$. Sum these comparisons to get the first inequality of (1). For the second, average first over $`x`$ at $`y=x+h`$ and apply Jensen, using disjointness and the digit implication.

## 2. The discrepancy on one affine space

Write $`\alpha=|A|`$. Fix $`a,u\in(0,1]`$. Suppose $`\alpha\ge a`$. For the primes in use take arbitrary sets $`D_{p,c}`$ between $`E_{p,c}`$ and $`A`$. They need not be disjoint. Say an index $`c`$ is good if

```math
p|U_{p,c}|\ge u,\qquad
\big|p|A\cap L_{p,c}|-\alpha\big|\le a\gamma/4. \tag{2}
```

The sets $`D_{p,c}`$ play no role in (2) itself. In the application we establish (2) by the approximation of $`D_{p,c}`$.

Let $`F`$ be a real function on $`P`$ such that every normalized Fourier coefficient of $`\mathbf1_A-F`$ has magnitude at most

```math
a\gamma u/(8Y).
```

The provision includes the constant coefficient. We claim

```math
\frac{a\gamma u^2}{8}
  \left[\frac{\#\{\text{good }c\}}p\right]_Y
  \le\int |F-\alpha|[W_p]_Y. \tag{3}
```

Indeed if $`c`$ is good then $`L=L_{p,c}`$ has $`|L|\ge u/p`$. The number $`p|L|`$ is relatively separated from one, since $`|L|`$ is an inverse power of two. In particular $`|p|L|-1|\ge(\gamma/2)p|L|`$ and $`|p|L|-1|\ge\gamma`$. Thus (2) implies

```math
\left|\int_L(\mathbf1_A-\alpha)\right|
  \ge \frac{\alpha}{p}|p|L|-1|-\frac{a\gamma}{4p}
  \ge \frac{a\gamma}{4}|L|.
```

The sum of the absolute normalized Fourier coefficients of an affine subspace indicator is one. Hence changing $`\mathbf1_A`$ to $`F`$ costs at most $`a\gamma |L|/8`$. In $`W_p`$ this leaves a contribution of at least $`a\gamma u^2/(8p)`$ from this good index. Sum and average.

The combination of (1) and (3) is useful even when $`A`$ has small fixed positive density or has holes concentrated on some of the intersections. A small $`L^2`$ error in $`F-\alpha`$ controls the aggregate cost on the adaptive subspaces. The absolute sizes of the ambient spaces do not appear.
