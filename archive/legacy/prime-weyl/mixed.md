# The excess of pairs seen from a carrier point

[Results](README.md) · [Rooted counts](twomarks.md)

## 1. A positive measure

Use the [carrier and rooted count assumptions](twomarks.md#1-rooted-counts), including both conditions there, and suppose $`Z`$ is simple with second factorial measure bounded by a constant times product Haar in the original law. All the following arguments are valid without carrier marks. In particular they do not use pairwise independence of the marks.

Write $`\mathbb E_\Pi`$ for integration against the finite rooted measure, without dividing by its mass. Define the measure $`\rho`$ by

```math
\mathbb E_\Pi[Z^{(2)}(dx,dy)]
  =(\mathbb E_\Pi c_B^2)\,dx\,dy+\rho(dx,dy), \tag{8}
```

where $`Z^{(2)}`$ counts ordered distinct pairs.

**Theorem.** The measure $`\rho`$ is nonnegative. It counts precisely the triples consisting of the carrier root and two $`Z`$ sites whose three finite differences have a common prime agreement set of full normalized size in the sense of (10) below. Every ordered distinct pair of $`Z`$ sites has at most one such carrier root almost surely. In particular the marginal of $`\rho`$ in $`y-x`$ is bounded by the original displacement measure of $`Z`$ per unit volume.

Indeed the measure in (8) on the left is locally finite by the assumed second moments. For any two bounded compactly supported functions the inner product in (7) is

```math
\langle\mathcal L f,\mathcal L g\rangle
  =(\mathbb E_\Pi c_B)\langle f,g\rangle+
  \iint f(x)\overline{g(y)}\,d\rho(x,y).
```

This uses the constant conditional first intensity at the carrier root in the absence of a query. By the [closed graph argument](coordinate.md#2-the-spectral-operator-on-the-output) applied to (7), this inner product is unchanged on replacing both tests by $`D_u f,D_u g`$. Consequently for any relatively compact Borel $`J\subset G^2`$,

```math
\rho((R_u\times R_u)J)=e^u\rho(J). \tag{9}
```

The left side is bounded below by $`-(\mathbb E_\Pi c_B^2)e^{2u}|J|`$ by (8). Divide by $`e^u`$ and send $`u\to-\infty`$ to get $`\rho(J)\ge0`$.

## 2. Common prime agreements

The measure $`\rho`$ is invariant under simultaneous rational dilations. Composing an integer dilation with the compensating real rescaling in (9) shows that multiplying both finite coordinates by any integer $`n\ge1`$, while keeping both real coordinates fixed, multiplies the measure of a set by $`1/n`$.

Write

```math
H(P)=\sum_{p\le P}1/p,\qquad
I_P(x,y)=\#\{p\le P:x_p,y_p\in p\mathbb Z_p\}.
```

Then

```math
I_P(x,y)/H(P)\longrightarrow1
  \qquad \rho\text{-almost everywhere}. \tag{10}
```

In fact restrict to two bounded real intervals and both finite coordinates in $`m^{-1}K`$ for any integer $`m\ge1`$, normalizing on a set of positive measure. For a product $`n`$ of distinct primes not dividing $`m`$, multiplication of both finite coordinates by $`n`$ takes this set exactly to its part satisfying all the corresponding prime tests. Thus these tests are independent with probabilities $`1/p`$. The assertion follows by Chebyshev and Borel–Cantelli on first crossings of $`j^2`$ by $`H(P)`$, then monotonicity between crossings, and finally exhaustion.

For product Haar on $`G^2`$ the same boxes give only finitely many common agreements almost surely since $`\sum_p 1/p^2<\infty`$. Thus in (8), restriction of the left side to (10) is exactly $`\rho`$. This proves its interpretation by actual triples.

## 3. Uniqueness of the carrier site

For the original stationary process take a pair $`z,z'`$ of distinct $`Z`$ sites. Almost surely, simultaneously on all pairs, the set

```math
\{p:z'_p-z_p\in p\mathbb Z_p\}
```

has count up to $`P`$ asymptotic to $`H(P)`$ by the product upper bound and the same independent test argument. For any carrier site $`a`$ giving (10) with $`x=z-a,y=z'-a`$, its common agreement set is contained in this set and misses only $`o(H(P))`$ of it up to $`P`$. Hence two distinct such sites $`a,b`$ would satisfy

```math
z_p-a_p,\ a_p-b_p\in p\mathbb Z_p
  \qquad\text{for infinitely many }p.
```

But the triple measure of $`z,a,b`$ is bounded by a constant times product Haar. Indeed $`C`$ is known to the factor, the conditional intensity of $`Z`$ is bounded by a constant times Haar and the second factorial measure of $`C`$ has the product bound. The displayed event therefore has zero probability, by summing $`1/p^2`$ on the usual boxes. This proves uniqueness.

For the marginal bound, use expectation in the original law to sum the triples giving (10). By the rooting formula the result in $`(a,x,y)`$ is $`da\,\rho(dx,dy)`$. Replacing $`a`$ by $`z=a+x`$ gives $`dz\,\rho(dx,dy)`$. Keep only $`z`$ and $`d=y-x=z'-z`$. By uniqueness the resulting measure is bounded by the original factorial pair measure of $`Z`$ written in these coordinates. This proves the theorem.


## 4. A representation by ratios

In particular there are two finite measures $`\sigma_+,\sigma_-`$ in a ratio variable $`r`$ such that

```math
\iint F(x,y)\,d\rho(x,y)
  = \sum_{\epsilon=\pm1}\int_{\epsilon d_\infty>0}
\int F(rd,(1+r)d)\,d\sigma_\epsilon(r)\,dd \tag{11}
```

for all nonnegative measurable $`F`$. Here the products are coordinatewise in $`G`$.

Indeed $`d=y-x`$ has bounded density by the theorem. All coordinates of $`d`$ are nonzero almost everywhere. The ratio $`r=x/d`$ initially takes values in the unrestricted product of the local fields. Its law in (11) is independent of $`d`$ on either half-space by the [ratio argument](../prime-pairwise/triples.md#3-the-ratio), applying the invariant function lemma with a countable algebra of ratio tests. The same argument shows that $`r\in G`$ almost everywhere, since otherwise $`rd`$ would have infinitely many nonintegral coordinates almost surely for $`d`$ uniform on a bounded real interval times $`K`$. This proves (11).

The form (11) permits continuous measures on real ratios. It is a restriction on the rooted second moment under the closability assumption. The argument does not establish that assumption or classify all such ratio measures.
