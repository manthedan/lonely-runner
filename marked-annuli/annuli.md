# The signed annuli and their common output spaces

[Main results and proof index](README.md)

[Tensor estimate](symbols.md)

## 1. The finite block

Use [the notation of the tensor estimate](symbols.md#1-statement). At each $`p\in\mathcal B`$ the local variables are $`a_p,l_p\in\mathbb Q_p`$, both with additive Haar measure normalized on $`\mathbb Z_p`$. Let $`v_p\in p\mathbb Z_p`$ be any coefficient, allowing zero. The coefficients can be measurable functions of a common auxiliary variable in a measure space. We use the formulas below fiberwise in that variable with uniform bounds. The input factors are

```math
h_0=1_{\mathbb Z_p}(a_p),\qquad
h_j=\frac{1_{\{\nu_p(a_p)=-j\}}}{\sqrt{p^j-p^{j-1}}}
  \quad(j\ge1).
```

They are orthonormal. In all these initial factors require $`l_p\in\mathbb Z_p`$ as well.

Take a bounded operator $`C`$, of norm at most one, on a space with the indicated finite variables, one real spectral coordinate $`\tau`$, and arbitrary additional multiplicity. The inner product is linear in the first entry. Assume $`C`$ commutes with the following operators.

1. Translations $`(a_p,l_p)\mapsto(a_p+b,l_p+v_p b)`$ for $`b\in\mathbb Q_p`$, and bounded multiplications in $`l_p`$.
2. For each $`p`$ a unitary with action on the current inputs and their local projections given by

```math
U_{1/p}f=e^{i\tau\log p}\,p f(a_p/p,l_p/p).
```

The action can include the simultaneous pullback by the unit $`1/p`$ at the other finite places. We require those other actions to fix the factors in use there. This holds for simultaneous unit rotations of radial inputs, since the projections below commute with such rotations.

It suffices that the commutations hold on a reducing subspace, extending the operator as zero on its orthogonal complement. In §4 the argument also works if the local formulas are realized only by isometries on the indicated vectors and their projected images.

Let $`D_c`$ denote multiplication by $`e^{-i\tau\log c}`$ for $`c>0`$. We require no commutation of $`C`$ with $`D_c`$. We shall use pairings $`\langle C f_R,f_L\rangle`$ with input frequency $`\tau'`$ for $`f_R`$ and output frequency $`\tau`$ for $`f_L`$. Multiplying a pairing by

```math
Z^r=e^{-ir(\tau-\tau')\log p}
```

means applying $`D_{p^{-r}}`$ to both entries before taking this pairing, as in the monomial convention of [Symbols §1](symbols.md#1-statement). In particular either side of the pairing may have unbounded frequency support.

## 2. The completed pairing

A vector on either side is a sum over tuples $`\mathbf j=(j_p)_{p\in\mathcal B}`$ of nonnegative integers of an outside factor $`f_{\mathbf j}`$ times the tensor of the corresponding $`h_{j_p}`$. The outside factor may depend on all remaining variables including the real frequency. Write $`B=\{p:j_p>0\}`$ on the left and $`B'`$ on the right. Fix the sizes $`b=|B|\ge b'=|B'|`$ with $`b\le C_0 H`$. Use $`s_L,s_R,w`$ as in Symbols, with $`\epsilon`$ small as specified after (2) there.

For each pair of tuples make the following local changes. Multiply the full resulting pairing by $`s_L^{-b}s_R^{-b'}`$.

* When both indices vanish, use the original factors. When both are positive, use the original factors times $`s_Ls_R`$.
* When only the left index is positive, say $`j`$, use the coefficient $`s_L`$ on $`h_j`$. If $`j=1`$ add

```math
(s_L-s_R(1+Z))\,\frac{h_0}{\sqrt{p-1}}
```

in place of that left factor.
* When only the right index is positive, say $`j`$, use the coefficient $`s_R(1+Z^{-1})`$ on $`h_j`$. If $`j=1`$ add

```math
\big(s_R(1+Z^{-1})-w\big)\,\frac{h_0}{\sqrt{p-1}}
```

in place of that right factor.

All coefficients act on the pairing by the monomial convention. Multiply the local expressions by expanding over choices, then sum over both tuples. For finitely many primes these rules already define a bounded form on the stated direct sums. Indeed each pattern of positive coordinates is one orthogonal sum of the original factors. Replacing a specified set of $`j=1`$ factors by $`h_0`$ times fixed constants is a bounded map on that sum. The number of patterns for each block is finite.

**Claim.** For vectors supported in the respective disjoint compact intervals of Symbols, the absolute value of this completed pairing is at most

```math
e^{-.07H}\|f_L\|_2\|f_R\|_2
\tag{7}
```

for all sufficiently large $`x`$. The same holds with reversed orientation by taking the adjoint and using the larger size on the left. Without restrictions on frequencies one has instead

```math
\exp(O_{\epsilon,C_0}(H))\,\|f_L\|_2\|(1+|\tau'|)f_R\|_2.
\tag{8}
```

The constants do not depend on the maximal values of the positive indices.

## 3. Exact prime projections

Suppress the prime index. Work on the subspace where $`l\in\mathbb Z_p`$ and the simultaneous translations by $`\mathbb Z_p`$ fix the vector. All the initial factors qualify. Let $`E`$ be the projection averaging the translations over $`p^{-1}\mathbb Z_p`$ with probability measure, and put $`D=1_{\{l\in p\mathbb Z_p\}}`$. The projections we need are

```math
P_A=E,\qquad
P_L=\begin{cases}
  (1-E)D(1-E)/(1-1/p),&\nu_p(v)=1,\\
  (1-E)D,&\nu_p(v)>1,
\end{cases}
\qquad P_N=1-P_A-P_L.
```

Indeed $`EDE=E/p`$ and $`DED=D/p`$ in the first case by counting the $`p`$ residues in the average. In the second case $`E,D`$ commute. These are orthogonal projections commuting with $`C`$ and summing to the identity. When treating coefficient fibers together assume $`C`$ also commutes with the cases of the displayed split, as it does when they belong to auxiliary base coordinates of a decomposable operator.

Put $`g_j=\sqrt p\,1_{\{l\in p\mathbb Z_p\}} h_j(a)`$. Omitting the real phase from $`U_{1/p}`$ gives the following exact images:

```math
e^{-i\tau\log p}U_{1/p}P_A h_0=p^{-1/2}g_0,\qquad
e^{-i\tau\log p}U_{1/p}P_A h_1=(1-1/p)^{1/2}g_0,\qquad
e^{-i\tau\log p}U_{1/p}P_A h_j=g_{j-1}\quad(j\ge2).
\tag{9}
```

To check them, $`E h_0=p^{-1}1_{p^{-1}\mathbb Z_p}(a)`$, $`E h_1=\sqrt{p-1}\,E h_0`$, and $`E h_j=h_j`$ for $`j\ge2`$, always keeping the initial $`l`$ condition. For $`P=P_N,P_L`$ we have

```math
P h_1=-P h_0/\sqrt{p-1},\qquad P h_j=0\quad(j\ge2),
\tag{10}
```

since $`h_0+\sqrt{p-1}h_1`$ is fixed by $`E`$.

The remaining estimates are

```math
\|P_L h_0-p^{-1/2}g_0\|\ll1/p,\qquad
\|P_L h_0\|^2=1/p+O(p^{-2}),\qquad
\|P_N h_0\|^2=1-2/p+O(p^{-2}).
\tag{11}
```

Indeed $`D h_0=p^{-1/2}g_0`$ and $`\|D E h_0\|=1/p`$. Also $`\|E D h_0\|=1/p`$ by $`DED=D/p`$ or by commuting. In the noncommuting case the squared norm of $`P_L h_0`$ is

```math
\frac{\|D(1-E)h_0\|^2}{1-1/p}
  =\frac{1/p-2/p^2+1/p^2}{1-1/p}=1/p,
```

and in the commuting case it is $`1/p-1/p^2`$. Subtracting the two squared norms from one proves the last equality.

## 4. Passing to one contraction per subset

Set $`c_p=\sqrt{1-1/p}`$. Include a factor $`c_p`$ in the outside coefficient at every $`j_p=1`$, on each side. For the calculations below this means dividing the local input at such an index by $`c_p`$, also on its replacement term in §2. Store the nonnegative indices

```math
\alpha_p=(j_p-1)_+
```

in an orthonormal basis of an additional multiplicity space. Group all the outside factors with a common $`B`$ (or $`B'`$) into a single vector, using these basis indices. The sum of their squared norms over the subsets is at most the original squared norm, since the subset and the additional indices determine the full tuple.

In the completed pairing project both sides to identical outcomes at every prime. These pairings sum to the original because the projections commute with $`C`$. For every outcome $`A`$ at $`p`$ apply $`U_{1/p}`$ to both sides by the same commutation. Write $`T`$ for the set of all primes with outcomes $`A`$ or $`L`$. The following contractions on the outside factors with additional indices will be used on each side:
* for $`p\in T`$ send the basis index $`\alpha_p`$ to $`g_{\alpha_p}`$,
* for $`p\notin T`$ kill positive indices and send index zero to $`P_N h_0/\|P_N h_0\|`$.

Thus for fixed $`T`$ their tensor product defines a common map $`J_T`$ and the compressed operator $`C_T=J_T^* C J_T`$ has norm at most one. The maps act independently of the outer subset indices $`B,B'`$ and of the real frequencies. There is no orthogonality requirement between vectors with different subsets after compression.

We check that the contribution from each prime agrees with (1) of [Symbols](symbols.md#1-statement), with $`u_p=s_Ls_R`$, up to the perturbations allowed there. In this verification an error of order $`O(p^{-3/2})`$ means a bounded number of terms of that size, each a matrix unit with a monomial in $`Z`$ and arbitrary contractions replacing the local maps on its two sides. Bounds uniform in any base coordinate suffice, since the normalized errors may be incorporated in those maps.

For $`p\notin T`$ the factor $`\|P_N h_0\|^2`$ multiplies the following matrix by (10):

```math
\begin{pmatrix}
1&-w/(c_p\sqrt{p-1})\\
  -s_R(1+Z)/(c_p\sqrt{p-1})&s_L s_R/(c_p^2(p-1))
\end{pmatrix}.
```

For example at the lower left the $`-s_L`$ from (10) combines with $`s_L-s_R(1+Z)`$ from the replacement. All entries use the same maps because every positive $`\alpha_p`$ is killed. By (11) this is $`M_{p,0}`$ to the stated accuracy.

For $`p\in T`$ add the two possibilities. For $`A`$, ignoring the replacement factors $`h_0/\sqrt{p-1}`$ in §2, the exact matrix from (9) is

```math
Z\begin{pmatrix}
1/p&s_R(1+Z^{-1})/\sqrt p\\
s_L/\sqrt p&s_L s_R
\end{pmatrix}.
```

The ignored replacements have size $`O(p^{-1})`$ after (9), against an opposite factor of size $`p^{-1/2}`$, and apply only for $`\alpha_p=0`$. For $`L`$, (10) and (11) make every entry except the upper left $`O(p^{-3/2})`$. At the upper left use $`p^{-1/2}g_0`$ on each side, giving $`1/p`$, with a remaining cost $`O(p^{-3/2})`$ by (11). This proves the formula for $`M_{p,1}`$ with the same maps as for $`A`$.

Finally expand the tensor product of the two formulas and their errors. On a set $`D`$ where errors were chosen, fix their local entries and monomials. Their products on each side are contractions, since the maps act fiberwise on distinct local variables and multiplication by a spectral phase is unitary. At primes outside $`D`$ the choices of $`A`$ and $`L`$ sum through a common contraction exactly as before. Composing the maps, $`C`$, and the adjoints, therefore gives a family of contractions indexed by subsets of $`\mathcal B\setminus D`$, with the errors at the primes of $`D`$ contributing only their scalar bound and a single matrix unit. These are the perturbations in [Symbols §1](symbols.md#1-statement). Applying (2) there with the size multiplier gives (7), while (6) there gives (8). This proves the claim.

For a realization by isometries only on specified test vectors, one needs precisely the Gram identities in the argument. Before compressing to the vectors just described one may extend the bounded form by zero on their orthogonal complement. Every contraction bound then follows by composition with the displayed local maps. We use this observation when the outside factors are obtained through limits.
