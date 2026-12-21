# Concentration at a projected center

[Main results and proof index](README.md)

## 1. Numerator gcds and prime divisors

For a set $`S`$ of at most $`N`$ positive integer speeds the following conditions are equivalent:

```math
\begin{aligned}
  &\lim_{T\to\infty}\limsup_N\frac1N\sum_{v\in S} P_T(v)=0,\\
  &\lim_{T\to\infty}\limsup_N\frac1N\sum_{v\in S}
    \Pr_{n\bmod v}(\gcd(n,v)>T)=0,
\end{aligned} \tag{4}
```

where $`n`$ is uniform and $`P_T`$ is as in [the statement](README.md#1-results).

Indeed the chance that a prime above $`T`$ divides both $`v`$ and $`n`$ is

```math
1-\prod_{\substack{p\mid v\\p>T}}(1-1/p)
```

by independence for distinct primes. This lies between $`(1-e^{-1})P_T(v)`$ and $`P_T(v)`$. For the remaining prime factors fix a cutoff $`Y`$. The mean logarithm of the part of the gcd supported at primes at most $`Y`$ is at most $`\sum_{p\le Y}(\log p)/(p-1)`$ by summing the probabilities of divisibility by prime powers. At fixed $`Y`$ this bounds the probability that this part exceeds $`T`$ by $`O_Y(1/\log T)`$. Now let $`Y`$ grow to obtain the equivalence.

We use the [divisor interval estimate](../index-colors/divisors.md#ordinary-divisor-windows). The natural density of integers with a divisor in $`[Z,Z^{1+o(1)}]`$ tends to zero as $`Z\to\infty`$. In particular this holds for any fixed-factor interval $`[Z,CZ]`$. Densities of such conditions are well defined by periodicity.

## 2. The projected probabilities

Consider a list $`S\subseteq[1,N^C]`$ of at most $`N`$ speeds at a radius $`1/N'`$ where $`N'\ge N`$ and $`N'=O(N)`$. Keep only the interval of the smallest speed at every common center. Suppose part of the list is grouped by rationals $`r=r_0/s`$ in lowest terms, writing $`S_r`$ for each group. On these groups assume

```math
v/s=a_v/q_v\ \text{in lowest terms},\qquad
P<q_v\le N^{1/16},\qquad P\to\infty. \tag{5}
```

Notice that $`q_v=\operatorname{den}(vr)`$ divides $`s`$, and $`s\le vq_v\le N^{C+1}`$.

Use the notation of [the cyclic average](../period-two/cyclic.md#1-a-projected-center). In a group write time as $`(u+y)/s`$, $`0\le u<1`$, $`y`$ uniform modulo $`s`$. For a real projected center $`z`$ let $`w_{rz}(u)`$ be the probability over $`y`$ of a retained hit from the group at the actual center $`(y+z)/s`$. Use real lifts of the centers. A contributing speed $`v`$ must satisfy

```math
a_v z\in\mathbb Z,\qquad
|u-z|\le q_v/(N'a_v),\qquad
n=a_v(y+z)/q_v\in\mathbb Z. \tag{6}
```

Here $`n`$ is its actual center numerator, so the actual center is $`n/v`$. At fixed $`u,y,z`$ there is at most one contribution. Thus $`0\le w_{rz}\le1`$ and

```math
\sum_r\int_0^1\sum_z w_{rz}(u)\,du\le 2|S|/N'\le2.
```

There is no restriction on the number of groups.

Writing $`z=c/k`$ in lowest terms with $`k>0`$, put $`a_v=k d_v`$. Since $`a_v`$ is coprime to $`q_v`$, (6) gives

```math
q_v\mid ky+c,\qquad d_v=\gcd(n,a_v)\mid\gcd(n,v).
\tag{7}
```

For the identity use $`q_v n=d_v(ky+c)`$ and $`\gcd(k,ky+c)=1`$. The possible $`q_v`$ at any one center divide $`s`$ and are coprime to $`k`$. Hence $`ky+c`$ is uniform modulo their lcm.

## 3. Concentration from the prime condition

Assume (4). We claim

```math
J=\sum_r\int_0^1\sum_z w_{rz}(u)^2\,du=o(1). \tag{8}
```

Fix $`T>1`$. Omit retained hits with $`\gcd(n,v)>T`$. Also omit those in the innermost $`1/T`$ fraction of their intervals. This changes $`J`$ by at most

```math
\frac4N\sum_{v\in S}\Pr_{n\bmod v}(\gcd(n,v)>T)+4/T,
```

since the loss in squared probabilities is at most twice the loss in first moments, which we bound using the unmasked intervals.

At fixed $`r,u,z=c/k`$, all surviving hits satisfy

```math
Z\le q_v\le T^2 Z,\qquad Z=N' k|u-z|>P/T^2.
```

Indeed (6) after discarding the inner part gives $`q_v/(Td_v)< Z\le q_v/d_v`$, and (7) gives $`1\le d_v\le T`$. By (7), the probability of any such hit is at most the density of integers with a divisor in $`[Z,T^2Z]`$. This is $`o_T(1)`$ uniformly, by §1. The first moments sum to at most two, so the remaining sum of squares tends to zero. Taking $`T\to\infty`$ proves (8).

## 4. Concentration from the denominator condition

For this argument we can drop (4). Suppose that $`D\le(\log N)^{1/100}`$ is a positive integer, and that for every grouped row $`v`$ there is an integer $`d`$ satisfying

```math
q_v=d/\gcd(d,D),\qquad
|v\theta-a/d|\le1/(N X_0^{1/2}),\qquad (a,d)=1.
```

Assume the [denominator condition](README.md#2-a-criterion-depending-on-the-return), with $`D`$ growing sufficiently slowly that $`\log D=o(\log Z_j)`$ for the ranges chosen at each integer $`A\ge1`$ and each $`\eta=1/i`$ for positive integers $`i`$.

Fix such $`A,\eta`$. Discard the exceptions from (3) at cost at most $`4\eta`$ in (8). Among the remaining labels with $`d\le(\log N)^A`$, the bounded denominators are impossible for large $`N`$ by (5). The others have

```math
q_v\in[Z_j/D,Z_j^{1+o(1)}]
```

for a bounded number of $`j`$. Thus at fixed $`r,u,z=c/k`$ the probability of any such hit tends uniformly to zero by (7) and §1.

The remaining denominators satisfy $`q_v>(\log N)^{A-1/100}`$. For their lcm $`L`$ at this center, $`L\mid s`$ and $`L\le N^{C+1}`$. By (7),

```math
\mathbb E_y \log\gcd(ky+c,L)
  \le\sum_{p\mid L}\frac{\log p}{p-1}\ll_C\log\log N.
```

The bound follows from the [elementary prime sums](../index-colors/divisors.md) up to $`\log N`$, and $`\log L/(\log N-1)`$ above it. A hit requires this random logarithm to exceed $`(A-1/100)\log\log N`$, hence has probability $`O_C(1/A)`$. This bounds the probability of their union directly. As in §3, the sum of first moments is bounded. We obtain (8) by letting $`A\to\infty`$ and $`\eta\downarrow0`$.
