# Replacing the masks and computing the first three moments

[Main results and proof index](README.md)

## 6. Replacing the masks in short tuples

### The single-row test

For (9) at a prime $`p`$, write $`t=\nu_p(a)`$ and $`f=\nu_p(d)`$. The required exponent is $`(t+\nu_p(d_w)-\nu_p(a_w)-f)_+`$. Its excess beyond $`t`$ is at most $`(\nu_p(d_w)-f)_+`$. All information up to $`t`$ is known at a basic label from $`\gcd(k,a)`$. If a requirement above $`t`$ is possible, the remaining request $`p^{t+l}\mid\ell`$ tests $`l`$ additional scalar digits above the $`f`$ already available. Indeed (8) gives the nested conditions

```math
u\cdot y+z\equiv0\bmod p^{f+l}. \tag{17}
```

Here $`z=k/a`$ is $`p`$-integral when these conditions are possible. Conditional on the basic assignment they have probability $`p^{-l}`$. In particular the probabilities of all further requirements depend just on the known gcd data. A prime with further requirements must divide some residual denominator, hence exceeds $`j`$.

Define the test $`U_v`$ between zero and the basic hit by modifying the full mask as follows.

* For $`m=1`$ keep competition just from rows with $`m=1`$. For $`m>1`$ with $`s(d)=1`$ omit competitors with $`s(d_w)>1`$.
* For rows with $`s(d)>1`$ omit a competitor if it needs at least two additional digits at any prime of $`U_0`$.
* Average the remaining mask over the unknown additional digits at **all** primes outside $`U_0`$ in the ideal product law. Keep the actual first additional digit at the primes of $`U_0`$.

The first mask always remains. For $`s(d)=1`$, and in particular for $`m=1`$, $`U_v`$ is simply the basic hit times a weight depending on $`\gcd(\ell,a)`$. For $`s(d)>1`$ it is a function of that gcd and the bits $`p^{1+\nu_p(a)}\mid\ell`$ at primes $`p\in U_0`$ where additional digits are possible. It uses no additional primes outside $`U_0`$. Write

```math
\mu_v=\mathbb E_{\mathrm{id}} U_v\quad (m>1),\qquad
\mu_v(x)=\mathbb E_{\mathrm{id}}(U_v\mathbf1_{\mathrm{nonheavy}}\mid x)
  \quad(m=1). \tag{18}
```

For $`m=1`$ the nonheavy restriction is applied label by label. The total of the latter functions concentrates by §5.

Here are bounds for omitting competitors. In a given row $`v`$, coincidence with a candidate $`w`$ requires $`d_w/(d_w,d)\mid\ell`$. For $`m=1`$ an omitted $`m_w`$ in band $`Z`$ thus requires a multiple of $`m_w/(m_w,d)`$, at least $`Z^{1-o(1)}`$ by (5). The sum of the reciprocal costs is $`o(1)`$ by (5), summing over **distinct** $`m_w`$, since the divisor just used is determined by $`m_w,d`$. With $`s(d)=1`$ the omitted small parts cost $`o(1)`$ by (6). Omitting requests for two or more additional digits costs at most $`\sum_{p>j}p^{-2}=o(1)`$. Each such restriction by a divisor $`b'`$ costs at most $`2c/(Nb')`$ in integrated single-row probability. When combined with a hit in another row at a distinct center, it costs at most $`(2c/N)^2/b'`$ by the grid estimate of §3. These statements also hold if the two laws are compared on the necessary congruences, since each such divisor is polynomially bounded. Consequently all these omissions cost $`o(1)`$ when summed over single rows or pairs at distinct centers. For upper bounds we can omit freely.

### Expansions for the small primes

We record how to use $`U_v`$ in §4 although a few extra digits can occur at many primes. For $`s(d)>1`$ let $`k_0=\lfloor L^{e/10}\rfloor`$. On a fixed basic label, expand the remaining weight as a multilinear polynomial in the additional bits of (17) at primes of $`U_0`$. Coefficients depend only on the gcd data and have absolute values at most $`2^l`$ for monomials of degree $`l`$, by inclusion-exclusion. Keep degrees at most $`k_0`$. If $`Y`$ bits equal one, the expansion is exact for $`Y\le k_0`$. Otherwise the error is bounded by

```math
(1+3^{k_0+1})\binom{Y}{k_0+1}
```

by comparing each $`\binom Yl`$ with $`\binom Y{k_0+1}\binom{k_0+1}l`$. Multiply this bound by the basic indicator to obtain $`E_v`$. Add $`E_v`$ to the truncated test to get $`P_v`$. Thus

```math
0\le U_v\le P_v,\qquad P_v-U_v\le 2E_v. \tag{19}
```

For $`s(d)=1`$ just take $`P_v=U_v,E_v=0`$. For these expansions at $`m>1`$ the total mean of $`E_v`$ is $`o(L^{-100})`$ for fixed $`j`$. Conditional on a basic hit, a prescribed set of bits all equal one with probability at most the reciprocal of the product of their primes. Use $`\sum_{p\in U_0}1/p=O_{K_0}(1+\log\log L)`$ from the same dyadic prime bound and the factorial in the binomial estimate. More precisely, writing $`S=\sum_{p\in U_0}1/p`$ and $`k=k_0+1`$, the total error mean is at most $`2c(1+3^k)S^k/k!`$.

Each term has the form in §3 with $`b`$ a product of at most $`k_0+1`$ distinct primes of $`U_0`$. Thus $`\log b=O_{K_0}(L^{e/10}\log L)=o(\log m)`$ whenever any such extra bits occur. The number of possible $`b`$ and the weights fit §4 since their logarithms are also $`O_{K_0}(L^{e/10}\log L)`$, while $`\log m\ge L^{e/3}`$ in these cases. The sum over all rows of the means of the **absolute terms**, meaning absolute values taken before summing the polynomial, is at most $`L`$ eventually. Indeed it is bounded by a constant times $`\prod_{p\in U_0}(1+C'/p)`$ for an absolute $`C'`$ by the preceding coefficient bounds. The same bound up to a constant applies to their projected sums on the good bases of §4 after (13), by including the absolute terms separately in that section. All expansion polynomials, their error bounds and their absolute-term lists are predetermined. When conditioning such a sum at the extra digits, the nonnegative extension in §4 can be taken for the whole polynomial by fixing $`Q`$ digits at primes dividing $`m`$ or in $`U_0`$ and averaging $`R`$ afresh. This gives precisely the projections there term by term.

## 7. Moments in the product law

Fix a base $`x`$ off the exceptional sets of §4 and with $`\Lambda(x)\le C`$, for fixed $`C`$. Write

```math
\lambda(x)=\sum_{m_v=1}\mu_v(x)+\sum_{m_v>1}\mu_v,\qquad
\lambda=\int\lambda(x)\,dx.
```

Here and below all the indices in moment sums are residual rows. In particular $`m_v=1`$ in this notation always has $`d_v>1`$. We have $`\lambda\le 2c\,\#\{d_v>1\}/N`$ and $`\lambda(x)-\lambda=o(1)`$ in $`L^1`$ by §5. Exclude a further set of measure $`o(1)`$ so this difference is uniformly $`o(1)`$ on the remaining bases.

Use the test $`U_v`$ of §6, counting only labels at nonheavy centers. For each ordered independent tuple of $`a_0\le3`$ rows, count the product on **distinct centers** in the ideal law conditional on $`x`$. Denote the sum of those conditional expectations by $`S_{a_0}(x)`$. We claim the following estimates, with an integrated error for the lower bound at order two.

```math
S_1(x)=\lambda+o(1),\qquad
S_2(x)=\lambda^2+o(1),\qquad
S_3(x)\le\lambda^3+o(1). \tag{20}
```

For the lower bound on $`S_2`$ the error is in $`L^1`$ on the indicated base set, which suffices for integration against any bounded nonnegative weight. For the upper bounds we may omit distinctness of centers and include all centers for $`m>1`$. All upper bounds apply also to basic hits instead of $`U_v`$, with the corresponding means and regularity choices.

### Summing in increasing order

First count each tuple once in increasing order and multiply by $`a_0!`$ afterwards. To upper bound these nonnegative sums we permit more tuples by requiring only

```math
(m_v,d_i)\le Z^{\gamma_0}
  \quad\text{for earlier }i\text{ and later }v
\text{ with }m_v\in[Z,2Z),\ m_v>1. \tag{21}
```

For these tuples use an extended product law. Keep the common prime blocks $`y`$. At every prime of the later $`R_v`$ that occurs in an earlier $`d_i`$, use a fresh independent copy for that row instead. On independent tuples no change occurs by §2. This rule does not depend on any future entry, and does not replace any digit used by a small-prime expansion. In particular, when exposing previous terms with factors $`b_i`$, we can expose all common digits modulo $`Q=\prod d_i b_i`$ even when some previous entries used independent copies. The remaining copies are fresh. When integrating a later term, the only prior digits used have modulus $`h=(m_v b,Q_Z)`$ as in §4. For a later $`m_v=1`$ all its coordinates are fresh or unused, and its conditional mean on nonheavy centers is $`\mu_v(x)`$.

We give the estimates explicitly because taking absolute values of the entire expansion before each multiplication could lose the needed main term. Use $`P_v`$ in place of $`U_v`$ at $`m>1`$ and let $`\pi_v=\mathbb E_{\mathrm{id}}P_v`$ there, $`\pi_v=\mu_v(x)`$ at $`m=1`$. In the latter case keep the nonheavy restriction. For a fixed prefix of at most two earlier rows, expand each of its factors, one term per row at a time. For any such choice of earlier terms expose their digits as just described. The sum of the conditional means of $`P_v`$ over possible later rows in any interval, subject to (21), is

```math
\sum_{\text{same later rows}}\pi_v +o(L^{-90}). \tag{22}
```

Indeed apply §4 to each band, using the individual gcd restrictions as permitted after (13), and sum over $`O_A(L)`$ bands. This is an estimate after exposing digits for **one term at a time**. No conditioning on occurrence of the whole masked prefix is needed.

More explicitly, fix $`x`$, a prefix $`I`$ of length at most two and a choice of one signed term per prefix factor. Let their product be $`T`$ and write $`\mathcal A(I)`$ for the subsequent indices in the desired interval allowed by (21). Write $`\mathbb E_x`$ for expectation in the extension with $`x`$ fixed. Let $`P_v`$ include the nonheavy restriction at $`m=1`$ only. Then in the extension

```math
\left|
\sum_{v\in\mathcal A(I)}\mathbb E_x[T P_v]
  -\mathbb E_x[T]\sum_{v\in\mathcal A(I)}\pi_v
\right|
  \le o(L^{-90})\mathbb E_x|T|.
```

For $`m=1`$ the conditional mean is exact, since all primes are fresh or untouched. For larger $`m`$ use the uniform projection estimate of §4, separately for the predetermined new terms. The index set $`\mathcal A(I)`$ does not depend on the earlier term choices. Thus summing the main term over those choices gives the actual nonnegative prefix product. The absolute-term lists give a bound $`O_C(1+L)`$ per summed prefix position, hence $`O_C((1+L)^2)`$ overall. These losses fit the displayed error. The same proof applies with an $`E_v`$ at any one position and with any uniformly bounded monotone suffix weight by integrating level sets.

For an upper bound, drop (21) in the main term of (22). The resulting sum of the $`\pi_v`$ after the last prefix index is a bounded decreasing weight. Repeat the argument one position earlier. The new weight, the sum of the ordered products in the suffix, again has these properties. Thus the increasing sum through degree three is bounded above by the corresponding increasing sum of products of the $`\pi_v`$, up to $`o(1)`$. The expansion errors (19) have negligible means. Since $`\sum\pi_v=\lambda(x)+o(1)`$, this proves the upper estimates in (20). The same argument bounds the sums of products of basic hits on independent tuples by $`O_C(1)`$, without requiring that their means equal those of $`U_v`$. At $`m=1`$ even the nonheavy restriction can be dropped for this last bound.

### The first and second moments from below

For a pair use (22) retaining (21) in its main term. After summing over the later entry, the main term weights the first conditional mean by the suffix sum of the allowed later means. The allowed set is independent of the extra factors of the first row. To replace the first conditional mean by $`\pi_i`$ we first remove (21) in the suffix sum, and then its weight is monotone, as required by (22). To account for missing terms of (21), their total mass is $`o(1)`$ after integration over $`x`$. Indeed every excluded later row has $`m_v>1`$, so its $`\pi_v`$ is constant in $`x`$. Each such later mean is at most $`2c/N+2\mathbb E E_v`$, the first-row integral is at most $`2c/N+2\mathbb E E_i`$, and the graph has $`o(N^2)`$ edges. For $`m_i=1`$ its integrated conditional mean is also at most $`2c/N`$. Using (19) to bound the difference from the $`U`$ products by $`2E_iP_v+2P_iE_v`$ costs $`o(1)`$ by the preceding weighted argument. Repetitions in the product of the means cost $`o(1)`$ since $`\mu_v(x)\le2c/N+1/d_v`$ at $`m_v=1`$ and $`d_v>j`$. These estimates apply to absolute losses on the regular bases. The first moment follows directly from (22) and (19).

It remains to remove the extra pairs, repeated centers and any heavy centers at $`m>1`$ from this lower estimate. We work with the $`U`$ products bounded by basic hits. At a fixed pair in the extended law, the two scalar phases are those of an ordinary common torus plus independent translations at some primes of the later $`R_v`$. At distinct centers the usual $`O_c(N^{-2})`$ grid bound needs a qualification for these translations. Here is the direct calculation.

For the later row having $`m_v>1`$, conditional on the earlier $`d_i`$ the basic projection at $`h=(m_v,d_i)`$ simply uses (10). This ignores the parts of $`d_i`$ contributing to the newly copied $`R_v`$. Use the common variable $`w=x+y`$ on the covering torus. The two grids on a common line now have scalar spacings $`d_i/a_i`$ and $`h/a_v`$ in $`u\cdot w`$, with radii $`cd_i/(Na_i),cd_v/(Na_v)`$ and weights $`1,h/d_v`$, respectively. In projecting the second grid its lifted center is $`u\cdot y+z_v`$, by (8). Thus unequal base centers correspond precisely to nonzero differences. The grid bound gives $`(2c/N)^2`$. Different directions give the same upper bound by independence. For two $`m=1`$ rows the extension uses the same formula with $`h=1`$. This proves a total cost $`o(1)`$ on distinct centers for the added graph edges.

For equal centers with $`m_v>1`$, bound the earlier mask by the basic hit, condition at fixed $`x`$ on $`y\bmod d_i`$ (which determines the earlier basic center), and use the final bound of §4 summed over bands. The sum of the resulting losses is $`o(1)`$ after integration, by the first-moment bound on basic hits. With both $`m=1`$ the projected masses at each nonheavy center are at most $`\delta_0+o(1)`$ by §5 and their sum is at most $`C`$. Their products at equal centers therefore cost $`o(1)`$. Finally $`m>1`$ hits at the at most $`C/\delta_0`$ heavy centers cost $`o(1)`$ by the same §4 estimate. If the first entry of a pair is such a hit, the projected sum of possible second basic hits is bounded by (22) for basic hits. These arguments also suffice for the omitted single hits. This proves (20).

Continue to [§§8–9, the transfer and mass estimate](transfer.md).
