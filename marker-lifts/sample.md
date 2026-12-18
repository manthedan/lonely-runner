# Sampling integer markers while preserving rank

[Main results and proof index](README.md)

## 1. Statement

Let $`M=N^{\mu+o(1)}`$ with fixed $`\mu>2`$. Take one list of $`N^{1+o(1)}`$ elements of $`G=(\mathbb Z/M\mathbb Z)^\times`$, with multiplicity at most $`N^{o(1)}`$. Write the labels as $`y_i`$. On this list specify finitely many systems of rational vectors of polynomial height

```math
(Z_{i,d})_{0\le d\le D},
  \qquad Z_{i,d}\in\mathbb R^{r_d}
```

of fixed dimensions, allowing empty blocks. For every block suppose that on every restriction to $`N^{1-o(1)}`$ labels the vectors still span their whole block. Here and below a full-exponent restriction has size $`N^{1+o(1)}`$. Assume the hypotheses persist on subsequences. Equivalently one may work with limits along a nonprincipal ultrafilter.

**Proposition.** For every sufficiently small fixed $`\epsilon>0`$, there is a unit $`t`$ and a sample of the list with positive integer markers

```math
a_i\equiv t y_i\pmod M,\qquad
a_i=N^{\mu-1+\epsilon/2+o(1)},
```

on which the rows

```math
\bigoplus_{d=0}^D a_i^d Z_{i,d} \tag{1}
```

span the full direct sum in each system. All sampled markers are divisible by primes $`p_i>N^{\mu-1+\epsilon/8}`$, distinct across sampled labels. The same unit works for every system. A diagonal choice works with $`\epsilon\to0`$ sufficiently slowly and any countable collection of such fixed systems.

For the applications to projective varieties take degree-$`d`$ monomials in one vector and degree-$`(D-d)`$ monomials in another, and keep a basis of the corresponding evaluation functions in each block. For rational data the ranks over $`\mathbb Q`$ and $`\mathbb R`$ agree. Thus (1) preserves all rank tests obtained by varying the multiplier freely.

## 2. A measure with few large character averages

Write $`\widehat\nu(\chi)=\sum_{x\in G}\nu(x)\chi(x)`$ for a measure. Densities are with respect to uniform probability on $`G`$. With this convention the squared norm of a density is $`\sum_\chi|\widehat\nu(\chi)|^2`$.

For every fixed $`\eta>0`$ there is a probability measure $`\omega`$ on integers prime to $`M`$ in $`[U,2U]`$, with $`U=N^{9\eta/2}`$, such that

```math
\#\{\chi:|\widehat\omega(\chi)|>\tau\}\ll_{\mu,\eta,\tau}1
  \quad\text{for every fixed }\tau>0. \tag{2}
```

The measure in the transform is reduced modulo $`M`$.

Put $`X=N^\eta`$ and

```math
P_\chi(v)=\sum_{X<p\le X^2,\ p\nmid M}\frac{\chi(p)p^{iv}}p
```

over primes. For every unit interval $`I`$,

```math
\int_I |P_\chi(v)|^2\,dv\ll_{\eta}(\log N)^{-1}. \tag{3}
```

Indeed cover its indicator by a translate of a fixed smooth compactly supported majorant. Expansion gives a kernel bounded by $`O((1+|\log(p/q)|)^{-2})`$. On each unit interval in $`\log p`$ the total absolute weight is $`O_\eta(1/\log N)`$ by the prime number theorem, and its total over all primes here is $`O_\eta(1)`$.

Choose a fixed positive integer $`m`$ with $`m\eta>\mu+2`$. We also have

```math
\sum_\chi\int_I |P_\chi(v)|^{2m}\,dv
  \ll_{\mu,\eta,m}(\log N)^{-1}. \tag{4}
```

To see this, write the coefficients in the $`m`$-th power as $`b_n\chi(n)`$ times $`n^{iv}`$. Then $`0\le b_n\le m!/n`$, their sum is bounded, and all prime factors of $`n`$ exceed $`X`$ on the support.

For a unit residue $`a`$ and $`T\ge X^m/e`$, we claim

```math
\sum_{\substack{T<n\le eT\\ n\equiv a\bmod M}} b_n
  \ll_{\mu,\eta,m}\frac{1}{\varphi(M)\log N}. \tag{5}
```

Here is a direct upper sieve. Set $`z=N^{\min(\eta/2,1/10)}`$ and let $`\mathcal D`$ be the squarefree integers at most $`z`$ prime to $`M`$. With $`\mu_0`$ denoting the Möbius function, let

```math
J=\sum_{l\in\mathcal D}\frac1{\varphi(l)},\qquad
\sum_{\substack{d\in\mathcal D\\ l\mid d}}\frac{\lambda_d}d
  =\frac{\mu_0(l)}{J\varphi(l)}.
```

Inverting gives $`\lambda_1=1`$ and $`|\lambda_d|\le d`$. The square of $`\sum_{d\in\mathcal D,\,d\mid n}\lambda_d`$ majorizes the indicator of the support of $`b_n`$. Summing the square on the indicated progression in the interval gives

```math
\frac{(e-1)T}{M}
\sum_{d,d'\in\mathcal D}\frac{\lambda_d\lambda_{d'}}{[d,d']}
  +O(z^4)=\frac{(e-1)T}{MJ}+O(z^4),
```

where brackets denote the least common multiple. The equality follows on expanding $`\gcd(d,d')=\sum_{l\mid d,\,l\mid d'}\varphi(l)`$.
Grouping integers by their radicals gives

```math
J\ge\sum_{\substack{n\le z\\(n,M)=1}}\frac1n
  \gg_{\eta}\frac{\varphi(M)}M\log N.
```

Indeed use the integers from $`\sqrt z`$ to $`z`$, counting in dyadic intervals by inclusion-exclusion with error $`O(\tau(M))=N^{o(1)}`$. As $`T/M\ge N^{2-o(1)}`$, this proves (5).

Use the same majorant as in (3) on the $`m`$-th powers. Orthogonality of characters costs $`\varphi(M)`$ and enforces $`n'\equiv n\bmod M`$. Summing (5) with the kernel decay over unit log intervals for $`n'`$ and then summing $`b_n`$ proves (4).

Now choose independent primes $`p,q,r`$ in the range of $`P_\chi`$, with weights $`1/(pqr)`$, and multiply the joint weight by $`f(\log(pqr/U))`$ for a fixed smooth nonnegative function supported in $`(0,\log 2)`$ and positive on an open interval. The total mass is $`\asymp_\eta 1/\log N`$. The upper bound follows by fixing two primes. For the lower bound use $`p,q`$ between $`X^{1.4}`$ and $`X^{1.6}`$ and sum over the permitted range of $`r`$ by the prime number theorem. Omitting primes dividing $`M`$ has negligible cost as there are only boundedly many of that size.

Normalize and take the product $`pqr`$ to define $`\omega`$. Fourier inversion on $`\mathbb R`$ gives

```math
|\widehat\omega(\chi)|\ll_\eta
(\log N)\int_{\mathbb R} |\widehat f(v)|\,|P_\chi(v)|^3\,dv.
```

By (3) and the rapid decay of $`\widehat f`$, a value exceeding $`\tau`$ requires $`|P_\chi(v)|\ge c_{\eta,\tau}>0`$ somewhere in a fixed bounded interval. Since $`|P_\chi'|\ll_\eta\log N`$, half this lower bound persists on an interval of length $`\gg_{\eta,\tau}1/\log N`$. Applying (4) on a slightly larger fixed interval proves (2).

## 3. A long interval with one large prime factor

Take $`0<\epsilon<1/2`$ and put

```math
L=N^{\mu-1+\epsilon/4},\qquad
P=N^{\mu-1+\epsilon/8}.
```

Let $`\lambda_0`$ be uniform on the integers in $`[L,2L]`$ prime to $`M`$. Their count is $`(1+o(1))L\varphi(M)/M`$ by inclusion-exclusion with divisor bound error. Restrict it without renormalizing to the measure $`\lambda_1`$ on integers with a prime divisor $`p`$ in

```math
L/N^{\epsilon/16}\le p\le L/N^{\epsilon/32}.
```

This prime is unique and exceeds $`P`$. Write $`q`$ for the mass retained. Then $`q\ge c`$ for some $`c=c(\epsilon,\mu)>0`$. Indeed for each such prime coprime to $`M`$, the count of admissible cofactors is $`(1+o(1))(L/p)\varphi(M)/M`$ by the same argument. Sum $`1/p`$ over the indicated band by the reciprocal-prime estimate, omitting the boundedly many prime factors of $`M`$ of this size.

For any measure $`\nu`$ on the inverted label list with individual absolute weights at most $`N^{-1+o(1)}`$ we claim

```math
\sum_\chi|\widehat\nu(\chi)\widehat\lambda_1(\chi)|^2
  \le N^{o(1)}. \tag{6}
```

By orthogonality and the weight bounds it suffices that there are at most $`N^{2+o(1)}L^2/M`$ solutions to

```math
y_i n'\equiv y_j n\bmod M,\qquad
n,n'\in\operatorname{supp}\lambda_1. \tag{7}
```

At fixed labels, this congruence defines a lattice in the two integer variables of determinant $`M`$. If two independent solutions occur, the box contains $`O(L^2/M)`$ lattice points. In fact a shortest vector has length $`l\ll L`$ with $`M\ll lL`$ by independence. Parallel lines through lattice points in its direction are spaced at least $`M/l`$ apart, and points along each line are spaced at least $`l`$ apart.

Otherwise all solutions at these labels are on one line through the origin. If any solution has different large primes on its two integers, the reduced fraction $`n/n'`$ has height at least $`P`$. Indeed the cofactors are much smaller than either prime. There are at most $`2L/P`$ solutions on the line, which is $`o(L^2/M)`$ since $`\mu>2`$. For a solution with a shared large prime, the two cofactors at most $`2N^{\epsilon/16}`$ give at most $`4N^{\epsilon/8}`$ possibilities for $`y_j`$ at fixed $`y_i`$ by canceling the prime in (7). Each residue occurs at most $`N^{o(1)}`$ times, and each pair of labels gives at most $`O(L)`$ solutions since $`2L<M`$. Thus the total cost here is at most $`N^{1+\epsilon/8+o(1)}L=o(N^2L^2/M)`$. This proves (6).

For some fixed $`\gamma>0`$ we also have

```math
|\widehat\lambda_0(\chi)|\le N^{-\gamma}\qquad (\chi\ne1). \tag{8}
```

Indeed the unnormalized sum is $`O(\sqrt M\log(2M)\,\tau(M))`$, and $`L`$ exceeds $`\sqrt M`$ by a fixed power. For a primitive nonprincipal character of conductor $`Q\mid M`$, the additive Fourier transform modulo $`Q`$ vanishes at frequencies $`k`$ with $`\gcd(k,Q)>1`$. Otherwise the character would be trivial on all units congruent to one modulo $`Q/\gcd(k,Q)`$, by multiplicatively permuting the sum, contradicting primitivity. The coefficients at unit frequencies have common magnitude $`\sqrt Q`$ by the same permutation and Parseval, using unnormalized transforms. Fourier inversion and the geometric sum bound $`O(Q/\min(k,Q-k))`$ for $`1\le k<Q`$ give $`O(\sqrt Q\log(2Q))`$ on every interval. For an induced character remove the extra coprimality conditions by inclusion-exclusion. There are at most $`\tau(M)`$ resulting terms, each a primitive character sum times a factor of modulus at most one.

For every set $`\mathcal S`$ of at most $`N^{\gamma/2}`$ characters it follows that

```math
\sum_{\chi\in\mathcal S}|\widehat\lambda_1(\chi)|^2
  \le q(1+o(1)). \tag{9}
```

Indeed for $`F=\sum_{\chi\in\mathcal S} c_\chi\chi`$ with $`\sum|c_\chi|^2=1`$, the diagonal and (8) give $`\int |F|^2\,d\lambda_0\le1+|\mathcal S|N^{-\gamma}`$. By Cauchy,

```math
\left|\int F\,d\lambda_1\right|^2
  \le q\int |F|^2\,d\lambda_0.
```

Taking the supremum proves (9).

## 4. Reduction to a bounded set of characters

Take $`\eta=\epsilon/22`$ and let $`\lambda_D`$ be uniform on the units in $`[N^\eta,2N^\eta]`$. For fixed $`k`$ with $`k\eta>\mu`$, one has $`\sum_\chi |\widehat\lambda_D(\chi)|^{2k}\le N^{o(1)}`$. The $`k`$-fold product has maximum integer mass $`N^{-k\eta+o(1)}`$ by the divisor bound and hence maximum mass modulo $`M`$ at most $`M^{-1}N^{o(1)}`$. Use character orthogonality. Thus for some fixed $`\alpha>0`$ the set

```math
\mathcal S=\{\chi:|\widehat\lambda_D(\chi)|>N^{-\alpha}\}
```

has size at most $`N^{\gamma/2}`$.

Put $`\Lambda=\lambda_1*\lambda_D*\omega`$ under multiplication, with $`\omega`$ from Section 2, and write

```math
W=L N^\eta U=N^{\mu-1+\epsilon/2}.
```

Every positive integer product realizing $`\Lambda`$ lies in $`[W,CW]`$ with $`C`$ fixed.

Consider any measure $`\nu`$ on the inverted labels of total variation at most one and individual absolute weights $`N^{-1+o(1)}`$ or smaller. Denote the density of $`\nu*\Lambda`$ by $`X_\nu`$. By (6), outside $`\mathcal S`$ its squared Fourier mass is bounded by $`N^{-2\alpha+o(1)}`$. By (9), on $`\mathcal S`$ it is at most $`q+o(1)`$. Furthermore for every fixed $`0<\tau<1`$, outside

```math
\mathcal F=\mathcal S\cap\{\chi:|\widehat\omega(\chi)|>\tau\}
```

its squared Fourier mass is at most $`\tau^2+o(1)`$. By (2), $`|\mathcal F|`$ is bounded independently of $`N`$. Thus

```math
\|X_\nu\|_2^2\le q+o(1),\qquad
\|(1-P_{\mathcal F})X_\nu\|_2\le \tau+o(1), \tag{10}
```

where $`P_{\mathcal F}`$ keeps the indicated Fourier coefficients.

Restrict to a largest cell on which each $`\chi(y_i)`$ for $`\chi\in\mathcal F`$ varies by at most $`\tau`$. Partition the unit circle into a fixed number of arcs to do this. The restricted list still has full exponent. If $`\nu_0`$ is any probability measure on the inverted labels of such a restriction with individual weights at most $`N^{-1+o(1)}`$, and $`\nu`$ as above is also supported there, then

```math
\|X_\nu-\nu(G)X_{\nu_0}\|_2\le 5\tau+o(1). \tag{11}
```

Indeed on $`\mathcal F`$ the two label transforms differ after the indicated scaling by at most $`2\tau`$, so apply (9), and on the complement use (10).

## 5. Conditioning the given vectors

On the restricted list of cardinality $`n`$ we can discard $`o(n)`$ labels and change coordinates by an invertible real matrix in each nonempty block so that the resulting vectors $`v_{i,d}`$ satisfy

```math
\frac1{n'}\sum_i v_{i,d}v_{i,d}^{\top}=I_{r_d},
  \qquad \max_{i,d}\|v_{i,d}\|\le N^{o(1)}, \tag{12}
```

where $`n'`$ is the final size. Include all systems when making these deletions.

Indeed while at least half the list remains, each matrix $`A_d=\sum_i Z_{i,d}Z_{i,d}^\top`$ is invertible by the spanning hypothesis for large $`N`$. Each determinant lies between $`N^{-O(1)}`$ and $`N^{O(1)}`$, by polynomial height and the contribution of a single nonzero maximal minor squared. Delete any row having $`Z_{i,d}^\top A_d^{-1} Z_{i,d}>(\log N)^2/n`$ in some block. The product of the determinants decreases by a factor at most $`1-(\log N)^2/n`$ at each deletion by the determinant lemma. Hence only $`O(n/\log N)`$ deletions are possible. Now use $`v_{i,d}=\sqrt{n'} A_d^{-1/2} Z_{i,d}`$.

Take $`\nu_0`$ uniform on the remaining inverted labels, with density $`X=X_{\nu_0}`$ after convolution as above. For each block let $`G_d(t)`$ be the matrix with entries $`X_\nu(t)`$ for the measures assigning each inverted label weight

```math
(v_{i,d})_j(v_{i,d})_k/n'.
```

These measures obey the bounds in Section 4 by (12) and Cauchy. Thus by (11) each entry of $`G_d-XI_{r_d}`$ has $`L^2`$ norm at most $`5\tau+o(1)`$.

## 6. A common multiplier in separated scales

Let $`J`$ exceed $`\binom{D+1}{2}`$ for every system. Choose units

```math
1\le h_1<\cdots<h_J\le N^{o(1)},\qquad
\min_{j<J}h_{j+1}/h_j\longrightarrow\infty,
```

such that each $`\chi(h_j)`$ varies by at most $`\tau`$ over these indices for $`\chi\in\mathcal F`$. Indeed choose a prime in $`[(\log N)^2,2(\log N)^2]`$ not dividing $`M`$, by the prime number theorem. Use sufficiently many but a bounded number of consecutive powers, and pigeonhole on the arcs used above. The number of powers depends on $`\tau`$ but $`J`$ does not.

For a common uniform $`t\in G`$ evaluate the list at $`t/h_j`$. The estimate (10) and the variation on $`\mathcal F`$ give

```math
\|X(t/h_j)-X(t/h_1)\|_{L^2(t)}\le4\tau+o(1).
```

Also $`\mathbb E X=q`$, $`X\ge0`$ and $`\mathbb E X^2\le q+o(1)`$, so for $`b=c/2`$,

```math
\mathbb P\{X(t/h_1)\ge b\}\ge
  \frac{(q-b)^2}{q+o(1)}\ge c/5
```

for all large $`N`$. By (11), (12) and the shift estimate, for sufficiently small fixed $`\tau`$ depending only on $`c`$, the number and dimensions of the systems and $`J`$, there exists a $`t`$ in that event such that for every block and every $`j`$,

```math
\frac12 X(t/h_1)I_{r_d}\ \le G_d(t/h_j)\le\
2 X(t/h_1)I_{r_d}. \tag{13}
```

Indeed apply Chebyshev to the finitely many matrix entries. The order here is positive semidefinite.

For each $`j`$ take all labels contributing to $`X(t/h_j)`$. Each has an integer $`n_i\in[W,CW]`$ in the support of $`\Lambda`$ with $`n_i\equiv t y_i/h_j\bmod M`$. Set $`a_i=h_j n_i`$. Since $`h_J C W<M`$ for large $`N`$, all such markers are the unique positive representatives below $`M`$. The label sets for different $`j`$ are disjoint by separation.

Finally, suppose a nonzero collection of coefficient vectors $`u_d`$ annihilates (1) on the union, using the coordinates of (12). Fix any large constant $`K`$. At some $`j`$ the largest of the numbers

```math
(h_j W)^d\|u_d\|
```

exceeds each other positive one by a factor greater than $`K`$. Indeed each pair of distinct nonzero terms can be within a factor $`K`$ at at most one scale. Let $`d_*`$ be the maximizing index. Use the weighted Euclidean norm on that group of labels with weights $`|G|\Lambda(n_i\bmod M)/n'`$ defining $`G_d(t/h_j)`$. By (13), the norm of $`a_i^{d_*}u_{d_*}^\top v_{i,d_*}`$ is at least

```math
(h_jW)^{d_*}\|u_{d_*}\|\sqrt{X(t/h_1)/2}.
```

The sum of the norms of the other terms is at most $`2D C^D/K`$ times this bound. Taking $`K>2D C^D`$ gives a contradiction by the triangle inequality. This proves the required span.

We can impose distinctness of the designated large primes. The largest mass of $`\Lambda`$ at any integer is $`W^{-1}N^{o(1)}`$ or smaller by the fixed-fold divisor bound and the individual weight bounds, including $`U^{-1}N^{o(1)}`$ for $`\omega`$ directly from its construction. For each $`j`$ and fixed prime $`p>P`$, at most $`(CW/p)N^{o(1)}`$ labels can have $`n_i`$ divisible by $`p`$. This follows by counting such integers and using the multiplicity hypothesis. Consequently deleting those labels changes each matrix entry in (13) by at most

```math
\frac{M}{NP}N^{o(1)}=N^{-\epsilon/8+o(1)}.
```

The same conclusion holds for deleting any fixed number of these primes. Thus the full span still holds, allowing slightly weaker constants in (13). Choose spanning rows successively for the finitely many systems, forbidding all primes already used as designated factors of earlier rows. This proves the proposition.
