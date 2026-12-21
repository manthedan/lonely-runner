# Linear forms and subsets of cyclic fibers

[Main results and proof index](README.md)

## 1. Nonparallel forms

Let $`B_N`$ be any bounded finite grid expression from [Uniformity §1](uniform.md#1-random-translates) on $`G=\mathbb T_m^d`$. Write $`F_N=B_N-\mathbb E B_N`$. Let $`u_1,\ldots,u_l`$ be integral rows of a common length $`s`$, where $`l\ge2`$ is fixed and $`s`$ may vary. Write $`u x=\sum_j u_j x_j`$ for $`x\in G^s`$, using the entries of the row. If $`u_1`$ is nonzero and not proportional to any of the other nonzero rows, then

```math
\mathbb E_{x\in G^s}
F_N(u_1 x)\prod_{i=2}^l f_{i,N}(u_i x)=o(1) \tag{8}
```

uniformly over all these rows and all functions on $`G`$ of modulus at most one at the remaining positions. The other rows can be proportional to one another. Constant shifts in all arguments are allowed.

For each $`i\ge2`$ take an integral column $`v_i`$ with $`u_i v_i=0`$ and $`u_1 v_i\ne0`$. Translate $`x`$ by $`v_i h`$, averaging over $`h\in G`$. Cauchy–Schwarz in $`x`$ and all previous draws removes all copies of $`f_{i,N}`$, since they are unchanged by this translation. Expand the square using two independent copies of $`h`$ with the second product conjugated. Apply this operation successively for $`i=2,\ldots,l`$.

Only $`F_N`$ remains. The two shifts in its argument at each stage are independent uniform on $`G`$, since multiplication by $`u_1 v_i`$ is onto. Absorb the sum of the first shifts into the uniform $`u_1 x`$, leaving the independent differences as increments. This bounds the absolute value in (8) by $`\|F_N\|_{U^{l-1}(G)}`$, which tends to zero by [uniformity (6)](uniform.md#3-gowers-norms).

## 2. Polynomial phases on a cyclic fiber

Take $`m=d=1`$ for the underlying grid expressions and $`D=D_N\to\infty`$. Suppose their steps $`g_i`$ obey

```math
D/\gcd(D,g_i)\longrightarrow\infty.
```

Put $`f_x(n)=B_N(x+n/D)-\mathbb E B_N`$ on $`\mathbb Z/D\mathbb Z`$. Write $`e(t)=\exp(2\pi i t)`$. For every fixed nonnegative integer $`b`$,

```math
\mathbb E_{x\in\mathbb T}
  \sup_{\substack{P\in\mathbb Z[n]\\ \deg P\le b}}
  \left|\mathbb E_{n\bmod D} f_x(n)e(P(n)/D)\right|
  \longrightarrow0. \tag{9}
```

Indeed, a phase of degree at most $`b`$ has alternating product one on every cube of dimension $`b+1`$ by finite differencing. Multiplication by it preserves the corresponding Gowers quantity. For any bounded function the absolute mean is at most its $`U^r`$ quantity for every $`r\ge1`$. This follows by starting with $`U^1`$ and using Cauchy–Schwarz in the earlier increments in the squared-mean formula to pass to each higher dimension. Thus the supremum in (9) is at most $`\|f_x\|_{U^{b+1}}`$. Use (6) with the subgroup of order $`D`$ and Hölder.

## 3. Choosing the subset after seeing the fiber

Fix $`b,k`$ and $`\epsilon>0`$. Let $`S`$ range over all subsets of the cyclic group of size at least $`\epsilon D`$ cut out by a Boolean combination of at most $`k`$ conditions

```math
P(n)/D\bmod 1\in I,
```

with $`P`$ as in (9) and $`I`$ an arbitrary arc of the circle, allowing points and any endpoint convention. Then

```math
\mathbb E_x\sup_S
  \left|\frac1{|S|}\sum_{n\in S} f_x(n)\right|
  \longrightarrow0. \tag{10}
```

In particular all arithmetic progressions of distinct residues of such lengths are allowed simultaneously. Indeed write them $`a+j s`$ with $`0\le j<L\le D/g`$ and $`g=\gcd(s,D)`$. Require $`n=a\bmod g`$ and put $`c`$ inverse to $`s/g`$ modulo $`D/g`$. The second condition

```math
c(n-a)/D\bmod 1\in[0,Lg/D)
```

then selects exactly the required progression.

We prove the approximation needed for (10). For each fixed $`b`$ and accuracy $`\eta>0`$, every one of the arc indicators can be approximated in normalized mean absolute error $`\eta`$ by a polynomial in $`e(P(n)/D)`$ and its conjugate. Its frequencies and absolute coefficient sum are bounded in terms of $`b,\eta`$, and its values on the group lie in $`[0,1]`$.

Otherwise take a failing sequence and extract so that every nonconstant coefficient of $`P/D`$ has reduced denominator either fixed or tending to infinity. If all are fixed, finite Fourier inversion on the corresponding cyclic subgroup translated by the constant term gives an exact representation with bounded frequencies and coefficient sum. Otherwise let $`r`$ be the greatest degree with denominator tending to infinity, call that denominator $`q`$, and let $`M`$ be a common multiple of the higher denominators dividing $`D`$, fixed on the subsequence. One can use their least common multiple, or one if the list is empty.

In each residue class $`n=a+M j`$ the higher terms are constant modulo one. At each fixed nonzero Fourier frequency $`l`$, the remaining phase in $`j`$ has degree $`r`$ with leading coefficient of denominator $`q'=q/\gcd(q,lM^r)\to\infty`$. Also $`q'\mid D/M`$. The absolute character average over $`j\bmod D/M`$, raised to $`2^{r-1}`$, is at most

```math
\Pr\big(q'\mid r!\,h_1\cdots h_{r-1}\big)
```

for independent uniform increments modulo $`D/M`$. Indeed repeatedly square the mean, average the difference phase, and use Cauchy–Schwarz in the earlier increments. The last linear average vanishes unless the displayed divisibility holds. For $`r=1`$ the probability is eventually zero. For $`r>1`$ factor $`q'/\gcd(q',r!)`$ into $`r-1`$ ordered positive integers as possible divisors of the corresponding increments. There are at most $`\tau(q')^{r-1}=q'^{o(1)}`$ such choices by the divisor bound, each costing at most $`r!/q'`$.

Thus the phases become uniformly distributed on the circle, by trigonometric approximation. Extracting the starting points and lengths of the arcs, their indicators converge outside the limiting endpoints. Approximate the limiting indicator in mean by a fixed continuous function between zero and one and then by its Fejér means. The approximation works along this subsequence as well, by removing small fixed neighborhoods of the endpoints first. This contradicts failure at fixed accuracy and proves the uniform assertion.

For the Boolean combinations expand in disjoint truth assignments and use these approximations on each literal. This gives error $`O_k(\eta)`$ in normalized mean absolute value. Every resulting product is a bounded linear combination of phases with integral polynomial of degree at most $`b`$ and denominator $`D`$, with bounds allowed to depend on $`\eta,b,k`$. Apply (9), divide by the density bound $`\epsilon`$ and then send $`\eta`$ to zero. This proves (10).
