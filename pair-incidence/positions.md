# Position and residue calculations

[Main results and proof index](README.md)

Use the [presentations and two columns](README.md#1-presentations-and-observations) of the main text. In each factor under consideration the horizontal index is $`j`$, the fixed layer is $`k`$, and the label and scaled error are

```math
v=aBj+h^Tk,\qquad z=N(vt+n).
```

Both signs of the label are allowed. Restrict horizontal positions to fixed bounded boxes, with null boundaries, and scaled errors to bounded intervals. The zero column is omitted. All relevant labels are eventually nonzero by the relation hypothesis, since pure vertical columns escape such windows.

## 1. Uniform integrability

At finite $`N`$ sum only over pairs at distinct rational centers $`-n_i/v_i`$ in the real lift. On these bounded error ranges two centers agreeing modulo one also agree in the real lift for large $`N`$. In one factor distinct centers imply independence of the extended columns. Conversely on compact frame charts, coincidences of centers with independent columns disappear in the limit, also between factors. Indeed normalize the two affine speed functions by a common maximum of the norms of their linear parts and the absolute values of the constants on their specified layers. On any convergent extraction some limiting affine function is nonzero. With $`x_i`$ the horizontal positions and $`\lambda_i`$ the limiting forms, equality would require

```math
\lambda_1(x_1)z_2=\lambda_2(x_2)z_1.
```

This is null by the [product Lebesgue intensity of independent columns](../level-pairs/two.md#3-independent-structural-pairs). That intensity covers independent or dependent nonzero layers and a zero and a nonzero layer. For two zero layers in one factor it uses $`D=d+1\ge3`$. In different factors it follows from the product Haar law and the single intensities, including zero layers with $`d=1`$.

Thus unweighted distinct-center counts converge in distribution to the indicated pair counts in the reference observation. For a common error window $`[-r,r]`$ every ordered pair of labels has distinct-center probability at most $`4r^2/N^2`$ by [the pair bound](../level-pairs/two.md#3-independent-structural-pairs). The sum gives the matching upper bound for the mean, since the shrinking horizontal mesh has covolume $`1/N`$ in both positions. Nonnegativity and convergence in law give convergence of means and uniform integrability. This also justifies domination of all limits with bounded weights or extra observations by these full pair integrals.

For each fixed $`L>0`$ it follows that

```math
\#\{(j_1,j_2):H(v_1,v_2)\le LN\}=o(N^2),\qquad
H(v_1,v_2)=\frac{\max(|v_1|,|v_2|)}{\gcd(v_1,v_2)}. \tag{2}
```

Indeed take $`2rL<1`$. At distinct centers the positive integer $`|v_1n_2-v_2 n_1|/\gcd(v_1,v_2)`$ is at most $`2rH/N`$, so the indicated pairs contribute zero. The matching upper bound for the full count forces (2).

## 2. The two numerators

For any fixed positive integer $`m`$ take time modulo $`m`$ and prescribe vertical residues modulo $`m`$. For two bounded error intervals the integrated pair weight equals, up to $`o(1)`$ in total absolute error over the label pairs, the product of the two interval lengths times $`N^{-2}`$ and the probability of the residues under independent uniform integers modulo $`m`$. One may multiply by any deterministic horizontal pair weights bounded by one.

Indeed write $`g=\gcd(v_1,v_2)`$, $`a_i=v_i/g`$ and

```math
\Delta=a_1n_2-a_2n_1.
```

Complete $`(a_1,a_2)`$ to a determinant-one integral basis. For each signed $`\Delta`$ the numerators are parametrized by an integral coordinate along $`(a_1,a_2)`$ taken modulo $`mg`$. This uses all real lifts, identifying simultaneous translation by a period. Thus given $`\Delta\bmod m`$ the other coordinate supplies its full residues, and the transformation of the two coordinates to the numerators is unimodular.

The overlap length per translate is a trapezoid in the signed separation $`\Delta/(g a_1a_2)`$ up to a sign convention. Its supremum and total variation are $`O(1/(N\max_i|v_i|))`$, with constants depending on the common error bound. The integral in signed separation is the product of the two time lengths by convolution. Sum on each progression modulo $`m`$ in $`\Delta`$, omitting zero. Replacing this sum by its integral costs $`O_m(1/(NH))`$ including the $`mg`$ translates and time normalization. The main term is as claimed, since the separation density per unit time over all translates is $`g^2|a_1a_2|=|v_1v_2|`$. For $`H>LN`$ the aggregate error is $`O_m(1/L)`$, and (2) and the distinct-center upper bound dispose of the others. Send $`L`$ to infinity. This is the [fixed-residue calculation](../sparse-pairs/mixed.md#arithmetic-in-a-pair-integral) without elections.

Consequently the limiting pair intensity in real positions and original finite coordinates is

```math
dy_1\,dy_2\,d\xi_1\,d\xi_2,\qquad
y_i=(x_i,z_i),\quad \xi_i=(u_i,l_i), \tag{3}
```

suppressing the fixed layers. Here $`u_i,l_i`$ are the original horizontal and vertical profinite coordinates with Haar probability on the respective integral groups. This follows from the mesh on every fixed residue class and the calculation at all fixed levels. With any bounded deterministic horizontal pair weight, replace the horizontal product measure by the corresponding weak empirical limit from [the joint weight statement](README.md#3-an-arbitrary-joint-weight). The errors and finite vertical integers keep their product law. This comparison is first on continuous position tests and fixed residues, by approximation on rectangles. Measurable tests on the identified laws can then be used in the limit.
