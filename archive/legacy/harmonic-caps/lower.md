# Realizing the degree bounds

[Main results and proof index](README.md)

We work under the first hypothesis of Theorem 2. Keep $`s=2`$ or $`3`$ fixed and set $`\rho=\rho_s`$, $`\alpha=1-\rho`$, $`q=s-1`$. In contrast to the [upper bound](upper.md), the lower construction will prescribe only the part $`g`$ of the common divisor supported on selected primes. Extra prime factors elsewhere cause no duplication.

## 1. Prescribed prime supports

Use the primes

```math
\mathcal P=\{p:L^4<p\le N^{1/L^3}\},\qquad
S_0=\sum_{p\in\mathcal P}1/p=L+O(\log L).
```

A coefficient of class $`i`$ has exactly $`i`$ divisors in $`\mathcal P`$ that are prime, each with exponent one. Call that set its support. Take

```math
S_0+z\sqrt{S_0}\le i\le S_0+(z+1)\sqrt{S_0},\qquad
m=\lfloor\alpha S_0\rfloor, \tag{4}
```

where $`z>0`$ is a large fixed number to be chosen later. To avoid confusion with the parameter $`z`$, write the offsets of the three speeds as $`x,y,u`$.

Use positive $`k,k'`$ in the separate intervals

```math
N/4\le k\le N/3,\qquad N/2\le k'\le 2N/3,
  \qquad h=k-k'.
```

Require that the first $`s`$ coefficients among $`k,k',h`$ are of one common class $`i`$ as in (4). Their supports share a block of $`m`$ primes and are pairwise disjoint outside this block. Write $`g`$ for the product of the common primes. In particular $`g`$ is uniquely determined, with $`g\le N^{O(1/L^2)}`$.

Put

```math
P_j=\exp(-S_0) S_0^j/j!,\qquad
T_i=\binom{i}{m}P_{i-m}^{\,q}. \tag{5}
```

We need the following uniform counts.

* In either given interval the number of coefficients of class $`i`$ is $`(1+o(1))P_i`$ times the interval length. Summed over (4), this gives $`\gg_z N`$ coefficients, by Stirling's estimate.
* Fix a coefficient of class $`i`$ in one of the first $`s`$ positions and any choice of its $`m`$ common primes. The number of completions meeting the coefficient conditions is $`O((N/g)P_{i-m}^{\,q})`$, and is $`\gg(N/g)P_{i-m}^{\,q}`$ if the fixed coefficient is $`k`$ in the first interval.

Here and below the estimates hold for all sufficiently large $`N`$ with $`z`$ fixed. For the second count divide all three coefficients by $`g`$. The fixed divided coefficient is a nonzero integer $`a_0`$ with $`|a_0|\le N/g`$. In the two-position problem one more coefficient, a free integer, is tested for its support. In the three-position problem the two other divided coefficients are linear forms in a single free integer with slopes $`\pm1`$. Their roots modulo $`p`$ are distinct unless $`p\mid a_0`$. The free variable ranges in an interval of length $`O(N/g)`$, enlarged to length comparable to $`N/g`$ for the upper bound. With $`k`$ fixed the interval for $`k'/g`$ already has comparable length.

Let $`S`$ be the fixed support. For $`p\in S`$ require every other divided coefficient being tested to be a unit. For $`p\notin S`$ in the prime set, $`a_0`$ is a unit. Give each of the $`q`$ forms a prescribed support $`T_j'`$ of $`i-m`$ primes there, disjoint from the other assigned sets. At an assigned prime $`p`$ require divisibility by $`p`$ exactly once in its one form, with local probability $`(1-1/p)/p`$ modulo $`p^2`$. The other forms are automatically units. At an unassigned prime avoid all roots.

The independent product for a specified collection of supports is

```math
(1+o(1)) e^{-q S_0}
\prod_{p\in\bigcup_j T_j'}1/p. \tag{6}
```

Indeed $`\sum_{p\in\mathcal P}1/p^2=o(1)`$, and the $`O(L)`$ designated primes including $`S`$ have reciprocal sum $`o(1)`$. This gives the actual density to relative error $`o(1)`$ as well. Keep the assigned conditions throughout and truncate inclusion-exclusion on the remaining primes at consecutive even and odd orders near $`100L`$. As in [the sieve estimate](upper.md#1-deletion-and-a-sieve-estimate), the main-term truncation error is at most $`e^{-100L}`$ times the probability of the assigned conditions. Each modulus and the number of terms are $`N^{O(1/L^2)}`$, giving a total rounding error $`N^{-1+o(1)}`$ in density. Both errors are negligible relative to (6).

Summing the reciprocal products over disjoint assigned sets gives

```math
(1+o(1))\left(S_0^{\,i-m}/(i-m)!\right)^q.
```

Indeed $`q(i-m)`$ independent draws from $`\mathcal P`$ with probabilities $`1/(p S_0)`$ avoid $`S`$ and repeats with probability $`1-o(1)`$, by the lower cutoff $`L^4`$. This proves the second count. The same calculation for one free form with a prescribed support of size $`i`$ and no fixed set $`S`$ proves the first.

## 2. Choices of the common block

Uniformly in (4), with $`x_i=(i-S_0)/\sqrt{S_0}`$,

```math
\log T_i
  =\tau_s L-s\log(\rho)\, x_i\sqrt L+O_z(\log L).
\tag{7}
```

Indeed the logarithm at $`i=S_0`$ up to integer rounding is

```math
S_0\big(H_0(\alpha)-q I(1-\alpha)\big)+O(\log L)
```

by Stirling's estimate, using the functions in the main statement. Substituting $`\alpha=\rho^s`$ gives $`\tau_s S_0`$. The change per unit increase in $`i`$ is

```math
\log\frac{i+1}{i+1-m}
  +q\log\frac{S_0}{i+1-m}
  =-s\log\rho+O_z(L^{-1/2}).
```

This proves (7). Choose $`z`$ so that $`-s z\log\rho`$ exceeds the assumed upper bound for $`(\log\ell-\tau_s L)/\sqrt L`$ by at least one. Thus $`T_i/\ell\to\infty`$ uniformly in (4).

## 3. Edges before sampling speeds

Use all $`K`$ possible offsets temporarily. Write $`k=ga`$, $`k'=gb`$ and create the edge with coefficients $`k,k',h`$ on the offsets

```math
\begin{gathered}
x=u+b d,\qquad y=u+a d,\\
1\le u\le K/2,\qquad 1\le d\le \ell g/4
\end{gathered} \tag{8}
```

for each tuple of coefficients chosen above. These are distinct positions in $`\{1,\ldots,K\}`$. The speeds satisfy (1), and an edge determines $`g`$ from the supports and then $`d`$ from the positions. All three absolute coefficients are at most $`N`$.

For a fixed coefficient in one of the first $`s`$ positions and a fixed speed there, the number of incident edges is

```math
O(N\ell T_i). \tag{9}
```

For each of the $`\binom{i}{m}`$ common blocks use the second count in §1 and $`O(\ell g)`$ choices of $`d`$. Together with the fixed position these determine $`u`$. For $`s=2`$ and a fixed speed in the third position the same bound holds **for each fixed $`k`$**, by using its choices of common block and completion.

At a first harmonic with $`K/3\le x\le K/2`$ and $`k`$ in the first interval of a class in (4), the bound (9) is also a lower bound up to an absolute constant. Every allowed $`d`$ gives a valid $`u=x-bd`$ since $`0<bd\le K/6`$. There are $`\gg\ell g`$ choices of $`d`$ and we have the matching lower count in §1.

At a harmonic in the first $`s`$ positions, specifying the speed in **any one** more position reduces the number of choices to $`N^{o(1)}`$. In fact the nonzero difference of the two positions must be divisible by $`d`$, giving $`N^{o(1)}`$ possibilities by the divisor bound. There are at most $`2^i=N^{o(1)}`$ possibilities for $`g`$. A difference of two positions specifies one of $`a,b,b-a`$ up to the known sign after division by $`d`$. It is a different one from that determined by the already fixed coefficient and $`g`$. These determine the edge. If $`s=2`$ and just the third speed and another speed are fixed, the corresponding bound is $`N^{1+o(1)}`$, by summing this argument over the coefficient at the other position.

## 4. Sampling and enforcing all the bounds

Take the random $`N`$-subset of offsets $`A`$. Keep edges supported there, thinning them independently with probabilities

```math
\lambda_i=c\,\ell/T_i
```

for a small fixed $`c>0`$. These are less than one by (7).

At a vertex with a degree bound $`D`$ in Theorem 2, condition on the presence of its speed. Here $`D=N`$ or, only for a bare third speed, $`D=N^2`$. The probability of having both other speeds present is

```math
(N-1)(N-2)/((K-1)(K-2))\sim\ell^{-2}.
```

It follows from (9), summing over $`k`$ in the bare-speed case, that all the conditional mean degrees are $`\le D/2`$ for $`c`$ sufficiently small. Those in the lower bound in §3 have mean $`\gg N`$.

The conditional degree variance at each such vertex is at most $`D^2 N^{-1+o(1)}`$. There are $`D N^{o(1)}`$ potential incident edges, by (9) and (5). Edges with disjoint pairs of other speeds have nonpositive covariance by sampling without replacement and independent thinning. For each edge at most $`D N^{-1+o(1)}`$ others share one of those two speeds, by the last assertion of §3. This also bounds the diagonal contribution.

Sum the absolute deviations from the conditional means over present vertices in all positions. The expectation is at most

```math
O(KN)N^{1/2+o(1)}+O(K)N^{3/2+o(1)}
  =o(N^3)
```

by Cauchy–Schwarz. Thus the sum is $`o(N^3)`$ with probability tending to one. Meanwhile a positive fraction of the chosen offsets are in $`[K/3,K/2]`$ with probability tending to one by the hypergeometric variance bound. The lower bounds in §§1 and 3 then supply $`\gg N^2`$ first harmonics of conditional mean degree $`\gg N`$. We therefore have $`\gg N^3`$ distinct edges. Delete incident edges from overloaded vertices until all upper bounds hold. This costs at most the total absolute deviation, and proves the required lower bound. The argument uses probabilities over both $`A`$ and the independent thinnings, so existence of such a family holds with probability tending to one over $`A`$ alone.
