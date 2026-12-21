# Linear phases and extra offset columns

[Main results and proof index](README.md)

## 1. Separated copies

Take copies of the presentations in [the setup](README.md#1-setup). Use $`B,a,h`$ for an original horizontal lattice, integral form on it, and row of integral offset speeds. Allow any fixed number of copies with these same $`B,a`$ and allow the rows of offset speeds to differ among the copies, subject to the original no-bounded-relation condition separately. In one copy choose a time shift $`\tau`$ and arbitrary additive phases on the offsets, so the columns read

```math
\left(b,\ N\big(a(b)(t+\tau)+h k\, t+\eta k+n+\omega c\big),\
k,\ c\right), \tag{1}
```

with $`b\in B`$, $`n\in\mathbb Z`$, and integer layers $`k,c`$ in fixed dimensions. All coefficients can vary with $`N`$. For genuine time shifts take $`\eta=h\tau`$. The extra columns indexed by $`c`$ have speed zero and phase row $`\omega`$. Allow them only in horizontal dimension $`d\ge2`$ and require

```math
N\|\omega c\|\to\infty
  \quad\text{for every fixed integer }c\ne0. \tag{2}
```

Here $`\|\cdot\|`$ is distance to the nearest integer.

For two copies of the same original base use the separation condition

```math
N\operatorname{dist}\big(l(\tau-\tau')a,B^*\big)\to\infty
  \quad(l=1,2,\ldots), \tag{3}
```

in dual Euclidean norm, with $`B^*`$ the dual lattice. We always keep the original noncomparability between different bases.

**Lemma.** Under (2) and (3), all copies in (1) have independent ordinary Haar laws, including all fixed levels. This also holds with arbitrary linear grid marks in horizontal dimension one, in the sense of [the joint law](../grid-companions/companions.md#1-the-system-and-conclusion). The entire family remains jointly independent of the optional weight data.

**Proof for ordinary observations.** Use [the joint Haar proof](../progressions/bases.md#2-joint-haar-law). Each single linear projection is a genuine translate of the old periodic orbit. The primal and dual exclusions hold for its limiting law and offset fibers are compact. At the near-identity conjugations carrying a support point to the orbits, the simultaneous time-one action is integral in the orbit frames because it adds the integer $`a(b)+h k`$ to the vertical integer. Thus the tail Lie algebra is rational in the reference frames as there. Its linear projection to each factor is full by the same proof, undoing the full time including $`\tau`$ in that projection.

For the [individual affine projection](../progressions/bases.md#affine-projection-onto-one-factor), if some translations were missing, there would be a vector of the reference extended lattice with fixed nonzero layer $`(k,c)`$ killed by every conjugated generator in the tail. Transport it to the orbit. Its horizontal coordinate $`b_N`$ remains bounded and the generator gives $`a(b_N)+h k=0`$. Hence $`b_N=0`$ and $`k=0`$ eventually by the original relation hypothesis. Thus $`c\ne0`$ and the bounded vertical coordinate gives $`N\|\omega c\|=O(1)`$, contrary to (2).

In [separating the factors](../progressions/bases.md#separating-the-factors) the exclusions across different bases and the transpose exclusion are unchanged. An inner identification of two copies of a base gives an intertwiner in physical coordinates

```math
(b,z)\mapsto (D b,\sigma b+c_0 z),
```

where the matrix and its inverse are bounded, $`c_0`$ is nonzero rational of bounded height, $`aD=c_0a`$, and the image of the first orbit lattice is contained in the second up to a fixed denominator. In particular $`l_0 D B\subseteq B`$ for a fixed positive integer $`l_0`$ clearing that denominator and the denominators of $`c_0`$.

In fact $`D=c_0 I`$ for all sufficiently large $`N`$. Apply $`l_0(D-c_0 I)`$ to each vector of a shrinking basis of $`B`$. The results are bounded vectors of $`B`$ killed by $`a`$, so each is zero. At the support-approximating time $`s_N`$ apply the intertwiner to $`(b,N a(b)(s_N+\tau))`$ for all $`b\in B`$. Membership after clearing the denominator gives

```math
l_0 c_0(\tau-\tau')a+l_0\sigma/N\in B^*.
```

This contradicts (3) after passing to a constant nonzero integer multiplier. The remaining translation ideal splits by the ordinary argument since all individual affine projections are full.

**Marks and weight.** In horizontal dimension one there are no extra zero-speed columns. The missing-translation proof for the structured coefficients in [the structured law](../grid-companions/companions.md#2-structured-marks) therefore applies. The independent phases $`\eta`$ on the ordinary offsets are harmless there, since the columns are still vertical at every time. All other factors use only the ordinary law. In particular a nontrivial standard module of these other factors cannot mix with the polynomial modules of the linear grids.

Apply [the removal of arbitrary marks](../grid-companions/companions.md#3-removing-arbitrary-marks). The divisions are unchanged with the additive phases retained and $`\tau`$ rescaled with time. In the induction, a restriction of any offset system to a saturated submodule can be put back into form (1). Indeed take a basis of the kernel of projection onto the old $`k`$ coordinates, and lift a basis of the image. The kernel columns correspond to independent integer combinations of the $`\omega`$ columns and still satisfy (2). The other columns have independent images in the old $`k`$ coordinates and satisfy the required bounded-relation exclusion, with some additive phases. No extra columns occur in horizontal dimension one. The projection and recording arguments thus apply verbatim, including when some horizontally active factors have no marks.

For the optional weight use two copies of every observation at times $`t,t+J/G`$ with $`J`$ uniform modulo $`GN!`$. In each original base a vector $`b_N`$ of a shrinking basis can be chosen with $`G/\gcd(G,a(b_N))\to\infty`$, by [relative mixing](../relative-lattices/mixing.md#2-proof). In comparing different time families at the same base, boundedness of the left side of (3) at a threshold $`C`$ would imply

```math
\|l(\tau-\tau'+J/G)a(b_N)\|
  \le C|b_N|/N.
```

The probability of this tends to zero by the translated cyclic subgroup count, since the order still tends to infinity after multiplication by fixed $`l`$. Condition (3) therefore holds in probability at every pair, unchanged within each time family. The [doubled projection](../grid-companions/companions.md#4-the-weight) proves the last assertion of the lemma.

## 2. Forming the classes

Return to the actual finite list of shifts, including zero at every base. Pass to a subsequence so that each rational linear combination $`u`$ of the shifts at any given base satisfies one of the alternatives

```math
\begin{aligned}
  &N\operatorname{dist}(l u a,B^*)\longrightarrow\infty
  &&(l=1,2,\ldots),\\
  &u a=\lambda_N/L+\sigma_N/N,\qquad
    \lambda_N\in B^*,\qquad \sigma_N\to\sigma
  &&\text{for some fixed positive integer }L.
\end{aligned} \tag{4}
```

Failure of the first alternative supplies the second on a further subsequence. A diagonal choice works for all combinations at once. The second alternative is closed under rational linear combinations. Split the shifts into classes modulo this subspace. In the class of zero use zero as representative. The representatives satisfy (3).

Fix a representative $`\tau`$ and another shift $`\tau+u`$ in its class. The linear change at the representative consists of the rational shear adding $`\lambda_N(b)/L`$ to the vertical integer, followed by the physical shear

```math
(b,z)\mapsto (b,z+\sigma_N b).
```

The offsets differ by the constant vertical columns $`(0,N h_j u)`$. In dimension at least two, collect the real sequences $`h_j u`$ for all members of the class and all offset slots. After extraction their rational span can be taken modulo the subspace of sequences $`s_N`$ with $`N\|l s_N\|`$ bounded for some fixed positive integer $`l`$. Indeed stabilize the alternative of boundedness or divergence for every rational combination and multiplier as in (4). Choose representatives $`\omega_1,\ldots,\omega_s`$ of a basis of the quotient. These satisfy (2). Each sequence in the list is now a fixed rational combination of these, plus a varying rational number with bounded denominator, plus $`\theta_N/N`$ with $`\theta_N`$ bounded and taken convergent. Include these $`\omega`$ columns in the representative observation (1), keeping the original offsets.

In dimension one there is a different direct reading of every added vertical column $`w=(0,N h_j u)`$. At a local linear basis $`(v_1,v_2)`$ of determinant one,

```math
\det(v_i,w)=j_i h_j u,
```

where $`j_i`$ is the original horizontal index of $`v_i`$ and we use $`B=N^{-1}\mathbb Z`$. The two characters $`\exp(2\pi\mathrm i\,j_i h_j u/m)`$ are allowed bounded horizontal marks. They determine $`w`$ modulo $`m`$ times the linear lattice. Use any sufficiently divisible fixed $`m`$. This is why no independence assertion for extra constant columns in dimension one is needed.

To detail these readings at a target level $`m`$, let $`D`$ clear the finitely many rational denominators, including $`L`$. Write $`K`$ for the original representative's linear frame and $`e`$ for its last coordinate vector, so $`K e=(0,N)`$. Before the physical shear $`S_N`$ the target linear frame is $`K P`$, with $`P`$ the rational shear above. An offset in the target is given before this shear by

```math
Y_j+\sum_a r_{j,a} W_a+(r_{j,N}/D)K e+(0,\theta_{j,N}),
```

where $`Y_j`$ is the corresponding offset at the representative, $`W_a`$ the added columns, $`r_{j,a}`$ fixed rationals with denominators dividing $`D`$ and $`r_{j,N}`$ integral. In dimension one simply add the column $`w`$ read by the determinant. This calculation is valid on the representative at level $`mD^2`$. Replacing $`K`$ by $`K\gamma`$ with $`\gamma\equiv I\bmod mD^2`$ changes the linear frame by $`P^{-1}\gamma P\equiv I\bmod m`$, integral since both rational factors lose at most one $`D`$. The changes in the offsets lie in $`m K P\mathbb Z^{d+1}`$ before the shear, since this contains $`mD K\mathbb Z^{d+1}`$. Only fixed residues of the varying integer data in $`P`$ and $`r_{j,N}`$ are required, and these may be stabilized by extraction. For example it suffices to keep the integer numerator row of $`P-I`$ with denominator $`D`$ modulo $`mD^2`$.

The limiting physical shears and translations suffice by continuity and compact exhaustion. The same argument reads shifted horizontal marks at the rational source columns of linear grids as in [the shift reading](../grid-independence/separate.md#4-reading-the-shifts). On compact charts the changes of frame are finite after fixing the rational residue data, and chart boundaries cost arbitrarily little by the individual marginal laws. Thus the desired observations are read from the separated representative systems with the stated extensions.
