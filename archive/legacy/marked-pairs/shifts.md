# The effect of rational shifts on the marks

[Main results and proof index](README.md)

We use the [coefficient space](../nil-marks/coefficients.md) of a single presentation. This includes any quotient by a term of the lower central series and the trivial coefficient group. We recall the notation so as to specify exactly which parts of the observation survive a shift.

## 1. The coefficient space

Write $`E=\mathbb R^D`$ with $`D=d+1\ge2`$, last coordinate vector $`e`$, and $`F=E\oplus\mathbb R^r`$. An ordinary frame is

```math
M=\begin{pmatrix}K&Y\\0&I_r\end{pmatrix},
  \qquad K\in\mathrm{SL}_D(\mathbb R).
```

Let $`G`$ be this frame group and $`\Gamma(m)`$ its integral principal subgroup of level $`m`$. Write $`U`$ for the nilpotent coefficient group, with action $`\pi(M)v=v\circ M^{-1}`$. Its Lie algebra and each lower central term $`\mathfrak u_j`$ are sums of spaces

```math
\mathcal P_b(F)\otimes V_{b,j},
```

where $`\mathcal P_b`$ denotes homogeneous polynomials of degree $`b\ge1`$, there are finitely many degrees, and we use rational multiplicity spaces with fixed bases adapted to the nested subspaces. The bracket is pointwise. Use the periods $`\Lambda(m)`$ in the cited construction. In the logarithmic monomial coordinates they are the multiples of $`mL`$ for a fixed integer $`L`$ chosen there.

Write $`X_m`$ for the space of $`(M,u)`$ modulo

```math
(M,u)\sim (M\gamma,u\,\pi(M)\lambda),
  \qquad \gamma\in\Gamma(m),\quad\lambda\in\Lambda(m).
```

Its probability measure uses Haar in the base and Haar on the compact coefficient fibers. At any fixed level the actual observations converge to this law, jointly and independently over the different presentations, by the [coefficient lemma](../nil-marks/coefficients.md#3-the-limiting-measure).

For a prime $`p\nmid m`$ and an integral row $`\alpha=(\alpha_E,\alpha_h)`$ on $`F`$ with $`\alpha(e)=0`$, put

```math
C_s=I+(s m/p)e\alpha,\qquad
b_s(M,u)=b(M C_s,u),\qquad 0\le s<p.
```

For any bounded continuous $`b`$ on $`X_m`$ these are functions at a common finer level $`m p^a`$, where $`a`$ can be fixed large enough in terms of the degrees. Indeed conjugation on frames loses at most two powers of $`p`$, and monomial substitution in a coefficient period loses at most its degree. Changing $`\alpha`$ by a row divisible by $`p`$ with zero $`e`$ entry does not change these functions. Each has the original marginal law. This follows from left invariance under $`G\ltimes U`$ of the pushforward of the finer Haar probability, since right multiplication by $`(C_s,1)`$ commutes with the left action. Likewise a joint correlation between shifts $`s,t`$ is obtained by using $`0,t-s`$ on a sufficiently fine level. To see this, first take a level fine enough for $`0,t-s`$ and push to it by the shift $`s`$ from a still finer level. We may always use these enlarged levels for the calculations.

## 2. Statement

Take a sequence of primes tending to infinity and arbitrary such rows. After passage to a subsequence the following description applies.

* If $`\alpha_E`$ is nonzero modulo $`p`$ throughout, let $`P`$ be averaging over the entire observation.
* Otherwise take $`\alpha_E=0`$ modulo $`p`$ throughout. Pass to a further subsequence so for every fixed $`k\in\mathbb Z^r`$ the condition $`\alpha_h k=0\bmod p`$ eventually always holds or eventually always fails. Let $`S`$ consist of the $`k`$ for which it holds. This subgroup is saturated. Use a fixed unimodular basis making $`S`$ the first $`r_0`$ coordinates. Let $`P`$ be conditional expectation given the linear lattice, these $`r_0`$ offsets and the coefficient restricted to $`F_0=E\oplus\mathbb R^{r_0}`$, all at level $`m`$. It can be the identity.

In the second case a change of layer basis is made on the frame on the right and by the corresponding coordinate identification on the left so the lower block stays the identity. It preserves the integral groups and their principal levels. Restriction to $`F_0`$ means dropping the other offsets in $`M`$ and restricting the polynomial on physical vectors. It commutes with changes of frame by the period group, since every ordinary frame preserves $`F_0`$. In this case $`P b`$ is unchanged by every shift for all sufficiently large $`p`$. Indeed we may take the row supported on the omitted coordinates. For a continuous compactly supported $`b`$ the conditional expectation has a continuous representative obtained by integrating the omitted compact fibers in local charts. This also holds for a constant plus such a function.

**Shift lemma.** In the cases just described,

```math
\left\|\frac1p\sum_{s=0}^{p-1}b_s-P b\right\|_2
  \longrightarrow0. \tag{1}
```

The norm is at the requisite common finer level. It suffices to prove the assertion on a dense subspace of $`L^2(X_m)`$ by the marginal laws and contraction. In either case, for a test $`b`$ orthogonal to the indicated projection, we can use vanishing correlations between $`b_0,b_s`$ uniformly for $`1\le s<p`$. Equal shifts cost only $`\|b\|_2^2/p`$ in the squared norm.

## 3. Testing a period on the coefficient fiber

Fix a first ordinary frame $`M_0`$ in a chart at level $`m`$. Its lift has frame $`M_0\gamma`$ with $`\gamma`$ uniform in the finer principal cover. The second ordinary frame for comparison with $`b_0`$ can therefore be taken to be $`M_0 C`$, where

```math
C=\gamma C_s\gamma^{-1}=I+\frac{s m}{p}v\ell,
  \qquad v=\gamma e,\qquad \ell=\alpha\gamma^{-1}.
```

Here $`v\in E`$ is nonzero modulo $`p`$ and $`\ell v=0`$. Write the first coefficient as $`u=\pi(M_0)z`$. The two tests use the same $`z`$ with right periods $`\Lambda(m)`$ and $`\pi(C)\Lambda(m)`$ respectively. Its law for this pair of tests is Haar modulo the intersection of these two groups. This follows by projection from the finer coefficient fiber, whose period group in these coordinates lies in both groups.

We use quotients of $`U`$ by normal subgroups invariant under the frame changes in use, with their induced periods. The preceding description is valid there as well, by the same projection. Suppose $`\lambda\in\Lambda(m)`$ and

```math
\pi(C)\lambda=z_0\lambda
```

in such a quotient, with $`z_0`$ central. Right multiplication by $`\pi(C)\lambda`$ normalizes both period groups, since it lies in the second and is a central translate of an element of the first. It preserves Haar modulo their intersection by unimodularity. It leaves the second test unchanged and multiplies the first by its character at $`z_0`$ if the first test is a single central mode. Thus the correlation on this fiber vanishes whenever that character is nontrivial on one such $`z_0`$.

Here is a convenient form of the test. In a lower central layer take one adapted multiplicity direction and degree $`b`$. Use logarithmic periods $`mL`$ times arbitrary monomials in that direction. The dual integral vector for the character in the frame is written as an ordinary integral polynomial $`Q`$ in a row variable $`\xi`$, by evaluating the character index on $`(\xi X)^b`$ for a variable column $`X`$. This representation is injective over $`\mathbb Q`$ by the multinomial theorem. The change of a logarithmic period at this layer uses

```math
(\xi C^{-1}X)^b-(\xi X)^b.
```

When these changes are central in the quotient and the character is defined on their space, extend its index by zero on the complementary monomials. A necessary condition for a nonvanishing fiber correlation is that

```math
Q\left(\xi-\frac{s m}{p}(\xi v)\ell\right)-Q(\xi)
  \quad\text{has integral coefficients}. \tag{2}
```

Indeed the value of the character index on the change of each monomial must be integral, and the multinomial expansion gives (2). We have divided logarithmic coordinates by $`mL`$ as in the choice of periods. This argument only uses the indicated layer when brackets from taking the period difference vanish in the quotient, as verified below.

## 4. A unit in the horizontal row

Assume first that $`\alpha_E\ne0\bmod p`$. In the last nonzero lower central term take a mode with a nonzero index $`Q`$ as in §3, fixed in a chart. This whole term is central. The necessary condition (2), after multiplying by $`p^b`$ and reducing modulo $`p`$, gives

```math
(\xi v)^b Q(\ell)=0\bmod p.
```

Hence $`Q(\ell)=0\bmod p`$. The row $`\ell`$ modulo $`p`$ is uniform among rows with nonzero restriction to $`E`$, since the linear block of $`\gamma`$ modulo $`p`$ ranges uniformly over $`\mathrm{SL}_D(\mathbb F_p)`$ and the offset block is uniform. Here we use $`D\ge2`$ and reduction of the principal group away from its level. A fixed nonzero polynomial is nonzero modulo every sufficiently large prime. Its zero set has probability $`O_b(1/p)`$ under this row law by the elementary polynomial zero bound. This estimate is independent of the chart point and of $`s\not\equiv0\bmod p`$. It bounds the exceptional part of the correlation for bounded tests.

Finite sums of such modes in compact ordinary charts, together with the zero mode, approximate continuous tests in $`L^2`$. This follows by Fourier approximation on the compact central torus in a frame and a partition of unity. For each individual nonzero mode the shift average vanishes in norm in the limit. The zero mode descends to the quotient by this central layer. Repeat until all coefficients have been removed.

For the remaining ordinary space the centered shift average tends to zero by [the calculation with a horizontal unit](../joint-moments/prime.md#1-pairs-with-greater-common-divisibility). For a centered linear test the two linear lattices have intersection of index $`p`$ in each, giving vanishing correlations. For a nonzero offset Fourier mode one nonzero fixed column of the frequency matrix must annihilate the distinguished vector modulo $`p`$ for the correlation to survive. Its probability is $`O(1/p)`$. This proves (1) in this case.

## 5. Units only on omitted offsets

Now take $`\alpha`$ supported on the omitted layer coordinates as in §2. If none are omitted, (1) holds identically. In the chart of §3, $`\ell=\alpha`$ since the frame group leaves layer coordinates unchanged. For every fixed nonzero integral vector $`k`$ supported on the omitted coordinates, $`\ell k\ne0\bmod p`$ for all sufficiently large $`p`$ on our subsequence.

Let $`\mathfrak i`$ be the kernel of restricting the polynomial Lie algebra to $`F_0`$. It consists of the terms involving at least one omitted variable. It is an ideal, invariant under frames. We integrate successively over

```math
\mathfrak i_j=\mathfrak u_j\cap\mathfrak i,
```

starting at the deepest layer. In the quotient by $`\exp\mathfrak i_{j+1}`$ the subgroup from $`\mathfrak i_j`$ is central, because its brackets belong to $`\mathfrak i_{j+1}`$. These are rational layers with the coordinate periods already used, by the adapted bases. The periods projected to the quotient and intersected with this central subgroup have exactly the required monomial lattice there. In fact in logarithmic coordinates one simply drops the indicated coordinates.

Consider a nonzero mode of this compact central torus. To use §3 take a period $`\lambda`$ from the entire $`j`$-th lower central term, allowing also monomials without omitted variables. The difference of logarithms under $`\pi(C)`$ vanishes on $`F_0`$, because $`C`$ is the identity on $`F_0`$. It therefore belongs to $`\mathfrak i_j`$ and is central in the quotient. In particular the logarithm of $`\pi(C)\lambda\lambda^{-1}`$ in the quotient is exactly this difference. Thus (2) applies, with some fixed nonzero $`Q`$ whose monomials all use the omitted variables.

Take the highest degree $`k\ge1`$ of $`Q`$ in the omitted row variables alone and write $`Q_k`$ for that component. The part of (2) of omitted degree $`k-1`$ is exactly

```math
-\frac{s m}{p}(\xi v)\,\partial_\ell Q_k(\xi).
```

Here $`\partial_\ell`$ is the directional derivative in the omitted variables, and $`\xi v`$ uses only $`E`$. Some coefficient of $`\partial_\ell Q_k`$ is a fixed nonzero integral linear form in the omitted entries of $`\ell`$, since $`Q_k`$ has positive degree in them. It is nonzero modulo $`p`$ eventually by the choice in §2. As $`\xi v`$ is nonzero modulo $`p`$ as well, this contradicts (2). Every such mode has vanishing shift average in $`L^2`$ in the limit.

Fourier approximation and descent in $`j`$ now remove exactly the omitted part of the coefficients. We are left with the reduced observation and the extra ordinary offsets alone. Indeed the restricted coefficient periods depend only on the reduced frame. In a chart of that frame the omitted offsets have the uniform torus law modulo $`m`$ times the linear lattice, independently of the restricted coefficients given the reduced frame. A nonconstant Fourier mode in those offsets has a nonzero integral frequency matrix $`B`$ in the chart. The shift multiplies it by the phase

```math
\exp(2\pi i s\, v^T B\ell_{\mathrm{om}}^T/p),
```

where $`\ell_{\mathrm{om}}`$ is the row of omitted entries and the linear coordinates of $`v`$ are used. The average in $`s`$ kills the mode unless this pairing vanishes modulo $`p`$. The vector $`B\ell_{\mathrm{om}}^T`$ is nonzero modulo $`p`$ eventually, and $`v`$ is uniform on the nonzero linear vectors modulo $`p`$. The exceptional probability is $`O(1/p)`$. Equivalently at each fixed nonzero shift residue the mean phase over $`v`$ is $`-1/(p^D-1)`$, by summing first over the whole vector space and removing zero. The zero mode is the reduced conditional expectation. This proves (1).

For a finite product of factors the same convergence holds with $`P`$ the product projection. On products of bounded tests subtract the product of their projections by telescoping. Projected factors are unchanged by shifts. In any remaining summand a centered factor has the vanishing unequal-shift correlations just proved for the dense class of individual modes and centered linear tests. The other factors have bounded correlations, and independence of the Haar laws lets us multiply these bounds. Apply approximation to finish.
