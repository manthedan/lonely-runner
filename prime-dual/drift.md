# A finite-dimensional drift for the finite coordinates

[Results](README.md) · [Classes](classes.md) · [Rational cosets](cosets.md)

Work in a marked component with the [collision property (6)](classes.md#3-a-collision-estimate). Give $`\Gamma=\Gamma_\omega`$ the discrete topology. In particular tightness below means concentration on a finite set up to arbitrarily small error.

## 1. Discrete centers

There is a measurable $`b:F\to\Gamma`$ such that

```math
Z_z-b(z)\ \text{is uniformly tight for }z\in F,\qquad
b(z+z')-b(z)-b(z')\in D_0 \tag{7}
```

for some finite $`D_0\subset\Gamma`$ independent of $`z,z'`$.

For clarity we give the argument, following [the real cocycle proof](../prime-atoms/cocycles.md). Denote marked samples by $`X,Y`$ and use two independent copies together with counting measure on $`\Gamma`$. The action

```math
(X,Y,g)\mapsto(T_z X,T_z Y,g+Z_z(X)-Z_z(Y))
```

preserves this measure. The limit in (6) is the squared norm of the invariant projection $`J`$ of $`1_{\{g=0\}}`$, by averaging the inner product over the exhausting compact subgroups $`A_n`$. On the invariant positive-probability event $`0<\sum_g |J(X,Y,g)|^2<\infty`$, sample $`g`$ proportionally to these squares. The resulting joint law is stationary, so the difference $`Z_z(X)-Z_z(Y)`$ is uniformly tight on the event.

This tightness persists on every fixed separate translate of the event by $`(T_a,T_b)`$. Indeed replacing $`X`$ by $`T_a X`$ changes $`Z_z(X)`$ by $`Z_a(T_z X)-Z_a(X)`$, uniformly tight by stationarity and the bounded cost of conditioning. Use the same argument for $`Y`$. The union over a countable dense family of separate translates has full measure by ergodicity in each coordinate. Here a measurable unitary representation on a separable Hilbert space is continuous, so invariance under a countable dense group suffices. Approximating the union by finite unions proves the unconditional uniform tightness of the difference.

Take a finite set $`B\subset\Gamma`$ capturing these differences with probability greater than $`9/10`$ uniformly. For each $`z`$, some translate $`b(z)+B`$ captures $`Z_z`$ with probability greater than $`9/10`$, by independence. Choose the first such center in an enumeration. The centered variables are uniformly tight, since for finite $`E`$ the events $`Z_z(X)\notin b(z)+B+E`$ and $`Z_z(Y)\in b(z)+B`$ have multiplying probabilities and jointly imply $`Z_z(X)-Z_z(Y)\notin E`$. In the cocycle identity all three variables can lie in their respective translates simultaneously by stationarity. Thus (7) holds with $`D_0=B+B-B`$.


## 2. Lifting the finite direction

Put $`D=\langle D_0\rangle`$. Modulo $`D`$, $`b`$ is a measurable homomorphism to a countable discrete group and therefore continuous. Some fiber has positive measure in a compact window, so its differences contain a neighborhood of zero by continuity of translations in $`L^2`$. Its image on each compact subgroup is finite. Hence each $`b(z)`$ belongs to

```math
V=\operatorname{span}_{\mathbb Q}D\subset F,
```

using that the additive group $`F`$ is torsion free and uniquely divisible. Choose a basis of the free abelian group $`D`$, giving rational coordinates in $`V`$ of dimension $`k`$. Write $`v_\infty,v_f`$ for the real and the finite diagonal coordinate vectors of $`v\in V`$.

In these coordinates there exists $`u\in V\otimes_\mathbb Q F`$ satisfying

```math
b(z)_\infty=O(1),\qquad b(z)_f-u z\in K^k
  \quad\text{for all }z\in F. \tag{8}
```

Indeed $`2^{-j}b(2^j z)_\infty`$ converges uniformly to within bounded distance of $`b(z)_\infty`$, by summing the geometric bounds on differences from (7). The limit is measurable and additive, so continuous, and zero since $`F`$ is exhausted by compact subgroups and $`\mathbb R^k`$ has no nontrivial compact subgroups.

For the finite assertion reduce each coordinate of $`b(z)_f`$ modulo $`K`$. The result is a continuous homomorphism $`F\to F/K`$, by (7) and the same open-kernel argument. Every such homomorphism is $`z\mapsto w z\bmod K`$ for a unique $`w\in F`$. To see this, project to $`\mathbb Q_p/\mathbb Z_p`$. On a local additive subgroup $`\mathbb Q_\ell`$ for $`\ell\ne p`$ the projection vanishes, since the image of a compact subgroup is both a finite $`\ell`$-group and a $`p`$-group. Finite-support inputs are dense. On $`\mathbb Q_p`$, the values at $`p^{-j}`$, $`j\ge0`$, specify compatible cosets

```math
w_p\equiv p^j\phi_p(p^{-j})\pmod{p^j\mathbb Z_p}
```

for the required scalar, where $`\phi_p`$ is this coordinate homomorphism. Their intersection gives a unique $`w_p`$, and the map agrees with multiplication by it on a dense subgroup. For all but finitely many $`p`$ the kernel contains the copy of $`\mathbb Z_p`$, giving $`w_p\in\mathbb Z_p`$. This proves the assertion and gives (8).


## 3. Intrinsic data

Write $`\lambda:V\otimes_\mathbb Q F\to F`$ for the $`F`$-linear extension of physical evaluation. In a rational basis $`v_1,\ldots,v_k`$ of $`V\subset F`$ it sends $`(x_i)`$ to $`\sum_i v_i x_i`$. Then

```math
\lambda(u)=1. \tag{9}
```

Indeed $`Z_z-z`$ is uniformly tight in the ordinary topology of $`F`$ by its reference formula. Tightness in (7) gives this also for the deterministic differences $`b(z)-z`$, so they all lie in one compact set. Applying $`\lambda`$ to (8) shows that $`(\lambda(u)-1)z`$ remains bounded in every local coordinate as $`z`$ varies. This forces (9).

Any two centering functions with (7) differ by a fixed finite set of possible errors, by tightness. In the sum of the two rational spaces, their drifts from (8) therefore coincide, since the difference multiplied by $`z`$ stays bounded in every local coordinate. Changing reference members, for example to a different bounded time window of positive length, changes the cocycle by a uniformly tight error in $`\Gamma`$, by stationarity. Thus the same drift works. Translation of time or finite coordinates takes it to itself, and simultaneous dilation by $`q`$ uses centers $`q b(z/q)`$ up to tight errors, also with the same drift in the physical rational space.

Take $`U`$ to be the smallest rational subspace supporting $`u`$, namely with $`u\in U\otimes_\mathbb Q F`$. In a finite-dimensional ambient space take the common kernel of all rational linear equations holding at $`u`$. This gives the same answer in larger spaces. In any rational basis of $`U`$ the coordinates of $`u`$ are rationally independent as elements of $`F`$. Write $`r=\dim U\ge1`$.

All this data can be used measurably. For instance take any finite set whose translate captures more than half the law of $`Z_{1/n!}`$ for every $`n`$, and take translating centers $`b_n`$, each by first occurrences in countable enumerations. They differ from $`b(1/n!)`$ by elements of one finite set. Their rational span is finite-dimensional and in its finite coordinates

```math
\lim_{n\to\infty} n!\,(b_n)_f=u.
```

Indeed errors in (8) and those from the finite set are compact, and multiplication by $`n!`$ sends compact sets uniformly to zero in the finite adèles. The calculation may be made in the sum of the finite-dimensional spaces. Membership, rational coordinates and limits are measurable by enumeration and the countable local coordinates. This also shows how to recover the same drift after any of the preceding choices.
