# Carrying a system to the next prime

[Main results and proof index](README.md)

## 1. Parameters and choices

Use the [shifted table](../slope-translate/local.md#1-incidences) on rational fractions, allowing any set of shifts for the columns. Thus at each fixed column $`z`$ the neighboring row labels are the translates $`h=x-z`$ of the fraction residues $`x\in\Omega`$. On a set of rows the entry differences have prescribed residues modulo $`M`$, and we record further residues by steps at fixed auxiliary primes. Write $`x`$ also for a **lower bound on the exponent of the current combined modulus** when discussing a step. This modulus is $`M`$ times the product of the preceding primes and the local choices use the current difference class on the rows being tested.

Use $`k=d+2`$ and this table.

```math
\begin{array}{c|ccc}
  d& k & f_d &\text{budget}\\\hline
  7&9&2.68&5\\
  6&8&2.727&4\\
  5&7&2.7973&3\\
  4&6&2.9273&2
\end{array} \tag{13}
```

Use all stages from some initial row down to $`4`$. At each step suppose $`f_d\alpha<x<3\alpha`$. Then the [local conclusion](jets.md#1-local-conclusion) applies. Indeed take $`\delta,\gamma`$ sufficiently close to $`2\alpha/3,\alpha`$ from below, which gives (9). For $`k=8,9`$ the mean $`M'`$ there is at most one by using $`i=2`$, since the mean of each coordinate on the [basis polytope](../slope-translate/sections.md#1-limits-of-the-counts) is at most $`1/2`$ by downward closure.

For $`k=6,7`$ integrate (12) with its $`l=2`$ replacement to obtain $`M'`$. This is precisely [the section calculation](../slope-translate/sections.md#1-limits-of-the-counts), with the upper bounds on $`z`$ replaced by the affine functions in that minimum. Denoting by $`W`$ the limiting degree parameter, the pairs $`(W,M')`$ are respectively

```math
\left(\frac{23}{11},\frac{9129609}{19712000}\right),\qquad
  \left(\frac{29689}{11774},\frac{72195591198877}{176643202680000}\right).
```

The [exact calculation](check_sections.py) uses the [rational volume algorithm](../ordered-slots/volume.md#3-exact-volume-algorithm) and checks (10) throughout and $`W>2M'`$ for all these choices.

Follow the [preparation for local recovery](../slope-translate/local.md#2-choices-before-recording) on an incidence of a sufficiently long fixed ordered tuple of distinct rows with one common column. We give details of the adaptations.

* Exclude every fixed subtuple with the [earlier short dependence exception](../slope-translate/packing.md) at the indicated $`\delta`$ on $`k`$ or fewer slots, for all required ranks $`r`$ with one or two more slots than the rank. Also exclude the [new packing exception](packing.md) at $`k=d+2`$, $`r=d`$, with $`\epsilon`$ such that $`2\gamma<2\alpha-\epsilon`$. Fixed ranks, arities and height bounds suffice for all uses. These exclusions lose a vanishing proportion at each column, by the subpower multiplicity of the squared denominator labels and the power savings at fixed tuple lengths.

* At each step prepare all local lists on each indicated subset with its actual earlier difference class, based on all its common columns in that class. Include projection tests from gradient recovery on the bounded combined systems below, including earlier systems when used. To combine, use separate auxiliary variables, as in [the joint tests](jets.md#2-algebraic-tests). One need only include lists on boundedly many labels independently of the ambient tuple length. Impose primality and unit tests as in the cited preparation, including all entry denominators and every nonzero derivative used at the true normalized entries. This also applies to earlier tests repeated at a later prime. Because all heights are polynomial, choose a prime at each prescribed positive exponent, retaining at least half the incidences by averaging over sufficiently many fixed choices.
* Thin to a homogeneous block by finite Ramsey. Include the support patterns, choice of local outcome, ranks of the selected spans and kernel coordinate independence patterns on all sizes below, with all indicated fixed exterior positions. Each selected vector or system is chosen once per subset at its actual column. All colors are for analysis and have bounded arity independent of the original tuple length. Fix a homogeneous block long enough for each packing test, allowing boundedly many successive trimmings at its ends. The height bound for any common matrix below is fixed by solving a bounded number of equations on boundedly many labels at a time.

An active equation on $`s`$ slots uses all of them with nonzero derivatives at the point. A spanning calculation may use its transformed gradient as one row. Write $`L`$ for the kernel of any selected collection of transformed rows, in the coordinates of a set of positions. The entries of each row are the ordinary gradient entries multiplied by $`C_i^{-2}`$ at their respective slots, or a combination as in the local result. Thus they annihilate the square labels. If every coordinate occurs in some row and $`\dim L=b`$, record differences at the new prime on $`b`$ positions forming a coordinate basis on $`L`$, from one of them. This costs $`b-1`$ residues and can avoid **any one** position called missing.

Indeed a specified coordinate is redundant for spanning since a row uses it. Every other position can be expressed in the basis on $`L`$. A row combination supported there and on the basis and nonzero at that position therefore exists. [Gradient recovery](jets.md#2-algebraic-tests) and the unit tests give all differences up to bounded ambiguity, exactly as in the [one-step rule](../slope-translate/local.md#3-a-recovery-at-one-step). Neither the row coefficients nor auxiliary values have to be specified to use the lists.

## 2. An ordinary step

Start the step at $`d`$ with $`n=d+4`$ available positions. This means we use any $`n`$ positions in a long homogeneous block, with the earlier difference classes on those $`n`$ available up to bounded ambiguity. The latter only needs to hold for our actual selection. For rank or packing obstructions one may reason on the whole long block with the actual classes.

Suppose first that on each $`k`$-subset a local outcome supplies a support of size $`s\le d`$, either from an active equation or from an integral vector. Use this row and any changes of one position at a time to recover differences on the union of the supports by $`s-2`$ residues, avoiding any specified missing position in the union. Indeed start with any one support, omitting the missing position from its seed if necessary. Move along the connected graph of ordered $`k`$-subsets obtained by changing one index one unit at a time while preserving order. At most one position in a support changes on each move, so gradient recovery applies there. For $`s\le4`$ this rule can be repeated through the end within every budget. Otherwise repeat through the step at $`d=s`$, including the same exterior labels and using the original lists for that rule.

If the support pattern is nonconsecutive its union contains at least $`s+3`$ positions. Each supported rank can move right by zero, one or two among the $`n`$ positions, and a gap adds at least one position to the consecutive bound $`s+2`$. Use $`s+3`$ positions to start the ordinary step at $`s-1`$.

If the pattern is consecutive keep the appropriate $`k-s`$ exterior slots fixed at the ends. There are $`s+2`$ remaining positions and every $`s`$-subset there has a row with all $`s`$ entries nonzero. Each such row is available also on any $`s`$-subset of a long central block using those same exterior slots, with the actual class from before its first use. Go to the step of §3 at $`s-1`$.

Suppose next the selected outcomes are single short vectors, of support size at least $`d+1`$. Apply [ranks on subsets](../slope-translate/rank.md#1-statement-on-a-homogeneous-block) with $`l=2`$, leaving at least $`n-1`$ positions after trimming. The packing exception is excluded by §1. Thus the kernel dimension on the central positions is at most $`d-1`$, with every coordinate used. Record at most $`d-2`$ residues by §1. Go to an ordinary step on $`n-1`$ of the recovered positions at $`d-1`$.

Finally the selected outcomes may supply two short vectors of norm at most $`N^\gamma`$ on every $`k`$-set. Use them both. If their span has a nonzero row supported on at most $`d`$ slots, gradient recovery gives an active equation there and we can use the first case, including this test in the choices before thinning. Otherwise every coordinate on these $`k`$ slots occurs and the kernel has dimension $`d`$ projecting bijectively onto every $`d`$ coordinates.

On $`k+1`$ slots take all the selected rows extended by zero. The kernel embeds by restriction into the kernel on each $`k`$-subset, since every coordinate occurs. If its dimension is $`d`$, this holds homogeneously and restriction gives isomorphisms. Then the [common matrix construction](../slope-translate/rank.md#3-a-common-matrix) on the entire block supplies rational rows of length $`d`$, every $`d`$ independent, representing the square labels. Indeed on each $`d+1`$ positions the relation on coordinates is unique up to scale and independent of the completing labels by restriction from $`k+1`$. Choose any $`d`$ rows as basis and express all others from these relations. Each exchange of one basis row preserves the prescribed relations, using only $`d+2`$ positions at a time. The resulting rows have bounded polynomial heights by fixed minors, and represent the kernels on all $`k`$-sets. Thus the two short vectors there are dependencies as in [the packing estimate](packing.md#1-estimate), impossible.

The kernel on $`k+1`$ slots must therefore have dimension at most $`d-1`$, with every coordinate used. Recover these $`k+1=n-1`$ slots by at most $`d-2`$ residues. Proceed as in the preceding case. In all the cases when reaching $`d=4`$ we need only two recovered positions at the final step.

## 3. The step after a consecutive support

Here $`n=d+3`$ and on every $`d+1`$ positions there is a previously available row of full support, as in §2. These rows also extend to a long central block with fixed exterior positions. We can use the projected gradient rule with them. Their original wider systems involve the known labels of the exterior positions and their classes from before the first use. Use separate auxiliary coordinates in all systems. No residue at the new prime is required at an exterior position, since the relevant previous row combinations vanish on those slots and projection eliminates them.

Take the kernel on the $`n`$ slots using all the previous rows on their $`d+1`$-subsets and the local outcomes of the present step on their $`k=d+2`$ subsets. Its dimension is at most $`d`$ and every projection to $`d`$ positions is injective by those previous rows. If dimension $`d`$ holds, it holds on all such $`n`$-sets by homogeneity. Again there is a common rational matrix on the long central block, as can be seen directly from the relations previously chosen on every $`d+1`$ positions and the same basis-exchange argument. Each current row is a dependence among these vectors, and an active equation on at most $`d`$ positions is impossible. Either the [short dependence packing](../slope-translate/packing.md) or [the new packing](packing.md) gives a contradiction by §1.

Thus the dimension is at most $`d-1`$. Every coordinate occurs, so we recover all $`n`$ positions as in §1. These suffice for the next ordinary step at $`d-1`$ if one is required.

## 4. Reading the record

Start at $`d=d_0`$ and take $`n=d_0+4`$ positions. Choose the two final positions and designate one as missing. Every position and rule choice above can be fixed before designating which position is missing. At every prime one records only differences on nonmissing positions, and recovers all indicated differences up to bounded ambiguity given the record and all $`n`$ labels. In particular the final two positions are recovered together at every prime. The statement about repetitions also follows since the earlier class on all slots of any repeated test is already available. All lists and combined projection tests required are of bounded size independent of the long homogeneous block.

As in [the final pattern choice](../slope-translate/local.md#4-the-three-steps), restrict to one pattern, positions and missing and reference choices of positive relative frequency before forgetting the unused rows. This includes the seed or basis choices at all primes, of which there are only boundedly many. Thus the record consists of a fixed set of differences on specified nonmissing labels. It is determined by those labels and the column, regardless of which missing labels also occur.
