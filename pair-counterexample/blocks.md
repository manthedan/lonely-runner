# Many progressions with related steps

[Main results and proof index](README.md)

Fix a large even integer $`k`$. Write

```math
p=1000 k\log k,\qquad h=\frac{k}{\sqrt p}.
```

By the prime number theorem there are at least $`k`$ primes in $`[p,1.01p]`$ for all sufficiently large $`k`$. Choose $`k`$ of them with product $`P`$. All constants below are absolute. The integer intervals used to define the progressions start at zero.

## 1. The choice of steps

There are $`r`$ distinct squarefree $`s_i\mid P`$, each a product of $`k/2`$ primes, in a common interval $`[D,2D)`$ such that

```math
2^k e^{-0.05h}\le r\le 2^k,\qquad 1\le D\le P,
```

```math
\frac1D\sum_{i,j}\gcd(s_i,s_j)\le 2r e^h, \tag{1}
```

```math
\frac1D\mathbb E S(Q)^2\ge r e^{1.95h},\qquad
S(Q)=\sum_{i=1}^r\gcd(s_i,Q), \tag{2}
```

where $`Q`$ is uniform modulo $`P`$.

To see this, let $`\mathcal S`$ be all $`M=\binom{k}{k/2}`$ possible steps, and put $`b_s(Q)=\gcd(s,Q)/\sqrt s`$. If $`s,t`$ differ by exchanging $`\ell`$ primes, then

```math
\mathbb E b_s b_t
  =\prod_{u\mid\gcd(s,t)}(1+1/u-1/u^2)
\prod_{u\mid st/\gcd(s,t)^2}\frac{2-1/u}{\sqrt u}, \tag{3}
```

with products over primes. This follows from independence of divisibility modulo the squarefree $`P`$.
The expression is between $`x^{2\ell}`$ and $`2 y^{2\ell}`$ where $`x=(2-1/p)/\sqrt{1.01p}`$, $`y=2/\sqrt p`$. The common factors cost at most $`e^{k/p}<2`$. For fixed $`s`$ use the $`\binom{k/2}{\ell}^2`$ choices of $`t`$ and the inequalities

```math
\frac{(1+z)^k}{1+k/2}
  \le\sum_{\ell=0}^{k/2}\binom{k/2}{\ell}^2 z^{2\ell}
  \le(1+z)^k \quad(z\ge0).
```

Thus $`e^{1.98h}\le\sum_{t\in\mathcal S}\mathbb E b_s b_t\le2e^{2h}`$ for large $`k`$, since $`k\log(1+x)/h\to2/\sqrt{1.01}`$ and $`\log k=o(h)`$.

Partition $`\mathcal S`$ by dyadic size into $`J=O(k\log k)`$ groups. By the triangle inequality in $`L^2`$ some group has

```math
\left\|\sum_{i=1}^r b_{s_i}\right\|_2^2
  \ge J^{-2}\left\|\sum_{s\in\mathcal S}b_s\right\|_2^2
  \ge M e^{1.97h}.
```

It gives (2) by positivity. The upper bound on the same norm squared is $`2r e^{2h}`$, giving the required lower bound on $`r`$ since $`M\ge 2^k/(k+1)`$. Finally $`\gcd(s_i,s_j)/D\le2p^{-\ell}`$ and the preceding binomial upper bound at $`z=p^{-1/2}`$ proves (1).

## 2. Additive energy of a block

For any integer $`L\ge P^3`$ put $`n=rL`$. Take $`r`$ progressions of length $`L`$ with steps $`s_i`$ times a common positive integer $`d`$. They will be translated so their terms are distinct and any equal sum $`a+b=c+f`$ inside the block requires the same unordered pair of progression indices on both sides. Under this placement the block $`B`$ has energy

```math
E(B)/n^3\ll e^h/r^2. \tag{4}
```

Indeed for a fixed ordered pair of indices $`i,j`$, canceling the translations and $`d`$ gives the count of equal differences at steps $`s_i,s_j`$. It is at most

```math
L^2(1+2L\gcd(s_i,s_j)/D).
```

There are at most two choices of order on the second side of the sum equation. Sum by (1), using $`1/(rL)\ll 1/r^2`$.

## 3. A family of rational neighborhoods

Put $`H=e^{h/10}`$. Let $`\mathcal Q`$ consist of positive integers $`q`$ satisfying

```math
q\le \frac{L S(q)}{100 H r}. \tag{5}
```

On the circle take every arc

```math
\left\|t-\frac{b}{dq}\right\|\le\Delta,
  \qquad \Delta=\frac1{100 H n L D d},\qquad
q\in\mathcal Q,\quad 0\le b<d q. \tag{6}
```

If the block is contained in a prefix $`W_N`$ of length $`N\le4n`$, then throughout these arcs

```math
F_{W_N}(t,1/H)>10 H. \tag{7}
```

Indeed within progression $`i`$ the difference of indices can be any multiple of $`q/\gcd(q,s_i)`$. Such a pair gives integral displacement at the center and error at most $`2LDd\Delta\le1/(HN)`$ in the arc.
By Cauchy–Schwarz on those residue classes the number of ordered pairs of distinct indices is at least $`L^2\gcd(q,s_i)/q-L`$. Summing gives at least $`(100H-1)n`$ pairs by (5).

Write $`A`$ for the total length of all arcs in (6) with multiplicities. The subfamily with $`\gcd(b,q)=1`$ has distinct centers and total length $`A'`$ satisfying

```math
A'\gg A\gg r^{-2} e^{1.65h}. \tag{8}
```

The distinctness follows by multiplying a center by $`d`$ and reading the reduced denominator $`q`$. The two lengths are

```math
A=2\Delta d\sum_{q\in\mathcal Q}q,\qquad
A'=2\Delta d\sum_{q\in\mathcal Q}\varphi(q).
```

Here are uniform estimates for these sums. On each class $`v\bmod P`$ the bound (5) is a fixed $`X=L S(v)/(100Hr)`$, with $`L/(100H)\le X\le 2DL`$. In this class the sum of $`q`$ over $`0<q\le X`$ is $`\asymp X^2/P`$. So is the sum of $`\varphi(q)`$. To check the latter assertion, restrict to $`X/2<q\le X`$, containing $`M_v=X/(2P)+O(1)`$ terms. On each integer

```math
\frac{\varphi(q)}q\ge 1-\sum_{u\mid q,\ u\ {\mathrm{prime}}}\frac1u.
```

The terms from $`u\mid P`$ in the sum are at most $`k/p`$ in total. For the other primes the mean of the sum is at most

```math
\sum_{j\ge2}j^{-2} + O((1+\log X)/M_v) < 0.8
```

for all large $`k`$, since $`X\ge P^3/(100H)\ge P^2`$ and the progression hits each class modulo $`u`$ at most $`M_v/u+1`$ times.
Hence $`\sum_{q\in\mathcal Q}q`$ and $`\sum_{q\in\mathcal Q}\varphi(q)`$ are both comparable to $`L^2\mathbb E S(Q)^2/(H^2 r^2)`$. Substitution gives (8) by (2). The high incidence count in (3) uses shared divisors of the center denominator and the individual steps. It is larger than the step-to-step count in (1) needed for energy.
