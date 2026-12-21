# A bound for hits involving at least two different centers

[Main results and proof index](README.md)

Let $`V`$ consist of $`n\le N`$ distinct positive integers of arbitrary size. For real $`T>2`$ and uniform time $`t`$ modulo one write

```math
X_T=\sum_{v\in V}\mathbf 1_{\|vt\|\le1/T},\qquad
Y_u=\#\{v\in V:\|vt\|\le1/T,\
\operatorname{round}(vt)/v\equiv u\bmod1\}.
```

Each hit has a unique center modulo one. All subpower losses below are uniform in the speeds. Constants may depend on the positive integer $`k`$ and the fixed polynomial cutoff $`A`$.

**Theorem 2.** For $`2\le k`$ and $`2<T\le N^A`$,

```math
\boxed{\displaystyle
  \mathbb E\left[X_T^k-\sum_u Y_u^k\right]
  \le N^{o(1)}
  \sum_{j=0}^{k-2}\frac{N^{k-j/(k-1)}}{T^{k-j}}.} \tag{6}
```

The integrand counts all ordered tuples with at least two different centers, including repeated labels. The right side is a sum in geometric progression. Relative to $`N^{k-1}/T`$ its largest term when $`T\ge N^{1/(k-1)}`$ is the last one, with relative factor $`N^{1/(k-1)}/T`$ before the subpower loss. For $`k=3,T=N`$ this bounds the whole contribution to the third moment away from a single common center by $`N^{1/2+o(1)}`$.

## 1. Multiplication by small integers

We use the following elementary estimate. Suppose $`b_h`$ are nonnegative weights on nonzero integers $`|h|\le N^{O(1)}`$, and

```math
r(x)=\sum_h\sum_{v\in V}
b_h\mathbf1_{hv=x}.
```

Here $`h`$ ranges over the multiplier support independently of $`v\in V`$. Then

```math
\sum_x r(x)^2\le N^{1+o(1)}\sum_h b_h^2. \tag{7}
```

For completeness take positive $`h`$, handling negative ones separately. Assign independent uniform unit complex phases to the finitely many relevant primes and extend completely multiplicatively to $`\chi`$. By orthogonality the left side is

```math
\mathbb E\left|\sum_h b_h\chi(h)\right|^2
  \left|\sum_{v\in V}\chi(v)\right|^2.
```

For any fixed integer $`s\ge2`$ the $`2s`$-th moment of the first sum is at most $`N^{o(1)}(\sum b_h^2)^s`$. Group by product and apply Cauchy in each group, of size $`N^{o(1)}`$ by the elementary divisor bound for polynomial arguments. The second sum has second moment $`n`$ and absolute value at most $`n`$, hence squared $`L^{2s/(s-1)}`$ norm at most $`N^{1+1/s}`$. Apply Hölder and take $`s`$ arbitrarily large. This argument allows all the speeds to exceed every fixed power of $`N`$.

## 2. Counting matrices of short relations

Let $`1\le j<k`$ and $`1\le H_1\le\cdots\le H_j\le N^{O(1)}`$ be integers. Put $`H=\prod_i H_i`$. Count the pairs of

```math
\mathbf v\in V^k,\qquad
B\in\mathbb Z^{j\times k},\quad
\operatorname{rank}B=j,\quad |B_{i\ell}|\le H_i,\qquad B\mathbf v=0.
```

**Matrix bound.** The number of pairs is

```math
\le N^{k-j+o(1)} H^{k-1}. \tag{8}
```

In particular tuples admitting such relations number at most the smaller of this bound and $`N^k`$.

Choose $`j-1`$ columns of $`B`$ forming an invertible minor on its first $`j-1`$ rows. Their number of possible positions costs only a constant. Denote these columns by $`C`$. They have a primitive integer normal $`a=(a_1,\ldots,a_j)`$ up to sign, with $`a_j\ne0`$. Use the signed cofactors and divide by their gcd. Write

```math
R=\max_i H_i|a_i|,\qquad H_j\le R\le (j-1)!\, H.
```

For $`j=1`$ use the empty choice of columns, $`a=1`$, $`R=H_1`$.

For fixed $`C`$ and a remaining column $`b`$ in the coefficient box, the number of choices yielding any specified projected value $`a\cdot b`$ is $`O_j(H/R)`$. Here is a proof. The lattice $`\Lambda=\{z\in\mathbb Z^j:a\cdot z=0\}`$, scaled by $`z_i\mapsto z_i/H_i`$, has covolume

```math
H^{-1}\left(\sum_i H_i^2 a_i^2\right)^{1/2}
  \ge R/H
```

in its span. Indeed complete a basis of $`\Lambda`$ by $`w`$ with $`a\cdot w=1`$, possible by primitivity. This gives an integer basis of $`\mathbb Z^j`$. The scaled full volume $`1/H`$ is the scaled base volume times the altitude $`1/(\sum_i H_i^2 a_i^2)^{1/2}`$.
After scaling, the $`j-1`$ columns in $`C`$ are independent in that hyperplane and each has norm at most $`\sqrt j`$. Thus every point of the span lies within bounded distance of the scaled lattice by rounding coefficients in this basis of the real span. The nearest-point cells have bounded diameter and volume equal to the covolume. The cells on a given translate around points of the scaled unit box lie in a bounded ball in that translate. Volume comparison proves the asserted multiplicity. For $`j=1`$ the assertion is immediate. In particular the number of possibilities for $`C`$ for this given normal is at most $`O_j((H/R)^{j-1})`$, by taking projected value zero.

Let $`s=k-j+1`$. Multiplying $`B\mathbf v=0`$ on the left by $`a`$ gives

```math
\sum_{\ell=1}^{s}(a\cdot b_\ell)v_\ell=0
```

over the remaining columns, relabeling. At least one coefficient is nonzero by rank, hence at least two since all speeds are nonzero. Choose two such positions, and fix all other remaining columns and corresponding speeds at cost $`O_k((NH)^{s-2})`$. The two nonzero terms must sum to a prescribed integer. For each term, the multiplier $`h=a\cdot b`$ has absolute value $`O_j(H)`$, with multiplicity $`b_h=O_j(H/R)`$ and $`\sum b_h=O_j(H)`$. By (7) and Cauchy the number of completions for the two terms is at most

```math
N^{1+o(1)}H^2/R.
```

The speeds corresponding to $`C`$ are determined by the invertible minor. Thus for each $`C`$ the total bound is $`N^{k-j+o(1)} H^{k-j+1}/R`$.

At $`R_0\le R<2R_0`$ there are $`O_j(R_0^j/H)`$ possible normals by the coordinate bounds, since $`2R_0>H_j\ge H_i`$ for all $`i`$. The contribution from this range is at most

```math
N^{k-j+o(1)}
  \frac{R_0^j}{H}
  \left(\frac{H}{R_0}\right)^{j-1}
  \frac{H^{k-j+1}}{R_0}
  = N^{k-j+o(1)}H^{k-1}.
```

Dyadic summation proves (8).

## 3. The frequency lattice of a tuple

Fix $`\mathbf v\in V^k`$. Suppose it gives at least one contribution away from a single common center. At such a time $`t`$, take $`m_i=\operatorname{round}(v_i t)`$ after choosing a common real lift. Then $`\mathbf m`$ is not proportional to $`\mathbf v`$, since proportionality would give one common center. Put

```math
U=\lfloor T/(2k)\rfloor,\qquad
S=\{a\in\mathbb Z^k:a\cdot\mathbf v=0,\ |a|_\infty\le U\}.
```

Every $`a\in S`$ satisfies $`|a\cdot\mathbf m|\le kU/T\le1/2`$, hence annihilates $`\mathbf m`$. Therefore the rank $`j`$ of $`S`$ is at most $`k-2`$. This rank restriction is imposed *before* majorizing any individual tuple contribution.

Write $`\lambda_1\le\cdots\le\lambda_j`$ for the successive minima, the smallest sup-norm cutoffs containing each indicated number of independent vectors. We have

```math
|S|\ll_k T^j/\prod_{i=1}^j\lambda_i.
```

To see this, first sort $`S`$ into at most $`2^k`$ classes modulo two. For $`r\ge1`$, each class modulo $`2^r`$ splits into at most $`2^{d_r}`$ classes modulo $`2^{r+1}`$, where $`d_r=\#\{i:\lambda_i\le2U/2^r\}`$. Indeed subtract one representative and divide the differences by $`2^r`$. The resulting vectors belong to $`S`$ at this smaller cutoff. Their rank over $`\mathbb F_2`$ is at most their rational rank, by minors. Multiplication over $`r`$ separates all points, with each $`i`$ contributing at most $`2U/\lambda_i`$. The assertion includes $`U=0`$ with the empty product.

For $`m=U+1`$, the Fejér kernel

```math
F_m(s)=m^{-1}\left|\sum_{b=0}^{m-1}e^{2\pi i b s}\right|^2
```

has Fourier coefficients bounded by one and supported in $`[-U,U]`$. On $`\|s\|\le1/T`$ it is $`\gg_k T`$, by the sine quotient when $`m\ge2`$ and the constant value otherwise. Indeed $`m/T\le1/k\le1/2`$ if $`m\ge2`$. Multiplying majorants at the $`k`$ speeds and integrating, the contribution of this fixed tuple is

```math
\ll_k |S|/T^k\ll_k\frac{1}{T^{k-j}\prod_i\lambda_i}.
```

We have upper bounded it by counting all hits of the tuple while retaining the rank restriction.

For $`j=0`$ this gives $`O_k(N^k/T^k)`$ over all tuples. Otherwise put $`\lambda_i\in(H_i/2,H_i]`$ with dyadic $`H_i`$ and $`H=\prod_i H_i`$. Independent relations with these bounds exist by successively extending a basis in order of length. By (8) and the trivial bound, each such range costs at most

```math
\frac{N^{o(1)}}{T^{k-j}}
\min\{N^k/H,\ N^{k-j}H^{k-2}\}
\ \le\ \frac{N^{k-j/(k-1)+o(1)}}{T^{k-j}}.
```

Compare the two bounds at $`H=N^{j/(k-1)}`$. Summing over the logarithmically many ranges for each minimum proves (6).
