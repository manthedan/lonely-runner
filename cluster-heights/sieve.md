# A product estimate for directional tests

[Main results and proof index](README.md)

## 1. The planar estimate at prime powers

Use the [projective line](../projective-composite/identities.md#1-finite-lines) $`\mathcal P_d`$ on pairs primitive modulo $`d`$, with counting measure. A function on this line is primitive when its sum on each reduction fiber to $`\mathcal P_{d/p}`$ is zero for every $`p\mid d`$. Put $`C_\eta>6/\eta`$ for $`0<\eta<1`$. The [rough planar estimate](../rough-planes/README.md#1-results), Theorem 2, also holds with arbitrary powers of the allowed primes. Specifically let $`d\in[D,2D)`$ have all prime factors exceeding $`(\log(3D))^{C_\eta}`$. For primitive functions $`f_d`$ and a centered parallelogram of area $`W`$,

```math
\sum_{x}^{*}\left|\sum_d f_d(x)\right|^2
  \ll_\eta D^\eta(D+W/D)\sum_d\|f_d\|_2^2. \tag{5}
```

The star ranges over primitive integer vectors in the parallelogram and evaluation uses the corresponding direction. Use a containing ellipse of comparable area for the radial formulation.

Here are the changes to the [proof of the planar estimate](../rough-planes/planar.md). Take its supremum also over the nonsquarefree moduli in the same rough range, with the prime threshold set using its common upper bound $`R_0`$ as there. At its (4), fix a class modulo $`g`$ and use the corresponding lattice basis map of determinant $`g`$. The restricted test of modulus $`d/g`$ on the new vectors is the [local substitution](../theta-sieve/README.md#3-restricting-the-moduli) used for arbitrary moduli in the differentiated Gaussian argument. We need also its counting norm.

At $`p^a\Vert g,\ p^b\Vert d`$ with $`0<a\le b`$, choose local output coordinates sending the fixed class at $`p^a`$ to $`(1,0)`$. After an invertible change of input coordinates the substitution is $`(v,w)\mapsto(v,p^a w)`$. For $`a=b`$ simply use the fixed class. Otherwise take zero on directions with $`p\mid v`$. The remaining directions modulo $`p^{b-a}`$ are $`(1,z)`$ and correspond bijectively to $`(1,p^a z)`$ in the required fiber modulo $`p^b`$. This preserves the zero sums on last lifts, including when $`b-a=1`$. At primes outside $`g`$ the map is invertible. In particular, summing the squared norms of the restricted tests over all classes modulo $`g`$ counts each original value exactly once, proving the same (4).

The restrictions and errors in [§2 there](../rough-planes/planar.md#2-discarding-the-restrictions) are still indexed by squarefree divisors. They come from Möbius inversion on the common divisor of two moduli and on the multiplier along a ray. The products bounding the error at (7) range over distinct primes, so the same estimates hold, using $`\sum_{g\mid d}`$ over squarefree $`g`$. The [differentiated Gaussian identity](../theta-sieve/README.md#2-the-radial-weight) holds for any two coprime moduli including prime powers. Hence [§3](../rough-planes/planar.md#3-the-negative-dual-weight) still bounds the supremum. This proves (5).

## 2. Separating the prime factors

Use $`H=N`$ as the base for subpower comparisons. Consider a fixed number $`k`$ of factors. A setting $`s`$ in one factor has a modulus $`d_s`$ and a primitive test $`g_s`$ on it. In this paragraph give each setting its own test, allowing many settings with the same modulus. Assume

```math
d_s\asymp_*D,\qquad 1\le D\le N^{C_0},\qquad
\sum_s\|g_s\|_2^2\lesssim1. \tag{6}
```

Consider a designated set $`\mathcal T`$ of ordered tuples of settings, each with an output index $`u(\mathbf s)`$. Write

```math
F_u(x)=\sum_{\substack{\mathbf s\in\mathcal T\\u(\mathbf s)=u}}\prod_{j=1}^k g_{s_j}(x).
```

Fix a sufficiently small $`\eta>0`$. In each tuple suppose we can write $`d_{s_j}=a_j r_j`$ such that

* $`a_j\lesssim1`$, every $`r_j`$ has all primes larger than $`(\log N)^{2 C_\eta}`$, and the $`r_j`$ are pairwise coprime and coprime to every $`a_l`$.
* For each fixed $`u`$ and product $`\prod_j d_{s_j}`$ there are at most subpower many tuples with those data.

Then over the primitive vectors of the preceding parallelogram,

```math
\sum_x^*\sum_u |F_u(x)|^2
  \lesssim D^{k\eta}(D^k+W/D^k). \tag{7}
```

Indeed fix all $`a_j`$ and a direction modulo their product at subpower cost. Read all the tests at this fixed direction in their $`a_j`$ components. This leaves primitive tests at $`r_j`$, with squared counting norm at most the original one. The product is primitive at $`r=\prod_j r_j`$ and its squared norm is at most the product of the original squared norms.

Adding at fixed $`r,u`$ costs a subpower factor in the squared norms by the multiplicity assumption. The total squared norm summed over $`r,u`$ is thus $`\lesssim1`$ by (6). Extend the $`x`$-sum to all primitive vectors after freezing the direction. Apply (5) for each $`u`$ in dyadic ranges of $`r\asymp_* D^k`$, then sum, proving (7).

## 3. Short factors

We record two counts used in taking the tuples. Let $`J`$ have positive limiting exponent and let $`l\in[J,2J)`$. The following conditions hold after removing $`O(J N^{-c})`$ choices for some $`c>0`$ at each fixed $`\delta>0`$.

* The product of the full prime powers of $`l`$ with primes at most $`(\log N)^{2 C_\eta}`$ is at most $`N^\delta`$.
* The squarefull part, the product of full powers of exponents at least two, is at most $`N^\delta`$.

Indeed, for the first, sum over possible divisors of this type with weight $`(d/N^\delta)^\lambda`$, $`\lambda=1/(4C_\eta)`$. The number violating the bound is at most

```math
2J N^{-\delta\lambda}
\prod_{p\le (\log N)^{2 C_\eta}}(1-p^{-1+\lambda})^{-1}
  \le J N^{-\delta\lambda+o(1)},
```

since the logarithm of the product is $`O_\lambda(\sqrt{\log N})`$. For the second, a violation gives a square divisor with square root $`>N^{\delta/3}`$. Sum over its possible roots.

Among $`k`$ moduli of this size, tuples having any pair with gcd $`>N^\delta`$ number $`O_k(J^k N^{-\delta})`$, again by summing over divisors. Consequently, in a sum with $`\gtrsim1`$ magnitude and total absolute contribution $`\lesssim J^{-k}`$ per fixed tuple of moduli, all these deletions are permissible. Take $`\delta\downarrow0`$ sufficiently slowly. In the remaining tuples, put into $`a_j`$ the full powers at the small primes, at the repeated prime factors of $`l_j`$ and at the primes shared with any other $`l_i`$. These factors together are subpower by the three bounds. For a shared prime put its full power into the short factor in every occurrence. This gives the first condition of §2 for $`d_{s_j}=l_j`$, and also if each $`l_j`$ is multiplied by powers of a distinct large prime not dividing any other $`l_i`$. In the latter case leave the chosen prime, even with any original power of it, in $`r_j`$.
