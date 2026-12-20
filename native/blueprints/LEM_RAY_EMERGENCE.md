# LEM_RAY_EMERGENCE

[LEM_RAY_EMERGENCE](../claims.jsonl) · AI-assisted proof for independent review.

1. **Step 1 [uses OBJ_RAY_APERTURE].** Let $`W\ge H\ge1`$, $`I\in\widehat{\mathbb Z}`$, and take arbitrary linear forms $`\ell_p:\mathbb F_p^2\to\mathbb F_p`$, possibly zero. Write $`a=\gcd(m,n)>0`$ for each nonzero integer pair. Uniformly, with a fixed absolute factor allowed in the cutoff $`a\le\sqrt W`$,

```math
\sum_{\substack{|m|\le W,\ |n|\le H,\ 0<a\le\sqrt W,\ a\mid I\\
\ell_p(m/a,n/a)\ne0\text{ for }p\mid I/a}}a\ \ll WH. \tag{1}
```

This estimates the contribution of small common divisors across all primitive directions together.
2. **Step 2 [uses 1].** Here is the interval sieve used below. On an interval of $`X\gg\sqrt W`$ consecutive integers avoid one prescribed residue at each prime of any set $`S`$ through $`W`$. The count is $`\ll X\prod_{p\in S}(1-1/p)`$. For large $`W`$ take $`D=W^{1/12}`$. Use squarefree $`d\le D`$ supported on $`S`$, and put

```math
f_d=\prod_{p\mid d}\frac{1-p1_{\text{prescribed at }p}}{p-1},
  \qquad V=\sum_d1/\varphi(d).
```

On the allowed points $`\sum_d f_d=V`$. The square sums to $`XV+O(D^4)`$ on the interval since $`\|f_d\|_\infty\le1`$, $`f_df_e`$ has period at most $`de`$, and its period mean is $`1_{d=e}/\varphi(d)`$. Also $`V\gg\prod_{p\in S}(1-1/p)^{-1}`$. Indeed primes above $`W^\xi`$ contribute a bounded factor for fixed $`\xi>0`$ by the dyadic prime bound of [Adelic Sieve](LEM_ADELIC_SIEVE.md), Step 2. In the probability proportional to the remaining Euler terms the expected $`\log d`$ is $`\sum_{p\in S,\ p\le W^\xi}\log(p)/p=O(\xi\log W)`$, so at least half the weight is through $`D`$ for sufficiently small fixed $`\xi`$. This proves the estimate.
3. **Step 3 [uses 1–2].** The row $`n=0`$ costs $`O(W)`$ directly. For $`n\ne0`$ form $`S=\{p\le W:p\mid I,\ \ell_p(1,0)\ne0\}`$. If $`p\mid I`$ and $`\ell_p(1,0)=0`$, necessarily $`\nu_p(a)=\min(\nu_p(n),\nu_p(I))`$ since otherwise $`p\mid I/a`$ and $`p\mid n/a`$. Thus at most $`\prod_{p\in S}(1+\nu_p(n))`$ choices of $`a`$ occur. For each, $`m/a`$ avoids one residue at every $`p\in S`$ not dividing $`n`$. Its weighted count by Step 2 is

```math
\ll W\prod_{p\in S}(1-1/p)\prod_{p\mid n,\ p\in S}(1-1/p)^{-1}.
```

The mean on $`1\le n\le H`$ of $`\prod_{p\mid n,\ p\in S}(1+\nu_p(n))/(1-1/p)`$ is at most $`\prod_{p\in S}(1+1/p+O(1/p^2))`$. Expand each prime factor by its nonnegative successive increments, using frequency $`\le1/d`$ for a simultaneous divisor $`d`$. This proves (1).
4. **Step 4 [uses 1–3].** Suppose additionally $`d\perp I`$, $`d\ll W^2`$, and a nonzero linear form $`u_p`$ at each $`p\mid d`$ must satisfy $`u_p(m/a,n/a)\ne0`$. Assume that $`\prod_{p\mid d,\ u_p(1,0)=0}p\ll H`$. For $`n\ne0`$ the bound in (1) improves by $`\varphi(d)/d`$. Indeed, since $`a\perp d`$, primes of the last product $`D`$ require $`n`$ coprime to $`D`$. The remaining primes of $`d`$ up to $`W`$ supply additional avoided residues on $`m/a`$; larger primes cost a bounded Euler factor.
5. **Step 5 [uses 4].** To average

```math
g(n)=1_{(n,D)=1}\prod_{p\mid n,\ p\in S}\frac{1+\nu_p(n)}{1-1/p},
```

use $`\sum_{n\le H}g(n)\ll H(\log H)^{-1}\prod_{p\le H}(1+g(p)/p+O(1/p^2))`$ for $`H\ge2`$. Indeed, weight by $`\log n`$ above $`\sqrt H`$. Separate exact prime powers using multiplicativity, with $`\sum_{p^j\le U}g(p^j)j\log p\ll U`$ by the dyadic prime bound and $`g(p^j)\le 2(j+1)`$. The remaining sum is at most $`H\sum_{m\le H}g(m)/m`$ before division by $`\tfrac12\log H`$ up to an absolute factor. Small $`n`$ cost $`\le\sqrt H\sum_{m\le H}g(m)/m`$. Compare the product to $`\prod_{p\le H}(1-1/p)^{-1}\ll\log H`$ by [Adelic Sieve](LEM_ADELIC_SIEVE.md), Step 3. This gives the Step 3 mean bound times $`\varphi(D)/D`$, since $`D\ll H`$, as required.
6. **Step 6 [uses 1].** Fix a compact set of determinant-one real frames $`B`$, and write $`(x_c,y_c)=Bc`$. Let $`\gamma`$ be a profinite primitive row, $`d\mid L`$ positive integers, $`(I,d)=1`$, $`E_c=(\gamma c,L)`$, $`1\le Y\le2r`$, and

```math
\Psi_{\neg L}(J)=\prod_{p\nmid L,\ p\mid J}(1-1/p),\qquad
Z(I)=\sum_{a\mid I}a^{-1/2}.
```

Then uniformly, up to a constant depending on the compact set,

```math
\sum_{a,c} a\,d\,\frac{E_c}{\varphi(E_c)}
\Psi_{\neg L}(I/a)
\ \ll rY\,(1+r^{-1/10} Z(I)), \tag{2}
```

where $`a\ge1`$, $`a\mid I`$, $`c`$ is primitive, $`d\mid E_c\le |y_c|`$, $`(E_c,I/a)=1`$, $`|x_{ac}|\le2r`$, $`|y_{ac}|\le Y`$. The right side is finite for Haar-a.e. $`I`$ since $`Z`$ has all finite moments. The Euler factor at any fixed positive integer moment is $`1+O(p^{-3/2})`$ in expectation, by independence and $`\Pr(p\mid I)=1/p`$.
7. **Step 7 [uses 6].** Expand

```math
\frac{E_c}{\varphi(E_c)}
  =\frac d{\varphi(d)}
\sum_{e\mid E_c,\ (e,d)=1}\frac{\mu^2(e)}{\varphi(e)}.
```

For fixed $`a>r^{1/5}`$ ignore the two restrictions involving $`I/a`$. Each $`de\le E_c\le Y/a`$ has exactly $`\varphi(de)`$ primitive residue classes of $`c`$ with $`de\mid\gamma c`$, by completing the row. Each class contributes $`O(rY/(a\,de)^2)`$ points by packing, since the box for $`c`$ has both side lengths $`\gg de`$. After the expansion the weighted bound summed over $`e`$ is $`\ll (rY/a)\sum_e1/e^2`$. Sum over these $`a\mid I`$ using $`1/a\le r^{-1/10}/\sqrt a`$.
8. **Step 8 [uses 1,4–7].** At $`a\le r^{1/5}`$ fix $`e`$ as above. In the lattice $`\{v:de\mid\gamma v\}`$ of index $`de`$ choose a basis reduced in the norm from the box $`|x_v|\le2r,\ |y_v|\le Y`$. Every such $`v`$ has coordinates $`|m|\le W`$, $`|n|\le H`$ where $`W\ge H\ge1`$, $`WH\asymp rY/(de)`$. Indeed after scaling the box to a square take a shortest vector and a reduced companion with angle bounded from zero. The larger length is $`O(1)`$ since $`de\le Y`$ and the lattice contains $`de\mathbb Z^2`$. The first basis vector $`v_1`$ has original length $`\ll r/W\ll H`$. Also $`a\ll\sqrt W`$.
9. **Step 9 [uses 8].** For $`v=ac`$ the coordinate gcd is exactly $`a`$, since $`c`$ belongs to this lattice and is primitive. In (1) use the restriction of $`\gamma`$ in this basis at every $`p\mid L`$ and independent uniform linear forms at other primes. The required nonvanishing for $`p\mid L`$ follows from $`(E_c,I/a)=1`$, and the probability elsewhere is exactly $`\Psi_{\neg L}(I/a)`$. For each $`p\mid d`$ take $`u_p`$ the complementary row to $`\gamma`$ in this basis. It is nonzero because the lattice reduces onto the full line modulo $`p`$ by CRT and primitivity of $`\gamma`$. It must be nonzero on $`c`$. Primes annihilating the first coordinate direction divide both entries of $`v_1`$, so their product is $`\ll H`$. Also $`d\le2r\ll W^2`$. Step 4 gives the bound $`O(WH\varphi(d)/d)`$ for the sum of $`a\Psi_{\neg L}(I/a)`$, including $`n=0`$ since that row costs $`O(r^{2/5})`$ while $`WH\gg r`$. Multiplying by $`d^2/(\varphi(d)\varphi(e))`$ gives $`O(rY/(e\varphi(e)))`$, summable over $`e`$. This proves (2).
