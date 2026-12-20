# [BARRIER_HORIZONTAL_FLOW](../claims.jsonl) — clipping the two ends of each shear interval

AI-assisted proof for independent review.

1. **Step 1 [object].** Let $`K=\widehat{\mathbb Z}`$ with Haar probability and $`E`$ a bounded finite union of open intervals in $`(0,\infty)`$ with mass $`\sigma=|E|`$. Allow arbitrary measurable widths $`0\le b^\pm(x,I)\le1/x`$ on $`E\times K`$. For each positive integer $`k`$ let $`\rho_k`$ be the sum, with mass $`1/(k\zeta(2))`$ per summand, of the laws of

```math
(aR,cR+(k/a)S),\qquad a\mid k,\quad 0\le c<k/a,
```

   where $`(R,S)`$ is Haar on primitive pairs in $`K^2`$. Define

```math
\begin{aligned}
  \mathcal F_E(b)={}&2\sigma-\int_{E\times K}x(b^++b^-)\,dx\,dI\\
  &+\int_{E^2}\sum_{|x-y|<k<x+y}
    \int_{K^2}\left[b^+(x,I)+b^-(y,J)-\frac{x+y-k}{xy}\right]_+
    d\rho_k(I,J)\,dx\,dy.
\end{aligned}
```

   With $`b^\pm=\min(L,1/x)`$ the pair coefficient is $`\sigma_1(k)/(k\zeta(2))`$ where $`\sigma_1`$ sums divisors.

2. **Step 2 [claim, uses 1].** The conditions $`\mathcal F_E(b)\ge1`$ for all these widths imply only the sharp lower bound $`\sigma\ge1/2`$ on the mass. Necessity follows by taking zero widths. For every rational $`0<\epsilon\le1/4`$ we will give a rational window of mass $`1/2+\epsilon`$ meeting the conditions. This concerns the standalone inequalities. No assertion of coverage by these examples is made.

3. **Step 3 [uses 1].** Write $`\Psi(I)=\prod_{p\mid I}(1-1/p)`$. Both marginals of $`\rho_k`$ have Haar density

```math
w_k(I)=\sum_{a\mid k,\ a\mid I}\Psi(I/a).
```

   Indeed $`R`$ has density $`\zeta(2)\Psi`$ by conditioning prime by prime on primitivity, and scaling by $`a`$ supplies density factor $`a`$ on $`aK`$. The columns $`(a,0),(c,k/a)`$ represent the determinant-$`k`$ integral pairs up to left multiplication by $`\mathrm{SL}_2(\mathbb Z)`$, by reducing the first column and then shearing the second. Sending the columns to the second and the negative of the first permutes these classes. Haar primitivity is invariant under these left operations, proving equality of the marginals.

4. **Step 4 [uses 3].** For $`D=n!`$ one has $`w_D(I)\to\infty`$ for almost every $`I`$. Indeed $`\Psi(I)>0`$ almost surely by $`\mathbb E\sum_{p\mid I}1/p=\sum_p p^{-2}<\infty`$. Almost surely infinitely many primes divide $`I`$, since the probability that no prime beyond any fixed cutoff does so is zero by the Euler product and divergence of the harmonic sum. Every divisor of $`D`$ dividing $`I`$ contributes at least $`\Psi(I)`$.

5. **Step 5 [uses 2–4].** Put $`A=1/2+\epsilon/2`$, $`r=\epsilon/4`$, $`E=(0,A)\cup(D-r,D+r)`$ with $`D=n!`$ large. Call a mark good if $`2r w_D(I)\ge A`$, and let $`\beta`$ be the Haar probability of the remaining marks. Then $`\beta\to0`$.

6. **Step 6 [uses 1,5].** Keep just low-high pairs $`0<x<A`$, $`|y-D|<\min(x,r)`$ and $`k=D`$, and the reverse pairs. The strict determinant bounds hold and $`(x+y-D)/(xy)\le2/(D-r)`$. Discarding the widths at the high coordinate yields for each low sign the lower bound

```math
\int_0^A\int_K 2\min(x,r)\,w_D(I)
[b^\pm(x,I)-2/(D-r)]_+\,dI\,dx.
```

   On good marks the coefficient is at least $`x`$ by $`\min(x,r)\ge rx/A`$. Thus the low subtraction in Step 1 is compensated except for at most $`2A\beta+2A^2/(D-r)`$. The high subtraction is at most $`4r`$. Consequently $`\mathcal F_E\ge 2A-2A\beta-2A^2/(D-r)>1`$ for all large $`n`$, uniformly in both widths.

7. **Step 7 [unmarked checks].** For widths independent of marks, one can replace $`w_D`$ throughout by its mean. For example at $`\epsilon=1/4`$ even $`D=\operatorname{lcm}(1,\ldots,128)`$ suffices. For a smaller example take $`E=(0,3/8)\cup(2-3/16,2+3/16)`$ and $`b^\pm=\min(16/9,1/x)`$. Then $`\int_E xb^\pm\,dx=1/2`$. In the mixed strip from Step 6 with $`D=2`$, the integrand is at least $`16/9+(2-y)/(xy)`$, whose second term has nonnegative integral by symmetry. The high-high square allows $`k=1,2,3`$ with bracket $`k/(xy)`$. Thus the pair term alone exceeds $`1/2`$ by

```math
\frac1{\zeta(2)}
  \left(2\cdot\frac{16}{9}\cdot
  \left(2\cdot\frac38\cdot\frac3{16}-(3/16)^2\right)
\cdot\frac32
  +\frac{(3/8)^2}{4}\cdot8\right)
  =\frac{27}{32\zeta(2)}>\frac12.
```

   Here $`\int_{2-r}^{2+r}dy/y\ge r`$ by convexity. The [oracle](../oracle.py) verifies the rational estimates, using $`\zeta(2)<\sum_{j=1}^{32}j^{-2}+1/32`$, and checks the marginal formula for $`1\le k,Q\le16`$ modulo $`Q`$.
