# A rational action preserving one marked column

[Main results and proof index](README.md)

## 1. Incidence and coordinates

First use the linear case of [the theorem](README.md), with zero layers, no offsets or coefficient data and primary horizontal dimension $`d\ge2`$. The [extended case](extended.md) explains the changes in all other cases. Choose the convention of positive vertical numerators, so that the physical column is

```math
(x,z)=(B j,N(vt-n)),\qquad v=s_N j,
```

with original vector $`(j,n)`$ at finite primes. Reverse the sign of one original horizontal basis column and its index as well if necessary, so the frame with the positive numerator variable has determinant one. This is just an integral reindexing. In particular scaling the error by $`\rho`$ corresponds to scaling the vertical integer by $`\rho`$ in original coordinates. Write $`u,l`$ for the original finite horizontal and vertical coordinates. We use incidence measure of primitive columns, that is, sum over all of them and integrate in the underlying joint limiting probability law. It is finite in bounded position windows. We retain the ordinary observations $`Z`$ at all principal levels, the marked column $`c`$, its bounded mark $`r`$ and any fixed countable family of sparse count variables and rational time changes needed below. The incidence on ordinary data has position and finite measure

```math
dx\,dz\,du\,dl\;1_{\{(u,l)\ {\mathrm{primitive}}\}}
```

by the primitive Siegel formula, with integral Haar in the finite positions. At these positions it has the invariant probability on the ordinary frame fiber described in [the linear fiber calculation](../pair-incidence/fiber.md#3-the-linear-fiber). The extra factors have independent ordinary Haar measure.

We may assume $`x\ne0`$ and $`z\ne0`$ almost everywhere. Fix

```math
v_* = s u,\qquad
P=P(u)=\{p:v_*\in\mathbb Z_p^\times\}.
```

The complement has finite reciprocal sum almost everywhere. The primes at which $`s=0\bmod p`$ are covered by (1). At every other prime the measure of $`s u=0\bmod p`$ under integral Haar is $`1/p`$. Thus the expectation of the remaining reciprocal sum is finite. At each $`p\in P`$ the horizontal vector has a unit component. Define

```math
\tau_p = l_p/(v_*)_p\quad(p\in P),
  \qquad \tau_p=0\quad(p\notin P).
```

Here $`\tau=(\tau_p)_p\in\widehat{\mathbb Z}`$ is an integral adelic coordinate.

For $`q\in G_P`$ consider the sparse variables given by counting at

```math
q(t-\tau).
```

The notation means $`q(t-r_0)`$ with $`r_0`$ an integer representing $`\tau`$ modulo the reduced denominator of $`q`$. Only the indicated finite residues are used. For $`q=1`$ this is the original count. At each fixed tuple of $`q`$'s the choice of $`r_0`$ is made from ordinary data. Its dependence on the marked column will cause no problem.

## 2. The action

For $`\rho=a/b\in G_P`$ in lowest terms consider the following transformation on the incidence law,

```math
t\longmapsto \rho(t-\tau)+\tau,\qquad
(x,z)\longmapsto (x,\rho z),\qquad
(u,l)\longmapsto
(u,\rho l+(1-\rho)\tau v_*).
\tag{3}
```

The time notation describes an action on joint limiting data. In particular it keeps $`l_p`$ fixed on $`P`$, sends $`l_p`$ to $`\rho l_p`$ off $`P`$ and always keeps $`\tau`$ fixed. It keeps $`r`$ unchanged. It sends the sparse variable at $`q(t-\tau)`$ to the variable at $`q\rho(t-\tau)`$.

On the ordinary observation of every factor with limiting speed row $`s_i`$, the real position is transformed by $`J_\rho`$ multiplying the last coordinate by $`\rho`$, and the original finite vector by

```math
L_{\rho,i}(u',l')=(u',\rho l'+(1-\rho)\tau s_i u').
```

We pass to the common subsequence on which these speed rows have finite-coordinate limits. From a source lattice frame $`M`$ and finite orientation $`\Gamma`$ take the rational module of columns $`d`$ satisfying $`L_{\rho,i}\Gamma d`$ integral at every prime. It contains $`b\mathbb Z^{d_i+1}`$ and lies in $`a^{-1}\mathbb Z^{d_i+1}`$. It has determinant $`b/a`$ by its local indices, since the finite map is conjugate to $`J_\rho`$ by a fixed integral shear. An oriented basis $`C`$ of this module gives target frame and orientation

```math
J_\rho M C,\qquad L_{\rho,i}\Gamma C.
```

This is the ordinary rational change of time. All fixed precisions on the target require only fixed finer precisions at the source, by the displayed module bounds. In particular the marked column is integral at the target by (3), and is primitive there since it is primitive off $`ab`$ and has a horizontal unit at every prime of $`ab`$. The operations compose by multiplication of the ratios, using that $`\tau`$ stays fixed.

The action preserves the full indicated joint law with incidence measure multiplied by $`1/|z|`$. We verify this even for the arbitrary mark and sparse variables. Fix $`\rho=a/b`$ and restrict to the invariant set of columns with $`v_*`$ a unit at all primes of $`ab`$. First take any finite level tests, with the mark and finitely many counts at rational dilates. Choose a positive $`D`$ supported on a finite set of primes in $`P`$ containing those of $`ab`$, with $`D`$ divisible by all required powers at these primes. We may partition according to exactly which of the finitely many primes used belong to $`P`$. At the other primes in the tests represent $`\tau`$ by zero to sufficiently high precision.

In the original model take integers $`r_0`$ ranging over a complete set modulo $`abD`$, also imposing these fixed zero residues at the other primes by CRT. Impose the source condition

```math
n-r_0 v\equiv0\bmod bD. \tag{4}
```

At $`t'=\rho(t-r_0)+r_0`$ the corresponding column has the same horizontal index and vertical integer $`n'=\rho(n-r_0 v)+r_0 v`$. Condition (4) is equivalent under this bijection to

```math
n'-r_0 v\equiv0\bmod aD.
```

The position, column, mark and sparse transformations are now exact to the requested precision for sufficiently large $`D`$. This includes the choice of the integer representative of $`\tau`$ at each target denominator. Indeed (4) and its target version determine it at least modulo $`D`$ on the chosen good primes. The speed residues stabilize on all the fixed levels in use. The domain condition on the finite set of good primes is identical on source and target since the horizontal index is unchanged.

For a fixed $`r_0`$ the affine time change carries the original uniform law to the uniform law at the requested finite levels and rational times. The image time ranges over an interval of length $`\rho N!`$, eventually a multiple of every fixed period. The source and target column restrictions are bijective, including the primitive condition. On summing in $`r_0`$, each source column occurs $`a`$ times and each target column $`b`$ times. Thus if $`\mathcal T_\rho`$ denotes (3) and $`d\mu`$ the original incidence measure,

```math
\int F\circ\mathcal T_\rho\,d\mu
  =\rho^{-1}\int F\,d\mu.
```

The argument first uses bounded local tests on compact ordinary charts, in windows away from $`z=0`$. Each finite rational change of a compact chart lies in a compact set since the two lattices are related up to a bounded index and a fixed real map. Only finitely many column choices are involved there. Thus passage to the limiting law uses ordinary chart approximation and bounded tests, with count variables recorded jointly. The identities extend by exhaustion and measurable approximation. The factor $`1/|z|`$ gives the asserted invariant measure.

## 3. Fixed horizontal and finite variables

Disintegrate this invariant law with $`x,u`$ fixed, fixing also $`l_p`$ on $`P`$ and the valuations of $`l_p`$ off $`P`$. These parameters are invariant under (3). One may make this disintegration for the countably many transformations simultaneously, using the restrictions to their invariant domains. More explicitly, use the product description of the ordinary incidence in §1 and disintegrate the extra data by probability kernels. The $`z`$ measure is $`\sigma`$-finite, or one can restrict initially to a bounded interval of $`\log|z|`$. Equality of the transformed measures on a countable generating algebra of finite-measure sets gives the desired identities for almost every parameter tuple. Thus at almost every fixed tuple we have the full group $`G_P`$. Write $`\Omega`$ for the ordinary incidence in this disintegration, without the arbitrary mark or sparse variables.

The original finite vertical units off $`P`$ vary by Haar measure and are rotated by $`\rho`$. The condition on primitivity is already fixed by the horizontal data and the indicated valuations. Exact zero at any prime has measure zero. The two other parts of $`\Omega`$ are $`z`$ with measure $`dz/|z|`$ and the remaining ordinary frame fiber. Its transformation has the correlations in [the Hecke estimate](hecke.md).

Here are details of the frame choices for this last assertion. For the primary factor take a real frame starting with $`(x,z)`$, completing horizontally with zero vertical coordinates except for the last column, the vertical unit. Choose the horizontal completion to have determinant one. Thus $`J_\rho`$ takes this frame to the corresponding one for $`(x,\rho z)`$ times $`\operatorname{diag}(1,J_\rho^{\mathrm{quot}})`$ with the quotient matrix multiplying its last coordinate by $`\rho`$. At each $`p\in P`$ first subtract $`\tau_p s`$ times the horizontal coordinate from the original vertical coordinate, making the finite marker $`(u_p,0)`$. The finite time operation in these coordinates is pure vertical multiplication. Choose a determinant-one horizontal completion of $`u_p`$ over $`\mathbb Z_p`$, possible by its unit component, and again use the vertical unit last. Thus the finite action has exactly the same diagonal form in these adapted frames. Outside $`P`$ choose any integral completions of the prescribed primitive vectors. The changes there are invertible integral matrices taking the first basis vector to itself between the adapted frames. All choices can be made measurably by local elimination and choosing the first available pivot.

In every other factor the same preliminary finite shear by $`\tau s_i`$ reduces the action to pure vertical multiplication. Thus at the varying primes the local module law on each remaining linear factor is the one in the Hecke calculation. For the primary quotient the last row and column tests are on the lower block of its orientation, Haar in the special linear group by the stabilizer description. The top-row lift may acquire a rational translation, as allowed in the shear calculation. Changes outside the varying primes affect the old level only by fixed choices given the prescribed finite variables. They leave all bounds uniform.
