# The sparse comparison

[Main results and proof index](README.md)

Write $`f_6,f_7,f_8`$ for the [new thresholds](widths.md#2-the-local-assertion). Put $`F=f_6+f_7`$ and $`C=F+f_8`$. We prove the [weighted result](README.md#1-weighted-triples).

## 1. The initial schedule and the fixed graph

Suppose we have a family of weight $`N^{2-o(1)}`$ with uniform exponents $`\alpha=[h]`$, $`\mu=[D]`$, writing brackets for limiting logarithms to base $`N`$. Put $`t=1-\alpha`$. For $`\mu\ge2.70`$ the [eleven-label schedule](../simultaneous-roots/lift.md#3-one-fewer-label-at-every-step) gives

```math
5\mu+(C-7)t\le 5+C. \tag{1}
```

Indeed [our local assertion](widths.md#2-the-local-assertion) gives the same outcomes on the same numbers of labels using $`a=\alpha`$. For $`\mu\le f_8\alpha`$ the comparison is

```math
1\le 11t+2(1+2\alpha-\mu)+C\alpha-3\mu.
```

For $`\mu>f_8\alpha`$ the four upper bounds at the end of the cited schedule, using $`F`$ in the first of them, are still strictly below one at $`\mu=2.70`$ and decreasing thereafter. The order of all thresholds is unchanged. These and the numerical inequalities below are checked in [the arithmetic replay](check_bounds.py).

Suppose $`\mu\ge2.702`$. Then (1) gives

```math
\mu<2.7021,\qquad t\le(5+C-5\cdot2.702)/(C-7)<0.000316.
```

Take $`T=t+0.000001`$. In particular

```math
\begin{aligned}
  4\mu&>5+F+56.36T-(F+8.26)t,\\
  5\mu&>5+2.708+F+35.52T-(F+8.26)t.
\end{aligned}\tag{2}
```

Use [the fixed graph and its transpose](../sparse-height/comparison.md#1-one-graph-and-both-orientations). Recall that $`X=x/G`$ has exponent $`\mu`$ for a fixed largest speed $`x`$ and triple gcd $`G`$. We have at least $`N^{2-T}`$ edges among at most $`N`$ rows and $`N`$ columns after retaining scaled edge weights at least $`N^{-T}`$, and use their unweighted incidences. The entries have slopes $`B/C'`$ with $`AX+BY=C' Z`$ and coefficients of exponent $`\alpha`$, using $`C'`$ to distinguish the coefficient from our sum $`C`$.

On any subgraph of row and column sizes $`N^{1-u+o(1)},N^{1-v+o(1)}`$ with uniform column degrees $`N^{1-u-r+o(1)}`$, $`u+v+r<0.01`$, use [the restricted comparison](../sparse-height/comparison.md#2-a-comparison-with-a-growing-list). A recovery on $`m`$ labels of record exponent $`S`$ and list exponent $`\eta<0.01`$ on the full incidence exponent gives

```math
U>4\alpha-1+u+2r+\eta+T-\mu
  \quad\Longrightarrow\quad
1\le v+mr+S+\eta+2T, \tag{3}
```

where $`U`$ is the total prime exponent. The fixed-graph selection and (3) only require $`t<T`$, the indicated small losses and the spacing and load inequalities there, all valid here. They use neither of the old final score inequalities.

Put

```math
a=1-u-r-T,\quad
d_7=f_7\alpha+0.11(\alpha-a),\quad
d_6=f_6\alpha+0.15(\alpha-a).
```

Thus $`a\le\alpha`$ and $`a>0.989`$. In [the incidence preparations](../sparse-height/comparison.md#3-determinants-on-the-restricted-graph) use this $`a`$ as the available exponent for the radial and packing exclusions. The last two steps now need only **nine positions** with the earlier projective class available just above cumulative exponent $`d_7-\mu`$. They use three residues until just above $`d_6-\mu`$ and two until just above the endpoint in (3). Indeed this is the $`d=5,4`$ part of the eleven-label schedule using our local assertion. For both steps $`d_i<2\alpha+a`$. All prime selection, auxiliary tests and thinning take place on sufficiently long fixed initial tuples, with small increasing positive margins sent to zero after the comparison. The finite analysis in [the reordering proof](order.md) requires no extra data in any record.

## 2. Six rows

We need the [criterion excluding concentration on six rows](../sparse-height/spread.md#1-a-criterion-for-varying-degrees) with the following parameters.

```math
\begin{aligned}
  0\le r\le h\le1.01 T,\qquad &u+v+r\le24.2T,\qquad 0\le\eta\le1.1h,\\
  &2.26u+v+13.26r+6\eta\le52.1T.
\end{aligned}\tag{4}
```

Here $`h`$ is an auxiliary loss parameter, local to this calculation. On a subgraph of these sizes and density at least $`N^{-r-o(1)}`$, it is impossible that for every six ordered distinct rows there is a nonzero homogeneous polynomial over $`\mathbb Q`$ of degree at most $`N^{\eta+o(1)}`$ vanishing on their slopes at all common columns.

Indeed retain a dyadic column degree band and apply the same minor bounds, shortening of polynomials and prime exclusions as there. The new $`r`$ and $`v+r`$ cannot increase. Specializing all but one variable at the slopes gives the pivot test of that proof, with at most $`N^{6\eta+o(1)}`$ excluded primes, negligible since $`6\eta<0.003`$ and the first prime exponent $`d_7-\mu`$ exceeds $`0.11`$.

When all six positions supply pivots, use nine labels. At the first prime record the normalized class on the eight nonmissing labels. This costs

```math
4(d_7-\mu)+3\eta
```

before the margin. Indeed using one of them as reference leaves seven variables, with a nonzero equation on each five after adjoining that reference, by homogeneity and primitive coefficients. Thus [monomial reduction](../height-cap/classes.md) leaves at most four exponents reaching the degree bound, and every exponent below the prime. The missing slot has a list of exponent $`\eta`$ by the pivot test. With the two final steps of Section 1, (3) gives

```math
1\le 6+d_6+d_7-4\mu-8t+2u+v+13r+6\eta+4T. \tag{5}
```

For clarity, add $`3(d_6-d_7)+2(U-d_6+\mu)`$ to the first record cost, and use $`m=9`$ in (3). Every record uses only the nonmissing labels. The list for the missing slot is used to try the possible earlier classes at the next step.

If one pivot fails uniformly, use the [failed-pivot rule](../sparse-height/spread.md#a-failed-pivot) with five exterior labels and nine candidates. The shortened equation on at most five slots uses a fixed slot as pivot for each of the nine, with all other slots fixed. At most three normalized residues are needed on the exterior participants and the eight nonmissing candidates cost $`8\eta`$. This changes (5) by at most

```math
-(d_7-\mu)+5r+5\eta<0.
```

In both cases substitute $`d_6+d_7=F\alpha+0.26(u+r+T-t)`$ and use (4). The result is at most $`6+F-4\mu+56.36T-(F+8.26)t<1`$ by (2).

## 3. Sparse rational matrices

We prove the same [rank obstruction](../sparse-height/rank.md#1-rank-obstruction) with our $`T`$. In its notation, suppose that a graph on a padded list of $`N`$ rows and $`N^{1-v_0+o(1)}`$ columns with $`0\le v_0\le10T`$ has density at least $`N^{-T-o(1)}`$. On its edges suppose the slopes have the form

```math
\frac{A_i\cdot V_j}{P_i\cdot Q_j}
```

with two nonzero dot products and rational vectors of polynomial height in dimensions $`l,s\ge1`$ with $`l+s\le7`$.

Maximize density times relative product size to the power $`\kappa=1/13`$ on a subrectangle. For its exponents we have

```math
v\ge v_0,\qquad u+v\le v_0+13(T-r),\qquad 0\le r\le T.
```

Both sides have minimum degree at least $`1-\kappa`$ times the corresponding average. Write $`h=r+0.01T`$, $`D=\lceil N^{1.1h}\rceil`$. We claim $`l+s=7`$ and each nonzero bihomogeneous equation of bidegree $`(D,D)`$ holds on less than the fraction $`N^{-3h}`$ of the rows or $`N^{-13h}`$ of the columns respectively.

For a column equation violating this claim restrict to those columns. For a row equation restrict and transpose, inverting slopes. In either case the minimum degree bound preserves the lower bound $`N^{-r-o(1)}`$ for density. For new size losses $`u',v'`$ in this orientation we have

```math
u'+v'+r\le v_0+13(T-r)+13h+r\le24.2T.
```

For a column equation

```math
2.26u'+v'+13.26r+6.6h
  \le v_0+2.26\cdot13(T-r)+13h+13.26r+6.6h\le43.3T,
```

using $`u\le13(T-r)`$. For a row equation

```math
2.26u'+v'+13.26r+6.6h
  \le 2.26(v_0+13(T-r))+3h+13.26r+6.6h\le52.1T.
```

Thus (4) holds with $`\eta=1.1h`$, also without restriction if $`l+s<7`$. The [dimension count](../sparse-height/rank.md#choosing-the-rectangle) produces a forbidden homogeneous equation of degree $`O(D)`$ on every six rows. In detail, for $`D'`$ a sufficiently large constant times $`D`$ there are $`\gg(D')^5`$ distinct formal slope monomials of widths $`2D'`$ and total degree $`6D'`$. On clearing denominators to the same powers $`2D'`$ these lie in the bidegree $`(6D',6D')`$ forms, of dimension $`O((D')^4)`$ if $`l+s<7`$ or $`O(D(D')^4)`$ modulo the equation if $`l+s=7`$. This proves the claim.

Apply [the common-divisor estimate](tails.md) with exponent $`h`$ on this rectangle, or just the content argument for an alphabet of dimension one. As in [the complete block extraction](../sparse-height/rank.md#extracting-a-complete-block), after a loss in density exponent smaller than $`h-r`$ we have a graph of density at least $`N^{-h}`$ on which $`B,C'`$ themselves have factorizations of ranks at most $`l,s`$ by separate row and column scalings of the given vector pairs. The algebra uses a common gcd of $`B,C'`$ and a common sign, retained at subpower loss, and factors the dot-product gcd as a product of row and column factors. Scaling preserves independence of tensor rows and columns.

Put $`R=ls\le12`$. Choose $`R`$ rows independently and uniformly. For a column of relative degree $`b_j`$ in the retained graph the probability of $`R`$ neighbors with independent tensor rows $`A_i\otimes P_i`$ is at least $`(b_j-N^{-3h})_+^R`$. At each step a nonzero rational linear functional annihilating the preceding tensor rows gives a nonzero bilinear form, cutting out at most $`N^{-3h}`$ of the rows by the claim. Thus the expected fraction of common columns times the indicator of independence is at least

```math
(N^{-h}-N^{-3h})^R
```

by convexity. Some independent tuple therefore has more than $`N^{-13h}`$ of the columns as common neighbors. From these select $`R`$ independent tensor columns by the other bound of the claim. Now $`B,C'`$ have ranks $`l,s`$ on this block with product rank $`ls`$, where product means entrywise product. The same [unit reduction](../conditional-lifts/applications.md#1-dense-weighted-triples) and [two-matrix determinant](../dense-endpoint/minors.md) imply $`\mu\le8/3`$, a contradiction.

In particular the [exclusion of marked incidences](../sparse-height/rank.md#2-marked-incidences-on-eight-labels) on eight through eleven labels now holds with our parameters. Indeed that deduction uses only the rank obstruction above, with $`v_0\le10T`$, and the unchanged pencil argument.

## 4. Forcing the incidences

We give the changes in [the forcing argument](../sparse-height/forcing.md). Take a column degree band from the fixed graph with $`u=0`$, $`v+r\le T`$, $`a=1-r-T`$. Use four successive cumulative exponents and record sizes, before margins,

```math
\begin{array}{c|cccc}
  &2.708-\mu&d_7-\mu&d_6-\mu&4\alpha-1+2r+T-\mu\\ \hline
  \text{residues}&5&4&3&2.
\end{array}
```

No such recovery on at most **27 labels** with bounded lists is possible. In fact the record costs at most $`2.708+d_6+d_7-3\mu+2(4\alpha-1+2r+T-\mu)`$. In (3) add $`v+27r+2T`$, substitute $`d_6+d_7=F\alpha+0.26(r+T-t)`$ and use $`v+r\le T`$. This gives

```math
1\le 6+2.708+F-5\mu+35.52T-(F+8.26)t<1
```

by (2), allowing the indicated slack.

The [initial equations](../sparse-height/forcing.md#1-initial-equations) still give an active irreducible equation on at most seven positions using nine or ten labels without an earlier class. Indeed $`a\ge1-2T`$, both nine-position thresholds there stay below $`2.673`$, and $`\mu-2\alpha<a`$. As there thin for a common support pattern and repeat one participating slot through a long variable block, with all the other labels fixed. If the support has size at most six use this rule at the first two primes for nine candidates and finish by Section 1. This uses at most $`9+9`$ labels and is impossible.

Thus the support has size seven. Fix the other six participants and up to three more labels outside the variable block. At the first prime $`P`$, five residues on the fixed participants recover the class on any bounded number of variable labels up to a bounded list. A success will now mean an active equation on at most six variable slots using at most **ten variable labels**, the fixed labels and the earlier class at $`P`$ on those variable labels. Include all local tests below for this purpose.

If there is a success after the usual homogeneous thinning, repeat its support pattern at the second prime with one participating slot using nine candidates. Use at most four residues there and use the two final steps on the nine candidates. The total number of labels is at most $`9+10+8=27`$. As in the original forcing proof the five first residues determine the needed earlier classes up to bounded choices with all labels supplied. The other records use only nonmissing labels, with the missing one among the nine. This contradicts (3).

We may therefore assume no success, padding smaller lists to ten if needed. By [projection of the initial equations](../sparse-height/forcing.md#2-equations-on-the-variable-block), every seven variable slots have an active irreducible equation of full support there, listed from their own labels and the fixed labels only, before $`P`$. Indeed the seven gradients on the fixed six with each of the seven permit cancelling the fixed six. These equations are proportional to any arising from the initial pattern inside the variable block on the same support, since that comparison uses at most ten variable labels. Thin for common ordered individual degrees.

On ten variable labels apply the [normal procedure after the first prime](../sparse-height/forcing.md#3-at-the-first-prime) with the central slice of common even width and cutoff just below $`a/4`$. On each ten the combined transformed rank of the seven-slot equations and normal system is four, as any higher rank gives a success. The seven-slot gradients on any eight span dimension two by extension to ten. Thus the common matrix and packing argument of [the local assertion](widths.md#2-the-local-assertion) rules out a long homogeneous removed case using just ten variable labels in any local test. On a good block the ten-slot order inequality still requires $`J/(Dn)>0.859`$ since

```math
\frac{10-(2+a/4)0.859}{W_{10}-0.859}<2.708,
```

where $`W_{10}`$ is the central weight of the unit box. Thin also for common leading sets of all the good spaces on tens.

Apply [the change of free variables](order.md#1-changing-the-free-variables) to all seven-slot equations and good derivative equations. All its tests use at most ten variable labels. Embed the common field of the germs into $`\mathbb C`$, with every six entries algebraically independent. The good polynomials still vanish to their stated orders at this complex tuple. Now [the conjugate argument on ten slots](../dense-endpoint/conjugates.md#1-hypotheses-on-a-long-block) applies directly. Its nonlinear case forces $`J/(Dn)<0.859`$ for sufficiently large even width, using the uniform leading sets. Thus all seven-slot equations are multiaffine.

Use [the two-function construction](../sparse-height/forcing.md#4-two-functions-on-six-variables) inside the variable block. Solving for two slots over six base slots gives the required multiaffine rational functions. Every six generate the full field by the seven-slot equations. The original pattern **inside** the variable block gives the bounded lists on at most eleven labels, with the reference list independent of the variable label, since the corresponding equations before $`P`$ are proportional. Retaining these labels as there gives the full incidence exponent for these marked lists, contrary to Section 3. This proves the claimed impossibility.
