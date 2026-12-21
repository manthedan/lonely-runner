# Shift counts from two fast roles

[Main results and proof index](README.md)

## 1. The arithmetic input

Use $`N\to\infty`$ and uniform exponent bounds with subpower losses. Write $`[w]=a`$ if $`|w|=N^{a+o(1)}`$. Pass to subsequences to fix exponents when necessary. Suppose

```math
H=N^\alpha,\qquad .948\le\alpha<1,\qquad
\tau=1-\alpha,\qquad T=N^\tau.
```

Let $`Q_i`$ be pairwise coprime positive integers with $`[Q_i]=u_i\in[.948,\alpha]`$, for $`i=1,2,3`$. Put $`\delta_i=\alpha-u_i`$. At each role take a list of at most $`N^{1+o(1)}`$ distinct polynomially bounded positive integers $`n_i`$. Roles 1 and 2 are called fast. They have uniform heights with

```math
1.650\le\beta_i=[n_i]\le1.754
  \qquad (i=1,2).
```

We assume at least $`N^{2+\alpha-o(1)}`$ solutions, counting coefficients, of

```math
\sum_{i=1}^3 Q_i n_i h_i=0,\qquad
0<|h_i|\le H N^{o(1)}
```

with the following gcd conditions on each solution.

```math
(Q_i n_i,Q_j n_j),\ (h_i,Q_j)=N^{o(1)}\qquad(i\ne j),
  \qquad (h_1,h_2)=N^{o(1)}.
```

For a fast role $`i`$ write $`Q^{(i)}=Q_j Q_k`$, $`\rho_i=\delta_j+\delta_k`$ with $`\{i,j,k\}=\{1,2,3\}`$. Thus $`q_i=[Q^{(i)}]=2\alpha-\rho_i`$.

**Proposition.** Retain a subfamily as below, writing $`S_i`$ for the supporting set of products $`n_i h_i`$ in each role. For $`i=1,2`$ put

```math
R_i(d)=\#\{(s,s')\in S_i^2:s-s'=Q^{(i)}d\}.
```

Then

```math
\sum_d R_i(d)^2\le N^{3+\alpha+o(1)},\qquad
\sum_{d\ne0} R_1(d)R_2(d)=N^{3+\alpha+o(1)}. \tag{1}
```

In particular the two fast roles must attain their separate upper exponents on common shifts. Their coefficient gcd scales there will give a further restriction in [the next chapter](shifts.md).

We first arrange that $`(h_1,h_2)`$ is subpower even across independent choices of participating coefficients. Fix the gcd at subpower cost and divide it out of both coefficients temporarily. Give independent fair binary colors to all primes in range. Require the prime divisors of the first quotient to have the first color, those of the second the second color. The quotients are coprime and the total number of prime divisors is $`O(\log N/\log\log N)`$ by comparison with a factorial. Thus some coloring keeps a subpower fraction of the solutions. Use the original undivided coefficients on this family.

Next remove all fast labels occurring in fewer than $`N^{1+\alpha-o(1)}`$ solutions. Choose the loss exponent tending to zero slowly enough to make the deleted fraction negligible by summing over labels. All degree bounds used below refer to the family before this deletion. Take $`S_i`$ from the remaining solutions.

## 2. The separate upper bounds

Fix a fast role and abbreviate $`\rho=\rho_i`$, $`\beta=\beta_i`$, $`Q=Q^{(i)}`$, $`q=q_i`$, $`S=S_i`$, $`R=R_i`$. Denote its retained labels by $`\mathcal Y`$. Every $`y\in\mathcal Y`$ has $`(y,Q)=N^{o(1)}`$. We use the [duplicate-slope bound](duplicate.md) with this role placed second, the other fast role supplying $`B_1=1.754`$. The choices

```math
\lambda=\rho+\delta_i+.001,\qquad \sigma_0=.28
```

give the strict margins checked there. On any list of at most $`N^{\sigma_0+o(1)}`$ nonzero shifts, the label pairs admitting multiple slopes therefore contribute $`O(N^{2-\eta})`$ solutions for some $`\eta>0`$. In particular the number of distinct slopes summed over all label pairs is at most $`N^{2+o(1)}`$ on such a list.

The $`d=0`$ term is immediate from $`|S|\le NH N^{o(1)}`$. For other $`d`$, write $`s=y h,s'=y' h'`$, using a single specified representation per product.

Split $`R(d)`$ by dyadic size of $`(h,h')=N^{\theta+o(1)}`$, writing $`R_\theta(d)`$ for one part, and group nonzero $`d`$ by the dyadic size of that part. It suffices to bound any such group along a subsequence giving limits

```math
R_\theta(d)=N^{1+\alpha-l+o(1)},\qquad
|D|=N^{\sigma+o(1)},\qquad  d\in D.
```

Indeed there are only logarithmically many choices of each band and a dyadic band for $`R_\theta`$ may be chosen separately at each gcd size.

At fixed $`d`$ the gcd divides $`Qd`$. It has subpower many choices. Each such choice leaves at most $`N^{1+\alpha-\theta+o(1)}`$ products $`y h`$ by divisibility on $`h`$, and hence $`l\ge\theta`$. At fixed $`y,y'`$, reducing $`(h,h')`$ to primitive directions gives at most

```math
N^{\max(0,\rho-2\theta)+o(1)}
```

directions. Indeed the determinant of two such directions is divisible by $`Q`$ up to subpowers by cross coprimality with $`Q`$, whereas their heights are at most $`N^{\alpha-\theta+o(1)}`$. Bound the angular separation within either of the two coordinate slope charts. Each direction permits at most $`N^{\theta+o(1)}`$ scales. Thus

```math
\sum_{d\in D}R_\theta(d)\le
  N^{2+\max(\theta,\rho-\theta)+o(1)}.
```

If $`l>\max(\theta,\rho-\theta)`$, multiplication by the size of one summand gives a strict saving over $`N^{3+\alpha}`$ in the square sum. If $`l=\theta\ge\rho-\theta`$, it proves the required bound. Otherwise $`l\le\rho-\theta`$ and $`\theta<\rho/2`$, so

```math
\sigma\le\tau+l+\rho-\theta
  \le\tau+2\rho\le.260<\sigma_0.
```

The distinct-slope bound just proved applies. Restoring at most $`N^{\theta+o(1)}`$ scales per slope gives

```math
\sum_{d\in D}R_\theta(d)\le N^{2+\theta+o(1)}.
```

Multiplication by the size of one summand proves the bound also here since $`l\ge\theta`$. This argument proves the first assertion of (1), summing the dyadic levels by Cauchy with only logarithmic losses.

In all cases attaining the full square-sum exponent on a nonzero level requires

```math
l=\theta,\qquad \sigma=\tau+2\theta. \tag{2}
```

Indeed the upper bounds force $`l=\theta`$, and then $`\sigma+2(1+\alpha-l)=3+\alpha`$ fixes $`\sigma`$.

## 3. The three matrices

Put $`P=Q_1 Q_2 Q_3`$, $`e(x)=\exp(2\pi i x)`$,

```math
f_i(t)=\sum_{s\in S_i} e(Q_i s t),\qquad
K_i(t)=\mathbb E_{b\bmod P}|f_i(t+b/P)|^2.
```

All time integrals use normalized circle measure. We have $`\int K_i=|S_i|`$ at every role. By orthogonality the fast roles satisfy

```math
K_i(t)=\sum_d R_i(d)e(Pdt),\qquad
\int K_i(t)^2\,dt=\sum_d R_i(d)^2\le N^{3+\alpha+o(1)}.
```

For fixed $`t`$, write $`b`$ in independent CRT coordinates modulo $`Q_1,Q_2,Q_3`$. The function $`f_i(t+b/P)`$ depends only on the other two coordinates. Regard it as the kernel of a matrix $`F_i(t)`$ on the corresponding two probability spaces, oriented cyclically. Its squared Hilbert–Schmidt norm is $`K_i(t)`$. The number of zero sums of products is at least $`N^{2+\alpha-o(1)}`$, since each product triple determines the labels and coefficients up to subpower choices by factoring. Translation invariance followed by matrix and integral Cauchy–Schwarz therefore gives

```math
\begin{aligned}
  N^{2+\alpha-o(1)}
  &\le\int f_1 f_2 f_3=\int\operatorname{tr}(F_1 F_2 F_3)\\
  &\le\int\|F_3\|_{\mathrm{op}}\sqrt{K_1K_2}
    \le\left(|S_3|\int K_1 K_2\right)^{1/2}
    \le N^{2+\alpha+o(1)}.
\end{aligned}
```

Here we used $`|S_3|\le N^{1+\alpha+o(1)}`$ and $`\|F_3\|_{\mathrm{op}}^2\le K_3`$. It follows that

```math
\sum_d R_1(d)R_2(d)=\int K_1 K_2
  =N^{3+\alpha+o(1)}.
```

The term $`d=0`$ is at most $`N^{2+2\alpha+o(1)}`$, negligible since $`\alpha<1`$. This proves (1).
