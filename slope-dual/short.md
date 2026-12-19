# The primes unavailable on long coordinates

[Main results and proof index](README.md)

Use [the new basis and box](long.md#3-keeping-the-long-axes), and put

```math
W=C_* r.
```

This has size at most a fixed power of $`X`$ because $`|c_i|\le U/T_i`$, $`U\le CM`$, and $`M=N^{\mu+o(1)}`$ with $`\mu>1`$. For the profile through bin $`m_0`$ all primes dividing $`W`$ are unavailable in the sieve. The portion of $`D`$ at these primes has been accounted for by $`P,e`$. Here we treat their effect on the supply of primes of $`\ell`$.

## 1. Choices of dual vectors

If $`k\ge1`$ use only the vectors in [Geometry (2)](geometry.md#2-many-small-dual-points) with $`n_s\ne0`$. This excludes annihilation of $`g'_s`$. For $`k=2`$ choose a line $`L_1`$ spanned by a shortest nonzero vector of the horizontal lattice $`B\mathbb Z^d`$. The projection of $`G_*`$ to the horizontal coordinates is injective. Indeed the vertical vector $`(0,U/e)`$ in the basis $`g'_i`$ has coefficients $`c'_i`$, all nonzero on the long axes. Consequently

```math
G_*\cap(L_1\times\mathbb R)
```

has dimension at most one. If it is a line, also exclude dual vectors annihilating it, after transport to the corresponding spaces. These choices are permitted by [the full-rank observation](long.md#3-keeping-the-long-axes). In particular at least a fixed multiple of $`q\delta^d`$ dual vectors remain at every selected occurrence.

## 2. Two short coordinates

Consider $`p\mid W`$ in the first $`m_0`$ bins with $`p\mid\ell`$. Let $`i`$ be the first index with $`p\nmid c'_i`$, which exists by primitivity. If $`i=s>l`$, then $`p\mid n_s`$ by (4) of the box conditions, and therefore $`p\le M_s`$.

The other case on a short coordinate is $`k=2`$ and $`i=s-1`$. Write $`T=T'_{s-1}\ge T'_s`$. We claim that outside vanishing mass as $`N\to\infty`$, at each fixed $`q`$ we need consider only

```math
p\le T^{100s}. \tag{1}
```

Suppose otherwise. In the $`g'_i`$ coordinates, modulo $`p`$, the vector

```math
g=n_s g'_{s-1}-n_{s-1} g'_s
```

is a unit multiple of the vertical vector $`(0,U/e)`$. Indeed its first $`l`$ components vanish, $`p\nmid n_s`$ since $`0<|n_s|\le C_3\delta T<p`$, and

```math
c'_{s-1}n_{s-1}+c'_s n_s\equiv0\pmod p.
```

The horizontal component of $`g`$ is thus $`B j`$ with $`j\in p\mathbb Z^d`$. It lies outside $`L_1`$. Otherwise $`g`$ would be on the excluded line since $`g`$ is nonzero, lies in $`G_*`$, and pairs to zero with the selected dual vector. We have $`\|g\|\ll T^2`$ by the box bounds, and $`D_t g`$ is an actual lattice vector with the same horizontal component and norm $`O_{C,\varepsilon}(T^2)`$.

We bound the probability of any such point directly at uniform time. On a dyadic range $`T_0\le T<2T_0`$ the candidates satisfy

```math
\|B j\|\ll T_0^2,\qquad B j\notin L_1,\qquad p\mid j,\quad
p>T_0^{100s},\qquad
\| (b j)t\|_{\mathbb R/\mathbb Z}\ll T_0^2/N.
```

Here $`b j\ne0`$. In dimension two, when the kernel could be short, this last assertion requires justification. If $`b j=0`$, the small vertical coordinate of $`D_t g`$ is zero, since $`qN\gg T_0^2`$. The vertical coordinate of $`g`$ is then zero too, and its numerator in the $`\Gamma_e`$ basis is zero. But the congruence to a unit multiple of $`(0,U/e)`$ modulo $`p\Gamma_e`$ excludes this. The argument also works in the higher dimensions.

Count $`j/p`$ in the horizontal lattice in a ball of radius $`O(T_0^2/p)`$. If a point off $`L_1`$ occurs, at least two successive minima are at most that radius. Therefore the number is

```math
\ll_d N T_0^{2d}/p^2.
```

Indeed in the usual product bound by successive minima, the first two factors have total denominator $`p^2`$ after absorbing the additive ones and the remaining factors are bounded by constants times $`T_0^2`$ divided by their respective minima. All minima are at most one eventually. This use of the second minimum avoids any restriction on the ratio of the horizontal side lengths.

Each nonzero speed costs $`O(T_0^2/N)`$ in probability. Summation over $`p>T_0^{100s}`$ therefore gives $`O(T_0^{2d+2-100s})`$. Sum over the dyadic ranges starting at an arbitrarily large lower bound at fixed $`q`$, which is possible by [the lower bounds in the new basis](long.md#3-keeping-the-long-axes). This gives vanishing upper limit, even after multiplying by $`q^2K^2`$ for the capped mass, proving (1). No union over the pairs, multipliers or choices of basis is needed.

## 3. What is left to count

For $`i=s-1>l`$ the range $`T^{1/2}<p\le T^{100s}`$ is included in a block as in [Integer profiles (2)](profiles.md#1-parameters-and-profile). Its loss of prime factors in any prefix of $`t`$ bins is at most $`.03t+B_q`$. The remaining primes in this case satisfy $`p\le M_{s-1}`$, since $`T`$ can be taken arbitrarily large at fixed $`q`$. Thus, apart from the indicated block, any unavailable prime in the first $`m_0`$ bins dividing $`\ell`$ satisfies

```math
p\mid W,\qquad p>Y,\qquad p\mid y',\qquad
i\le l\quad\text{or}\quad (i>l\ \text{and }p\le M_i). \tag{2}
```

We call a row exceptional if it satisfies (2) for at least one such prime, with $`i`$ the first unit coefficient as above. Its total cost will be negligible by the elementary box sieve since $`\sum_{p\mid W,\ p>Y}1/p\ll(\log X)^{-9}`$.

For a nonexceptional row, the number of available distinct prime factors of $`|\ell|`$ in every prefix of length $`t\le m_0`$ is at least $`.91t-2B_q`$. We also need this conclusion for $`D`$. For that marginal, $`W`$ depends on $`P,\theta`$, so we give the check. At fixed $`P,\theta`$ the number of $`E`$ in its interval divisible by any $`p>Y`$ with $`p\mid C_*`$ is at most

```math
(2H/P)\sum_{p\mid C_*,\ p>Y}1/p
  \ll (H/P)(\log X)^{-9}.
```

We may drop the coprimality with $`r`$ in this upper bound. The sum of $`1/P`$ over integers supported on primes of $`r`$ is at most $`\prod_{p\mid r}(1-1/p)^{-1}\ll\log X`$. This proves a vanishing loss after averaging over the $`r`$ choices at each $`P`$ and dividing by $`H`$. Also $`D`$ has any prime factor $`p>Y`$ dividing $`r`$ with negligible weight by the same reciprocal bound directly on $`D`$. Thus we may require all factors of $`D`$ in the first $`m_0`$ bins to be available. Their number in each prefix of those bins is at least $`.94t-B_q`$ by (1) of Integer profiles.
