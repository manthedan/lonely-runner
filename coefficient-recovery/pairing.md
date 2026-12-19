# Forcing a divisor on the difference

[Main results and proof index](README.md)

We prove [the coefficient theorem](README.md#1-the-weighted-setting). Suppose to the contrary that on a large family $`b`$ is specified by $`x,y,d`$, where $`d\mid |c|`$ and

```math
g=\alpha-[d]>0.
```

Use the original edge weights $`w`$. Recall $`X=x/G,\ Y=y/G,\ Z=z/G`$.

## 1. Preparing the two factors

We may assume $`d`$ prime to $`x`$. Indeed $`(c,x)`$ is subpower outside negligible weight by the cap at $`x,y`$, summing over divisors of $`x`$ larger than $`N^\epsilon`$ for fixed $`\epsilon>0`$. Also $`|c|/\operatorname{rad}(|c|)`$ is subpower, where the radical denotes the product of distinct prime factors. For this, exclude divisibility of $`c`$ by $`m^2`$ for any $`m>N^\epsilon`$ by the same cap and summation. Then the largest square divisor is at most $`N^{2\epsilon}`$ and dominates this quotient by comparison of prime exponents. Send $`\epsilon`$ to zero slowly. The part of $`d`$ supported on primes of $`x`$ is bounded by the product of the two subpower quantities. Removing it leaves the same exponent and preserves specification of $`b`$ since one can list the removed factor.

Write $`|c|=d s`$. We can now take $`s`$ specified by $`x,z`$ on a further large restriction. Indeed [the first path crossing](../prime-threshold/paths.md#3-the-interval-missed-by-every-even-path) applies with $`\rho=g`$. The left residual exponent there is zero because $`b`$ is specified. Thus the sum of the two nonnegative residual exponents is zero and a divisor of $`s`$ of full exponent is specified by $`x,z`$. The remaining factor has subpower size.

Choose fixed signs and, after multiplying equations by $`-1`$ if necessary, take $`c>0`$. Fix $`s`$ as a function of $`x,z`$ and $`b,G`$ as functions of $`x,y,d`$ on a further large family. We retain $`(s,x)=N^{o(1)}`$.

## 2. Ordered pairs

Pair edges at each setting $`x,y,d`$, using weight $`d w_1 w_2`$ on ordered pairs. This gives total weight $`N^{2-o(1)}`$, by Cauchy–Schwarz since $`\sum 1/d\le N^{2+o(1)}`$ over the settings. Each marginal weight is at most a subpower times the original weight by the cap at $`x,y`$ with divisor $`d`$.

Write $`z,u`$ for the two third labels, $`Z=z/G,\ U=u/G`$, and $`h,s`$ for $`c_1/d,c_2/d`$. Subtracting the equations gives

```math
kX+hZ=sU,\qquad k=(a_1-a_2)/d\in\mathbb Z,\qquad
|k|\le N^{g+o(1)}. \tag{3}
```

Integrality follows from $`(d,X)=1`$.

At each $`x,z`$ and every integer $`n\ge1`$, the paired weight at $`n\mid s`$ is at most $`N^{o(1)}/n`$. Indeed the first edge has total weight at most $`N^{o(1)}`$ there. For each fixed first edge use $`dn\mid c_2`$ in the cap at $`x,y`$, including the factor $`d`$ of the pairing. In particular any individual value of $`s`$ costs at most $`N^{-g+o(1)}`$. The same bound holds for any individual value of $`k`$, including zero. Indeed $`h`$ is fixed at $`x,z`$ and $`G\mid z`$ gives subpower choices. Now $`s`$ divides the nonzero integer $`kX+hZ`$ and has subpower choices.

## 3. Choosing an intermediate divisor

Take $`j=\lfloor1/g\rfloor+1`$. Since $`0<g\le1`$, we have $`j\ge2`$ and $`1<jg\le1+g`$. Choose

```math
0<\tau<g,\qquad 1<jg-\tau<\mu-1. \tag{4}
```

A large family of the pairs in §2 has $`k\ne0`$ and a prime divisor $`D`$ of $`|k|`$ with $`[D]=\tau`$.

Here are the details, following [the auxiliary-prime count](../prime-cells/determinants.md#1-pairing-with-an-auxiliary-prime). For each prime $`D\in[N^\tau,2N^\tau]`$ group original edges by $`x,y,d`$ and the residue of $`a`$ modulo $`dD`$. At fixed $`x,y,d`$ all $`a`$ are congruent modulo $`d`$ by (3), so at most $`D`$ groups are needed. Pairing inside each group gives weight at least $`N^{2-\tau-o(1)}`$ in total, again by Cauchy–Schwarz. All these pairs satisfy $`D\mid k`$. The pairs at $`k=0`$ have total at most $`N^{2-g+o(1)}`$ by §2, negligible for each prime. There are $`N^{\tau-o(1)}`$ primes in this interval by the prime number theorem. Each nonzero $`k`$ has only boundedly many such prime factors. Thus one may assign a single eligible $`D`$ per surviving pair on a large family.

## 4. The remaining hypotheses

Impose all further deletions **after** assigning the prime. The bound on individual $`k`$ in §2 gives $`[k]=g`$ after a negligible deletion by excluding $`0<|k|<N^{g-\epsilon}`$ and taking $`\epsilon\downarrow0`$ slowly. Consequently $`\log_N(z/M)`$ has limit zero. Otherwise $`u`$ is equally slow and $`x`$ is fast, so (3) gives a strictly smaller upper exponent on $`|k|`$. Thus $`[Z]=\mu`$.

By §2 we have a multiple bound $`N^{o(1)}/n`$ on nonzero $`k`$ at $`x,z`$ as well as on $`s`$. Exclude large gcds with $`Z`$ for both using the divisors of $`z`$. Likewise exclude a large $`(s,h)`$ using $`h`$ fixed at $`x,z`$. This gives $`(k,s)`$ subpower since it divides $`hZ`$. We already have $`(X,Z),(s,X),(h,x)`$ subpower. Finally $`(U,Z)`$ divides $`kX`$, so is subpower too. These exclusions each cost $`o(1)`$ relative weight by first using a fixed positive exponent for the gcd cutoff and then decreasing it sufficiently slowly.

All hypotheses of the [path lemma](walks.md#1-setting-and-assertion) now hold, including $`2g<\mu`$. Its conclusion contradicts (4). This proves the theorem.
