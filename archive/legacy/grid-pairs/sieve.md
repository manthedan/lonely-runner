# A linear-form divisor bound on nonzero rows

[Results and proof index](README.md)

A narrow divisor window restricts which subsets of the primes of a linear form can occur. This chapter bounds the average number of such choices over a rectangular box with its central row removed.

Use the bins of [Random divisor logarithms](entropy.md), with $`U=\eta\log N`$ for a fixed small $`\eta>0`$. Thus every prime used is at most $`X=N^\eta`$. For an integer $`y\ne0`$, write $`d(y)`$ for the full part of $`|y|`$ supported on $`\mathcal P`$. Permit only patterns $`d=d_1 d_2^2`$ as in that chapter's §2, with the profile (1) there and $`B=B_0+2\omega(d_2)`$. Also require $`d\le N^\zeta`$ for fixed $`\zeta>0`$. Assign the score

```math
G(y)=2^{\omega(d_1)}\mathcal C(d_1)
```

at permitted $`y`$ and zero otherwise, including $`y=0`$. Thus $`G(-y)=G(y)`$. All fixed profile parameters, $`\eta,\zeta`$ can enter implicit constants.

## Claim

Let $`\alpha,\beta`$ be coprime integers with $`\alpha\ne0`$, and $`M\ge N^{10\zeta}`$, $`K\ge1`$ real. If $`\eta\le\zeta/100`$, then

```math
\sum_{\substack{|n|\le M\\0<|k|\le K}}
G(\alpha n+\beta k)
  \ll M K\prod_{\substack{p\in\mathcal P,\ p\mid\alpha\\p>K}}
(1-1/p)^{-1}. \tag{1}
```

The product on the right accounts for missed sieve conditions. [The remaining range §4](middle.md) bounds it using the arithmetic of the shortest lattice direction. There is no coprimality condition on $`n,k`$.

### A one-dimensional upper sieve

For a set of primes $`\mathcal R`$ through $`Z`$ and one forbidden residue modulo each, the number of integers in an interval of length $`L\ge1`$ avoiding them is

```math
\ll L\prod_{p\in\mathcal R}(1-1/p)
  \qquad(Z\le L^{1/50}). \tag{2}
```

To verify this, index by squarefree products $`d\le L^{1/8}`$ of primes of $`\mathcal R`$ and put $`H=\sum_d1/\varphi(d)`$. This is at least a constant times $`\prod_{p\in\mathcal R}(1-1/p)^{-1}`$. Indeed in the full normalized product the probability of including $`p`$ is $`1/p`$, so the expected log of the product is at most $`\log Z+O(1)`$ by [the prime estimates](entropy.md). Since $`\log Z\le(\log L)/50`$, Markov's inequality leaves a fixed fraction of the weight at products through $`L^{1/8}`$ for all large $`L`$. Bounded $`L`$ are covered by increasing the absolute constant.

For weights $`\lambda_d`$ with $`\lambda_1=1`$ square the sum of weights over products whose forbidden conditions all hold. This majorizes the sifted indicator. Summing and using the Chinese remainder theorem costs at most

```math
L\sum_{d,e}\frac{\lambda_d\lambda_e}{[d,e]}
  +O\left(\left(\sum_d|\lambda_d|\right)^2\right).
```

Using $`1/[d,e]=\sum_{r\mid d,\ r\mid e}\varphi(r)/(de)`$ gives the quadratic form $`\sum_r\varphi(r)y_r^2`$ with $`y_r=\sum_{r\mid d}\lambda_d/d`$. The indexing set is closed under divisors. Prescribe $`y_r`$ and recover the weights by Möbius inversion,

```math
y_r=\frac{\mu(r)}{\varphi(r)H},\qquad
\lambda_d=d\sum_{d\mid r}\mu(r/d)y_r.
```

Then $`\lambda_1=1`$, $`|\lambda_d|\le d`$ and the quadratic form is $`1/H`$. The error is $`O(L^{1/2})`$, absorbed by the upper bound since $`H\ll\log(2L)`$. This proves (2). For primes extending to $`L^C`$ with fixed $`C`$, the same result holds with a constant depending on $`C`$, by discarding primes above $`L^{1/50}`$ and using Mertens on the removed product. We use this extension only for $`L\ge2`$.

### Primes meeting the coefficient

Let $`\mathcal A=\{p\in\mathcal P:p\mid\alpha\}`$ and $`\mathcal B=\mathcal P\setminus\mathcal A`$. For each permitted pattern $`d`$ write

```math
t=(d,|\alpha|),\qquad b=d/t.
```

An integer with pattern $`d`$ forces

```math
t\mid k,\qquad p\nmid k
  \quad(p\in\mathcal A,\ p\nmid d).
```

Indeed $`\beta`$ is a unit at each prime in $`\mathcal A`$. Given $`k`$ divisible by $`t`$, the divisibility by $`d`$ specifies a single residue of $`n`$ modulo $`b`$ after division by $`t`$, since $`(\alpha/t,b)=1`$. For each $`p\in\mathcal B`$ not dividing $`d`$, avoid the single forbidden residue in this progression. Since $`M/b\ge N^{9\zeta}`$ and $`N^\eta\le(M/b)^{1/50}`$, (2) gives at most

```math
\ll (M/b)\prod_{p\in\mathcal B,\ p\nmid d}(1-1/p) \tag{3}
```

possibilities. We may ignore exact valuation requirements other than the ones just used.

It suffices to consider positive $`k`$ by symmetry. Then $`t\le K`$ and all primes of $`\mathcal A`$ in $`d`$ are at most $`K`$. If $`t\le\sqrt K`$, then $`K\le (K/t)^2`$. Apply (2) and its extension to $`k/t\le K/t`$ for the primes of $`\mathcal A`$ at most $`K`$ not dividing $`d`$. The number of possibilities is

```math
\ll (K/t)\prod_{\substack{p\in\mathcal A,\ p\le K\\
p\nmid d}}(1-1/p). \tag{4}
```

For bounded $`K`$ the same bound is trivial. Multiplying (3) and (4) gives $`MK/d`$ times the product over $`\mathcal P`$ excluding the primes of $`d`$ and those in $`\mathcal A`$ above $`K`$, up to a constant. These two excluded sets are disjoint. Multiply by the score and sum over the permitted patterns. This gives (1) by [Random divisor logarithms (7)](entropy.md). The omitted sieve primes are exactly those contributing the product on the right of (1).

### Large $`t`$ and a removed prime

It remains to handle $`\sqrt K<t\le K`$, so $`K\ge2`$. As the pattern exponents are at most two,

```math
1\le \frac{4}{\log K}\sum_{p\mid t}\log p.
```

Mark such a $`p`$ and remove its entire power from $`d`$, obtaining $`d^*=d/p^\nu`$ with $`\nu=1`$ or $`2`$. Define $`t^*,b^*`$ correspondingly. Then $`p\in\mathcal A`$ and $`p\le K`$. The product in (3) is unchanged and $`1/b\le1/b^*`$. The old score is at most twice the score for the remaining digits, since conditioning on one fair bit bounds the original maximum interval probability by that after removing the bit. Use $`B_0+3`$ in the profile for the new pattern. Deleting a single prime of exponent one changes each prefix count by at most one, while deleting a repeated prime reduces the allowed $`2\omega(d_2)`$ term by two.

Remove the full $`p`$-power in $`k`$, writing $`k=t^* p^j h`$ with $`j\ge1`$ and $`p\nmid h`$, since $`p\nmid t^*`$. The necessary remaining condition on $`h`$ is

```math
(h,\prod_{\substack{l\in\mathcal A,\ l\le K\\l\nmid d^*}}l)=1.
```

This includes the removed prime by construction. For fixed $`d^*,h,p,j,\nu`$ the original $`d,k`$ are determined. At fixed $`d^*,h`$ retain only $`p^j\le K/(t^* h)`$ when summing $`p,j`$. The prime estimate $`\sum_{p\le R}\log p\ll R`$ gives $`\sum_{p^j\le R}\log p\ll R`$ by bounding the higher powers by $`O(\sqrt R\log(2R))`$. Thus the sum of the marked weights over these choices, including both possibilities for $`\nu`$, is at most

```math
\ll K/(t^* h\log K).
```

Finally the harmonic sum of the allowed $`h\le K`$ is at most

```math
\prod_{\substack{l\le K\ {\mathrm{prime}}\\
l\notin\mathcal A\ {\mathrm{or}}\ l\mid d^*}}
(1-1/l)^{-1}
  \ll \log K\prod_{\substack{l\in\mathcal A,\ l\le K\\
l\nmid d^*}}(1-1/l).
```

Thus we recover (4) for the remaining pattern. Together with (3) and [Random divisor logarithms (7)](entropy.md) at the enlarged fixed slack this proves (1).

The proof needs $`k\ne0`$ in the final summation, and gives no estimate on the single omitted row.
