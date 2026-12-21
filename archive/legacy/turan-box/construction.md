# A box and its primitive directions

[Statements](README.md) · [Dilation averages](averages.md)

## 1. Projecting the box

Let $`N=2m^2`$. Use a power of two $`M\in[m^6,2m^6)`$ and an odd integer $`A`$ with $`|A-\sqrt 2 M|\le1`$. Use the map

```math
\ell(i,j)=M i+A j
```

and the box $`\mathcal B=\{0,\ldots,m-1\}^2`$. The map is injective on its difference box for large $`m`$, since $`\gcd(M,A)=1`$. Let $`\mathcal D`$ consist of the primitive integer pairs $`\alpha=(i,j)`$ with

```math
1\le J_\alpha=\max(|i|,|j|)\le m-1,\qquad
w_\alpha=\ell(i,j)>0.
```

Thus $`|\mathcal D|\le ((2m-1)^2-1)/2<N`$. Every nonzero difference of elements of $`\mathcal B`$ equals $`\pm r\alpha`$ for a unique direction from $`\mathcal D`$ and some integer

```math
1\le r\le R_\alpha=\lfloor(m-1)/J_\alpha\rfloor.
```

Set $`u_\alpha=m w_\alpha/M`$. For all large $`m`$,

```math
1/4\le u_\alpha\le 3mJ_\alpha,\qquad
\gcd(w_\alpha,w_{\alpha'})\le 2m^2
  \quad(\alpha\ne\alpha'). \tag{4}
```

Indeed $`|i+\sqrt 2 j|\ge1/(3m)`$ by multiplying by its conjugate, and the rounding error after dividing by $`M`$ is at most $`m/M`$. For the gcd bound use the nonzero determinant of the two directions. The gcd divides both the determinant times $`M`$ and the determinant times $`A`$.

Use an integer $`D=D_m\to\infty`$ as slowly as desired, with $`D\le\sqrt{\log m}`$. In both versions choose positive integers $`d_\alpha`$ and a common multiple $`Q`$, and use speeds

```math
v_\alpha= Q w_\alpha/d_\alpha.
```

We will always have $`w_\alpha/d_\alpha\gg M/(m D)`$. For distinct directions the gcd of the speeds divides $`Q\gcd(w_\alpha,w_{\alpha'})`$. Thus by (4)

```math
H(v_\alpha,v_{\alpha'})\gg M/(m^3 D)\gg m^3/D.
```

In particular all the labels are distinct and have the desired height separation.

## 2. Prime choices

Let $`\mathcal R`$ consist of the primes in $`[D/2,D]`$ and write $`k=|\mathcal R|\to\infty`$ by the prime number theorem. For all but $`o(N)`$ directions at least half of these primes do not divide $`w_\alpha`$. Indeed each odd prime $`p`$ divides at most $`O(m^2/p+m)`$ of these values by counting $`i`$ at each fixed $`j`$. Sum over the primes.

At any selected set of those directions we may give each direction one prime $`p_\alpha\in\mathcal R`$ not dividing $`w_\alpha`$, with every prime used $`O(1+N/k)`$ times. At each selection choose an available prime of least use so far. Assume the selected directions include all but $`o(N)`$ elements of $`\mathcal D`$.

In our choices below $`Q`$ is the product of all the primes in $`\mathcal R`$ times a power of two. At each selected direction $`d_\alpha`$ will be a power of two times exactly the assigned prime. Thus a sum relation among four selected speeds requires every prime used on those directions to occur at least twice. In fact modulo that prime every speed from a different assignment vanishes, while those assigned to it are units.

Choose the first speed in such an additive quadruple in at most $`N`$ ways, one more position using its prime in $`o(N)`$ ways, and one further speed in at most $`N`$ ways. The last is determined. Quadruples meeting the $`o(N)`$ excluded directions also cost $`o(N^3)`$. This proves additive sparsity.

## 3. Comparable labels

Take all the available directions of §2 with $`u_\alpha\ge 12D`$. The extra exclusions cost $`O(m)`$ since at each fixed $`j`$ we have $`|i+(A/M)j|<12D/m`$ there. On selected directions let $`d_\alpha`$ be the largest number of the form $`2^e p_\alpha`$ with $`e\ge0`$ integral and $`2^e p_\alpha\le u_\alpha/12`$. On all others take the largest power of two at most $`\max(1,u_\alpha/12)`$. Thus

```math
1/4\le u_\alpha/d_\alpha\le24,\qquad
d_\alpha\le \max(1,m J_\alpha/4).
```

Take $`Q`$ as above with the power of two the smallest one at least $`m^2`$. Then $`Q=m^{2+o(1)}`$ by the bound on $`D`$. All the speeds are comparable to $`Q M/m=m^{7+o(1)}`$, as needed.

Use the polynomial

```math
F(t)=\frac1{m^2}
  \left|\sum_{z\in\mathcal B}
\exp(2\pi i Q\ell(z)t)\right|^2. \tag{5}
```

It is nonnegative, with mean one by injectivity and $`F(0)=m^2`$. All nonzero frequencies have the form $`\pm Q r w_\alpha=\pm r d_\alpha v_\alpha`$ with

```math
r d_\alpha\le\max(m,m^2/4)<L.
```

This proves [Theorem 1](README.md#2-two-obstructions).

## 4. Labels for the second theorem

Take all the directions with at least half the primes available, choose $`d_\alpha=p_\alpha`$ on them and take $`d_\alpha=1`$ on the rest. Use $`Q=\prod_{p\in\mathcal R}p=m^{o(1)}`$. Now

```math
M/(4mD)\le w_\alpha/d_\alpha\le3m M.
```

Thus the speeds are again at most $`m^{7+o(1)}`$ and satisfy (2). Formula (5) with this choice of $`Q`$ still works, with $`r d_\alpha\le mD<L`$. The rate at which $`D`$ tends to infinity will be chosen in [the dilation proof](averages.md).

## 5. Miss probability

In both constructions $`\liminf p_N(V)>0`$. Otherwise pass to a subsequence with $`p_N(V)\to0`$. For each $`p\in\mathcal R`$ there are $`o(N)`$ nonmultiples, uniformly in the prime by the balanced assignments of §2. Use [the simultaneous divisor theorem](../tight-divisor/README.md#1-any-divergent-bound-on-the-loss) with this family of divisors and size bound $`\max V`$, taking $`L_N=\lfloor D/3\rfloor!`$. Every fixed integer divides $`L_N`$ eventually, yet $`L_N`$ is coprime to all the chosen primes. Thus the sublist divisible by their full product still almost covers. It omits every assigned direction, leaving only $`o(N)`$ labels. Their total hit measure tends to zero, a contradiction.
