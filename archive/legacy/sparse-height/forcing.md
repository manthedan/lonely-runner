# Forcing the marked incidences

[Main results and proof index](README.md)

Use [the fixed graph](comparison.md) and retain a dyadic column degree band with sizes as in that comparison, writing $`u=0`$, $`v+r\le T`$, $`a=1-r-T`$. We will contradict [the bound on marked eight-tuples](rank.md#2-marked-incidences-on-eight-labels).

Use the following successive cumulative prime exponents and record sizes, with small increasing positive margins as in the comparison.

```math
\begin{array}{c|cccc}
  \text{cumulative exponent}&2.708-\mu&d_7-\mu&d_6-\mu&4\alpha-1+2r+T-\mu\\
  \text{residues}&5&4&3&2
\end{array}
```

The first prime is denoted by $`P`$. In this proof any such recovery on at most 46 labels is impossible. Indeed (2) of [the comparison](comparison.md#2-a-comparison-with-a-growing-list) with $`\eta=0`$ and margins tending to zero would imply

```math
1\le6+2.708+F-5\mu+54.52T-(F+8.26)t<1.
```

Here $`F=f_6+f_7`$ and the $`d_j`$ are defined by (3) there. Indeed the record costs at most $`2.708+d_6+d_7-3\mu+2(4\alpha-1+2r+T-\mu)`$ before margins. Add $`46r+v+2T`$, use $`d_6+d_7=F\alpha+0.26(r+T-t)`$ and $`r+v\le T`$, then apply (1) of the comparison. All the following local tests and choices, including any required smaller subtuple or extra filler, are included in the [incidence preparations](comparison.md#3-determinants-on-the-restricted-graph). Each local list is bounded, with homogeneous equations of bounded degree and polynomial coefficient height.

## 1. Initial equations

Apply [the initial test on nine positions](../four-branches/recovery.md#1-first-test-on-nine-positions). After factorization and active reduction it gives an active irreducible equation on at most seven slots using nine or ten labels, with no earlier class needed. To check the thresholds, use $`a/8`$ and $`a/2`$ in place of the respective upper endpoints $`\alpha/8`$ and $`\alpha/2`$ of the radial and packing cutoffs. As before the coefficient exponent in the determinant remains $`\alpha\le1`$. Writing $`A_0=b_8/(8b_9)`$ and $`A=4062817/12000000`$, both

```math
\frac{9-(2+a/8)A_0}{W_9-A_0},\qquad
  \frac{9-(2+a/2)A}{W_9-A}
```

are below $`2.673`$. Also $`\mu-2\alpha<a`$. Thus all preliminary comparisons still hold.

Take a common ordered support pattern on all subsets of its indicated number of labels. We use the following simple way of repeating a pattern. Fix all labels except one participating slot, retaining a long block in the gap corresponding to that slot. Each label in this block can now be used in the slot with the same other participants and the same exterior labels. The fixed slots use at most nine labels. If the active support has size $`s`$, recording $`s-2`$ normalized residues among its fixed participants permits recovering every variable position at that prime up to bounded choices, by the nonzero partial in the variable slot. This record does not use the variable label.

If $`s\le6`$, keep ten variable positions and use this rule at the first two primes. The [two final steps](comparison.md#3-determinants-on-the-restricted-graph) apply to those ten, giving the impossible recovery. Thus $`s=7`$. Fix the other six participants and the at most three further labels as above. At $`P`$, five residues on the fixed participants recover any fixed number of positions in the variable block.

## 2. Equations on the variable block

Call it a success if an active equation on at most six positions in the variable block is obtained using at most 28 labels in this block, together with the fixed labels from Section 1. Lists can use the projective class at $`P`$ on the variable block labels in question. No such class is needed on the fixed exterior labels.

Every success test below can use a common support pattern by finite Ramsey and the incidence preparations, extending a shorter label list by padding when necessary. In the event of success repeat its pattern with ten choices of a single participating slot, keeping all other labels fixed as above. At most $`9+28+9=46`$ labels are used. The recovery at $`P`$ gives all the needed earlier classes from five residues. At the second prime the success gives the ten variable slopes projectively with at most four residues. The two final steps again contradict the comparison. Thus we can work on a long block with no success in the indicated lists.

On **every seven variable positions** we have an active irreducible homogeneous equation involving all seven, listed from these labels and the fixed labels only, before $`P`$. Indeed take the seven original equations on the fixed six and each of the seven in turn. Their gradients are independent by their partials in the seven separate positions. A combination cancels the fixed six. Apply [gradient projection](../branches/normals.md#1-a-criterion-for-a-projected-equation), active reduction and factorization. A shorter support would be a success. At an active point just one irreducible factor vanishes, simply, and has proportional gradient. Choose one such equation for each seven throughout the block. We may assume common ordered individual degrees by coloring.

We also compare with every seven-variable irreducible equation obtained by the original pattern from Section 1 on a subset lying entirely inside the variable block, possibly using up to three other labels there. The two equations on the seven participating positions are proportional. Otherwise the resultant eliminating one position gives a nonzero homogeneous equation on at most six, hence success. This test uses at most ten variable labels.

## 3. At the first prime

On every ten variable positions apply [the normal procedure](../branches/normals.md#2-good-columns-and-short-vectors) with the earlier projective class modulo $`P`$. Use sufficiently large even width $`D`$, with short-vector cutoff $`\delta<a/4`$ sufficiently close to $`a/4`$. We have

```math
\frac{10-(2+a/4)0.859}{W_{10}-0.859}<2.708.
```

Consequently the normal inequality on good columns with $`x_*=\mu+[P]>2.708`$ gives $`J/(Dn)>0.859+\eta`$ for some fixed $`\eta>0`$, using $`\alpha\le1`$ as in [the local estimates](comparison.md#3-determinants-on-the-restricted-graph). Color by goodness or removal and in the good case by all the leading exponent sets. Take the homogeneous block sufficiently long.

On any ten through sixteen variable positions consider all their seven-position equations and the applicable normal systems on all tens. The transformed gradients on $`m`$ such positions have rank precisely $`m-6`$. The lower bound follows by using a fixed six together with each other position. Any higher rank gives a gradient combination supported on at most six and thus a success. This uses the same invertible diagonal transformation on all overlapping slots.

A homogeneous removed block is impossible. Indeed fix six initial positions, and take the kernel of the transformed seven-position gradients formed from them and each other position. Its dimension is six and a basis with identity on the fixed six has polynomial height independently of the block length. It contains the vector of product labels by homogeneity. Every other seven-position transformed gradient and every short vector on a removed ten annihilates this kernel, by the preceding rank test on the union with the fixed six, padding to ten if necessary. The kernel projects bijectively on any six by single replacements, since on each seven all seven coefficients of their gradient are nonzero. The [packing exclusion](../branches/packing.md) now applies with rank six and four omissions, since $`4\delta<a`$.

We therefore have a long block on which every ten positions are good. Apply the [compatible branch argument](nonlinear.md) with its tests on up to twenty-eight variable positions. They include the individual and joint branches for up to twenty-two extras, and the specialization and active reductions on six free positions with these extras. The argument proves that all the seven-position equations are multiaffine. These are the original equations from Section 2 with no dependence on $`P`$.

## 4. Two functions on six variables

Choose eight variable positions. Six will be the base, with the remaining two called reference and variable. Solving the chosen equations on the six base positions with either further one gives functions $`\psi,\phi`$ of the base slopes, for the reference and variable respectively. They have relatively prime homogeneous multiaffine numerators and denominators of consecutive degrees by irreducibility, homogeneity and linearity in the new slot. The denominators are nonzero by activity.

All the equations on seven of these eight positions hold identically after substitution of the functions and clearing denominators. Indeed if a resulting homogeneous polynomial on the six base positions were nonzero, it would give a success there. Include these substitution tests using the same eight variable positions and the fixed exterior labels in the prepared lists. Now treat the six arguments as independent variables. By [single replacement](../dense-endpoint/triples.md#3-equations-on-seven-coordinates) every six of the eight functions are algebraically independent. They generate the full rational function field in the six base variables, since the multiaffine equations solve rationally for each other function. The coefficients for these linear solutions are nonzero by independence.

We need a short list for the two functions in which the reference list does not use the variable label. Take the original pattern of Section 1 on nine or ten positions **inside the variable block**. Fix six of its participants and all its nonparticipating positions, at most three. In the remaining participating slot use two alternative positions in the same gap, one for the reference and one for the variable. Use these eight participants in the preceding calculation. The original pattern provides an active irreducible equation on the six base positions with the reference, and one on the six with the variable. By Section 2 these are proportional to the chosen seven-position equations. Thus they give the same functions. In particular we can list them using just the $`m\le11`$ positions of this construction, and the list for the reference uses only the $`m-1`$ positions excluding the variable. The lists require neither the earlier prime nor the fixed exterior labels from Section 1.

By [the incidence count](comparison.md#3-determinants-on-the-restricted-graph), retaining these $`m`$ positions gives at least

```math
N^{1-v+m(1-r)-o(1)}
```

assignments with a common column. Each has a pair in the indicated lists satisfying the field property. This property depends only on the two functions, so we may delete other pairs in the lists even after forgetting all the auxiliary positions. We now contradict [the bound on marked incidences](rank.md#2-marked-incidences-on-eight-labels). This completes the proof.
