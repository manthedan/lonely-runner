# A short-frequency inverse theorem for multiplicative dilations

## 1. Statement

Use probability averages and write $`e_A(x)=\exp(2\pi i x/A)`$.
Throughout this note $`N^{o(1)}`$ as an upper bound denotes a loss smaller than every positive fixed power of $`N`$.
The lower bound $`N^{-o(1)}`$ means at least the reciprocal of such a loss.

**Theorem.** Let $`A=N^{1+o(1)}`$ be an integer and $`P=N^{\gamma+o(1)}`$, where $`0<\gamma<1/20`$ is fixed.
Take $`L=N^{o(1)}\ge1`$ and a function $`X`$ modulo $`A`$, zero off the units and bounded by $`N^{o(1)}`$.
Suppose

```math
\frac{1}{P^2}
\sum_{\substack{1\le a,b\le PL\\(ab,A)=1}}
\ \sum_{|k|\le PL}
  \left|\mathbb E_{x\bmod A}X(ax)\overline{X(bx)}e_A(kx)\right|^2
\ \ge\ N^{-o(1)}.
\tag{1}
```

Then there exist integers $`r,t`$ with $`1\le t\le N^{o(1)}`$, $`|r|\le N^{o(1)}`$, and a Dirichlet character $`\chi`$ modulo $`At`$, for which

```math
\left|\mathbb E_{x\bmod At} X(x\bmod A)e_{At}(rx)\chi(x)\right|
\ \ge\ N^{-o(1)}.
\tag{2}
```

No primality assumption is made on the modulus or the dilations. In particular, a lower bound in (1) on any subset of the indicated indices suffices.
The additive frequency in (2) is small even as an ordinary integer.

## 2. Passing to long products

For units $`a,b`$ define the unitary operator and its matrix coefficient by

```math
\pi(a,b,k)X(x)=e_A(kx/b)X(ax/b),\qquad
C(a,b,k)=\langle \pi(a,b,k)X,X\rangle,
```

where division takes place modulo $`A`$ and the inner product is linear in its first argument.
Changing variables $`x=by`$ identifies $`C`$ with the average in (1).
We may restrict (1) at the outset to $`a,b\ge P/L'`$ for some $`L'=N^{o(1)}`$.
Indeed for each fixed $`a,b`$, Parseval bounds the sum over $`k`$ by
$`\mathbb E_x |X(ax)X(bx)|^2\le \|X\|_\infty^4`$, as the range of $`k`$ injects modulo $`A`$.
The terms with one smaller dilation cost at most $`2L\|X\|_\infty^4/L'`$ in (1).
Choose $`L'`$ large enough to retain half the lower bound.

Sum over this restricted box and put

```math
\Gamma=\sum_g\overline{C(g)}\pi(g).
```

It is self-adjoint because $`\pi(a,b,k)^*=\pi(b,a,-k)`$. Also
$`\langle\Gamma X,X\rangle\ge P^2 N^{-o(1)}`$.
Choose a fixed even integer $`m`$ such that $`.61<m\gamma<.8`$, possible since $`2\gamma<.1`$, and put $`R=P^m`$.
Convexity of the even power on the spectral measure of $`X/\|X\|_2`$ gives

```math
\langle\Gamma^m X,X\rangle
\ \ge\ \|X\|_2^{2-2m}\langle\Gamma X,X\rangle^m
\ \ge\ R^2 N^{-o(1)}.
```

In each word $`g_i=(a_i,b_i,k_i)`$, $`1\le i\le m`$, the product in that order equals $`\pi(U,V,W)`$ with

```math
U=\prod_i a_i,\qquad V=\prod_i b_i,\qquad
B_i=\prod_{j>i}b_j,\qquad
W=\sum_i k_i B_i\prod_{j<i}a_j.
```

All three integers have magnitude at most $`H=mRL^m`$. Set
$`D=\prod_i\gcd(a_i,B_i)`$.
Expand and use weighted Cauchy–Schwarz to get

```math
R^4 N^{-o(1)} \le
  \left(\sum_{\mathrm{words}}D\prod_i|C(g_i)|^2\right)
  \left(\sum_{\mathrm{words}}D^{-1}|C(U,V,W)|^2\right).
\tag{3}
```

The first factor is at most $`R^2 N^{o(1)}`$.
Indeed we can sum over all $`k_i`$ by the same Parseval estimate as before.
After fixing all $`b_i`$ we use separately

```math
\sum_{a\le PL}\gcd(a,B_i)
\ \le\ \sum_{d\mid B_i} d\lfloor PL/d\rfloor
\ \le\ PL\,\tau(B_i)=P N^{o(1)}.
```

For fixed positive $`U,V`$, the number of ordered factorizations into the $`a_i,b_i`$ is $`N^{o(1)}`$ by the fixed-order divisor bound.
Fix one and prescribe $`W`$.
Reduction modulo $`a_1`$ fixes $`k_1`$ modulo $`a_1/\gcd(a_1,B_1)`$, if there is a solution.
Subtract its term and divide by $`a_1`$. Iterating, the number of choices of the $`k_i`$ is at most

```math
\prod_i \left((1+2PL/a_i)\gcd(a_i,B_i)\right)
\ \le\ D(3PL)^m/U.
```

Since $`U\ge R/(L')^m`$, the weighted multiplicity in the second factor of (3) is at most $`N^{o(1)}`$.
We have proved

```math
\sum_{\substack{1\le U,V\le H\\(UV,A)=1}}
\ \sum_{|W|\le H}|C(U,V,W)|^2
\ \ge\ R^2 N^{-o(1)}.
\tag{4}
```

## 3. Many representatives force a small plane

For a unit $`\lambda`$ and any residue $`j`$ modulo $`A`$, put

```math
c(\lambda,j)=\mathbb E_{x\bmod A} X(\lambda x)\overline{X(x)}e_A(jx).
```

Write $`M(\lambda,j)`$ for the number of triples in (4) with
$`(U,V,W)\equiv V(\lambda,1,j)\pmod A`$.
Then (4) is a sum of $`M(\lambda,j)|c(\lambda,j)|^2`$ and

```math
\sum_j |c(\lambda,j)|^2\le N^{o(1)}
  \quad\text{for each }\lambda.
\tag{5}
```

We use a simple lattice count. A finite set in real dimension $`d`$ spanning affinely can be triangulated using all its points, with at least its cardinality minus $`d`$ full-dimensional simplices.
For example, start with a simplex and add exterior points by coning the visible boundary. Insert any remaining points by subdividing all simplices containing the face in whose relative interior the new point lies. Each insertion gains at least one simplex.
We include the origin in each count so that affine dimension agrees with linear rank.

First fix $`\lambda`$ and count pairs $`(U,V)`$.
If these have rank two, every triangle has doubled area a positive multiple of $`A`$ by the congruence, so the count is $`O(H^2/A)`$.
If their rank is one, they are positive integer multiples of a primitive pair $`(u,v)`$.
Every such multiplier is a unit modulo $`A`$ since $`V`$ is a unit. In particular $`v`$ is a unit and $`(u,v)`$ determines $`\lambda`$.
The count is at most $`H/\max(u,v)`$. Where $`\max(u,v)>A/H`$ this is at most $`H^2/A`$.
In the remaining rank-one cases the total number of pairs, summed over $`\lambda`$, is

```math
\ll \sum_{h\le A/H} h(H/h)\ll A.
```

For fixed $`U,V,j`$ there is at most one $`W`$, since $`2H<A`$.
Thus (5) bounds the cost of deleting those remaining cases by $`A N^{o(1)}=o(R^2 N^{-o(1)})`$.
On all surviving indices,

```math
M(\lambda,j)\ll H^2/A.
\tag{6}
```

By (5) we may also delete all pairs of indices with
$`M(\lambda,j)<R^2/(A Q)`$, where $`Q=N^{o(1)}`$ is chosen large enough to retain at least half of (4) after the two deletions.
If the projection of the representatives of a surviving $`(\lambda,j)`$ to the first two coordinates has rank one, its primitive pair has height at most
$`HAQ/R^2=(A/R)N^{o(1)}`$.
There are at most $`(A/R)^2 N^{o(1)}`$ possible $`\lambda`$ from such a pair.
Delete all these $`\lambda`$. By (5) and (6) this costs at most $`A N^{o(1)}`$.

Now the projection has rank two.
If the representatives have rank three, every tetrahedron has volume at least $`A^2/6`$, by subtracting $`\lambda`$ and $`j`$ times the second coordinate from the first and third in its edge determinant.
Hence $`M(\lambda,j)\ll 1+H^3/A^2`$, smaller than the retained threshold since $`R^2/A`$ grows as a positive power and $`R/A`$ decays as one.
So they span a plane through the origin, with primitive integral normal $`(r,s,t)`$ and $`t>0`$, using the rank of the projection.

Every nondegenerate triangle there has area at least
$`A\|(r,s,t)\|_2/2`$. Its edge cross product is an integer multiple of this primitive normal, and each coordinate of the cross product is divisible by $`A`$.
The area of the plane section of our box is $`O(H^2)`$, for instance by enclosing it in a disk.
Triangulation now gives

```math
\|(r,s,t)\|_2\ll H^2/(A M(\lambda,j))\le N^{o(1)},
  \qquad r\lambda+s+tj\equiv0\pmod A.
\tag{7}
```

The congruence follows by dividing by the unit $`V`$.
For each fixed $`\lambda`$ this allows only $`N^{o(1)}`$ values of $`j`$, since each normal gives at most $`t`$.
By (4) and (6) the sum of the surviving $`|c|^2`$ is at least $`A N^{-o(1)}`$.
Each is at most $`N^{o(1)}`$, so by discarding small values and pigeonholing the normal, there are at least $`A N^{-o(1)}`$ distinct $`\lambda`$ with the **same** normal and with some $`j`$ satisfying (7) and
$`|c(\lambda,j)|\ge N^{-o(1)}`$.

## 4. Lifting the small denominator

For each such $`\lambda`$ choose one $`j`$ and a unit lift $`\lambda'`$ modulo $`At`$.
The map on unit groups is onto by the Chinese remainder theorem, with equal fibers.
Pass to a common $`0\le l<t`$ for which

```math
tj\equiv -r\lambda'-s+lA \pmod {At}.
```

This retains $`A N^{-o(1)}`$ shifts. On the group of units modulo $`At`$ put

```math
F(x)=X(x\bmod A)e_{At}(-rx),\qquad
G(x)=X(x\bmod A)e_{At}((s-lA)x).
```

The correlation $`\mathbb E_{x\ {\mathrm{unit}}}F(\lambda'x)\overline{G(x)}`$
equals $`A c(\lambda,j)/\varphi(A)`$, using the support of $`X`$.
Its squared magnitude averaged over **all** unit shifts modulo $`At`$ is therefore at least $`N^{-o(1)}`$.
Multiplicative Parseval expresses that average as
$`\sum_\chi |\widehat F(\chi)|^2|\widehat G(\chi)|^2`$,
while $`\sum_\chi|\widehat G(\chi)|^2\le N^{o(1)}`$.
Consequently $`F`$ has a character coefficient of magnitude at least $`N^{-o(1)}`$.
Extend the character by zero off the units and use $`\varphi(At)/(At)\ge N^{-o(1)}`$.
Renaming the character and changing the sign of $`r`$ gives (2).
