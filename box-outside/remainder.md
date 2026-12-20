# The remaining integral

[Theorem](README.md) · [Nonzero offsets](offsets.md) · [Completion](finish.md)

We estimate (12) off (17). Here $`|G_3|\ll H^{2\tau}`$ by [the envelope (18)](arcs.md#1-an-envelope-for-any-third-selection). This estimate alone would lose a power. We exploit the small measure of the set in (13) together with a third moment for the other two sums.

Fix $`a`$ from [the divisor expansion](transfer.md#4-two-forms-of-the-sum), so the $`e_i,w_i`$ are fixed at each label. Group $`d\in[D_1,2D_1)`$ dyadically with $`m=h/D_1`$, so $`m/2<M\le m`$. Use only nonempty bands, with $`1\ll m\le H`$. Let $`c>0`$ be as in (13). Fix $`0<\zeta<\min(1,c)/100`$, then $`0<\tau<\zeta/10`$.

## 1. Averaging the exceptional set

Put $`A_1=D_1^{-1}\sum_{D_1\le d<2D_1} E_d`$, including all integers in the band. Then $`0\le A_1\le1`$ using dyadic lower endpoints that are powers of two, and

```math
\int A_1^2\lesssim \frac m N H^{-c}. \tag{28}
```

Indeed $`\widehat{E_d}(j)=\widehat{1_E}(dj)`$. The constant term costs $`|E|^2\ll |E|/D_1`$ since $`D_1\ll H`$ and $`N\ge H^{2+2\epsilon}`$. On any fixed polynomial range of nonzero frequencies use Cauchy–Schwarz in $`d`$, then the divisor bound at $`dj`$. This part costs $`\lesssim |E|/D_1`$ by Parseval. Beyond a sufficiently large polynomial range use $`|\widehat{1_E}(j)|\ll H^{C_0}/|j|`$ for nonzero $`j`$, since $`E`$ is a union of polynomially many intervals. This proves (28).

## 2. The part at a single center

For $`m\ge H^{2\zeta}`$ take all the windows

```math
|u-b/q|\le\frac{H^\zeta}{NHm},\qquad
q\le HmH^{-\zeta},\qquad (b,q)=1. \tag{29}
```

They are disjoint by rational spacing and $`Hm/N\le H^2/N`$. Use the same windows for all $`M`$ in the band. In $`G_i`$ for $`i=1,2`$ let $`Z_i`$ take just the labels with $`q\mid w_i`$ in that window and be zero elsewhere. Put $`R_i=G_i-Z_i`$. If $`m<H^{2\zeta}`$ set $`Z_i=0`$.

First estimate the terms with at least one $`Z_i`$. Use (10) exactly, before expanding by signs, and work at each fixed label pair. Thus $`(w_1,w_2)\lesssim1`$. Suppose $`q\mid w_1`$, and use $`v=NHm(u-b/q)`$. The first individual harmonic sum, before any label weight or division by $`N`$, has modulus

```math
\lesssim m(1+|v|)^{-2}.
```

This follows by Poisson as in (19), since $`|v|\le H^\zeta`$ and $`m\ge H^{2\zeta}`$. For the second sum we have

```math
\sum_{b\bmod q}
  \left|\sum_j\phi_2(j/M)
e\left(jw_2\left(\frac bq+\frac{v}{NHm}\right)\right)\right|
  \lesssim q+m(w_2,q).
```

Indeed the phases at $`b/q`$ repeat a full grid of order $`q/(w_2,q)`$ with multiplicity $`(w_2,q)`$. Sum the rapid Poisson decay over this grid with any common shift. The same bound applies with the second sum restricted to its removed or remaining part in these windows, since the restriction here is on the label.

Taking $`E_d\le1`$, with normalization $`N/M`$ but before multiplying by the third sum bound, the cost for this denominator at the given pair is at most

```math
\lesssim \frac q{Hm}+\frac{(w_2,q)}H
  \lesssim H^{-\zeta}.
```

We used $`q\mid w_1`$ in the last estimate. Sum over divisors of $`w_1`$, then over pairs with the factor $`N^{-2}`$, and use the same argument with roles reversed. This gives a power error even with $`H^{2\tau}`$ and the coefficients $`|\alpha_\ell|/d`$.

## 3. Remaining third moments

In the term $`R_1R_2`$ we can now use the sign expansion in (10). For either list, uniformly in the signs,

```math
\int \sup_{m/2\le M\le m}|R_i(u;M)|^3\,du
  \lesssim H^{2\zeta}\frac m N. \tag{30}
```

We include the details adapting [the one-center subtraction](../raw-center-tail/fourier.md#1-the-subtraction) to the denominator cutoff (29). By the unit interval Sobolev bound in $`M/m`$, it suffices to estimate the cubic integral at fixed $`M`$ and also with one derivative in $`M/m`$. The derivative only changes the smooth test, preserving its support and subpower bounds. The deletion is independent of this parameter.

By (16), $`\int |G_i|^2\lesssim m/N`$. The same holds for $`Z_i`$. Indeed write $`\rho_q=N^{-1}\#\{w_i:q\mid w_i\}`$. Then $`q\rho_q\lesssim H`$ by the size and distinctness of the labels, and $`\sum_q\rho_q\lesssim1`$ by the divisor bound. The decay in §2 gives

```math
\int|Z_i|^2\lesssim
  \frac{m^2}{NHm}\sum_q q\rho_q^2\lesssim m/N.
```

Thus levels up to $`H^{2\zeta}`$ satisfy (30) at fixed $`M`$. When $`m<H^{2\zeta}`$ the trivial bound $`\lesssim m`$ suffices for all levels.

Otherwise take $`U\ge H^{2\zeta}`$ and $`0<\delta<\zeta/3`$. On $`|R_i|\ge U`$, Poisson summation gives $`\gtrsim NU/m`$ surviving labels with $`|w_i u-n|\le H^\delta/m`$ for some integer $`n`$. Here $`\gtrsim`$ reverses $`\lesssim`$. Indeed every individual sum is $`\lesssim m`$, and the other contributions decay to arbitrary power. If one center carried at least half these hits, its reduced denominator would be $`\lesssim Hm/U`$ by counting multiples. Its distance from $`u`$ is $`\lesssim H^\delta/(NHm)`$. Its window (29) would therefore have removed those labels, a contradiction.

Apply [the tail bound after removal of one center](../raw-center-tail/tail.md#1-statement) to the full list with radius $`H^\delta/m`$, using a size parameter a fixed multiple of $`N`$ if needed. The count after removal of the largest center is monotone under addition of hits. Here its lower bound $`\gtrsim NU/m`$ exceeds the raw mean $`O(NH^\delta/m)`$ by a fixed power. The result gives

```math
|\{|R_i|\ge U\}|
  \lesssim H^{2\delta}\frac{m}{N U^3}.
```

Sum over the logarithmically many dyadic levels. This proves (30) including the derivative version.

## 4. Summation

In the absolute bound on $`R_1 R_2`$, sum in $`d`$ using $`|\alpha_\ell|/d\lesssim1/D_1`$ and the two suprema of (30). The remaining density is at most a subpower times $`A_1`$. By Hölder with three exponents equal to three and $`\int A_1^3\le\int A_1^2`$, the total on this band is at most

```math
\lesssim H^{2\tau}\frac N m
  \left(\frac m N H^{-c}\right)^{1/3}
  \left(\frac m N H^{2\zeta}\right)^{2/3}.
```

This saves a fixed power, paying for all band and data choices. Only the [real integral from the zero offset](finish.md) remains.
