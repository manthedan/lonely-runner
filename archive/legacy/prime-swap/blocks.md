# Sparse blocks and a radial subspace

[Theorem](README.md) · [Frequency interchange](swap.md)

## 1. Choosing labels

Take $`N=M^2`$ with $`M\to\infty`$. Choose $`M`$ distinct primes
$`N^6<r_j\le N^8`$ so there is no nonzero relation on at most
four of them with integer coefficients of absolute value at most
$`8M`$. Indeed at each step there are $`O(M^3(16M+1)^4)`$ forbidden
possibilities. The elementary prime counting lower bound provides
more available primes. For example the central binomial coefficient
$`\binom{2n}n\ge 4^n/(2n+1)`$ has each prime power in its
factorization at most $`2n`$ by the floor formula for the valuations.

Use

```math
W_N=\{r_j d:1\le j\le M,\quad M<d\le2M\}.
```

All labels are distinct. In any additive quadruple the coefficients
at the separate primes $`r_j`$ must cancel. The number of such
quadruples is $`O(M^4)`$, by using one block or two blocks with
one label from each on each side. The divisibilities at every
fixed finite set of primes have the asserted product limit, by
counting $`d`$ modulo their product.

## 2. Coordinates

For $`a\in\mathbb A_f`$ let $`\operatorname{den}(a)`$ be the least
positive integer $`D`$ with $`Da\in K`$. The set with denominator $`D`$
has volume $`\varphi(D)`$ by the local shell measures. At a fixed
finite prime $`p`$ denote the valuation by $`k_p=\nu_p(a_p)\in\mathbb Z`$,
ignoring zero coordinates of measure zero. Use

```math
c_p=\frac{1-1/p}{1+1/p},\qquad
\lambda_p(k)=c_p p^{-|k|}\quad(k\in\mathbb Z),\qquad
\lambda=\bigotimes_p\lambda_p,\qquad c_0=1/\zeta(2).
```

At the $`j`$th block use the coordinates

```math
\operatorname{den}(a)=r_j d,\qquad
\rho=\log(d/M),\qquad \eta=r_j M y. \tag{5}
```

Here $`d`$ can be any positive integer. On a fixed compact range of
$`\rho`$ the possible blocks in (5) are disjoint for large $`N`$.
Given a bounded function $`G(\eta,\rho,k)`$ of compact support in
its two real variables, using only finitely many valuations and
continuous in the real variables, form a sequence by adding its
values from (5) over all eligible $`j`$. We call this a radial
sequence. It suffices to use step functions with zero-measure
boundaries in place of continuous functions.

The limiting measure on these tests from $`dy\,da/N`$ is

```math
d\Lambda=c_0\,d\eta\,e^{2\rho}d\rho\,d\lambda(k).
\tag{6}
```

To verify this with no finite restrictions, the factor at block
$`j`$ after integrating out the finite part is

```math
\frac{1-1/r_j}{MN}\sum_d\varphi(d)
```

with the test evaluated at $`\rho=\log(d/M)`$ inside the sum.
Use $`\varphi(d)=d\sum_{m\mid d}\mu(m)/m`$ and ordinary Riemann
sums. On any compact range the terms with $`m\ge B`$ cost
$`O(M^2/B)`$ before the prefactor, so the limiting scalar after
summing the blocks is $`\sum_m\mu(m)/m^2=c_0`$. Here $`\mu`$ is
the Möbius function.

For any fixed finite set of primes the same argument imposing
their exact valuations on $`d`$ works by congruences. The local
factor in the $`d`$-weighted average of $`\varphi(d)/d`$ at
$`\nu_p(d)=j\ge0`$ is

```math
(1-1/p)p^{-j}(1-1/p)^{1_{\{j>0\}}},
```

so normalize this by $`1-1/p^2`$. For $`j>0`$ this gives $`k_p=-j`$
of probability $`c_p p^{-j}`$. For $`j=0`$ multiply by
$`(1-1/p)p^{-k_p}`$ for $`k_p\ge0`$ from Haar on $`\mathbb Z_p`$.
This gives (6) by independence of the finitely many local factors.
One may start with finite sets of allowed valuation values and
then use that their total limiting mass exhausts the unrestricted
one.

## 3. Dilations and projection

Adjoin a countable dense family of radial sequences and their
rational affine copies to the sequences of (1). Take a common Gram
limit. Write $`\mathcal V^+`$ for this larger Hilbert space. It
contains both $`\mathcal V`$ and a copy of $`L^2(d\Lambda)`$, the latter
by (6) applied also to products. Their intersection need not be
trivial.

The separate real dilations $`q^{1/2}f(q y,a)`$ and finite dilations
$`q^{-1/2} f(y,qa)`$ for rational $`q>0`$ preserve both of these
subspaces in both directions. For the radial subspace the real
dilation acts in $`\eta`$. The normalized finite dilation at a prime
$`p`$ acts by

```math
Z_p G(\eta,\rho,k)=p^{-1/2}G(\eta,T_p(\rho,k)),\qquad
T_p(\rho,k)=\left(\rho-1_{\{k_p<0\}}\log p,\ k+\mathbf e_p\right),
\tag{7}
```

where $`\mathbf e_p`$ adds one at $`p`$. Indeed multiplication by
$`p`$ divides the denominator by $`p`$ exactly when $`k_p<0`$. The
factor $`r_j`$ is unaffected, since $`p`$ is fixed as $`N\to\infty`$.
One may use a dense family closed under the indicated fixed
changes, or extend by continuity of these isometries. In particular
$`d\Lambda(\eta,T_p(\rho,k))=p^{-1}d\Lambda(\eta,\rho,k)`$ by (6).

Finite translations of $`a`$ preserve $`\mathcal V,\mathcal V^+`$,
with no such assertion needed for the radial subspace. The shifts
by $`b\in\mathbb A_f`$ use strong continuity as in
[the affine Gram construction](../marked-annuli/incidence.md#2-an-abstract-hilbert-space).
Indeed each mask has a fixed open stabilizer in the finite adèles.
For radial sequences one may use tests restricting a finite
number of valuations to single values, or omitting them, besides
the real tests in (5). Then an integral shift preserves denominators,
and imposing a fixed additional divisibility on the shift at
these primes preserves the tested valuations. For (1) the
stabilizer follows from the fixed numerator conditions and
election. Thus each such shift is computed on any fixed finite
span by a single rational shift. Rational real rescalings extend
strongly continuously to all positive reals, by the interval and
continuous function tests and the election bound.

Let $`P`$ be orthogonal projection to the radial subspace. For
each finite linear combination $`f`$ of the original Gram generators,
including any one further fixed translation,

```math
\|P f\|_{L^1(d\Lambda)}
  \le \|f\|_{\mathrm{mass}}. \tag{8}
```

Test by radial sequences of absolute value at most one on compact
real ranges. For large $`N`$ they are bounded by one because their
blocks are disjoint. Pass to the limiting inner products and
exhaust the $`L^1`$ dual test by finite-coordinate step functions
on increasing ranges of finite measure. This proves (8). The
same applies after real rescalings, with mass multiplied by
$`q^{-1/2}`$ for the normalized real dilation by $`q`$.

## 4. The original count

Let $`f`$ be the elected vector of the theorem with every scaled
interval $`[0,20]`$. In the radial subspace its projection is

```math
(P f)(\eta,\rho,k)=
  1_{\{\rho\le\log 2\}}\,
1_{[0,20]}\left(e^\rho(\lfloor e^{-\rho}\rfloor+1)\eta\right).
\tag{9}
```

To see this, on the support of a radial sequence a label giving
this finite center must be $`r_j d'`$ with $`d\mid d'`$ by (5).
There is one in the required range if $`1\le d\le2M`$. For
$`d\le M`$ use the first multiple above $`M`$, at most $`M+d`$.
In all cases the least one uses $`d'=d(\lfloor M/d\rfloor+1)`$.
Testing against compactly supported radial sequences proves (9)
by (6). The floor function and interval endpoints have null
boundaries. In particular (9) is independent of $`k`$ and is
unchanged in the original variables by any finite shift in $`K`$.
