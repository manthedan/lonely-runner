# A marked pair estimate with arbitrary translated gcd data

[Main results and proof index](README.md)

Let $`V\subset[1,N^C]`$ consist of at most $`N`$ distinct positive integers for fixed $`C\ge1`$. Fix $`k\ge1`$. For each $`v`$ prescribe arbitrary residues $`\lambda_{v,1},\ldots,\lambda_{v,k}\bmod v`$ and a mask $`f_v(h)\in[0,1]`$ depending only on

```math
\big(\gcd(h-\lambda_{v,j},v)\big)_{1\le j\le k}.
```

At the centers $`h/v`$ take intervals of time radius $`a/(Nv)`$ with weights $`f_v(h)`$. Use real lifts. Let $`\mu_v`$ be the mean sum of weights of the occupied intervals of this row on the time circle. The other family on $`V`$ can use a second set of translated gcd data and masks, radius $`b/(Nw)`$ and means $`\mu'_w`$. Write $`D_{vw}`$ for the integrated product from **distinct** centers on the two rows. Put $`H(v,w)=\max(v,w)/\gcd(v,w)`$.

**Theorem.** Uniformly for $`0\le a,b\le2`$ and $`R\to\infty`$,

```math
\sum_{RN<H(v,w)\le2RN}|D_{vw}-\mu_v\mu'_w|
  \ll_{C,k} R^{-1/100}. \tag{1}
```

In particular the same bound up to a constant holds summed over $`H>RN`$. There is no assumption on multiplicities at identical centers or on monotonicity of the masks. The new issue for translated inputs is that a large prime dividing just one reduced speed can select an arbitrary residue of the determinant. In §2 we use a graph extraction to exclude precisely those exceptional pairs.

## 1. Graph estimates

Write $`v=GA,w=GB`$ with $`\gcd(A,B)=1`$ and $`G=\gcd(v,w)`$. Let $`D=AB`$. Fix

```math
J=10^6(C+2),\qquad \alpha=1/(100J),\qquad
W(D)=\prod_{p\mid D}(1-p^{-\alpha})^{-1}.
```

We use the following consequences of the [maximizing graph calculation](../period-grid/power.md#1-reduced-prime-factors). For fixed $`M\ge0`$ and two dyadic speed ranges with $`n_1,n_2`$ speeds, any bipartite graph of density $`\rho>0`$ whose edges have $`D/W(D)^M\le B_0`$ satisfies

```math
\rho^{5/2} n_1 n_2\ll_{C,M} B_0. \tag{2}
```

The proof there is unchanged by these weights. Indeed $`W(p)^M=1+O_{C,M}(p^{-\alpha})`$ for large primes. The exceptional edge sum after maximizing is bounded by a constant times $`\sum_{p>P_0}p^{-27/25}`$ as there, and

```math
\sum_{j\le X}W(j)^{2M}\ll_{C,M} X
```

by the convergent product of $`1+(W(p)^{2M}-1)/p`$. The box count in that proof uses just this bound. Also $`F/W(F)^M\gg_{C,M}1`$.

In particular, among $`H(v,w)\le2RN`$, the pairs with $`W(D)>R^{1/1000}`$ number $`O_C(N^2 R^{-5})`$. For dyadic speed indices $`i,l`$ take $`M=20000`$ in (2), since

```math
D\le 8 R^2 N^2 2^{-|i-l|}.
```

The resulting edge count is $`O_C((N^2 R^{-18} 2^{-|i-l|})^{2/5}(n_i n_l)^{3/5})`$ per pair of ranges. Sum by Cauchy on the index differences, using $`\sum_i n_i^{6/5}\le N^{6/5}`$.

For clarity we recall the structural information for $`M=0`$. Given the original graph in two dyadic ranges put $`Z_0=\rho^{5/2}n_1 n_2`$ and suppose $`D\le B_0`$ on every edge. In the same maximizing graph there are positive integers $`z_1,z_2`$, with $`Z=\operatorname{lcm}(z_1,z_2)`$ and $`F=(Z/z_1)(Z/z_2)`$, satisfying

```math
F^{1/10}\ll B_0/Z_0.
```

At least $`\gg Z_0 F^{-9/10}`$ edges admit the representations

```math
v=z_1 r/s,\quad w=z_2 u/t,\quad s\mid z_1,\quad t\mid z_2,
  \qquad
A=(Z/z_2)rt,\quad B=(Z/z_1)us \tag{3}
```

in lowest terms in each endpoint fraction. Indeed the proof of (2) gives these scales, at least half the maximizing edges good, and a good edge with $`B_0\gg F(\rho')^2 n'_1n'_2`$ for the final density and sizes. Compare this with $`(\rho')^{5/2}n'_1n'_2 F^{9/10}\gg Z_0`$. The identities in (3) follow by dividing $`\operatorname{lcm}(v,w)=Z r u`$ by $`w`$ and $`v`$.

## 2. Exceptional large primes

Let $`\lambda_v`$ be any one integer residue per left vertex. We claim there are $`O_C(N^2 R^{-3})`$ pairs with $`H\le2RN`$ such that

```math
p\mid A,\qquad p>R^J,\qquad
n\equiv B\lambda_v\pmod p,\qquad 0<|n|\le8R
\tag{4}
```

for some prime $`p`$ and integer $`n`$. The same bound holds with sides switched. Only $`R\le N^{1/10^6}`$ needs consideration, since otherwise $`R^J>N^C`$.

Suppose there are at least $`N^2 R^{-3}`$ such edges. By (2) with $`M=0`$ and the same dyadic summation, those with $`2^{|i-l|}>R^{20}`$ contribute $`O(N^2R^{-36/5})`$. For the remaining index differences, pairs of ranges with either size below $`N R^{-7}`$ contribute $`O(N^2 R^{-7}\log R)`$. Hence some pair of dyadic ranges has both sizes at least $`N R^{-7}`$ and density at least $`R^{-4}`$ of the indicated edges, so $`Z_0\ge N^2 R^{-24}`$.

Take $`B_0=4R^2 N^2`$ in (3). Thus $`F\le R^{300}`$ for large $`R`$, and we have at least $`N^2 R^{-300}`$ represented edges. The number of represented left vertices with $`rs\le U`$ is $`O(U)`$, since $`r/s`$ lies in a fixed factor-two interval, which bounds $`r,s`$ individually with product of bounds $`O(U)`$. The same estimate holds on the right. Remove vertices with either $`rs<N R^{-400}`$ or $`ut<N R^{-400}`$. Then $`rs,ut\le N R^{410}`$ by (3). Consequently there are bounds

```math
r\le L_1,\quad s\le S_1,\quad u\le L_2,\quad t\le S_2,
  \qquad L_i S_i\le N R^{420}.
```

We may also assume $`S_2\le N^{1/8}`$, removing fewer than $`N^{9/10}`$ right vertices. Indeed $`z_2=wt/u\le N^{C+2}`$, so there are at most $`N^{o(1)}`$ possible $`t`$, and for $`t>N^{1/8}`$ one has $`u\le N^{7/8}R^{410}`$. At least $`N^2 R^{-310}`$ edges remain.

For a prime in (4) we have $`p\mid rt`$ since $`Z/z_2\le R^{300}`$. The fraction of the integer box in $`r,s,t`$ meeting this condition is at most $`2/p`$. For fixed $`r,s,t,p,n`$ the congruence in (4) forces $`u`$ into a single residue modulo $`p`$ if it is possible at all, by $`B=(Z/z_1)us`$ and $`p\nmid n`$. It is important here that $`\lambda_v`$ was chosen independently of the right vertex. Hence the number of edges is at most

```math
\ll R (L_1S_1)(L_2S_2)\!
\sum_{R^J<p\le N^C}\left(\frac1{p^2}+\frac1{pL_2}\right)
  \ll_C N^2 R^{841}\left(R^{-J}+\frac{\log N}{L_2}\right).
```

Since $`L_2 S_2\ge NR^{-310}`$ by the number of right vertices and $`S_2\le N^{1/8}`$, we have $`L_2\ge N^{1/2}`$. The bound is $`o(N^2 R^{-310})`$, a contradiction. This proves the claim.

## 3. The local probability spaces

Take $`RN<H\le2RN`$. The determinant $`n=Bh-Ah'`$ for centers $`h/v,h'/w`$ has $`G`$ representatives per period, chosen uniformly by

```math
h=xn+A l,\qquad h'=zn+B l,
  \qquad Bx-Az=1,\quad l\bmod G.
```

Write $`\Phi`$ for the real overlap length of the intervals as a function of their displacement. Use weights

```math
b_n=N^2 G\,\Phi(n/(GAB))\mathbf1_{n\ne0}.
```

They have support in $`|n|\le8R`$, and every residue class modulo $`d\ge1`$ has weight

```math
4ab/d+O(1/R). \tag{5}
```

Indeed before omission of the origin the real kernel has integral $`4ab`$, and height and total variation $`O(1/R)`$.

Then $`N^2D_{vw}`$ equals $`\sum_n b_n`$ times the conditional mean of the mask product at determinant $`n`$, with the sum acting on both factors. At uniform $`n\bmod\operatorname{lcm}(v,w)`$ the outputs $`h\bmod v,h'\bmod w`$ are independent and uniform by the determinant-one substitution. Indeed we may first average $`l`$ over the whole lcm, since both outputs have period $`G`$ in $`l`$. Conditional on fixed $`n`$ the CRT coordinates of $`l`$ at distinct primes are independent. Each output used by the mask at a prime is the tuple of valuations at its prescribed translates, capped by the respective speed exponent. We allow the zero translate too, enlarging $`k`$ by one. All implicit constants below may depend on $`C,k`$.

At $`p\mid G,\ p\nmid D`$, the output tuples on the two sides have fixed uniform-input marginal distributions at every $`n`$. Write $`T_p(n)`$ for the conditional expectation operator from centered functions of one tuple to centered functions of the other in their probability $`L^2`$ spaces.
Use $`\Lambda,\Lambda'`$ for the two sets of translates on this pair and let

```math
\mathcal R_p=\{B\lambda-A\lambda':
\lambda\in\Lambda,\ \lambda'\in\Lambda'\}.
```

Use arbitrary integral representatives in this set. We need three elementary facts.

* At a common prime as above the average of $`T_p(n)`$ over $`n\bmod p^{\nu_p(G)}`$ vanishes, by independence. We have $`\|T_p(n)\|\le1`$ and, if $`n`$ avoids $`\mathcal R_p`$ modulo $`p`$, also $`\|T_p(n)\|\ll_k 1/p`$. In the latter case the two events that at least one valuation on the corresponding side is positive are disjoint and have probabilities at most $`(k+1)/p`$. For a centered test of norm one its value at the all-zero tuple is $`O_k(p^{-1/2})`$ by Cauchy whenever $`p>2(k+1)`$. The product expectation on disjoint events is the negative product of these two constant values. Use the trivial bound at smaller primes.
* At a common prime the full joint distribution is determined by the valuations $`\nu_p(n-r)`$ for $`r\in\mathcal R_p`$, capped at $`\nu_p(G)`$. Indeed prescribe lower bounds on all output valuations. These give congruences on $`l`$ to various prime powers. On the same side compatibility is independent of $`n`$. Across sides the congruences with exponents $`i,j`$ are compatible exactly when $`n\equiv B\lambda-A\lambda'\bmod p^{\min(i,j)}`$. Once they are compatible the probability depends only on the exponents. Lower-bound events determine the distribution.
* At a reduced prime $`p\mid D`$ write $`e=\max(\nu_p(v),\nu_p(w))`$. The joint distribution $`F_p(n)`$ is likewise determined by the valuations at $`\mathcal R_p`$ capped at $`e`$. Indeed suppose $`p\mid A`$, $`\nu_p(A)=a_0`$. Then $`h'`$ may be taken uniform on its prime coordinate, and $`h=(n+A h')/B`$ there with the additional $`a_0`$ digits. A lower bound $`i`$ on $`\nu_p(h-\lambda)`$ first requires $`n\equiv B\lambda\bmod p^{\min(i,a_0)}`$.
 If $`i>a_0`$ one also gets a congruence on $`h'`$ modulo $`p^{i-a_0}`$. Compatibility with a prescribed lower bound $`j`$ at $`\lambda'`$ requires $`n\equiv B\lambda-A\lambda'\bmod p^{\min(i,a_0+j)}`$. This proves the assertion by the same argument. Switch sides when $`p\mid B`$.

## 4. A bound on common-prime contractions

Put $`K=R^{1/10}`$. For any $`d\le K`$ and residue $`c\bmod d`$, and any nonempty subset $`S`$ of common primes $`p\mid G,\ p\nmid Dd`$, we have

```math
\left\|\sum_{n\equiv c\bmod d}
b_n\bigotimes_{p\in S}T_p(n)\right\|
  \ll_k R^{-1/40}/d. \tag{6}
```

If any $`p>K`$, bound the tensor norm by just the corresponding factor's norm. The exceptional residues in $`\mathcal R_p`$ contribute $`O_k(1/(dp)+1/R)`$ by (5) and CRT, and the rest cost $`O_k(1/(dp))`$.

If instead $`\prod_{p\in S}p\ge K`$ with $`p\le K`$ for every $`p`$, choose a subproduct $`P'`$ between $`K`$ and $`K^2`$. The product of the norm bounds in the first fact of §3 over this subproduct, using the minimum with one, has uniform mean modulo $`P'`$ at most $`C_k^{\omega(P')}/P'\ll_k (P')^{-1/2}`$, where $`\omega`$ counts distinct prime factors. Apply (5) modulo $`dP'`$ to conclude.

Now write $`P=\prod_{p\in S}p<K`$. Let $`z(n)`$ be the product over $`p\in S`$ of

```math
p^{\max_{r\in\mathcal R_p}\min(\nu_p(n-r),\nu_p(G))}.
```

For $`z(n)=z\le K`$ the tensor is determined by the residue modulo $`zP`$. If this uses a digit beyond a capped exponent, lift the uniform law of $`n`$ to a common multiple of the required moduli, with no change to the outputs. There are at most $`P C_k^{\omega(P)}`$ such residues for each $`z`$, since the positive exponents prescribe membership in one of at most $`(k+1)^2`$ classes to that power.
 By (5), replacing this part by $`4ab/d`$ times the uniform CRT average there costs $`O_k(KP C_k^{\omega(P)}/R)`$ in norm.

For $`z(n)>K`$ some divisor $`e`$ of $`z(n)`$ satisfies $`K<e\le K^2`$ by multiplying the factors one by one. Both the actual and uniform terms are bounded in norm by

```math
\ll_k C_k^{\omega(P)}
  \left(\frac{K^2}R+\frac{K^{-1/2}}d
  \prod_{p\mid P}(1-p^{-1/2})^{-1}\right).
```

Indeed the event $`e\mid z(n)`$ lies in at most $`C_k^{\omega(P)}`$ classes modulo $`e`$. The product of the constants and the Euler factors is $`\ll_k P^{1/10}`$ by bounding each prime larger than a fixed threshold. The full independent CRT average vanishes by §3. These estimates imply (6).

## 5. The reduced primes

Exclude the $`O_{C,k}(N^2 R^{-3})`$ exceptional edges of §§1–2, using both orientations in (4) and all the prescribed translates. For reduced primes $`p>K`$, set all output valuations on both sides to zero. In the determinant sum this costs $`O_{C,k}(R^{-1/20})`$ in the normalized probability comparison, as follows.

Suppose $`p\mid A`$. On the right the chance that any prescribed valuation was positive is $`O_k(1/p)`$ for every $`n`$. On the left it requires $`n\equiv B\lambda\bmod p`$ for a translate $`\lambda`$. No such event occurs at $`p>R^J`$ by (4). For $`K<p\le R^J`$ its summed cost under $`b_n`$ is $`O_k(1/p+1/R)`$ by (5). The other orientation is identical. Use

```math
\sum_{\substack{p\mid D\\p>K}}\frac1p
  \le K^{\alpha-1}\log W(D),\qquad
\#\{p\mid D:\ p\le R^J\}\le R^{J\alpha}\log W(D).
```

The same cost bound under the uniform CRT law follows directly by the union bound.

It remains to handle $`p\mid D,\ p\le K`$. By §3 the probability vector $`F_p(n)`$ of the two output tuples has an expansion

```math
F_p(n)=F_{p,0}+\sum_{j=1}^e\ \sum_{r\in\mathcal R_p\bmod p^j}
c_{p,j,r}\mathbf1_{n\equiv r\bmod p^j}
```

where repeated classes are counted once, $`F_{p,0}`$ is a probability vector and the signed vectors $`c`$ have $`\ell^1`$ norm at most two. To see this, on each residue class on the tree of the listed residues, assign the common distribution for inputs leaving the tree on the next digit, using any probability vector if no such exit exists. At depth $`e`$ use the actual distribution. The values for inputs exiting together are indeed the same, because all capped valuations are then determined. Take differences between a child and its parent, with the root giving $`F_{p,0}`$.

Multiply the expansions over the retained reduced primes. Keep terms whose combined modulus $`d`$ is at most $`K`$. Each term is a signed vector on one class $`n\equiv r\bmod d`$. At any fixed modulus the sum of the vector norms is at most $`C_k^{\omega(d)}`$ with $`C_k`$ enlarged as needed. The discarded part is bounded in summed $`\ell^1`$ norm, under both $`b_n`$ and the uniform CRT law, by

```math
\ll_k \sum_{\substack{K<d\le K^2\\p\mid d\ \Rightarrow\ p\mid D}}
C_k^{\omega(d)}(1/d+1/R)
  \ll_{C,k} K^{2+1/10}/R+K^{-1/4} W(D). \tag{7}
```

For the first estimate expand in a fixed order of the primes, stopping each term at its first crossing. If the current modulus is $`d_0\le K`$, combine all local terms starting at the first power $`p^j`$ with $`d_0p^j>K`$ into one error per residue at that power. Each has norm at most two there, by the difference between the actual distribution and the last retained probability vector. The remaining primes keep their full probability vectors.
 Thus the stopping moduli are at most $`K^2`$ and the same bound $`C_k^{\omega(d)}`$ applies. Use (5) on their supporting classes. For the last estimate use $`C_k^{\omega(d)}\ll_k d^{1/10}`$ and

```math
\sum_{p\mid d\ \Rightarrow\ p\mid D}\frac{C_k^{\omega(d)}}{d^{3/4}}
  =\prod_{p\mid D}\left(1+\frac{C_k}{p^{3/4}-1}\right)\ll_{C,k} W(D)
```

by primewise comparison beyond a fixed threshold.

## 6. Completing the comparison

For a retained term of modulus $`d`$ fix its output tuples at the reduced primes. Now the masks become bounded functions on products of common-prime spaces, with norms at most one. Decompose the two $`L^2`$ spaces orthogonally according to which prime coordinates are centered and which are constant. Each conditional operator respects the splitting by subsets because both marginal laws are fixed. By (6) the weighted operator on every nonconstant summand has norm $`O_k(R^{-1/40}/d)`$, which also bounds the norm on their orthogonal sum. On constants the multiplier is $`4ab/d+O(1/R)`$ by (5).

Thus we can replace the common-prime variables by independent ones and the weight by $`4ab/d`$ at total cost

```math
\ll_k \sum_{d\le K} C_k^{\omega(d)}
  \left(R^{-1/40}/d+1/R\right)\ll_k R^{-1/80}.
```

Use $`C_k^{\omega(d)}\ll_k d^{1/10}`$. These new contributions are exactly those obtained by the truncated expansion under the uniform CRT law with mass $`4ab`$. Restore the omitted parts there using (7) and the same large-prime bounds. Independence in §3 now gives $`N^2\mu_v\mu'_w`$. On the excluded edges the normalized error is $`O(1)`$ by (5) at modulus one. This proves (1).
