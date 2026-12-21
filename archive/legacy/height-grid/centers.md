# Projected counts and low-order Fourier coefficients

[Main results and proof index](README.md)

## 1. A strip of primitive vectors

Take at most $`N`$ distinct positive integer speeds of maximum $`U`$ and set

```math
F=\max(2,U/N^2).
```

Let $`Y\to\infty`$ with $`\log\log(3F)=o(\log Y)`$. Suppose there are two different rationals $`r_1,r_2`$ and positive integers $`t_i\le U`$ with

```math
t_i r_i\in\mathbb Z,\qquad |t_i(\vartheta-r_i)|\le1/N
  \quad(i=1,2). \tag{1}
```

These two integers need not belong to the list.

Group some of the speeds by assigned rationals $`r=p_0/s`$ in lowest terms, so for $`v`$ in a group

```math
|v(\vartheta-r)|\le1/N,\qquad
v/s=a_v/q_v\text{ in lowest terms},\qquad Y<q_v\le N^{1/16}. \tag{2}
```

Each speed belongs to at most one group. For every fixed $`\epsilon,\eta>0`$, all but $`o(N)`$ of the grouped speeds satisfy

```math
\sum_{\substack{p\mid a_v\\p>q_v^\epsilon}}1/p<\eta,
\tag{3}
```

with the sum over primes.

To see this, take $`Q<q_v\le2Q`$ for $`Q=2^iY`$, $`i\ge0`$. For each possible $`a=a_v`$ we must have

```math
0<s\le 2QU/a,\qquad |s\vartheta-p_0|\le 2Q/(aN).
```

This parallelogram contains $`O(1+NF Q^2/a^2)`$ primitive vectors $`(s,p_0)`$. Indeed, order them by slope and join consecutive ones to the origin. The resulting triangles have disjoint interiors, each with area at least $`1/2`$. At least one $`r_i`$ in (1) differs from $`r`$. Thus

```math
1\le |t_i p_0-s(t_i r_i)|\le4QU/(aN)
```

and $`a\le4NF Q`$. Given $`a`$, the primitive vector and $`q_v`$, the speed is determined.

Write $`R=Q^\epsilon`$. An exceptional $`a`$ has at least $`\eta R`$ prime factors above $`R`$, hence $`a\ge e^{\eta R}`$ for large $`Y`$. There are $`O(M e^{-\eta R})`$ such $`a`$ up to $`M`$, since

```math
\frac1M\sum_{a\le M}\exp\left(R\sum_{p\mid a,\ p>R}1/p\right)
  \le\prod_{p>R}\left(1+\frac{e^{R/p}-1}p\right)=O(1).
```

This follows by expanding the product and using $`\sum_{n>R} R/n^2=O(1)`$. Summing the primitive vector bound, the number of exceptions in this range is

```math
O\left(Q\left(NF Qe^{-\eta R}
  + NF Q^2\sum_{a\ge e^{\eta R}}1/a^2\right)\right)
  \ll NF Q^3 e^{-\eta Q^\epsilon}.
```

Summation over $`i`$ gives $`o(N)`$ by the hypothesis on $`F,Y`$.

## 2. Two energies

On each group of (2), mark the real center $`n/v`$ by a number $`f_v(n)\in[0,1]`$ depending only on $`\gcd(n,v)`$. Assume total weight at most one per actual center in a group. Use intervals of radius $`1/(N'v)`$ for $`N\le N'=O(N)`$. Write $`C_r(t)`$ for the marked count of a group, $`\mu_r`$ for its mean, and use the coordinates $`t=(x+y)/s`$, $`x\in[0,1)`$, $`y\bmod s`$. At real projected center $`z`$ define the count

```math
f_{r,z}(x,y)=
  \sum_v\mathbf1_{a_v z\in\mathbb Z}
\mathbf1_{|x-z|\le q_v/(N'a_v)}
\mathbf1_{q_v\mid a_v(y+z)}
f_v\big(a_v(y+z)/q_v\big)
```

over speeds in this group. Evaluate congruences and marks only when defined. Every contributing interval has actual center $`(y+z)/s`$. Thus $`0\le f_{r,z}\le1`$ and $`\sum_z f_{r,z}=C_r(t)`$.

Let $`B\ge1`$ with $`b=\log(2B)=o(\log Y)`$. Denote by $`\widehat f_{r,z}(x;k)`$ the normalized Fourier coefficients on $`y\bmod s`$ and by $`\widehat C_r(k)`$ those on the circle. Use $`o_s(k)=s/\gcd(s,k)`$. We claim

```math
\begin{aligned}
  &\sum_r\int_0^1\sum_z\sum_{\substack{k\bmod s\\o_s(k)\le B}}
    |\widehat f_{r,z}(x;k)|^2\,dx=o(1),\\
  &\sum_r\sum_{\substack{k\in\mathbb Z\setminus\{0\}\\o_s(k)\le B}}
    |\widehat C_r(k)|^2=o(1).
\end{aligned} \tag{4}
```

The first line includes the zero character. The second line concerns the entire sum over centers, where the zero frequency is omitted.

Use the [random divisor calculation](../period-grid/exposure.md#1-a-random-divisor) separately at each group. At primes $`p\mid s`$ draw independent $`E_p`$ uniformly on $`0,\ldots,k_p-1`$ with $`k_p=\lceil4b/\log p\rceil`$. Put

```math
D=\prod_{p\mid s}p^{\min(E_p,\nu_p(s))},\qquad U'=s/D,\qquad
v/U'=A_v/d_v,\qquad
d_v=q_v/\gcd(q_v,D),\quad A_v=a_vD/\gcd(q_v,D).
```

Every divisor of $`s`$ at most $`B`$ divides $`D`$ with probability at least $`3/4`$. Averaging at fixed $`x`$ over a residue class of $`y\bmod D`$ retains precisely the characters with order dividing $`D`$.

Write $`y=i+D y'`$, $`0\le i<D`$. After setting $`x'=(x+i)/D`$ the time is $`(x'+y')/U'`$. The projected center $`z`$ becomes $`z'=(z+i)/D`$ and $`f_{r,z}(x,y)`$ is precisely the corresponding individual count in this new projection. Let $`w_{r,z'}(x')`$ be its mean over $`y'\bmod U'`$. By this change of variables and Parseval, the sum on the first line of (4) is at most

```math
\frac43\,\mathbb E_D\sum_r\int_0^1\sum_{z'}w_{r,z'}(x')^2\,dx'. \tag{5}
```

Each $`w`$ takes values in $`[0,1]`$ and its integral summed over all $`r,z'`$ is at most two. Here $`\mathbb E_D`$ allows a separate random divisor in each group.

## 3. A projected center after averaging

Use the same score as in the cited random divisor calculation,

```math
S(d)=\log d+b\sum_{p\mid s}
  \left(\mathbf1_{E_p=0,\ p\mid d}+\mathbf1_{p^2\mid d}\right).
```

By (2) there, with $`L=\log q_v`$ individually, for an absolute $`0<c<1`$ we have

```math
\Pr_D(S(d_v)<c\log q_v)\ll b/\log q_v.
```

Omit such labels in (5). The expected integrated weight lost is $`o(1)`$ by summing $`O(b/(N\log Y))`$ per label. The change of the sum of squares is at most twice the lost weight.

Write $`z'=a/k`$ in lowest terms. A contributing interval with actual numerator $`n`$ satisfies

```math
k\mid A_v,\qquad d_v\mid ky'+a,\qquad
n=A_v(y'+z')/d_v,\qquad \gcd(n,A_v)=A_v/k. \tag{6}
```

In particular $`k`$ is coprime to $`d_v`$. The identities follow by clearing denominators, as in [the projected tests](../return-primes/centers.md#2-the-projected-probabilities).

First take the remaining labels with $`d_v<q_v^{c/2}`$. Primes above $`e^{4b}`$ contribute at most $`(\log d_v)/4`$ to the indicator part of $`S(d_v)`$, since at most one indicator is charged for each copy of a prime. Thus a contributing interval forces the indicator part on primes up to $`e^{4b}`$ to be at least $`(3c/8)\log Y`$. This remains true for $`d=\gcd(ky'+a,U')`$, a multiple of $`d_v`$. By (6) and uniform $`y'`$, the probability that any such interval contributes is at most

```math
u_D=\frac{8b}{3c\log Y}
\sum_{\substack{p\mid s\\p\le e^{4b}}}
  \left(\mathbf1_{E_p=0}/p+1/p^2\right).
```

Indeed the probability of each prime power dividing $`d`$ is bounded by its reciprocal, even if that prime divides $`k`$. Since $`1/k_p\le\log p/(4b)`$ and $`\sum_{p\le T}(\log p)/p\ll\log(2T)`$,

```math
\mathbb E_D u_D\ll b/\log Y=o(1).
```

Thus, restricted to these labels, each group's integral of squared weights is at most $`u_D\mu_r`$. Summing and taking expectations gives $`o(1)`$.

It remains to treat $`d_v\ge q_v^{c/2}`$. The integer $`A_v`$ divides $`v`$ and any prime factor introduced beyond those of $`a_v`$ is at most $`e^{4b}`$. For every $`\delta>0`$, uniformly in the choices of $`D`$,

```math
\frac1N\sum_v\Pr_{n\bmod v}\big(\gcd(n,A_v)>d_v^\delta\big)=o(1)
\tag{7}
```

over these labels. Indeed use (3) for fixed $`\epsilon,\eta>0`$. For large $`N`$ all the introduced primes are below $`q_v^\epsilon`$. The expected log of the gcd contributed by primes up to this bound is at most

```math
\sum_{p\le q_v^\epsilon}\frac{\log p}{p-1}
  \ll\epsilon\log q_v.
```

Off the exceptional labels, larger primes enter with probability at most $`\eta`$. Markov's inequality and then $`\epsilon,\eta\downarrow0`$ prove (7).

Choose $`\delta\downarrow0`$ slowly enough that (7) holds and $`\delta\log Y\to\infty`$. Discard hits violating the cutoff and those in the innermost $`d_v^{-\delta}`$ fraction of their interval. By (7) and $`d_v\ge Y^{c/2}`$ the total integrated cost is $`o(1)`$, since the unmasked interval weight is $`2/N'`$ per label. The remaining labels at a fixed $`x',z'`$ have

```math
d_v^{1-2\delta}<Z\le d_v,\qquad Z=N' k |x'-z'|.
```

Indeed the outer radius in $`x'`$ is $`d_v/(N'A_v)`$, and (6) gives $`1\le A_v/k\le d_v^\delta`$. Thus $`Z\to\infty`$ uniformly whenever a hit remains. By (6), $`ky'+a`$ must have a divisor in $`[Z,Z^{1/(1-2\delta)}]`$. The candidate divisors here divide $`U'`$ and are coprime to $`k`$, so $`ky'+a`$ is uniform modulo their lcm. The probability is $`o(1)`$ uniformly by the [ordinary divisor window estimate](../index-colors/divisors.md#ordinary-divisor-windows). Multiplying this bound by the first moments shows that these remaining squared weights also have sum $`o(1)`$. Combining the cases by $`(x+y)^2\le2x^2+2y^2`$ proves (5) is $`o(1)`$.

## 4. Summing the projected centers

For fixed divisors $`D`$ use the original averaged profiles $`w`$ of (5) before any deletions. At each reduced projected denominator $`k`$ these are identical at all reduced numerators, by [the unit symmetry of the masks](../period-grid/exposure.md#2-a-weight-bound-at-every-center). They are nonincreasing in distance from the center, and their radii are at most $`1/(2k)`$ since $`k\mid A_v`$ and $`d_v\le N^{1/16}`$.

Clip each such profile at a fixed $`0<\lambda<1`$. By [the weighted variance bound](../fixed-height/scales.md), the variance in each group of the sum of the clipped profiles is $`O(\sqrt\lambda\,\mu_r)`$, since their mean is at most $`\mu_r\le2`$. The excess profiles are also nonincreasing and capped by one, so the variance of their sum in each group is bounded by a constant times its mean. The expectation over $`D`$ of those means summed over the groups is $`o(1)`$ by $`(w-\lambda)_+\le w^2/\lambda`$ and (5). Thus the expected sum over groups of the variances of $`\sum_{z'}w_{r,z'}(x')`$ is $`o(1)`$ by letting $`\lambda\downarrow0`$.

On the original time circle this last sum of profiles in a group is just $`C_r`$ averaged along the subgroup of shifts by $`1/U'`$. Its variance is the sum of squared Fourier coefficients over all nonzero frequencies $`k`$ with $`U'\mid k`$, equivalently $`o_s(k)\mid D`$. Every term of the second line of (4) is kept with probability at least $`3/4`$. This proves (4).
