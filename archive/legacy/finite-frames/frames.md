# Frames and two time coordinates

[Results](README.md) · [Positive entropy](positive.md)

## 1. A test at one place

Almost surely at every prime $`p`$ each of the two coordinate lists $`\lambda_p,u_p`$ in any rational basis is rationally independent. Indeed [absolute continuity](../finite-siegel/README.md#1-the-two-rational-spaces) excludes zero in that coordinate simultaneously for all nonzero elements of $`U,V`$.

**Lemma 1.** Almost surely the only rational endomorphisms taking $`\lambda_p`$ to a scalar multiple of itself by pullback are rational scalars. Any two rational isomorphisms between $`U_i`$ and $`U_j`$ taking $`\lambda_{j,p}`$ to a scalar multiple of $`\lambda_{i,p}`$ by pullback are rational multiples of each other.

Indeed let $`E=\lambda_p(U)`$, a finite-dimensional rational space inside $`\mathbb Q_p`$. Its multipliers $`c`$ with $`cE\subset E`$ form a finite extension of $`\mathbb Q`$ by finite dimension and injectivity for $`c\ne0`$. Fix any one of the countably many nonzero algebraic $`c\in\mathbb Q_p`$. On the event that it is such a multiplier, the corresponding rational automorphism $`M`$ of $`U`$ is unique by injectivity of $`\lambda_p`$. It is preserved under every rational dilation since $`U\subset F`$ and its physical evaluation are unchanged. These are measurable tests by enumerating rational matrices in measurable bases. By [the preserved map lemma](../finite-blocks/spaces.md#1-linear-dependence), $`M`$ acts by an idèle $`b`$ on $`U`$. The minimal polynomial of $`c`$ kills $`M`$ by injectivity and hence vanishes at every $`b_\ell`$ since $`\lambda_\ell`$ is nonzero. An irreducible polynomial of degree greater than one cannot have a root in every $`\mathbb Q_\ell`$, by [Chebotarev and a derangement](../prime-directions/pairs.md#3-rational-obstructions). Thus only rational scalars occur.

The second assertion follows by composing one map with the inverse of the other.

Fix a first prime $`p_1`$. A map $`M:U_i\to U_j`$ is **compatible** at $`p`$ when for some $`c_p\in\mathbb Q_p^\times`$

```math
\lambda_{j,p} M=c_p\lambda_{i,p},\qquad
M u_{i,p}=c_p u_{j,p}. \tag{4}
```

If compatible at every prime it gives (1), since $`b=\lambda_j M u_i`$ and its inverse $`\lambda_i M^{-1}u_j`$ both lie in $`F`$. Thus for any two indices from distinct blocks, there is a finite set of primes including $`p_1`$ on which no single rational isomorphism is compatible everywhere. Indeed if there is a map compatible at $`p_1`$, Lemma 1 specifies it up to rational scalar. Add one prime where it fails. All tests are independent of any choice of scale or bases and unchanged under (3). They are measurable by countable enumeration in measurable bases.

For [Theorem 1](README.md#1-a-product-law) it suffices to prove the finite-dimensional assertion on any prescribed finite list of primes. By increasing our list and exhausting by the preceding invariant events we may therefore assume there is no compatible isomorphism on the list for any two chosen indices. We can also impose positive lower rate bounds and

```math
0<c\le h\Delta_i\le C \tag{5}
```

for every selected index. These too are invariant restrictions by [the covolume calculation](../finite-siegel/lattices.md#2-physical-restrictions). We only use restrictions with positive probability. Write $`m_h`$ for the conditional probability at $`h`$ including the frame choices below.

## 2. Adèlic matrices

In one factor use row vectors in a basis of $`D`$ with positive orientation in the chosen real frame. Write $`g_\infty\in SL_d(\mathbb R)`$ for the matrix reading out the normalized real vectors, so $`|v g_\infty|=\Delta^{-1/d}|v|_h`$. At each finite prime use $`g_p\in SL_d(\mathbb Z_p)`$ with first column giving $`\lambda_p`$ and the remaining columns reading out the coordinates of $`P_p v`$ in a basis of $`M_p`$. Such a choice exists by (2) and $`d\ge2`$. Then

```math
g_p e_1,\qquad e_1^{\mathsf T}g_p^{-1}
```

give respectively the column of the physical form and the row representing the drift. Randomize the hidden frame independently under the compact group $`SL_{d-1}(\mathbb Z_p)`$ at every prime. These choices give a well-defined law on $`SL_d(\mathbb Q)\backslash SL_d(\mathbb A)`$ for $`\mathbb A=\mathbb R\times F`$. A change of oriented lattice basis is by a common integral left matrix and the hidden choices with fixed determinant form a single compact orbit. Measurable bases suffice throughout, by enumeration for lattices and local coordinate elimination for (2).

Take a common multiple $`R`$ of the dimensions, $`q=t^R`$ with $`t>0`$ rational. Under (3) the [new ordinary lattice](../finite-siegel/lattices.md#2-physical-restrictions) is

```math
q\Lambda(q^{-1}K),\qquad
\Lambda(L)=\{v\in U:Pv_f\in M_f,\ \lambda(v_f)\in L\}.
```

In the old basis let the rows of $`C`$ be a basis of $`\Lambda(q^{-1}K)`$ with determinant $`1/q`$. Now use the rows of $`q C`$ as the new basis. The hidden module becomes $`q M_f`$, the new norm at $`qv`$ agrees with the old at $`v`$ and $`\Delta'=\Delta/q`$. Thus choices with the correct new frame laws are

```math
g'_\infty=q^{1/d} C g_\infty,\qquad
g'_f=C g_f\,\operatorname{diag}(q,1,\ldots,1).
```

Indeed we transported the real isometry and used $`q`$ times the old hidden bases. The common rational left factor $`q^{1/d} C`$ has determinant one. Consequently the induced right action is identity at infinity and at every finite place is

```math
a_d(t)=\operatorname{diag}
(t^{R-R/d},t^{-R/d},\ldots,t^{-R/d}). \tag{6}
```

The law with time measure $`dh/h`$ and conditioned frames $`m_h`$ is invariant for this action with $`h\mapsto t^R h`$. This is a simultaneous statement for the finite tuple, with measurable identities for each of countably many $`t`$.

## 3. Disjoint pairs

Enlarge our prime list to disjoint pairs $`(p_j,q_j)`$ with $`p_j>q_j`$, at least two pairs. The initial prime $`p_1`$ may be fixed above 2 from the start. Put $`S_f`$ equal to this list and $`S=S_f\cup\{\infty\}`$. Use the projection to

```math
X_d=\Gamma_d\backslash SL_d(\mathbb Q_S),\qquad
\mathbb Q_S=\prod_{v\in S}\mathbb Q_v,\qquad
\Gamma_d=SL_d(\mathbb Z[S_f^{-1}]).
```

Take any representative integral outside $`S`$ and keep the selected components. Two such representatives differ by $`\Gamma_d`$ on the left. The matrices above were integral at every finite place. Conversely every point of $`X_d`$ has such finite integral representatives, by [ordinary lattice reduction](../prime-directions/pairs.md#2-a-finite-set-of-places). Right average at each chosen finite place by $`a_d(\mathbb Z_\ell^\times)`$ with Haar probability, independently over factors and places. This preserves the normalized ordinary lattice and both summands of (2), and preserves (4). It allows us to ignore unit factors of (6) when passing between the averaged measures.

Take independent uniform variables $`s_j\in[0,\log q_j)`$, and set

```math
\log h=L_0+R\sum_j s_j \tag{7}
```

for any fixed $`L_0\in\mathbb R`$. Given this base, use the projected, averaged law at $`h`$. Call the resulting probability on the base and $`X=\prod_i X_{d_i}`$ the split law. The distribution of $`\log h`$ is boundedly absolutely continuous on a compact interval and has positive density on its interior. There are commuting invertible transformations $`T_j`$ preserving this probability. They act on the base only in the indicated coordinate,

```math
s'_j=s_j+\log p_j-k_j\log q_j\in[0,\log q_j).
```

On the frames they act by (6) at $`p_j`$ with $`t=p_j`$ and at $`q_j`$ with $`t=q_j^{-k_j}`$, identity elsewhere. In fact the new time in (7) is $`(p_j q_j^{-k_j})^R h`$. Use the simultaneous law in §2 on the finitely many branches, followed by the unit averages. The integer $`k_j`$ is positive and bounded and its sum over $`n`$ iterates is $`n\log p_j/\log q_j+O(1)`$.

Write $`A=T_1`$ and $`B=T_2`$. Let $`W`$ be the product over the lattice factors of the following two additive shear groups, identity elsewhere. At $`p_1`$ use upper right blocks connecting the first coordinate to the others, with identity on the diagonal. At $`q_1`$ use lower left blocks. Under $`A`$ their right displacements $`w`$ transform by $`w\mapsto a^{-1}w a`$ with $`a`$ given by its branch. This multiplies the shear entries by $`p_1^{-R}`$ and $`q_1^{-R k_1}`$ respectively, expanding at both primes. Crucially each scalar is common to all dimensions. For $`B`$ let $`V_+`$ be the corresponding expanding group at the second pair. These two groups act freely because any rational left stabilizer would have to be identity at infinity. The transformation $`A`$ commutes with every $`V_+`$ translation and $`B`$ with every $`W`$ translation.

Our aim is to prove that conditional on the base, the split law on $`X`$ is product Haar. The intermediate arguments apply also on any nonempty subtuple with the same base, $`R`$ and actions, and to any invariant probability dominated by a constant times that projected law.
