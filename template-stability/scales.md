# The exceptional scales

[Main results and proof index](README.md)

Continue with [the tests and notation](inverse.md). The issue here is that $`r`$ may be as small as an iterated logarithm. The proof counts possible holes with unusually few coprime test integers, even for an adversarial choice of $`n`$.

## 1. A list ordered by distance

Order the paired holes by increasing $`d`$, starting with index $`i=1`$. Put $`a_i=i+h`$. Use $`Y=2d`$ and the set of tests

```math
d<F<3d/2,\qquad(F,n-d)=1.
```

Write $`J(d)`$ for the size of this set. For an absolute constant $`B`$ large enough we have

```math
J(d)\le B a_i \tag{9}
```

except at $`o(h)`$ indices. Indeed we can ignore $`H(q)>1`$ by (8). In (5) we can take $`L\le i+u+1\le 2a_i`$ by the restriction in §2 of the test argument, and $`C_Y=1`$. A failure of (9) therefore costs at least $`h`$ in (2).

Fix an absolute $`A`$ sufficiently large in terms of $`B`$. Call an index exceptional if (9) holds but

```math
d>A a_i\log(2a_i). \tag{10}
```

Let $`m`$ count all nonexceptional indices, including failures of (9). We show

```math
\#\{\text{exceptional indices}\}
  \le\ell(n)+O(1+\log^2(2m+2h)). \tag{11}
```

Moreover every index satisfying (9) and failing (10) has $`d\ll (m+h)\log(2m+2h)`$.

For each geometric band $`D\le d<1.05D`$ there is at most one exceptional index. In fact primes in $`(1.1D,1.4D)`$ qualify as $`F`$ unless they divide $`n-d`$. By the prime number theorem there are $`\gg D/\log D`$ such primes, and by (9) and (10) an exceptional index must absorb more than half of them as divisors, for $`A`$ sufficiently large. Such $`D`$ tend uniformly to infinity since $`h\to\infty`$. Two distinct denominators in this band cannot share even one of these primes. Consequently

```math
i\le m+O(\log(2d)) \tag{12}
```

at every index. If (10) fails, then $`d\ll(m+h+\log(2d))\log(2m+2h+2\log(2d))`$. This gives the asserted bound on $`d`$, since $`\log(2d)>m+h`$ would imply $`d\ll\log^2(2d)`$ as $`h\to\infty`$.

## 2. One exception in a much wider range

Suppose $`D`$ is an upper bound on the $`d`$ under consideration. Put

```math
X=\max(m+h,\log D),\qquad M=X^4.
```

We claim at most one exceptional index can lie in

```math
\exp(C_0\log^2 X)\le d\le D \tag{13}
```

for an absolute $`C_0`$. Take three bands of primes

```math
(M,1.01M),\quad(1.03M,1.04M),\quad(1.06M,1.07M).
```

Each has $`\gg M/\log M`$ primes by the prime number theorem. At each exceptional $`d`$ in (13), $`J(d)\le C_1X`$ for an absolute $`C_1`$ by (9) and (12). At least two bands each have at most $`C_1 X`$ primes coprime to $`n-d`$.

Indeed, otherwise choose more than $`C_1X`$ disjoint pairs of surviving primes $`p<p'`$ across two bands with larger survivor counts. From each pair we get a different admissible $`F=p^{k-j}(p')^j`$. To see this, take $`k=\lfloor\log d/\log p\rfloor`$. Since $`\log(p'/p)`$ is bounded below and $`k\ge C_0\log^2 X/\log(1.07M)-1`$, choosing $`C_0`$ sufficiently large gives

```math
p^k\le d<(p')^k.
```

The first term of the geometric progression in $`j`$ above $`d`$ is less than $`3d/2`$, as $`p'/p\le1.07`$. Distinctness follows from unique factorization.

If two different exceptional $`d`$ occur in (13), some band has at most $`C_1 X`$ surviving primes for each of them. The product of their common absorbed primes has logarithm $`\gg M>\log D`$, impossible since that product divides the nonzero difference of the two $`d`$'s. This proves the claim.

## 3. Iterating the scales

Start with $`D=n`$. As long as $`\log D>m+h`$, apply (13) and replace $`D`$ by $`\exp(C_0(\log\log D)^2)`$. This costs at most one exception per step and takes at most $`\ell(n)+O(1)`$ steps. Indeed write $`x_j=\log D_j`$ and $`b_j=\log^{\circ(j+1)}n`$. As long as the iteration runs,

```math
x_{j+1}=C_0(\log x_j)^2.
```

Inductively $`x_j\le b_j^3`$ while $`b_j`$ is large, since $`9C_0 b_{j+1}^2\le b_{j+1}^3`$ for $`b_{j+1}\ge9C_0`$. On first crossing below that fixed threshold $`x_j`$ is bounded, so the process has ended since $`h\to\infty`$. Apply (13) once more with $`X=m+h`$. The geometric bands in §1 now cost $`O(1+\log^2(m+h))`$ exceptions in the remaining range. This proves (11).

Since there are $`r-u`$ paired holes, (8) and (11) give

```math
m\ge h-o(h)-O(1+\log^2(m+h)).
```

In particular $`m\ge h/2`$ eventually. By (9) and §1, at least $`m-o(h)`$ paired holes have

```math
d\le D_*=A_1m\log(2m) \tag{14}
```

for a fixed absolute $`A_1`$. By (12) there are at most $`m+O(\log(2m))`$ paired holes in this range.
