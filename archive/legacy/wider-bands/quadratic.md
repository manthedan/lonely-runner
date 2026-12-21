# Comparison in the quadratic range

[Theorems](README.md) · [Inverse matrix](matrix.md) · [Assembly](assembly.md)

## 1. Statement at polynomial height

Continue with a product of three single bands as in [Relations](relations.md#1-geometry-and-repeated-centers), after the deletions there. Take

```math
\delta=1/100,\qquad \mathcal Q=\{M/G\le N^{2+\delta}\},
  \qquad G=\gcd(x,y,z).
```

Assume in this chapter that the labels are at most $`N^A`$ for fixed $`A`$. For every fixed $`0<\zeta<1`$ and every rectangle $`\mathcal R`$, meaning a product of three sublists, we have

```math
\mu(\mathcal R\cap\mathcal Q)
  \le \pi(\mathcal R\cap\mathcal Q)
  +O_K(\zeta)\frac{|\mathcal R\cap\mathcal Q|}{N^3}
  +O_{\zeta,A}(N^{-1/200}). \tag{12}
```

The last implied constant can also use the fixed list and band parameters and $`K,K_1`$. The estimate is uniform in the sublists, with the original $`N`$ throughout. We use the pair cap and $`\lambda\ne0`$, with no further sparsity or election requirement.

Split by the **exact** common divisor $`G`$. Write $`n_i(G)`$ for the number of multiples of $`G`$ in the sublist at position $`i`$. Then $`\sum_G n_i(G)\le N^{1+o(1)}`$ by the divisor bound. All $`G`$ with $`n_1(G)<N^{.99}`$ together cost at most

```math
O(N^{-2})\sum_{G:\,n_1(G)<N^{.99}}n_1(G)n_2(G)
  \le N^{-.01+o(1)}
```

using the cap and the pair bound (4). Do the same in the other positions. At most $`N^{.01+o(1)}`$ choices of $`G`$ remain.

For each such choice with some positive score, divide the labels by $`G`$. Denote the new scale $`M/G`$ by $`M'`$ and the new labels again by $`x,y,z`$. We use their raw hit law, permissible by uniform time dilation. One can also average the original scores over the $`G`$ lifts of time, preserving all pair caps and comparisons of centers. The original numerator vector differs from the new one by an integer multiple of the divided speed vector. Thus the primitive normal stays unchanged up to sign. The divided labels are taken only in triples of gcd one. By (6),

```math
N^{2-o(1)}\le M'\le N^{2+\delta},\qquad
v_i=M' u_i+O(M'R/N).
\tag{13}
```

Round each radius up on a fixed mesh of step $`\zeta`$ and split the positions into the resulting finitely many sublists. Enlarge the rounded radii by $`\zeta`$ and convolve each interval indicator with a smooth even probability bump of radius $`\zeta`$, nonincreasing on the positive axis. These give smooth nonnegative majorants $`\psi_i`$ of the original interval indicators, even and nonincreasing on the positive axis, of integrals at most $`2r_{i,v}+4\zeta`$. Each majorant is fixed within its sublist. Their supports and smoothness bounds are uniform at fixed $`K,\zeta`$.

## 2. Separating the large coordinate

Split the triples by the increasing order of $`v_i/u_i`$, breaking ties by position. After permuting the names of the three positions suppose $`x/u_1\le z/u_3\le y/u_2`$. Use $`d,D_0,E_0`$ of [the matrix estimate](matrix.md#2-an-estimate-in-interval-coordinates). Fix $`a,b`$ with $`a u_1+b u_2=d`$ and set

```math
\begin{aligned}
  \nu &= a x+b y, & q&=(u_1 y-u_2 x)/d,\\
  W &=D_0\nu+E_0 z, & r&=d z-u_3\nu.
\end{aligned} \tag{14}
```

The integral transformation $`B:(x,y,z)\mapsto(W,q,r)`$ is unimodular and takes $`u`$ to $`(1,0,0)`$. In fact

```math
x=(u_1/d)\nu-bq,\qquad y=(u_2/d)\nu+aq.
```

Hence $`q\ge0`$, and for $`q>0`$ the ordering is the condition that $`r/q`$ lie in a fixed bounded interval with appropriate endpoint choices. Indeed subtract $`\nu/d`$ from each normalized label to obtain $`-bq/u_1`$, $`r/(d u_3)`$ and $`aq/u_2`$ in order. The case $`q=0`$ forces all labels proportional to $`u`$, hence $`\lambda=0`$ on every hit with three distinct centers. We may omit it. By (13),

```math
0<q\ll M'R/N,\qquad |r|\ll q,\qquad W=M'+O(M'R/N).
```

In particular $`q\le N^{1+\delta+o(1)}`$.

Transform the numerator vector by the same $`B`$, writing the new variables $`n_W,n_q,n_r`$. The condition $`\lambda\ne0`$ is exactly $`q n_r-r n_q\ne0`$ by taking determinants with $`u`$. Write

```math
c=\gcd(q,r),\qquad Q=q/c,\qquad H=r/c,\qquad
q n_r-r n_q=c\ell.
```

Now $`\ell\ne0`$, $`\gcd(Q,H)=1`$, and the exact gcd-one condition is $`\gcd(W,c)=1`$. Write the product majorant in the new coordinates as

```math
\Psi(s,e',f)=\prod_{i=1}^3\psi_i\big((B^{-1}(s,e',f))_i\big).
```

At time $`\theta`$ the transformed errors satisfy

```math
s=N(W\theta-n_W),\quad e'=N(q\theta-n_q),\quad
f=N(r\theta-n_r)=\frac rq e'-\frac{N\ell}Q.
```

By the fixed support and ordering, $`1\le|\ell|\ll Q/N`$. We may use the same constant in this range for all triples in this ordering. In particular $`Q\gg N`$ and $`c\le N^{\delta+o(1)}`$.

## 3. The exact vertical average

At fixed $`\ell`$ the solutions have $`n_q=m_0+jQ`$, where $`m_0\equiv-\ell\overline H\bmod Q`$. As $`\theta`$ runs through a unit period, at fixed $`e'`$ use $`j`$ in a complete residue system modulo $`c`$. This follows by substituting $`\theta=(m_0+jQ+e'/N)/q`$ and requiring $`0\le\theta<1`$. The Jacobian in $`e'`$ is $`1/(NcQ)`$. As $`j`$ and $`n_W`$ vary, $`W j-c n_W`$ runs once over all integers since $`\gcd(W,c)=1`$. Thus the possible $`s`$ form the mesh

```math
\frac N c\left(i+\frac{W m_0}{Q}+\frac{W e'}{N Q}\right),
  \qquad i\in\mathbb Z.
```

Sum the majorant on this mesh. Poisson summation in the first coordinate gives the contribution at $`\ell`$ as

```math
\frac1{N^2Q}\sum_{n\in\mathbb Z} e_Q(-n\ell W\overline H)
\int_{\mathbb R^2}
\Psi\left(s,e',\frac rq e'-\frac{N\ell}Q\right)
e\left(-\frac{nc s}N+\frac{nW e'}{NQ}\right)\,ds\,de'.
\tag{15}
```

We use $`e(s)=\exp(2\pi i s)`$ and $`e_Q(s)=e(s/Q)`$. This formula counts all numerator triples with the specified determinant, an upper bound on the corresponding score.

At $`n=0`$ the integral is the density at $`N\ell/Q`$ of the linear form $`(r/q)e'-f`$ for the measure $`\Psi(s,e',f)\,ds\,de'\,df`$. In the original coordinates this is a nonzero linear form of three variables with product density, since $`|\det B|=1`$. Its density is even and nonincreasing on the positive axis by convolution of the centered unimodal densities, integrating out any unused variables. Thus the sum over nonzero $`\ell`$ is at most the integral divided by the mesh size $`N/Q`$, by integrating toward zero. With the prefactor in (15) the result is at most

```math
N^{-3}\int\Psi\ \le\ \pi(x,y,z)+O_K(\zeta/N^3), \tag{16}
```

where $`\pi`$ denotes the original product mass of this triple.

For $`|n|>N^\delta`$ the terms are negligible to arbitrary power. Indeed $`W/(NQ)\gg 1/R=N^{-o(1)}`$. Repeated integration by parts in $`e'`$ gives decay to every fixed order in $`|n|W/(NQ)`$ using bounded $`r/q`$ and the uniform smoothness at fixed $`\zeta`$. The supports, number of triples and number of $`\ell`$ used have polynomial size. This leaves $`1\le|n|\le N^\delta`$.

## 4. Summing the nonzero phases

First remove exceptional pairs $`x,y`$ before applying (15) to the score. With $`Q_0`$ as in [the matrix estimate](matrix.md#2-an-estimate-in-interval-coordinates), we remove any $`q`$ whose part supported on primes dividing $`d u_3`$ exceeds $`N^{1/20}`$. There are $`N^{o(1)}`$ possible values of this part up to the polynomial bound on $`q`$ since the prime set is fixed. Therefore the number of such $`q`$ is at most $`N^{1+\delta-1/20+o(1)}`$ by counting multiples. At fixed $`q`$ there are $`O(N)`$ choices of $`x,y`$ by (14). By (4) and the pair cap this costs $`O(N^{\delta-1/20+o(1)})`$ per common divisor $`G`$. On every retained $`q`$ one has $`Q_0\le N^{1/20}`$.

Fix $`q,c,\ell,n`$ in the remaining sum. We have $`c\mid q`$ and

```math
|n\ell|c\ll N^\delta q/N\le N^{2\delta+o(1)}.
```

At fixed $`q`$ all conditions on $`x,y`$ from their two sublists are a single bit on $`\nu`$. The third sublist gives an independent bit on $`z`$. Both supports have $`O(N)`$ points in intervals of length $`O(M'R/N)`$, by (13) and (14). The remaining arithmetic conditions are precisely (10) of [the matrix estimate](matrix.md#2-an-estimate-in-interval-coordinates), including the exact gcd.

At fixed $`s,e'`$ the last exponential in (15) separates between the two indices by linearity of $`W`$. The remaining dependence through $`\Psi`$ and the ordering gives a function of $`r/q`$ of bounded supremum and total variation, supported in the fixed ordering interval. The values of $`r`$ before imposing the ordering have polynomial size. Apply (11) with $`t=-n\ell`$, then integrate over the fixed bounded range of $`s,e'`$. Thus the sum over labels at these fixed parameters, before the prefactor, is at most

```math
N^{7/4+1/20+13\delta/4+o(1)}
```

in absolute value. The use of the full comparison count at (15) matters here. The actual scores need not separate between the indices.

There are at most $`N^{1+3\delta+o(1)}`$ choices of $`q,c,\ell,n`$ using the divisor bound for $`c\mid q`$, and $`1/(N^2Q)\ll N^{-3}`$. The total error per $`G`$ from these nonzero phases is at most

```math
N^{-1/4+1/20+25\delta/4+o(1)}.
```

Summing this and the exceptional-pair cost over the $`N^{.01+o(1)}`$ remaining divisors gives $`O_{\zeta,A}(N^{-1/200})`$, also allowing the cost in §1. There were only finitely many choices of ordering and rounded radii at fixed $`\zeta`$, and (16) charges each triple only once, because the gcd was exact. This proves (12).
