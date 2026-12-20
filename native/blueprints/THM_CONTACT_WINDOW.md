# [THM_CONTACT_WINDOW](../claims.jsonl)

AI-assisted proof for independent review.

Step 1 [statement, uses THM_DOUBLE_APERTURE]. Fix $`k\ge1`$ and $`C>k`$ with $`0<x=(k+1-C)/k<C/(k+1)`$. Take the full list $`[1,CN]`$ with closed windows of radius $`L`$ at $`jxN`$, $`1\le j\le k`$, deleted. For $`\epsilon=L/N\to0`$ and $`L\to\infty`$ define

```math
R_N=\frac{p_N(V_{N,\epsilon})}{\epsilon^3},\qquad
A=\frac1{3\zeta(2)k(k+1)x(C-x)}.
```

For rational $`x`$, $`R_N\to A`$ for every such sequence. For irrational $`x`$, the set of possible subsequential limits is $`[0,A]`$, with zero attained by exact covers. For every $`x`$ the conclusion $`R_N\to A`$ holds if $`L/\log N\to\infty`$.

Step 2 [primitive wedge]. Apply (3)–(4) of THM_DOUBLE_APERTURE. Write $`u=Nx-d,\ v=d'-CN`$. Denote the region $`0<u\le L/k,\ 0<v<ku`$ by $`T_L`$. Since the difference in (4) there is $`(ku-v)/[N(k+1)(Q-X)]`$, we have

```math
R_N=\frac{2(1+O(\epsilon))}{(k+1)x(C-x)}\,
L^{-3}\sum_{T_L,\ (d,d')=1}(ku-v). \tag{1}
```

Each sum reads the translated integer grid in $`u,v`$ coordinates.

Step 3 [finite primes]. Removing simultaneous divisibility by all primes up to fixed $`P`$ gives a normalized weighted sum tending to

```math
\prod_{p\le P}(1-p^{-2})\int_{0}^{1/k}\int_0^{ks}(ks-t)\,dt\,ds
  =\frac1{6k}\prod_{p\le P}(1-p^{-2}).
```

Indeed use the ordinary scaled Riemann sum on each remaining residue class of this fixed modulus, uniformly in translations. Larger primes can only decrease the sum. Hence $`\limsup R_N\le A`$. Primes $`P<p\le H L`$ for fixed $`H`$ remove $`O_H(1/P)`$ in normalized sum since each costs $`O((L/p+1)^2/L^2)`$.

Step 4 [rational center or wide window]. For $`x=a/b`$ rational, every common divisor divides the strictly positive integer

```math
a d'-(b(k+1)-ka)d = a v + (b(k+1)-ka)u\ll_{a,b,k}L.
```

Thus Steps 2–3 suffice. For arbitrary $`x`$, fix $`d`$ and count primes $`p>L`$ dividing it. There are at most $`\log(CN)/\log L`$, each giving at most two partners $`d'`$. Hence if $`L/\log N\to\infty`$ the normalized contribution vanishes as well.

Step 5 [irrational center]. Prescribe a large integer $`L`$. Writing $`B=\lfloor Nx\rfloor`$, the candidate pairs in (1) all have

```math
d=B-a,\qquad d'=(k+1)N-k B+b,\qquad
0\le a\le L,\quad -2k\le b\le k L.
```

For each possible $`(a,b)`$ choose a separate prime $`p>k+1`$. Prescribe

```math
B\equiv a,\qquad N\equiv (ka-b)/(k+1)\pmod p.
```

The Chinese remainder theorem fixes both classes modulo the product $`M`$. With $`N`$ in its assigned progression, the fractional parts of $`Nx/M`$ are dense because $`x`$ is irrational. Thus arbitrarily large $`N`$ also realize the assigned value of $`\lfloor Nx\rfloor\bmod M`$. Choose $`N>L^4`$. Every candidate pair now has a common prime, so the exact identity yields $`p_N=0`$. The missed set is open, hence empty.

Step 6 [all intermediate limits]. For the same $`N`$ let the integer width vary from $`L`$ to $`\lfloor\sqrt N\rfloor`$. At the upper end $`R_N\to A`$ by Step 4. At every width $`s`$ in this range, increasing it by one introduces at most one additional $`d`$ and $`O(s)`$ partners, contributing $`O(1/s)`$ in (1). The previous normalized sum is bounded and replacing $`s^{-3}`$ by $`(s+1)^{-3}`$ also changes it by $`O(1/s)`$. The errors are uniform as $`\epsilon\le1/\sqrt N`$. Thus adjacent values of $`R_N`$ have difference tending to zero. Take the first crossing of each prescribed intermediate value.

Step 7 [checks]. The moving_windows oracle verifies 328 simultaneous congruence obstructions, 11,688 determinant bounds and 600 changes of width. Exact time probabilities are checked in chain_endpoint in THM_DOUBLE_APERTURE.
