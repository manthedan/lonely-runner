# Changing the widths at a marked column

[Main results and proof index](README.md)

## 1. Commuting with the rational action

Use a fixed bounded horizontal box for the presentation and a bit $`r_N(j)`$ on the horizontal indices, retaining the desired selection. First use a fixed scaled error interval $`J`$ and the numerator restriction $`m\mid n`$ in the raw count $`T`$. Use all columns of this layer in the box, omitting the origin. Take a joint limit with the ordinary data, marks, and rational copies of the count tests in [the group representation](groups.md). We use the incidence formed by summing over these columns, with bounded vertical windows exhausted countably. Use the coordinates

```math
x=Bj,\qquad u_*=j\text{ at finite primes},\qquad
z=N((s_N j+h_N)t-n),\qquad l=n\text{ at finite primes}.
```

Write $`\eta=(x,u_*,z,l)`$ and $`r`$ for the limiting bit. The base measure is $`dx\,du_*\,dz\,dl`$ on the box, integral horizontal finite part, real vertical coordinate and integral vertical finite part. This follows from [the ordinary incidence calculation](../progressions/incidence.md#1-conditional-counts), or directly by integration for each horizontal index with the prescribed finite residues. Work conditionally given $`\eta`$, and replace the base density by $`dx\,du_*\,dz\,dl/|z|`$ when using the dilation action. The conditional distributions are unchanged. Unbounded counts here are always integrated in a limiting law. As in [the incidence operator](../marked-annuli/incidence.md#1-columns-and-counts), one may first restrict to compact ordinary charts, then exhaust. The conditional Gram calculation holds on the incidence since the column and its coordinates are ordinary.

Put $`v_*=s u_*+h`$ using the profinite limiting coefficients. Take $`\mathcal P=\mathcal P(u_*)`$ to be the primes where $`v_*`$ is a unit, omitting also the primes dividing $`m M`$. Then [the frequency hypothesis](frequencies.md#1-representation) holds almost everywhere. Indeed outside $`\mathcal B`$ the probability of a nonunit at $`p`$ is at most $`1/p`$, so these additional exclusions have finite reciprocal sum almost surely. For (2) in the statement use also $`\sum_{p\le B}1/p\ge\log\log B-O(1)`$ from the Euler product. Thus along its sequence the retained reciprocal sum tends to infinity and the omitted sum is bounded by a constant times the square root of the retained one.

For $`q`$ supported on $`\mathcal P`$, use count copies at $`q(t-\tau)`$ where

```math
\tau_p=l_p/(v_*)_p\quad(p\in\mathcal P),
  \qquad \tau_p=0\quad(p\notin\mathcal P).
```

An integer representative of $`\tau`$ modulo the denominator of $`q`$ suffices. The action for $`\rho`$ supported on $`\mathcal P`$ sends $`z`$ to $`\rho z`$ and $`l_p`$ to $`\rho l_p`$ off $`\mathcal P`$, keeping all other coordinates and the mark $`r`$ unchanged. The copy indexed by $`q`$ becomes the one indexed by $`q\rho`$. The joint incidence with modified density is invariant.

Here one uses the [recentered action](../marked-fiber/incidence.md#2-the-action), with the affine speed form and without any primitivity test. To spell out the finite check, take $`\rho=a/b`$ reduced and a large enough fixed integer $`D`$ supported on the finitely many good primes needed, including those of $`ab`$. Partition by the finitely many relevant unit conditions on the speed. Use integers $`r_0`$ representing all residues modulo $`abD`$, and zero to the required precision at the other tested primes, by CRT. At a column of speed $`v`$ impose $`n-r_0v\equiv0\bmod bD`$. The map

```math
t'=\rho(t-r_0)+r_0,\qquad
n'=\rho(n-r_0v)+r_0v
```

takes this condition bijectively to the one modulo $`aD`$ on $`n'-r_0v`$. The horizontal data are fixed. These congruences determine the required $`\tau`$ residues on both sides, hence give the claimed copy transformation. Uniform time over the image interval gives the same law at every required fixed period for large $`N`$. In the sum over $`r_0`$ each source column occurs $`a`$ times and each target column $`b`$ times. This accounts for the real Jacobian and gives invariance with the stated modified density. Bounded tests pass by the full count bound, first away from $`z=0`$. Countable extraction gives the full assertion.

## 2. The operator and the original discrepancy

For almost every fixed $`x,u_*`$ use the closed span $`\mathcal K`$ of $`U_q f`$ in the group representation, with $`q`$ supported on $`\mathcal P`$ and $`f`$ the test vectors of §1. Include separate tests for each sector. Given $`\eta`$ identify $`U_q f`$ with the centered count $`B_{U_q f}`$ at $`q(t-\tau)`$ for that test. This is an isometry by [the conditional Gram formula](groups.md#1-inner-products-from-conditional-counts). It suffices to work first on the countable rational complex span and then complete. Define

```math
\langle C_\eta f,g\rangle
  =\mathbb E[(r-\mathbb E[r\mid\eta])
B_f\overline{B_g}\mid\eta].
```

This is a measurable field of contractions by conditional Cauchy–Schwarz. By §1 it transforms by conjugation under each rational action, exactly as in [the covariance construction](../marked-fiber/proof.md#2-the-operator). Each transformation preserves $`1_{\{l\in m\widehat{\mathbb Z}\}}\,dl`$, since the only changed coordinates are multiplied by units. Therefore, writing

```math
C_z=\int_{m\widehat{\mathbb Z}} C_\eta\,dl,
```

the multiplication operator with field $`C_z`$ on $`L^2(dz/|z|;\mathcal K)`$ commutes with the action $`F(z)\mapsto U_q F(qz)`$.

For original test vectors $`f_1,f_2`$, write $`Y`$ for their distinct-center pair. We have

```math
\mathbb E[YT]-m_1m_2\mathbb E T
  =\int_{z\in J}\langle C_z f_1,f_2\rangle\,dz\,dx\,du_*.
\tag{6}
```

Indeed the conditional single mean is unchanged given the mark by [the conditional mean with one line](../free-colors/README.md#1-substitution-lemma). The diagonal, an intersection test at the same winner, has that property as well. By the unmarked pair formula given $`\eta`$, the integrand before averaging in $`l`$ is therefore $`\mathbb E[r(Y-m_1m_2)\mid\eta]`$. Its absolute value is at most $`m_1m_2`$ by positivity and $`0\le r\le1`$. These assertions use any further count tests admitted in §1, including the real changes of the group vectors.

## 3. Two changes of scale

The [frequency calculation](frequencies.md#1-representation) applies on this reducing subspace of the group action. It first shows that the entries of $`C_z`$ between the two sectors vanish almost everywhere. In the same sector write $`D_c`$ for the corresponding sparse real action of [Groups §4](groups.md#4-real-changes-available-as-count-tests). Put $`j=1`$ for the short sector and $`j=2`$ for the long sector. Commutation with the recovered action gives

```math
\langle C_{c^j z} f_1,f_2\rangle
  =\langle C_z D_c f_1,D_c f_2\rangle
\tag{7}
```

almost everywhere, for each of the indicated $`c`$. All these identities can be used together along countable sequences of $`c`$, by disintegration and countable extraction.

For short groups let $`c\to\infty`$. Each transformed vector is $`c^{1/2}`$ times a count vector of mean $`m_i/c`$. Hence the right side is bounded by $`m_1m_2/c`$. By equivalence of the dilated measure this gives the same essential bound for the original entry, and its limit is zero.

For long groups let $`c\downarrow0`$. The transformed sparse tests keep just $`a/L_i\le c`$ on group $`i`$ and use the intervals expanded by $`1/c`$ at the changed multiplier argument. The transformed means are the original ones, by the [single-count formula](groups.md#3-long-groups-with-residues) with $`du\,dv`$ invariant under $`(u,v)\mapsto(cu,v/c)`$. Write $`Y_c`$ for the new pair. Changing variables by (7) in (6), the discrepancy equals

```math
c^2\left(\mathbb E[Y_c T_{c^{-2}}]
  -m_1m_2\mathbb E T_{c^{-2}}\right),
```

where the progression test now uses $`J/c^2`$ with the original horizontal selection and numerator restriction.

Apply [the broad residual estimate](../marked-profiles/broad.md#1-statement) at $`P=c^{-2}`$. Its ordinary and nilpotent conditional mean assumption on $`Y_c`$ follows from [the sparse moments](../slope-colors/README.md#1-statement), at each fixed $`c`$, including the further structured observations used in that estimate. Its $`L^{5/4}`$ bound is uniform in $`c`$. Indeed there are at most $`cN`$ tested labels on each side and their error radii are at most $`K/c`$ for fixed $`K`$. The total phase length is at most $`2K`$, so [the unequal-radii tail bound](../ratio-root/unequal.md#1-statement) gives a uniform $`L^{5/2}`$ bound for each sparse count. Thus the discrepancy tends to zero. Since it was independent of $`c`$, it vanishes.

Finally sum over the sectors and approximate arbitrary bounded progression intervals by grouping their endpoints on a fixed mesh and enclosing from above and below. The fixed-interval formula on each horizontal selection bounds the total gap by a constant times the mesh size. This proves (3).
