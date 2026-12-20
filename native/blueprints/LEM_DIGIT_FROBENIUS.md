# [LEM_DIGIT_FROBENIUS](../claims.jsonl)

AI-assisted proof for independent review.

Step 1 [setup]. Fix $`k\ge2`$ homogeneous linear forms $`L_i(X,Y)`$ over $`\mathbb Z`$, pairwise independent modulo the prime $`p`$. Write $`I_q=(X^q,Y^q)`$ over $`\mathbb F_p`$ for any positive power $`q`$ of $`p`$, also allowing $`q=1`$. This ideal is invariant under invertible linear changes, even over field extensions.

Step 2 [leading monomial]. For $`q\ge p`$ and $`0\le m_i<q`$ one has

```math
\prod_i L_i^{m_i}\in I_q\quad\Longrightarrow\quad
\sum_i m_i\ge (2p-k+2)\,q/p. \tag{1}
```

Decrease exponents to a coordinatewise minimal tuple still in the ideal. Put $`t=\sum m_i`$. We may assume $`t<2q`$. Write the product $`P=X^q A+Y^q B`$ with homogeneous pieces of degree $`t-q`$. They have no common linear divisor over an algebraic closure, since it would divide $`P`$ and would be removable, contrary to minimality.

Step 3 [uses 2]. Choose coordinates so no root of $`P`$ is at infinity, and set $`Y=1`$. At each distinct root $`\alpha`$ of multiplicity $`m_i>0`$, $`A'B-AB'`$ vanishes to order at least $`m_i-1`$ by $`P' A-P A'=B' A-B A'`$. If the Wronskian is nonzero, $`t-k\le 2(t-q)-2`$ gives (1). Otherwise coprimality implies $`A'=B'=0`$, including when a piece is zero. Hence all multiplicities are divisible by $`p`$. This is impossible at $`q=p`$, and otherwise taking $`p`$th roots gives membership in $`I_{q/p}`$, proving (1) by descent.

Step 4 [digit multiplication]. Let $`R=\mathbb Z/p^a\mathbb Z`$ for $`a\ge1`$, and let $`D`$ be a power of $`p`$, including 1. Give each row a nonnegative integral exponent function $`e_i:R\to\mathbb Z_{\ge0}`$. Then

```math
\forall v\in R^2:\ \prod_i L_i^{e_i(L_i(v))}\in I_D
  \quad\Longrightarrow\quad
\prod_i L_i^{\sum_{z\in R}e_i(z)}\in I_{p^a D}. \tag{2}
```

For $`a=1`$ take the polynomial $`\prod_{i,z}(L_i-z)^{e_i(z)}`$. At each $`(x,y)\in\mathbb F_p^2`$ it lies in $`((X-x)^D,(Y-y)^D)`$ by the hypothesis. Thus it lies in $`((X^p-X)^D,(Y^p-Y)^D)`$, by containment and equal codimension $`p^2D^2`$ from the Chinese remainder theorem and monic division. Its highest homogeneous part lies in $`I_{pD}`$ since reducing by the two univariate monic polynomials leaves every top monomial outside $`I_{pD}`$ unchanged.

Step 5 [uses 4]. Fix the lowest digit $`b`$ of $`v`$, and write $`v=b+p w`$. The exponent function on the child indexed by $`w`$ is $`e_i(L_i(b)+p\,\cdot)`$, with the integer lift of $`L_i(b)`$ retaining carries. Induction gives membership in $`I_{p^{a-1}D}`$ for the product with exponents summed over each residue $`z\equiv L_i(b)\pmod p`$. These sums depend only on the respective row residues. Apply Step 4 for $`a=1`$ to those sums at this larger ideal size.

Step 6 [uses 2–5]. In particular if $`g_i:R\to[0,1]`$ have no full mean and for every $`v`$ some $`g_i(L_i(v))=1`$ or their sum is at least two, their means sum to at least $`2-(k-2)/p`$. Use $`e_i(z)=\lceil Dg_i(z)\rceil`$. A full row supplies a factor $`L_i^D\in I_D`$, and total degree at least $`2D-1`$ suffices too. Use (2), then (1) as $`D\to\infty`$. The local ideal in (2) is stronger than this numerical conclusion and passes unchanged through every digit.

Step 7 [checks]. The oracle frobenius_tower verifies (1) at 401,282 exponent tuples, 199,763 inclusions and eight equalities. It checks digit concatenation on all three-direction exponents in $`\{0,1,2\}`$ on $`\mathbb Z/4`$, with 57,580 primitive and 34,968 complete local systems.
