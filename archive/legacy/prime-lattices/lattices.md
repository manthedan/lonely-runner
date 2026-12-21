# A lattice over the adèles for a planar color

[Statement and proof index](README.md)

Use the data of [projection indices](drift.md#3-restriction-to-the-direction-space), on the preserved condition that the color is planar and $`\nu([0,\delta])<1/2`$. Put $`\mathbb A=\mathbb R\times\mathbb A_f`$. We will get a random point of

```math
SL_2(\mathbb Q)\backslash SL_2(\mathbb A).
```

The first coordinate in the associated row lattice is the physical one, including its finite marks. The second is auxiliary. No hypothesis of a lattice presentation of the original samples is made.

## 1. The two-sided system of projections

On the space of marked ergodic components, let $`R_d`$ be the map to the component under zero-residue projection modulo $`d`$. The maps preserve the law, and $`R_dR_e=R_{de}`$, with simultaneous versions on sets of full measure. Take a stationary extension $`(\xi_q)_{q\in\mathbb Q_{>0}}`$ with

```math
\xi_{q/d}=R_d(\xi_q).
```

Explicitly, for blocks of rational indices take a common positive integer multiple $`M`$ of all the indices, sample $`\xi_M`$ with the given law, and project to the other positions. The laws are consistent by passing to common multiples, and invariant under multiplying all indices by a positive rational.

Write $`D_*=D_U(\xi_1)`$ and work in its ordered basis, so that $`U=\mathbb Q^2`$ and $`D_*=\mathbb Z^2`$ in column coordinates. All the direction spaces in the extension agree by comparison with common multiples. Put

```math
D(q)=q^{-1}D_U(\xi_q)\subset\mathbb Q^2.
```

The [exact subgroup formula](drift.md#2-the-shape-and-the-subgroup) and the index on $`U`$ give

```math
\begin{aligned}
  D(q/d)&=D(q)\cap\{v:q\lambda(v)\in dK\},\\
  [D(q):D(q/d)]&=d,\qquad
    \overline{q\lambda(D(q))}=K.
\end{aligned} \tag{1}
```

In particular the real covolume of $`D(q)`$ in the chosen coordinates is $`1/q`$.

## 2. Recovering the second finite coordinate

Fix a prime $`p`$. Write $`\lambda_p`$ for the $`\mathbb Q_p`$-linear extension of the finite coordinate at $`p`$. It maps $`\mathbb Z_p^2`$ onto $`\mathbb Z_p`$, so its integral kernel in $`\mathbb Z_p^2`$ is a direct summand $`E_p`$ of rank one. Let $`M_j`$ be the $`\mathbb Z_p`$-span of $`D(p^j)`$, $`j\ge0`$. By (1) the image of $`M_j`$ is $`p^{-j}\mathbb Z_p`$, and its index over $`\mathbb Z_p^2`$ is $`p^j`$. This follows also by putting the inclusion of the integer lattices in diagonal form. Thus the kernel on $`M_j`$ is still $`E_p`$.

Choose $`y_j\in M_j`$ with $`\lambda_p(y_j)=p^{-j}`$. The integral vectors $`p^j y_j`$ are compatible modulo $`p^j E_p`$ as $`j`$ increases, since $`p y_{j+1}-y_j\in E_p`$. Their limit $`u_p`$ is the unique vector with

```math
\lambda_p(u_p)=1,\qquad
M_j=E_p+p^{-j}\mathbb Z_p u_p \quad(j\ge0).
```

Define $`\rho_p`$ as the form killing $`u_p`$ and making the matrix with rows $`\lambda_p,\rho_p`$ have determinant one. This matrix is in $`SL_2(\mathbb Z_p)`$, as is clear in a basis of $`E_p`$ and $`u_p`$. The construction is measurable, for example by choosing the lifts using the finite congruence conditions to each needed precision.

In the completion at $`p`$, the span of $`D(q)`$ is

```math
E_p+q^{-1}\mathbb Z_p u_p.
```

For $`q`$ an integer this follows from the prime power case and (1), since adjoining factors prime to $`p`$ changes the index by a unit. For a fraction use (1) to require the physical coordinate to belong to the smaller local subgroup. These simultaneous congruence restrictions at finitely many primes act separately on the completions by the Chinese remainder theorem. Therefore, with $`\rho_f=(\rho_p)_p`$,

```math
D(q)=\{v\in\mathbb Q^2:q\lambda(v)\in K,\ \rho_f(v)\in K\}. \tag{2}
```

Indeed a rational vector is in an integer lattice exactly when it is in the integral span of its basis at every finite place.


## 3. Transformation of the lattice

Let $`g`$ have rows $`(L,\lambda)`$ and $`(\rho_\infty,\rho_f)`$ in the sense of local matrices. Thus $`g\in SL_2(\mathbb A)`$ and the desired point in the left quotient is represented by $`g^{\mathsf T}`$. The vectors in the row lattice are the transposes of $`g v`$ for $`v\in\mathbb Q^2`$. Ordinary vectors, meaning those integral in both finite coordinates, correspond exactly to $`D_*`$ by (2).

To avoid an orientation choice, sample one of the two orientations of the initial basis uniformly. The quotient point depends only on this choice. More generally, after multiplying the indices by $`q`$, use as the initial basis the physical vectors corresponding to the columns of $`q C`$ for a basis matrix $`C`$ of $`D(q)`$ of positive determinant $`1/q`$. This transports the two orientations bijectively. In the new coordinates the local matrix is

```math
g'=\operatorname{diag}(q,1)\,g C. \tag{3}
```

Indeed the physical row and determinant are correct. At infinity the second row still vanishes in the drift direction. At $`p`$, the new system of modules is $`C^{-1}D(qs)`$ at index $`s`$, and (2) and uniqueness of the local section give precisely $`\rho_p C`$ for the second row. Taking $`q=1`$ shows independence of the basis of a fixed orientation.

In particular when $`q=t^2`$ with $`t\in\mathbb Q_{>0}`$, the matrix $`tC`$ belongs to $`SL_2(\mathbb Q)`$. Transposing (3) shows that the law of the quotient point is invariant by right multiplication by

```math
a(t)=\operatorname{diag}(t,t^{-1}).
```

This extends to negative rational $`t`$ since the central element $`-I`$ acts trivially. It holds jointly for several planar colors using independently sampled orientations. All these conclusions persist on conditioning on any positive-probability restrictions invariant under the changes of indices, for instance fixed lower bounds on $`b_0`$ and upper bounds on the volume ratios from [the shape argument](drift.md#2-the-shape-and-the-subgroup).

## 4. The marginal law

We use [Einsiedler and Lindenstrauss, *Rigidity of non-maximal torus actions, unipotent quantitative recurrence, and Diophantine approximations*, Theorem 1.7](https://arxiv.org/pdf/2307.04163#page=5) over $`\mathbb Q`$. As specified immediately before Theorem 1.6 there, the diagonal copy of $`\mathbb Q^\times`$ in the idèles satisfies their conditions (A1)–(A3). Apply the theorem to the ergodic components of the marginal for the action $`a(t)`$.

The non-Haar alternatives are supported on triangular or diagonal representatives. In particular the row lattice contains a nonzero vector whose first coordinate is zero at every place or whose second coordinate is zero at every place. The first is impossible because the physical embedding of $`U`$ in $`\mathbb R\times\mathbb A_f`$ is injective. The second is already impossible at infinity, since the kernel of $`\rho_\infty`$ is the real line through $`u`$. If this line contained a nonzero rational vector, $`U`$ would have dimension one, excluded in [the direction-space argument](drift.md#3-restriction-to-the-direction-space). Hence the marginal law is Haar.
