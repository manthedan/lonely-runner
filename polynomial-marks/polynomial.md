# Polynomial phases on horizontal labels

[Main results and proof index](README.md)

Use the observations of [Bases §§1–2](../progressions/bases.md) for a finite family of pairwise noncomparable bases, with any finite numbers of offsets satisfying the no-bounded-relation hypothesis, including when the horizontal dimension $`d`$ equals one. In one factor write $`D=d+1`$, $`E=\mathbb R^D`$, $`F=E\oplus\mathbb R^r`$ and $`\mathcal L=M\mathbb Z^{D+r}`$ for the extended lattice. At finite $`N`$ the original columns correspond to indices $`(j,n,k)\in\mathbb Z^d\oplus\mathbb Z\oplus\mathbb Z^r`$. Thus before any basis change,

```math
M_N(t)(j,n,k)=(B j,N((aB j+h^T k)t+n),k).
```

## 1. Observations and statement

In each factor assign finitely many polynomial phases $`e(P_{i,N}(j,k))`$ on the original indices, with $`e(s)=\exp(2\pi i s)`$. Each degree is bounded independently of $`N`$. Coefficients are arbitrary real numbers and can vary with $`N`$. Observe these phases at **all** points of the extended lattice, as well as the lattice and its full congruence data. In a local frame this means the phases at each column with prescribed integral coordinates in the frame. Rational columns with any fixed denominators can also be observed, by evaluating the actual polynomials at the corresponding rational indices. For example a measurable event may use observations on finitely many bounded windows at once, retaining simultaneous polynomial conditions on all the points seen there.

**Theorem.** Under the winner and sparsity hypotheses of [External](../progressions/external.md), in any joint limit, writing $`A`$ for the sparse winner count and $`M_W`$ for its limiting mean,

```math
\mathbb E[A\mid Z,\ \text{all the phases}]=M_W. \tag{1}
```

Here $`Z`$ includes all the linear and affine lattices and principal levels. The precise joint-limit convention is convergence in local frames, changing the indexing of all point data together on a change of frame. Equivalently one may use continuous chart tests with compact support and finitely many rational indices. A countable collection follows by conditioning on increasing finite observations. The phases can be independent copies, related polynomially, or repeated. The proof will also describe the law of a set of independent phase coefficients. This does not assert independence of the individual phases at different lattice points.

### Reduction to homogeneous lists

Group the summands of each $`P_{i,N}`$ by monomials of $`k`$ and degree in $`j`$. Constants in $`j`$ can be treated by subsequences, taking limits of phases at every fixed rational layer. It suffices to consider lists of homogeneous polynomials $`P_{\nu,N}(j)`$ of fixed positive degrees, separately in each factor, satisfying the following condition within each degree $`b`$. For every nonzero fixed integral tuple $`n=(n_\nu)`$,

```math
\inf_{R\in\mathcal P_b(\mathbb Z^d)}
  \left\|\left(\sum_\nu n_\nu P_{\nu,N}+R\right)\circ B^{-1}\right\|
\ \longrightarrow\ \infty. \tag{2}
```

Here $`\mathcal P_b(\mathbb Z^d)`$ means polynomials homogeneous of degree $`b`$ with **integer coefficients**, and the norm in physical variables is any fixed coefficient norm.

Indeed if (2) fails, pass to a subsequence with the corresponding bounded physical polynomials converging coefficientwise. Solve for one original polynomial using the others with fixed rational coefficients, the convergent real polynomials evaluated on the physical horizontal coordinate, and an integral polynomial with a fixed rational coefficient. Repeat on the shorter list. This terminates and the surviving list satisfies (2). Every integral polynomial introduced can be read modulo any fixed denominator, by taking subsequences of its coefficients modulo each integer and using the full congruence data. This applies also to rational inputs by clearing their fixed denominators. The same applies to any factor coming from a fixed rational layer monomial. The surviving real polynomial marks below are recorded with periods $`m`$ for **every** $`m`$, so rational multiples of their values are available.

This reduction works on a further subsequence of any given joint limit. In a compact frame chart evaluation at a fixed rational index is continuous in the real data and locally constant in the required finite-prime data, including after any of the substitutions above. One may always adjoin the extra marks and extract joint limits. The original limiting mark values are then measurable in those augmented limits. It is therefore enough to prove (1) for lists satisfying (2).

## 2. Homogeneous space with polynomial coefficients

Let $`G`$ be the real matrix group of [Bases](../progressions/bases.md),

```math
g=\begin{pmatrix}K&Y\\0&I_r\end{pmatrix},
  \qquad K\in\mathrm{SL}(E),\quad Y\in E^r.
```

Let $`U`$ be the real vector space consisting of one copy of the homogeneous degree-$`b`$ polynomials on $`F`$ for each surviving polynomial of degree $`b`$. Use the action $`\pi(g)u=u\circ g^{-1}`$. Define

```math
\mathcal G=G\ltimes U,\qquad
(g,u)(g',u')=(gg',u+\pi(g)u').
```

The lattice $`\mathcal G_{\mathbb Z}`$ uses the integral matrices in $`G`$ and polynomials with integer coefficients. At principal level $`m`$ use the subgroup with $`g\equiv I\bmod m`$ and all coefficients divisible by $`m`$. Thus in an extended frame $`M`$ the marks in physical coordinates have periods $`m\,\pi(M)U_{\mathbb Z}`$. The fiber over the ordinary level space is a compact torus with its normalized Haar probability. Integration first on the fiber and then on the base gives invariant probability, by the action formula.

At finite $`N`$ take the observation

```math
(M_N(t),u_N),\qquad
(u_N)_\nu(x,z,k)=P_{\nu,N}(B^{-1}x).
```

Thus its value on a lattice column is precisely the prescribed polynomial of its original horizontal indices. This observation is a periodic orbit under $`(M_N(t)M_N(0)^{-1},0)`$ because that shear fixes $`u_N`$. In the initial frame the return at time one is an integral shear with zero polynomial translation, so the period divides $`m`$ at level $`m`$. Use uniform time modulo $`T_N`$, with $`T_N=N!`$ for instance.

**Haar assertion.** Under (2), at each fixed level the joint laws over the factors tend to independent invariant probabilities on these larger homogeneous spaces.

### Tail Lie algebra

Tightness follows from the compact fibers over compact subsets and the ordinary joint Haar law. Take a joint limit. Choose a point in its support satisfying the exclusions (2)–(3) of [Bases §2](../progressions/bases.md#2-joint-haar-law) on the ordinary lattices after the subsequence choices used there. Call a representative of this point $`R_0`$. Choose $`s_N\to I`$ in the product of the enlarged groups carrying it to points of the periodic orbits. All the actions are by unipotent one-parameter groups. Indeed on polynomials composition by the shear is polynomial in its parameter, and one may use the faithful block representation on $`F`$ and on $`U\oplus\mathbb R`$ by linear and affine actions. In this representation the integral subgroup has integral matrices.

By [Mozes and Shah, Theorem 1.1(2)–(3)](https://people.math.osu.edu/shah.595/limitmeasures.pdf#page=2), the limit is invariant under all sufficiently late flows conjugated back by $`s_N`$. As in Bases every point on each periodic orbit is generic for its periodic probability. Conjugate further by $`R_0`$ into reference coordinates, so the generators are

```math
X_N=\operatorname{Ad}_{(s_N R_0)^{-1}}(\mathcal X_N,0),\qquad
\mathcal X_N(x,z,k)=(0,N(a x+h^T k),0)
```

in the respective factors. The Lie algebra $`\mathfrak h`$ they generate over $`\mathbb R`$ is rational, since the time-one matrices in the conjugated reference coordinates are integral and the logarithm of a unipotent matrix is a rational polynomial in it. In fact $`s_N R_0`$ differs from the actual orbit representative by right multiplication by an integral group element. Its projection to the ordinary product is full by the tail Lie algebra calculation of [Bases §2](../progressions/bases.md#2-joint-haar-law). That argument applies to the projected $`s_N`$ and the chosen ordinary reference point.

### Detecting missing translations

First quotient the polynomial part of each factor by all terms involving at least one layer variable. This amounts to restricting the polynomials to $`E`$ and is equivariant since $`E`$ is invariant. The resulting Lie algebra is a semidirect product of the product $`\mathfrak s`$ of the special linear algebras with an abelian module. This module consists of the offset copies of $`E`$ and one copy of $`\operatorname{Sym}^b(E^*)`$ for each degree-$`b`$ polynomial in the corresponding factor.

If the image of $`\mathfrak h`$ is not full, consider its intersection with this abelian module. The intersection is a proper rational $`\mathfrak s`$-submodule since the projection onto $`\mathfrak s`$ is full. Some nonzero integral linear combination of copies of one irreducible module annihilates it. Here and below this means a map to one copy given by integral coefficients on the multiplicity space. To justify this, the polynomial representations are irreducible even over $`\mathbb C`$. The traceless diagonal weight spaces in a fixed degree are the separate monomials, and elementary off-diagonal operators move units between exponents. The corresponding endomorphisms commuting with the action are scalar. Distinct degrees have distinct dimensions. Different factors act separately. The standard module is distinct from its dual for $`D\ge3`$ by diagonal weights. For $`D=2`$ identify them by a fixed integral determinant pairing. By complete reducibility the desired annihilating map exists over $`\mathbb C`$, and the linear constraints on its coefficients are rational, so it can be taken integral. We use the standard complete reducibility and first Whitehead lemma for semisimple Lie algebras, for example [Etingof, §§17–18](https://ocw.mit.edu/courses/18-745-lie-groups-and-lie-algebras-i-fall-2020/mit18_745_f20_lec_full.pdf#page=95).

Project the translation part by this combination. The resulting image is a graph of a cocycle on $`\mathfrak s`$. It fixes a point $`c`$ for the affine action on that module, by the first Whitehead lemma. Take $`c`$ rational by solving the rational linear equations. This action is defined at the group level too, with linear part the indicated representation and translation the selected combination. The combination must use a polynomial copy, since the ordinary projection was full.

### Transport of the fixed point

First suppose the combination involves only degree-$`b`$ polynomials with coefficients $`n_\nu`$. The images of $`c`$ by $`s_N R_0`$ are bounded in physical coordinates and fixed by the original shear. They are thus polynomials on $`E`$ independent of the vertical variable. Indeed the shear adds an arbitrary real multiple of $`a x`$ to that variable, which proves the assertion when $`a x\ne0`$ and then everywhere by polynomial identity.

Write $`s_N R_0=(M_N(t_N),u_N)\gamma_N`$ in this factor, with $`\gamma_N`$ integral. In the chosen affine action the image of $`c`$ by $`\gamma_N`$ is a rational polynomial with a fixed common denominator $`d_0`$, since integral changes of variables and integral polynomial translations preserve that bound. Applying the orbit representative and evaluating at $`(B j,N t_N aB j)`$ in $`E`$ gives

```math
\sum_\nu n_\nu P_{\nu,N}(j)+d_0^{-1}R_N(j),
  \qquad R_N\in\mathcal P_b(\mathbb Z^d).
```

The inverse linear lattice matrix takes that argument to $`(j,0)`$. By vertical invariance the same expression comes from evaluation at $`(B j,0)`$ of a bounded family of polynomials. Multiplication by $`d_0`$ contradicts (2).

There is one potential mixing of modules. When $`D=2`$ identify $`E^*`$ with $`E`$ by the inverse of $`v\mapsto\det(v,\cdot)`$. A combination of degree-one polynomials with offsets in the quotient action could give the translation

```math
Y k+\iota\left(\sum_\nu n_\nu u_\nu|_E\right),
  \qquad 0\ne k\in\mathbb Z^r.
```

Here $`\iota`$ is the identification. In this case $`\gamma_N`$ takes $`c`$ to a rational vector of bounded denominator. Let $`j`$ be its horizontal coordinate. In the orbit representative the offsets are vertical, and the actual polynomial covectors are horizontal, so their images under $`\iota`$ are vertical too. The image of $`c`$ by $`s_N R_0`$ therefore has bounded horizontal coordinate $`B j`$. A fixed point of the original shear with this offset combination must satisfy

```math
aB j+h^T k=0.
```

Clearing the bounded denominator gives a forbidden bounded relation. This eliminates the last possibility.

### Recovering all polynomial translations

We have proved fullness in the quotient. In particular the pure polynomial translations in $`\mathfrak h`$ project onto every tuple of top parts (restrictions to $`E`$). For each offset direction there is also a lift of that pure offset in $`\mathfrak h`$, with at most extra polynomial translation. Taking its bracket with pure polynomial translations acts, up to sign, by differentiation in an $`E`$ coordinate times a layer coordinate. The extra translations commute.

Filter the polynomials in each copy by the minimum layer degree of their monomials. Starting with arbitrary top terms of layer degree zero, the indicated operations span every successive graded piece. Indeed any monomial with $`j>0`$ layer factors comes from a monomial with $`j-1`$ of them by one such differentiation, up to a nonzero integer. Higher layer-degree errors remain higher. The finite filtration proves all of $`U`$ is present, simultaneously across copies and factors. Together with the ordinary projection this proves the full Lie algebra. The groups are connected, so the limit is the full invariant probability. This proves the Haar assertion.

## 3. The extra data at a prime

At an old level $`m`$ and a new prime $`p\equiv1\bmod m`$, let $`\mathcal J`$ stretch the vertical coordinate by $`p`$ and leave horizontal and layer coordinates unchanged. The ordinary extended lattice changes to

```math
\mathcal L'=\mathcal J(\mathcal L+\mathbb Z w_p/p),
```

where $`w_p`$ represents the extra line in the linear lattice, as in [Bases §3](../progressions/bases.md#3-qualitative-mixing-of-one-prime-step). In the actual observation each polynomial is fixed by $`\mathcal J`$ in physical variables. Thus the new mark is

```math
u'=u\circ\mathcal J^{-1}
\pmod {m\,\mathcal P(\mathcal L')}. \tag{3}
```

Here $`\mathcal P(\mathcal L')`$ denotes the whole tuple of polynomial lattices integral in an extended lattice frame. To use (3) take a lift of the old mark to periods $`mp^b`$ for a degree-$`b`$ component. Changing that lift by a period changes (3) by an allowed period, since $`\mathcal J^{-1}\mathcal L'\subset p^{-1}\mathcal L`$.

Under the joint Haar law, conditionally on the old observation, the line is uniform and the polynomial lifts are independent uniform among their choices. These extensions are also conditionally independent at distinct primes, using the full principal levels. Indeed the lattice of polynomial periods is the same in any extended integral basis. After fixing the old frame, the finite fiber of principal levels consists of ordinary congruence choices and independent additive coefficient choices. This follows directly from the semidirect product law, or by giving the right coset representatives using first the integral base change congruent to the identity at $`m`$, then arbitrary coefficients divisible by $`m`$ in the source basis. Explicitly at a common higher level $`mQ`$ we can use representatives

```math
(M,u)(\gamma,mw)=(M\gamma,u+m\pi(M)w).
```

Here $`\gamma`$ ranges over the ordinary kernel at $`m`$ modulo the kernel at $`mQ`$, and $`w`$ independently ranges over $`U_{\mathbb Z}/Q U_{\mathbb Z}`$. The higher kernel changes the second coordinate only by $`mQ\pi(M)U_{\mathbb Z}`$ since $`\pi(\gamma)`$ preserves the entire integral polynomial lattice. Each pair is equally weighted. CRT separates the choices at distinct primes. All these correspondences to old-level targets are continuous on the indicated finite covers in local charts.

## 4. The conditional prime average

Consider a Fourier mode of the polynomial torus in a target frame chart with continuous coefficient supported on a compact part of the ordinary target. Suppose one of the degree-$`b`$ frequencies is nonzero. Write its character as

```math
e\left(\langle Q',u'\rangle/m\right),\qquad
0\ne Q'\in\mathcal P_b(\mathcal L')^*.
```

Here $`Q'`$ has bounded physical norm, because the target frame is in a compact set and we take a fixed Fourier index in this chart. By averaging over the lifts in (3) the conditional mean vanishes unless

```math
Q'\in\mathcal P_b(\mathcal J\mathcal L)^*. \tag{4}
```

Indeed the lift differences are precisely the polynomials in $`m\,\mathcal P_b(\mathcal L)`$ modulo the higher period. After the change of variables they range over $`m\,\mathcal P_b(\mathcal J\mathcal L)`$ up to periods irrelevant to this character. Thus the condition is integrality against that polynomial lattice.

For any lattice $`\Lambda`$ in fixed dimension and nonzero $`Q`$ integral on the degree-$`b`$ polynomial lattice of $`\Lambda`$,

```math
\|Q\|\gg_b\lambda_1(\Lambda)^b \tag{5}
```

with constants also depending on dimension and norm conventions. To see this choose a basis of bounded orthogonality defect. Such bases exist by taking a shortest primitive vector, inducting in the orthogonal quotient and lifting each projected basis vector with parallel component at most half the first length. The nonzero projected lengths are at least $`\sqrt3/2`$ times the first length by shortestness. Hence each dual basis vector has norm $`O(1/\lambda_1)`$. Their degree-$`b`$ monomials span and have norm $`O_b(\lambda_1^{-b})`$. At least one pairs with $`Q`$ in a nonzero integer. This proves (5) without any convention on factorials in the pairing of symmetric tensors.

It follows that the conditional prime average for this mode is supported on

```math
\lambda_1(\mathcal J\mathcal L)\le C \tag{6}
```

for a constant independent of $`p`$. On the actual source (6) requires a nonzero extended lattice vector with horizontal and layer coordinates bounded by $`C`$ and vertical coordinate bounded by $`C/p`$. For each fixed layer there is a bounded union of progressions of bounded rank and volume $`O_C(N)`$ containing the speed labels of these points, by the lattice window bound in [Shared rational centers](../progressions/coincidence.md). The relevant speeds are nonzero for large $`N`$, by absence of bounded relations and the escape of pure vertical vectors. Thus, writing $`A_p`$ for the sparse count at radius $`1/(pN)`$,

```math
\limsup_N\mathbb E[A_p\mathbf 1_{\text{(6)}}]
  \ll_C p^{-2} \tag{7}
```

by (1) there. Crucially the layer in this argument need not be zero.

## 5. Conclusion

At every finite level continuous compact chart coefficients times finitely many torus characters span a dense family in $`L^2`$ of the enlarged observation. Use the prime averaging argument in [External §1](../progressions/external.md#1-reducing-to-a-conditional-prime-step) on a product of such tests. The bounded prime remainders there are conditionally independent because of §3. If any polynomial frequency is nonzero, the test has zero ordinary mean and (7) gives the required $`o(1/p)`$ bound against $`A_p`$ for its conditional prime average. This bound is used at finite $`N`$ for the conditional function evaluated on the actual source. It does not require a prime lift independent of $`A_p`$. For the zero polynomial mode the conclusion is precisely the unmarked theorem, including [the extension to affine offsets in dimension one](plane.md). Extension in $`L^2`$ is valid by the uniform second moment of $`A`$. This gives (1) and completes the proof.
