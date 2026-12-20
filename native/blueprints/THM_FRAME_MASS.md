# [THM_FRAME_MASS](../claims.jsonl)

AI-assisted proof for independent review.

Step 1 [statement]. Let $`V_N\subset[1,CN]`$ be an actual almost-cover with $`C\le3`$. Along a subsequence write $`A_d(X)`$ for the real weak density of the positive $`v`$ for which $`jv\in V_N`$ for some $`1\le j\le d`$. Take the determinant-one frames of THM_ALL_RAYS Step 8, taking just nonzero rows strictly inside $`[-C,C]\times[-1,1]`$ away from boundary contacts. Use one representative per primitive ray, with first coordinate $`X_i`$ and eligible multiples $`1,\ldots,d_i`$. For almost every horizontal input $`(x,z)`$ and all shears in the strict cells,

```math
\sum_i A_{d_i}(|X_i|)\ge1. \tag{1}
```

There is no hypothesis on profinite residues or on $`|V_N|`$. At $`d=1`$ this is the ordinary real profile. At $`d>1`$ all multiples are tested on a common input before averaging.

Step 2 [one transverse row]. Let $`L_i`$ be primitive forms with some $`L_0`$ having determinant $`\pm1`$ with every other form. Suppose all projective directions are represented only at primes in $`S=\{2,3,5\}`$, in the sense that for every prime outside $`S`$ at least one direction is missing. Suppose unary $`[0,1]`$ functions on $`\widehat{\mathbb Z}`$ satisfy

```math
f_0(L_0)<1\quad\Longrightarrow\quad \sum_{i\ne0}f_i(L_i)\ge1
```

at almost every primitive pair. Then $`\sum\int f_i\ge1`$ for unrestricted Haar. To prove this, take the tilted laws of THM_PROJECTIVE_MARGINAL Steps 1–4 at the primes outside $`S`$ and fix almost every realization. All remaining integrals are over the untouched primes in $`S`$. In unimodular coordinates $`L_0=x`$ the others are $`\pm y+a_i x`$. Put $`B=\sum_{i\ne0}\int f_i`$. For almost every $`x`$ with $`f_0(x)<1`$ integrate over $`y`$, obtaining

```math
B\ge D(x):=\prod_{p\in S:\,p\mid x}(1-1/p),
```

since this is the measure of the primitive fiber and each other form is uniform before restriction.

Step 3 [uses 2]. The exact distribution of $`D`$ is given by the following values, with cumulative masses in units of $`1/30`$,

```math
\begin{array}{c|rrrrrrrr}
  D &4/15&1/3&2/5&1/2&8/15&2/3&4/5&1\\ \hline
  30\Pr(\text{at most }D)&1&5&7&15&16&20&22&30.
\end{array}
```

Consequently $`B+\int f_0\ge B+\Pr(D>B)\ge1`$. Integrate over the fixed realizations, whose individual marginals are Haar. This distribution argument itself fails upon adjoining 7, since at $`1/2`$ every even input and every odd multiple of 105 lies below or at the threshold.

Step 4 [real shape enumeration]. An empty frame is excluded by THM_ALL_RAYS, and a one-ray frame is immediate. Otherwise the largest absolute pair determinant $`d`$ among the primitive rows satisfies $`1\le d<2C\le6`$. Up to signs and a unimodular change of input coordinates a maximizing pair is $`(1,0),(a,d)`$ with $`0\le a<d,\ (a,d)=1`$. Every remaining primitive row $`(i,j)`$ may be signed with

```math
1\le j\le d,\qquad |di-aj|\le d.
```

All such rows with $`j+|di-aj|\le d`$ are mandatory by convexity. Enumerate subsets of the rest and discard sets having any larger pair determinant. For each retained set $`R`$, form the polygon

```math
P_R=\{w\in\mathbb R^2: |w\cdot r|\le1\text{ for each }r\in R\}.
```

Keep only sets with $`\max_{u,v\in P_R}|\det(u,v)|>1/3`$. Indeed the two coordinate functionals after dividing the horizontal one by $`C`$ belong to its interior and have absolute determinant $`1/C`$. The maximum occurs at vertices by separate linearity.

Step 5 [exact output, uses 4]. The frame_mass oracle returns 12 sets from 30 candidates and checks 7,921 shear points. At $`d=1`$ there are the pair and its two extensions by $`(\pm1,1)`$. For $`d=2,3,4,5`$ there is one set per admissible $`a`$, consisting just of the maximizing pair and its mandatory rows. All sets have at most seven rows and thus miss a direction at every prime above 5. Each has a transverse row as in Step 2 except the two sets $`d=5,\ a=2,3`$. They differ by a unimodular reflection preserving the first row up to sign. At $`a=2`$ the set is

```math
(1,0),(2,5),(0,1),(1,1),(1,2),(1,3).
```

Put $`A=(0,1), B=(1,2)`$. These are the six directions

```math
A,\ B,\ B-A,\ B+A,\ U=2B+A,\ V=B-2A.
```

No new primitive direction can enter while all six remain, since Step 4 has no strict extension for that maximizing pair.

Step 6 [shear deletion, uses 5]. For this exceptional set only $`A,B`$ can have doubles while all six are present. Every other direction has determinant at least three with another, and $`A,B`$ each attain two so cannot have triples. At most one of $`|Y_A|,|Y_B|`$ exceeds $`1/2`$, since otherwise $`|Y_U|`$ or $`|Y_V|`$ exceeds one. If one exceeds $`1/2`$, choose the shear direction increasing its magnitude. Otherwise use either direction. Until the first loss of a primitive row no new multiple can enter. A double of $`A`$ or $`B`$ with $`|Y|\le1/2`$ on the primitive row is already present if horizontally eligible. Such a lost double cannot be regained in that direction since the vertical interval is convex.

Step 7 [genericity, uses 6]. For generic horizontal inputs all nonzero row coordinates are nonzero and no two distinct rows modulo sign touch a vertical boundary at the same shear. In fact simultaneous boundary equations imply a signed sum of their horizontal coordinates is an integer determinant, a null line. The first primitive loss occurs at finite shear. Over the compact shear segment through that loss only finitely many rows can enter by boundedness of the inverse matrices. By the no-tie condition a strict cell just after the loss has a proper subset of the original rows and at most five primitive directions, and has no new multiple. Step 5 therefore gives a transverse row there.

Step 8 [uses THM_ALL_RAYS Steps 8–9, 2–7]. In each strict cell the weak profinite densities of the fused ray activations satisfy the implication of Step 2 by THM_ALL_RAYS. Their Haar means are exactly the $`A_{d_i}(|X_i|)`$, with sign absorbed by reflection of the argument. Use Step 3 in all cells admitting the transverse row. In the exceptional cells apply this result after Step 7 and use monotonicity of $`A_d`$ in $`d`$ at the same horizontal inputs. Countably many strict cells and row indices suffice throughout. This proves (1).
