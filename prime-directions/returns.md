# Shears and the fast recurrence alternative

[Overview](README.md) · [Entropy](entropy.md) · [Eigenvalues](eigenvalues.md)

## 1. Which shears to use

Use [the finite-place action](pairs.md#2-a-finite-set-of-places). We will show that almost every $`A`$-ergodic component has a nontrivial $`A`$-normalized unipotent group of invariance. We use specific results of Einsiedler and Lindenstrauss from [Symmetry of entropy](https://arxiv.org/pdf/1803.07762) and [Rigidity of torus actions and unipotent recurrence](https://arxiv.org/pdf/2307.04163), called the symmetry and recurrence papers below. The results used from the latter, in particular Theorems 4.3 and 5.6, are stated for general linear algebraic groups in the arithmetic setting. We do not need an extension of their classification theorems to repeated weights.

Fix an ergodic component $`\tau`$ with the [positive entropy property](entropy.md). Use the convention $`a.x=xa^{-1}`$ as in the recurrence paper. The arithmetic lattice is $`\Delta_S`$ in $`G_S`$. The group $`A`$ of rank $`|S_f|\ge2`$ is of class $`\mathcal A'`$. It has positive real diagonal entries and, at each $`p`$, diagonal entries that are powers of $`p`$. Its nonzero coarse Lyapunov groups at each place $`v`$ are the two groups of off-diagonal shears. Indeed the weights are, up to sign, $`r\log t`$ at infinity and $`r k_p\log p`$ at $`p`$. No two different places give proportional forms on the exponent lattice. Write

```math
U_v=\left\{
\begin{pmatrix}1&0\\ z&I_{r-1}\end{pmatrix}:z\in\mathbb Q_v^{r-1}
\right\}.
```

This changes only the physical coordinate of any row. The expanding groups of $`a=b(2)`$ are $`U_2`$ and the transpose of $`U_\infty`$.

The entropy formula for coarse Lyapunov groups (recurrence paper §2) gives a positive contribution to $`h_\tau(a)`$ from one of these two groups. If it comes from the transpose and the opposite group $`U_\infty`$ does not have positive contribution for $`a^{-1}`$, then the symmetry paper, Theorem 1.1, gives a nontrivial translation stabilizer of the leafwise measures in that transpose, almost surely. To match quotient conventions use inversion between the left and right quotients.

Here the stabilizers are closed subgroups of a real vector group and transform under $`a^{-1}`$ by a fixed scalar contraction. Contracting any such subgroup repeatedly gives its real span as a limit of closed subgroups, by taking a basis in it and rounding coefficients. Recurrence of the stabilizer law therefore makes it a vector subspace almost surely, and ergodicity makes it constant since all of $`A`$ acts by scalars. Invariance of the measure under this subspace follows from the leafwise invariance criterion used in the proof of Lemma 5.5 of the recurrence paper.

Thus we may assume that $`U=U_v`$ for $`v=2`$ or $`\infty`$ has a positive entropy contribution $`\alpha=h_\tau(a,U)`$, using $`a=b(2)`$ or $`b(2)^{-1}`$ respectively.

## 2. Choosing a second element

Let $`w`$ be the other place from $`\{2,\infty\}`$. We can find $`b\in A`$ with the following properties for any prescribed large $`K`$.

* Conjugation by $`b`$ is neutral or expanding on $`U`$, with $`h_\tau(b,U)<\alpha/4`$, using zero in the neutral case.
* The absolute value of the nonzero logarithmic weight at $`w`$ is greater than $`K`$.

For $`v=2`$ take $`b=b(q^l)`$ for another fixed $`q\in S_f`$ and large $`l`$. For $`v=\infty`$ take $`b=b(2^k q^l)`$ with $`|k|`$ large and $`k\log2+l\log q`$ negative arbitrarily close to zero, possible by irrationality. Use the proportionality of contribution to weight on the expanding half-space as in the symmetry paper (1.1).

Let $`V`$ be the product of the expanding coarse groups for $`b`$ at the other places than $`v`$. It commutes with $`U`$ and

```math
G_b^+\ \subseteq\ U V\ \subseteq\ G_b^+ C_{G_S}(b),
  \qquad U\cap V=\{1\}.
```

Apply Theorem 4.3 of the recurrence paper with $`\kappa=1`$. Let $`\mathcal A_V`$ be the invariant sigma algebra of the leafwise measure map along $`V`$. If $`h_\tau(b\mid\mathcal A_V)\ge\alpha/4`$, the relative product formula, as in that paper §6.2, gives

```math
h_\tau(b\mid\mathcal A_V)
  \le h_\tau(b,U)+h_\tau(b,V\mid\mathcal A_V).
```

Thus the second term is positive. Lemmas 5.4 and 5.5 of that paper give the required nonzero unipotent group of invariance normalized by $`A`$, with local factors the points of algebraic unipotent groups.

## 3. Excluding fast returns by the pair estimate

The other alternative gives, for $`\tau`$-almost every $`x=\Delta_S g`$ and a sufficiently small fixed neighborhood $`B`$ of the identity, at least $`e^{\alpha j/4}`$ distinct matrices in $`\Delta_S`$ for every sufficiently large $`j`$, of the form

```math
\gamma=g h u g^{-1},\qquad
u\in a^j (B_1^U) a^{-j},\qquad
h\in\bigcap_{k=-j}^j b^k B b^{-k}. \tag{9}
```

Here $`B_1^U`$ is the fixed unit ball in $`U`$. Indeed an independent return $`x u^{-1}=x h`$ gives such a matrix. If two matrices coincide then $`u_1u_2^{-1}=h_1^{-1}h_2`$, contrary to independence for small enough $`B`$, exactly as in the recurrence paper §6.3. Use $`g`$ with integral finite components, and take $`B`$ with integral finite components.

The matrices have entry heights $`\le e^{C j}`$ for large $`j`$ with $`C`$ depending only on $`r,S,a`$, independently of $`b`$ and $`K`$. Indeed only the component at $`v`$ grows in the conjugated coordinates, at most exponentially by the choice of $`a`$. This bounds the numerators and denominators using integrality outside $`S`$. At $`w`$ each off-diagonal block of $`h_w`$ is $`O(e^{-K j})`$ by the two extreme conjugations. Thus $`g_w e_1`$ is a common approximate right eigenvector for all $`\gamma`$, with approximate eigenvalues $`(h_w)_{11}`$. Normalize the vector and apply [Lemma 3](eigenvalues.md#2-simultaneous-approximation) with $`\eta=e^{-Kj/2}`$, taking $`K`$ sufficiently large compared with $`C,r`$.

The resulting exact eigenvalues are $`S`$-units of heights $`\le e^{O_r(Cj)}`$ in one field of bounded degree. By the [unit count](eigenvalues.md#3-a-count-for-units) the number of values is polynomial in $`j`$. Restrict to a fiber of size at least $`e^{\alpha j/5}`$. For any two matrices of this fiber,

```math
\|(\gamma_1-\gamma_2)g_w e_1\|_w
  \le e^{-K j/(5r)} \tag{10}
```

for large $`j`$. For some row $`i`$ there are at least $`e^{\alpha j/(5r)}`$ distinct rows $`e_i^{\mathsf T}\gamma`$. Consider the rows $`e_i^{\mathsf T}\gamma g=e_i^{\mathsf T}g h u`$. Their real auxiliary coordinates have a fixed bound depending on $`g`$, and all finite auxiliary coordinates are integral since $`u`$ changes only the physical coordinates.

* For $`v=\infty`$ the rows are ordinary. Subtract one of them from the rest. They meet [the pair estimate](pairs.md#1-a-probability-bound) at $`x`$ with $`X=e^{2Cj}`$ after enlarging $`C`$ if needed, and $`m=2^{\lfloor K j/(5r\log2)\rfloor}`$ by (10) at $`w=2`$.
* For $`v=2`$ the physical coordinate at 2 has magnitude $`\le e^{Cj}`$, and all other finite coordinates are integral. Set $`l=\lceil Cj/\log 2\rceil`$. At the translated point $`x b(2)^l`$ take the rows obtained by right multiplying by $`b(2)^l`$ and scaling the row by $`2^l`$. These are ordinary, with unchanged real auxiliary coordinates. Subtracting one of them from the rest gives by (10) at $`w=\infty`$ the pair estimate tests with $`X=2^{r l} e^{-K j/(5r)}`$ and $`m=1`$.

Choose $`C`$ an integer and then $`K`$ so large that in each case $`X/m`$ decays exponentially. Take all positive integer bounds $`D_0`$ on the auxiliary coordinates. For each the events of (6) for these parameters are summable under $`\mu_S`$, also with the displayed translations by invariance. Therefore almost every point in almost every $`A`$-ergodic component belongs to just finitely many of the events for each bound. The parameters can be fixed before the components are chosen, even though $`b`$ depends on the component. For sufficiently large $`j`$ the number of distinct vectors in the preceding construction exceeds the threshold $`J`$ for the required bound. This contradiction excludes (9) and completes the unipotent invariance argument.
