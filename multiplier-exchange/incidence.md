# The product law on a marked column and a sparse pair

[Main results and proof index](README.md)

Use the reduction in [the statement](README.md#2-reduction-and-proof-index). Write $`w_1=b_i d`$ for a label of $`W`$, and $`w_2`$ for one of $`V`$. The first election is on all of $`W`$, the second uses its given masks. We first take fixed bounded error intervals $`I_1,I_2,J`$ and deterministic zero-one tests $`a_1(w_1),a_2(w_2),r_N(j)`$ for the horizontal selections, extended by zero off their respective lists or selections. Include $`m\mid l`$ in the marker test. The case without that restriction uses $`m=1`$.

## 1. Coordinates of the sparse hits

Use label measure of mass $`1/N`$ per label. On both lists record the selection and all finite residues of the label. On $`W`$ also record the group multiplier $`d`$ at every finite level, $`d/L_i`$ in $`[0,1]`$, and

```math
a_1(b_i qd)\,1_{\{qd\in[1,L_i]\cap\mathbb Z\}}
  \quad (q\in\mathbb Q_{>0}),
```

with zero used unless the indicated condition holds. Use independent uniform finite numerators $`n_1,n_2\in\widehat{\mathbb Z}`$ with the respective label measures. On the second list also record the countably many table bits

```math
F_{U,e}= f_{w_2}(n_2\text{ with valuations on }U
\text{ set to }e_p),
  \qquad U\text{ finite},\quad e_p\in\mathbb Z_{\ge0}.
```

In particular $`F_{\varnothing}=f_{w_2}(n_2)`$. Such tests are well defined by the gcd property in [Assignments §1](assignments.md#1-the-finite-experiment).

Take joint weak limits of these finite measures on compact countable products. Use $`\mu_1`$ for the first measure restricted to winners and $`\mu_2`$ for the second restricted by $`F_{\varnothing}=1`$. Here are two useful facts about the limits.

* On $`W`$, before the election the multiplier has Haar distribution at finite primes, independently of $`d/L_i`$ which is uniform on $`[0,1]`$, after normalizing by total label mass if positive. This follows by residue counting in each group and $`\min L_i\to\infty`$. The distribution need not be independent of the other label data. The restriction to winners is exactly $`(d,n_1)=1`$ at all primes. Indeed the within-group election is that condition, and (1) of the statement bounds the further loss. For primes $`p>R`$ the common divisibility condition costs at most $`(|W|/N)\sum_{p>R}p^{-2}`$ before taking the limit, by the full multiplier intervals.
* On $`V`$ before restriction, for any finite $`S`$ of primes, the raw coordinates of $`n_2`$ on $`S`$ are independent Haar given the label, the other numerator coordinates and all bits $`F_{U,e}`$ with $`S\subset U`$. Indeed this holds exactly before the limit. To compute the other table bits from these data and the valuations on $`S`$, substitute those valuations on $`S\setminus U`$ and use a bit on $`U\cup S`$. These identities pass at every fixed finite valuation, hence almost surely. All table bits are decreasing under multiplying the variable numerator by a positive integer and have period $`w_2`$ before the limit.

Denote the complete limiting sparse coordinates so far by $`\omega_1,\omega_2`$. Write $`y_i=N(w_i t-n_i)`$ for the real scaled errors.

## 2. Incidence and the mark

On the chosen layer, take all the columns in a fixed bounded horizontal box enclosing the selection. Omit the origin. Use the ordinary observations of [the conditional moments](../slope-colors/README.md#1-statement) with all principal levels. For a column with speed $`v=s_N j+h_N`$ use

```math
x=B_N j,\qquad u_*=j\text{ at finite primes},\qquad
z=N(vt-l),\qquad l\text{ at finite primes}.
```

Here $`B_N`$ is the horizontal normalization of the presentation. Put $`\eta=(x,u_*,z,l)`$. The unmarked column intensity in these coordinates is $`dx\,du_*\,dz\,dl`$ with finite coordinates integral Haar by [ordinary incidence](../progressions/incidence.md#1-conditional-counts). One can obtain this marginal directly by residue counting and integrating time at each horizontal index. With the extra bit $`r_N(j)`$ the intensity has density $`\bar r(x,u_*)`$ in $`[0,1]`$ relative to this measure. Indeed integration over time gives the same vertical Lebesgue and residue factors for every horizontal index, including after this horizontal test.

Take incidence of this column with a first and a second retained sparse hit at **distinct** sparse centers. This means integrating the sum over the columns and the two hits in a joint limiting law. With the bit omitted its measure is

```math
d\Lambda=dx\,du_*\,dz\,dl\ d\mu_1(\omega_1)\,dy_1\
d\mu_2(\omega_2)\,dy_2. \tag{10}
```

With the bit included its measure has density $`k`$ relative to (10), where $`0\le k\le1`$. In particular the discrepancy in (3) of the statement is

```math
\int (k-\bar r)\,1_{\{z\in J,\ m\mid l\}}
a_1(w_1)a_2(w_2)1_{\{y_1\in I_1,\ y_2\in I_2\}}\,d\Lambda. \tag{11}
```

Here and throughout use bounded real windows, then exhaustion. We justify (10) including the table bits. At finite levels with any fixed tests on the two sparse label records, numerator residues and error intervals, the conditional mean of the pair given ordinary observations in a limiting law is the product of the single means by [the affine conditional moment theorem](../slope-colors/affine.md#1-statement). To test table bits on the second hit, expand their Boolean combination by inclusion and exclusion. For a product of bits multiply the original retention by these bits. It still has at most one label per center, the required monotonicity and the original period. The single means are exactly those computed by uniform finite numerators and Lebesgue error length at mass $`1/N`$ per label. This proves (10) against cylinder tests by conditioning on the ordinary data, which specify all the unmarked columns and their coordinates. The degree of approximation for a bounded continuous test of $`d/L_i`$ can be taken arbitrarily fine, since its limiting boundaries at fixed cut points are null.

For more detail on existence, include the retained hit records and their ordered distinct-center pairs in the extraction on successively larger bounded windows. These are finite point measures with tight masses by the first moments and [uniform integrability of products](../slope-colors/affine.md#1-statement). Include also all columns with the horizontal bit. On bounded windows use ordinary charts or the full unmarked column count to truncate to boundedly many columns. These unmarked counts converge on boxes with null boundaries, with the limiting means given above. Under a fixed truncation of the column count, the pair bound gives uniform integrability for sums over the triple. Thus one can compute them by passage from finite size under such truncations. Removing the truncations in the limiting law is justified by (10), first for nonnegative unmarked tests and then by domination for bounded marked tests. In particular the construction requires no finite-size uniform integrability of a third moment. These arguments apply simultaneously to every fixed finite residue test and every fixed rational change of time used below, by joint extraction. Formula (10) determines the unmarked measure, and domination gives the claimed density with the bit.

## 3. Approximation and conditioning

On any fixed bounded windows, $`k`$ can be approximated in $`L^1(d\Lambda)`$ by bounded functions of the real coordinates and finitely many discrete coordinates above. This is the ordinary cylinder approximation on the countable product. In particular a fixed approximation sees just finitely many numerator primes and finitely many table bits. Individual table bits can still depend on other numerator primes, a point handled by [the averaging step](averaging.md).

We will also use new weights on the pair at a fixed block $`S`$. Suppose such a weight is in $`[0,1]`$ and is read from finitely many discrete label coordinates, finitely many table bits and cut points in $`d/L_i`$. It gives a physical sparse pair test at finite size by the same rule. The weighted limiting pair $`Y_*`$ then satisfies

```math
\mathbb E[Y_*\mid\mathcal Z]=\mathbb E Y_* \tag{12}
```

where $`\mathcal Z`$ includes ordinary and structured observations of [the broad residual estimate](../marked-profiles/broad.md#1-statement). Indeed expand the weight into products of separate tests and use the proof of (10), now with the structured observations by the same affine theorem. There is no uniform bound needed on the number of terms in this finite expansion. Additional extractions used to form $`\mathcal Z`$ preserve the original count law. The same statement applies to an extra bound $`d/L_i\le1/P`$ with fixed $`P>1`$ and fixed enlarged error intervals.
