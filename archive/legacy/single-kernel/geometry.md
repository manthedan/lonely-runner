# Integer directions transverse to a random matrix

[Main results and proof index](README.md)

The following estimates are for fixed dimensions. For a matrix of independent integral columns $`V`$ in $`\mathbb Z^D`$, let $`g(V)`$ be the index of their span in its saturation. This equals the gcd of the maximal minors. Write

```math
H_V=\ker V^T\cap\mathbb Z^D.
```

A primitive matrix means one with $`g(V)=1`$. The covolume of $`H_V`$ in its span is

```math
\det H_V=\sqrt{\det(V^TV)}/g(V). \tag{1}
```

Indeed a basis of the saturated span can be extended to a unimodular basis. The last dual columns then form a basis of $`H_V`$, and their exterior product has the same norm as the exterior product of the initial primal columns. We use the [basis estimate](../progressions/bases.md#1-presentations) that if a lattice has independent vectors of lengths at most $`L`$ spanning its ambient space, it has a basis of lengths $`O_D(L)`$.

## 1. A typical transverse lattice

Take $`1\le s\le D-3`$, $`M_1\le\cdots\le M_s`$, $`M_1\to\infty`$, $`P=\prod_{a=1}^s M_a`$. Fix $`C>0`$ and sample $`W=(w_1,\ldots,w_s)`$ by taking the integer columns independently in $`[-C M_a,C M_a]^D`$ with equal probability. Let $`V_0`$ be any fixed matrix of $`b=0,1`$ or $`2`$ independent integer columns, allowing the empty matrix. Put $`V=(V_0,W)`$ and $`r=D-b-s\ge1`$.

**Lemma.** Given $`\epsilon>0`$, with probability at least $`1-\epsilon`$ for all sufficiently large $`N`$, the following hold with constants allowed to depend on $`\epsilon`$ and the fixed data.

* $`V`$ has full column rank, $`\sqrt{\det V^T V}\asymp P`$ and $`g(V)=O(1)`$.
* $`H_V`$ has a basis of lengths $`O(P^{1/r})`$ and shortest length $`\gg P^{1/r}`$.

The conclusions hold simultaneously for any fixed finite set of $`V_0`$, by the union bound.

### Appending one column

Suppose the assertions hold for an initial block $`V'`$ with corresponding product $`P'`$ using only its random columns. This is automatic for $`V_0`$. Put $`R=\operatorname{rank} H_{V'}\ge2`$, $`S=(P')^{1/R}`$, and let $`A`$ be a basis matrix of $`H_{V'}`$ with columns of size $`O(S)`$. By (1) their product volume is $`\asymp S^R`$, so the map $`A`$ expands lengths by factors comparable to $`S`$. In the next step use $`w`$ sampled with length parameter $`M`$, the next $`M_a`$.

For $`q=A^T w`$, each value has probability

```math
\Pr(q=q_0)\ll (MS)^{-R}. \tag{2}
```

In fact each nonempty fiber is a translate of the saturated span of $`V'`$. This lattice has rank $`D-R`$, covolume $`\asymp P'`$ and a basis of size $`O(M)`$ by the order of the length parameters and the basis estimate. Its translates contribute at most $`O(M^{D-R}/P')`$ points in the box, by adjoining the fundamental cells. Division by the number of choices of $`w`$ proves (2).

Put $`T=MS\to\infty`$. The vector $`q`$ has length $`O(T)`$. The probability that $`|q|<\gamma T`$ is $`O(\gamma^R)+o(1)`$ for fixed $`\gamma>0`$. Thus outside an arbitrarily small probability the distance of $`w`$ to the span of $`V'`$ is comparable to $`M`$, giving the new volume bound. For $`q\ne0`$, the probability that its coordinate gcd exceeds $`L`$ is

```math
\ll\sum_{l>L} l^{-R},
```

by counting nonzero multiples of $`l`$ in the box and using (2). Since $`H_{V'}`$ is saturated, $`A^T`$ maps $`\mathbb Z^D`$ onto $`\mathbb Z^R`$, with kernel the saturated span of $`V'`$. Therefore

```math
g((V',w))=g(V')\gcd(q_1,\ldots,q_R).
```

This proves the index bound outside a further small probability.

For any primitive integer $`a\in\mathbb Z^R`$ with $`0<|a|\le T`$, the number of integer $`q`$ of size $`O(T)`$ with $`a^T q=0`$ is $`O(T^{R-1}/|a|)`$. Indeed choose a largest coordinate of $`a`$, solve for the corresponding entry of $`q`$, and group the other entries modulo that largest coordinate in absolute value. The divisibility test has index exactly that modulus, by primitivity. Using (2) and summing over primitive $`a`$ of length at most $`\lambda T^{1/(R-1)}`$, the probability of any such orthogonality is $`O(\lambda^{R-1})`$ for $`0<\lambda<1`$. Since

```math
H_{(V',w)}=\{A a:a\in\mathbb Z^R,\ a^T q=0\},
```

its shortest length is then at least a fixed multiple of

```math
S\lambda T^{1/(R-1)}=\lambda(P'M)^{1/(R-1)}.
```

By (1) and Minkowski's second theorem the last successive minimum is $`O_\lambda((P'M)^{1/(R-1)})`$, giving the desired basis. At the finitely many steps allocate arbitrarily small exceptional probabilities successively, after fixing the constants at the preceding step. This proves the lemma. In particular no comparability of the $`M_a`$ is needed.

## 2. Translations preserving a second column

Put $`d=D-1`$ and allow $`r_0\ge0`$ further free variables called offsets. Take side lengths $`L_i\to\infty`$ for $`1\le i\le d`$, and assume

```math
P=o\big((\min_i L_i)^{D-s-2}\big). \tag{3}
```

Let $`u,v\in\mathbb Z^{D+r_0}`$ be fixed linearly independent columns. Fix positive integers $`b_0,l`$. Outside an arbitrarily small exceptional proportion of $`W`$ as in §1, a bounded positive integer $`g`$ exists with the following property. For each fixed $`0<\rho<1`$, every $`h\in g\mathbb Z^d`$ with $`|h_i|\le\rho L_i`$ has an integral lift $`D_h=(D_h^{\mathrm{lin}},D_h^{\mathrm{off}})`$ of size $`d`$ by $`D+r_0`$ satisfying

```math
D_h\equiv0\bmod l,\qquad
D_h^{\mathrm{lin}}W=0,\qquad
D_h v=0,\qquad
D_h u=b_0 h,\qquad
|(D_h)_{ij}|\ll \rho L_i. \tag{4}
```

The implicit constant and the bound on $`g`$ can depend on the exceptional proportion, independently of $`\rho`$. Take $`N`$ large enough depending also on $`\rho`$.

First let $`u,v`$ use only the first $`D`$ entries, writing the same letters for their linear parts. The lattice $`H_{(W,v)}`$ maps under $`u^T`$ onto $`g_0\mathbb Z`$ with $`g_0=g((W,v,u))/g((W,v))`$ by the quotient calculation in §1. In particular $`g_0`$ is bounded. Moreover the orthogonal projection of $`u`$ onto the real span of $`H_{(W,v)}`$ has length bounded below by the ratio of volumes in §1. Thus the least real norm needed to attain a value $`t`$ of $`u^T`$ in that span is $`O(|t|)`$. For $`t\in g_0\mathbb Z`$ there is an integral solution of size

```math
O\big(|t|+P^{1/(D-s-2)}\big).
```

Indeed the set of solutions is a translate of $`H_{(W,v,u)}`$ with covering radius of that order in the real solution space, by the basis bound. Apply this with $`h_i\in l g_0\mathbb Z`$ and $`t=b_0 h_i/l`$, then multiply the solution by $`l`$. This proves (4) by (3). The same proof with $`v`$ omitted handles one linear form.

For completeness split into linear and offset parts $`u=(u_1,u_2)`$ and $`v=(v_1,v_2)`$. If $`u_2`$ is outside the span of $`v_2`$, one fixed integral offset row killing $`v_2`$ and nonzero on $`u_2`$ gives all needed translations by scaling. If both offset parts vanish use the previous case. Otherwise $`v_2\ne0`$ and $`u_2=\alpha v_2`$ for a fixed rational $`\alpha`$. Choose a fixed integral row $`b`$ with $`b v_2\ne0`$, so

```math
(x,\,-(x v_1)b/(b v_2))
```

kills $`v`$ and evaluates on $`u`$ as $`x(u_1-\alpha v_1)`$. The linear column $`u_1-\alpha v_1`$ is nonzero. Use the one-form case, clearing the denominators of the form and of the displayed row by fixed integer multiples of the output step and translation. This proves (4) in all cases.

## 3. One prescribed value

We also use a counting consequence. For a fixed nonzero $`u\in\mathbb Z^{D+r_0}`$, consider integral matrices $`T=(J,H)`$ of size $`d`$ by $`D+r_0`$ with $`JW=Z`$ fixed and $`|T_{ij}|\ll L_i`$. Put $`k=D+r_0`$ and $`N_0=\prod_i L_i`$. Outside the same type of exceptional proportion the number of such matrices is

```math
O(N_0^{k-s}/P^d),
```

and with any prescribed value of $`Tu`$ the bound is $`O(N_0^{k-s-1}/P^d)`$. For the first bound, each row of $`J`$ is in a translate of $`H_W`$, of covolume $`\asymp P`$ and basis lengths $`o(L_i)`$ by (3) and §1. Count fundamental cells as above. For the second, solve for one free offset entry in each row if possible. Otherwise use the same volume argument on $`H_{(W,u_1)}`$ with the additional linear column. All these assertions may be imposed at once for finitely many columns and pairs.
