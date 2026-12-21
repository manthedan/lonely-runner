# Grouping the observations

[Main results and proof index](README.md)

## 1. Phases and proportional rows

Take $`x`$ uniform on $`\mathbb T_m^d`$, where $`\mathbb T_m=\mathbb R/m\mathbb Z`$ for a fixed positive integer $`m`$. The dimension $`d`$ may vary with $`N`$. A row $`u`$ is a nonzero integral vector of length $`d`$. Use tests $`F_N(u x+\alpha)`$, with $`\alpha`$ an arbitrary phase, from [Rational shifts §1](../grid-independence/rational.md#1-the-limits). Use a common period $`m`$ of all the tests in their phase variable. Thus the lattice at phase $`\vartheta`$ has columns

```math
M_N(\vartheta)(j,n)=(j/N,N(j\vartheta+n)).
```

We use bounded continuous local frame tests with compact support at any fixed principal levels, multiplied by bounded arbitrary marks on the original horizontal indices of fixed nonzero columns in those charts. Finite sums and bounded approximations in mean square are allowed. The horizontal marks may vary with $`N`$.

For example, for $`m=1`$ use any sets $`S_N\subseteq[1,CN]\cap\mathbb N`$, with $`C`$ fixed. Take any bounded function of the number of indices $`j\in S_N`$ with $`\|j\vartheta\|\le1/N`$. Here $`\|\cdot\|`$ is distance to the nearest integer. Exhausting compact ranges of the limiting ordinary law, finitely many columns suffice on each range and the strip boundaries are null. The same argument allows bounded functions of a fixed number of such counts. Even these bounded functions may vary with $`N`$, by extracting limits on every finite tuple of count values.

For a pair $`(u_i,\alpha_i),(u_j,\alpha_j)`$ consider the following separation condition. At indices $`N`$ where the rows are proportional, write $`u_i=a w,\ u_j=b w`$ with coprime nonzero signed integers $`a,b`$ and $`w`$ integral. Require

```math
\max(|a|,|b|)+N^2\|\ell(b\alpha_i-a\alpha_j)\|\longrightarrow\infty
  \qquad(\ell=1,2,\ldots). \tag{1}
```

Count the left side as infinity on nonproportional pairs. The representatives of the phases modulo $`m`$ are immaterial.

**Block independence.** Partition finitely many tests into fixed blocks. Assume (1) between every two tests in different blocks. Write $`B_{h,N}`$ for the product within block $`h`$. Then

```math
\mathbb E\prod_h B_{h,N}
  -\prod_h \mathbb E B_{h,N}\longrightarrow0. \tag{2}
```

There is no separation hypothesis within a block.

## 2. Restriction to one circle

For fixed $`N`$ and any finite family of bounded measurable factors of individual row variables, one can approximate all their product integrals to arbitrary accuracy on a single circle. Use

```math
x=c t,\qquad c=(1,A,A^2,\ldots,A^{d-1})^{\mathsf T},
  \quad t\text{ uniform on }\mathbb T_m,
```

where $`A`$ is a sufficiently large integer. Every row evaluation $`u c`$ is eventually nonzero. Approximate the factors in mean by trigonometric polynomials with the same supremum bounds, which costs arbitrarily little on either space by the uniform scalar marginals. For each of the finitely many frequencies in the resulting products, its inner product with $`c`$ vanishes for large $`A`$ exactly if the frequency vector vanishes. This proves the approximation.

For each nonproportional pair of rows the reduced ratio $`(u_i c)/(u_j c)`$ has numerator or denominator of arbitrarily large absolute value for all sufficiently large $`A`$. Indeed any fixed bound excludes just finitely many rational ratios and each equality rules out only finitely many $`A`$. For proportional rows the old ratio is unchanged. Thus for the proof of (2) choose $`A`$ at each $`N`$ giving errors less than $`1/N`$ and reduced heights greater than $`N`$ for all formerly nonproportional pairs. The resulting tests on a circle satisfy (1) between blocks.

We may orient all the resulting steps positively by reflecting the corresponding tests and changing the signs of their phases. Indeed $`M_N(-\vartheta)=I M_N(\vartheta)I`$ with $`I=\operatorname{diag}(1,-1)`$, which transports the frame charts, column labels and congruence data and preserves the mark convention.

## 3. Combining comparable steps on the circle

Write the steps as $`g_i>0`$. Pass further from an arbitrary subsequence so that each pair of steps has fixed ratio or escaping reduced height. Within each class of fixed ratios write $`g_i=a_i h`$ with $`a_i`$ fixed positive integers of gcd one and $`h`$ a positive integer depending on $`N`$.

Take representatives of the phases in $`[0,m)`$ and set $`\beta_i=\alpha_i/a_i`$. Extract again so that each difference $`\beta_i-\beta_j`$ within a class either escapes, in the sense

```math
N^2\|\ell(\beta_i-\beta_j)\|\to\infty
  \qquad(\ell=1,2,\ldots),
```

or is a fixed rational plus $`N^{-2}`$ times a convergent real sequence. Indeed, failure of escape supplies the latter alternative on a subsequence. This second alternative is an equivalence relation and can only occur within one block by (1).

Take a representative $`\beta`$ of each resulting family. Every member can be read on the one marked grid at $`\vartheta=h t+\beta`$. Its phase is $`a\vartheta+\gamma+e_N/N^2`$, for fixed $`a\in\mathbb N`$, $`\gamma\in\mathbb Q`$ and $`e_N`$ convergent. The exact formula for its columns is

```math
M_N(a\vartheta+\gamma+e_N/N^2)(j,n)
  =D_N M_N(\vartheta)P(j,n),\qquad
P=\begin{pmatrix}a&0\\\gamma&1\end{pmatrix},\qquad
D_N(x,z)=(x/a,z+e_N x/a).
```

If $`Y=M_N(\vartheta)\Gamma`$ is a source frame with $`\Gamma\in\mathrm{SL}_2(\mathbb Z)`$, the target columns have the form $`D_N Y b`$ with $`b\in\Gamma^{-1}P\mathbb Z^2`$. This last lattice lies between $`L\mathbb Z^2`$ and $`L^{-1}\mathbb Z^2`$ for a fixed integer $`L`$ clearing denominators in $`P,P^{-1}`$. Its membership test $`P^{-1}\Gamma b\in\mathbb Z^2`$ and the target residues at fixed level $`l`$ are read from $`\Gamma\bmod l L^2`$. On compact ranges only finitely many $`b`$ occur in bounded windows or as columns of compactly supported target frames. At such a column the original target horizontal index is the original source horizontal index of $`L b`$ divided by $`aL`$. This is an allowed mark with the integrality condition above. The formula generalizes the [rational shift reading](../grid-independence/separate.md#4-reading-the-shifts).

For chart tests one can now use the limiting matrix in place of $`D_N`$. Work first on compact chart ranges with null boundaries. Conditional on fixed source residues the map on real frames is a fixed nonsingular matrix operation on each of finitely many patches, preserving the Haar measure class. Thus boundary errors vanish. Compact exhaustion and bounded approximation give the general claim. If a larger principal level is needed, integrate on the corresponding fixed multiple of the original period $`m`$. This preserves the original means, and the same convention is obtained by using time modulo $`N!`$ in the cited theorem.

The representatives in different families now satisfy the [marked separation theorem](../grid-independence/separate.md#1-phases-and-observations), by escape of the step ratios or of the phase differences. Apply it to all the families and separately to those in each block. The product of the individual family means is the same on both sides of (2). This proves (2) after extraction and hence along the original sequence.
