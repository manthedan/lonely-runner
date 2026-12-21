# A projective moment on a plane lattice

## 1. Estimate

Let $`P\ge2`$ be real. For each prime $`P\le p\le2P`$ take a complex function $`f_p`$ on $`\mathbb F_p^2`$, extended to $`\mathbb Z^2`$ by reduction. Suppose

```math
\begin{gathered}
|f_p|\le1,\qquad f_p(0)=0,\qquad
f_p(a x)=f_p(x)\quad(a\in\mathbb F_p^\times),\\
\sum_{x\in\mathbb F_p^2}f_p(x)=0,\qquad
F(x)=P^{-1}\sum_{P\le p\le2P} f_p(x).
\end{gathered} \tag{1}
```

Any unused prime can have zero function. Write $`\|\cdot\|_2`$ for the Euclidean norm on the plane. Let $`T`$ be any invertible real two by two matrix,

```math
W=|\det T|^{-1}, \qquad G_T(x)=e^{-\pi\|T x\|_2^2}.
```

Choose $`v\in\mathbb Z^2\setminus\{0\}`$ minimizing $`\|Tv\|_2`$, and put $`\ell=\mathbb R v`$.

**Theorem 1.** For every fixed positive integer $`k`$,

```math
M_k(T):=\sum_{x\in\mathbb Z^2\setminus\ell}
G_T(x)|F(x)|^{2k}
  \ll_k \frac{W}{P^k}+P\sqrt W. \tag{2}
```

The constant is uniform in the shape. By Gaussian domination this also applies to points in the centered parallelogram $`\|T x\|_\infty\le1`$ off the same line. We exclude the line because, with $`T`$ of determinant one and arbitrarily small $`\|Tv\|_2`$, arbitrarily many points on that line can have the same nonzero test value. For instance take the functions supported with values $`1,-1`$ on two directions, one the direction of $`v`$, and zero on all other directions and at the origin. Use multiples with factor coprime to all the primes.

For $`k=0`$ we use $`M_0(T)\ll W`$, interpreting the zero power as one. Indeed a centered ellipse $`\|Tx\|_2\le R`$ containing any integral point off $`\ell`$ also contains $`\pm v`$ and spans the plane. Its area is $`\pi R^2 W`$. Triangulating the hull using all integral points in it gives at least the number of points minus two triangles each of area at least $`1/2`$. The bound follows by summing over dyadic radii $`R\ge1`$ with Gaussian decay.

## 2. A product of distinct prime tests

Take any $`2k`$ distinct primes in the range, a factor $`g_p`$ equal to $`f_p`$ or its conjugate at each, and write

```math
q=\prod p,\qquad g(x)=\prod g_p(x).
```

For $`\xi=(\xi_1,\xi_2)`$ put $`\xi^\perp=(-\xi_2,\xi_1)`$. The finite normalized Fourier transform with negative phase satisfies

```math
\frac1{p^2}\sum_{x\bmod p}g_p(x)e^{-2\pi i \xi\cdot x/p}
  =\frac1p\,g_p(\xi^\perp).
```

At zero this is (1). Elsewhere the additive character summed over the nonzero elements of a direction gives $`p-1`$ on $`\mathbb F_p\xi^\perp`$ and $`-1`$ on all other directions. The values of $`g_p`$ on directions sum to zero. This proves the formula. By the Chinese remainder theorem the corresponding identity holds with $`q,g`$, since the frequency in each factor is changed only by a unit.

The Fourier transform of $`G_T`$ is $`W G_{T^{-\mathsf T}}`$, where $`-\mathsf T`$ denotes inverse transpose. Apply Poisson summation in residue classes modulo $`q`$ and use

```math
\|T^{-\mathsf T}\xi\|_2 = W\|T\xi^\perp\|_2.
```

Changing the index by the rotation gives the exact identity

```math
\sum_{x\in\mathbb Z^2} G_T(x)g(x)
  =\frac Wq\sum_{x\in\mathbb Z^2}G_{(W/q)T}(x)g(x). \tag{3}
```

The same identity over $`\mathbb Z^2\setminus\ell`$ holds with additive error $`O_k(1+W/q)`$. Indeed $`v`$ is primitive and on $`n v`$ the weight is $`g(v)1_{(n,q)=1}`$. For $`L>0`$,

```math
\sum_{(n,q)=1} e^{-\pi n^2/L^2}
  =L\,\varphi(q)/q+O_k(1).
```

Use inclusion-exclusion on the $`2k`$ primes and compare each sum to its integral by monotonicity on each half-line. Taking $`L=\|Tv\|_2^{-1}`$ on the first side and $`Lq/W`$ on the second, the main terms on this line agree after the prefactor.

## 3. Recursion

We prove (2) by induction. Suppose $`W\le P^{2k}`$. The trivial bound $`|F|\le2`$ gives $`M_k(T)\le4M_{k-1}(T)`$. The induction bound and $`W/P^{k-1}\le P\sqrt W`$ suffice, also for $`k=1`$ by the estimate on $`M_0`$.

Now take $`W>P^{2k}`$. Expand $`|F|^{2k}`$ into ordered prime tuples with the last $`k`$ factors conjugated. For use in both sums, put

```math
F_\tau(x)=P^{-1}\sum_p (p/P)^{i\tau} f_p(x)
  \qquad(\tau\in\mathbb R).
```

When each of the $`2k`$ factors is multiplied by $`(p/P)^{i\tau}`$ **after** any conjugation, the unrestricted sum with prefactor $`P^{-2k}`$ is
$`F_\tau^k\overline{F_{-\tau}}^{\,k}`$. Its contribution from tuples with a repeated prime has absolute value at most

```math
C_k\left(P^{-k}
  +P^{-1}(|F_\tau|^{2k-2}+|F_{-\tau}|^{2k-2})\right).
\tag{4}
```

Use inclusion-exclusion on equalities of positions. With $`a\le2k-2`$ singleton blocks there are at most $`(2k-a)/2`$ further blocks, each giving $`O(P)`$ by absolute values. Use the bound $`P^{-k+a/2}\max(|F_\tau|,|F_{-\tau}|)^a`$ and split at maximum $`P^{-1/2}`$. This proves (4).

At $`\tau=0`$, summing (4) against $`G_T`$ off the line costs

```math
\ll_k W/P^k+P^{-1} M_{k-1}(T)
```

as required.

Use (3) off the line for the remaining distinct tuples. The summed normalized error is $`O_k(1+W/P^{2k})`$. To estimate the new sum put $`T'=(W/P^{2k})T`$. For $`t=\log(q/P^{2k})`$ the weight after removing $`W/P^{2k}`$ is

```math
e^{-t}G_{e^{-t}T'}(x).
```

Multiply by a fixed smooth cutoff in $`t`$ equal to one on $`[0,2k\log2]`$ and zero outside $`[-1,2k\log2+1]`$. Fourier inversion writes the result as the integral of $`b_x(\tau)e^{i\tau t}`$, with

```math
|b_x(\tau)|\ll_k
(1+\tau^2)^{-1}G_{c_k T'}(x)
```

for some fixed $`c_k>0`$. This follows by up to two integrations by parts and Gaussian decay of the differentiated weights. The factor $`e^{i\tau t}`$ is exactly the product of the $`2k`$ twists above.

By the unrestricted formula and (4), the normalized sum over distinct tuples at fixed $`x,\tau`$ with these twists is bounded by

```math
C_k\left(P^{-k}+|F_\tau(x)|^{2k-2}
  +|F_{-\tau}(x)|^{2k-2}\right)
```

using $`|F_{\pm\tau}|\le2`$. The matrix $`c_k T'`$ has the same shortest line and parameter $`W'=c_k^{-2}P^{4k}/W`$. The tests defining $`F_{\pm\tau}`$ still satisfy (1). Sum and integrate by the preceding bounds and induction, at total cost

```math
\ll_k \frac W{P^{2k}}
  \left(\frac{W'}{P^{k-1}}+P\sqrt{W'}\right)
  \ll_k P^{k+1}+P\sqrt W
  \ll_k P\sqrt W.
```

This completes the induction.
