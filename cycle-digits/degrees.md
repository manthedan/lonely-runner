# Counting compatible legs

[Main results and proof index](README.md)

## 1. The planar variance estimate

Fix any lifted row $`u`$ in a chosen system, or any original row $`u`$. In this paragraph write $`L=T,X`$ respectively for its resolution. Count all possible fractions $`a/d`$ with $`(a,d)=1`$, $`d>0`$,

```math
d\lesssim P^4,\qquad |a-du|\lesssim P^4/L.
```

Use common slack large enough for all fractions obtained in [Transport](transport.md). The strip cut out by these inequalities, allowing both signs of $`d`$, lies in a centered ellipse of area $`\asymp_*V`$ with

```math
V=P^8/L\asymp_*
\begin{cases}P^{2+g}&\text{lifted},\\
  P^{3+g}&\text{original}.
\end{cases}
```

There are $`\lesssim V`$ primitive points in the ellipse by triangulation in rank two and primitivity otherwise.

At a fixed $`u`$ a leg with labels $`q,h`$ and branches $`I_1,I_2`$ requires

```math
q a\equiv (I_1-I_2)d\bmod h. \tag{7}
```

Write $`P^\sigma`$ for a bound on the number of legs and $`P^\kappa`$ for a bound on the number specifying the same $`h`$ and the same projective direction in (7), up to subpowers. We can take

```math
\begin{array}{c|cc}
  &\sigma&\kappa\\ \hline
  \text{lifted}&5/3&1-2t\\
  \text{original}&2&1-t.
\end{array} \tag{8}
```

Indeed the total bounds follow from the degree bounds. For the original graph the row and bin degree bounds are $`\lesssim P^{1-t},\lesssim P^{1+t}`$. Given the first edge and the direction, (7) fixes $`I_2\bmod h`$. This gives only subpower choices since $`I_2=O(h)`$, and the local bound then applies at the other endpoint.

Let $`F_h`$ count legs specifying each direction modulo $`h`$, and let $`f_h`$ be $`F_h`$ minus its mean over the $`h+1`$ directions. With counting norms,

```math
\sum_h\|f_h\|_2^2\lesssim P^{\sigma+\kappa},
  \qquad \sum_h \operatorname{mean}(F_h)\lesssim P^{\sigma-1}.
```

Apply [Rough Planes, Theorem 2](../rough-planes/README.md#1-results) in this ellipse, using dyadic prime blocks and taking the exponent loss arbitrarily small as in [Path Sections §2](../path-sections/projection.md#2-a-planar-sieve).

This gives

```math
\sum_{a,d}\left|\sum_h f_h(a,d)\right|^2
  \lesssim (P+V/P)P^{\sigma+\kappa}
  \lesssim V P^{\sigma-1+\kappa}. \tag{9}
```

Here the sum may include all primitive points of the ellipse. We used $`V\gtrsim P^2`$. The estimate holds also on any sublist of the legs, with $`\kappa`$ adjusted to that sublist. In particular if $`P^H`$ compatible legs occur at a fraction, up to subpowers, and $`H>\sigma-1`$, its summand is $`\gtrsim P^{2H}`$, since the sum before subtracting the means is at least the compatible count.

For the original graph, (9) and the mean bound show that the compatible counts $`D(x,a/d)`$ satisfy

```math
\sum_{x,a,d} D(x,a/d)^2\lesssim K P^{3+g+2}
\asymp_*P^{25/3}. \tag{10}
```

For the lifted graph (8) allows bigger concentrations relative to the mean. We address those using the cycle itself.

## 2. Two orientations at each row

**Lemma 3.** We can keep $`\gtrsim P^n`$, $`n=26/3`$, of the [assigned lifted cycles](transport.md#1-assigned-lifts) so that at each assigned lifted row in a given position of a cycle, at most $`\lesssim P^{2/3}`$ distinct legs occur in each orientation, read outwards. Consequently there are $`\lesssim P^{4/3}`$ retained cycles at this assigned lifted row in that position by [Transport §3](transport.md#3-two-prescribed-legs).

**Proof.** A group at $`u`$ consists of the legs giving the same congruence (7), specified by $`h`$ and the residue $`z=(I_1-I_2)/q\bmod h`$. A compatible leg belongs to a group satisfying (7). At fixed starting row and label $`q`$ that group contains $`\lesssim1`$ legs by the observation after (8).

Use indices $`i\in\mathbb Z/4`$ for the successive lifted rows $`u_i`$ in a cycle. Each has two outgoing legs, one to $`u_{i+1}`$ with sign $`+`$ and one to $`u_{i-1}`$ with sign $`-`$. For each of these eight positions choose a dyadic size band of groups and a dyadic band for the number of groups of this size at the assigned $`u_i`$ satisfying (7). Include all groups of this size in the count, even those containing no leg of a retained cycle. Use only $`h`$ prime to the assigned denominator. A simultaneous choice retains $`\gtrsim P^n`$ cycles.

On subsequences write

```math
P^{a_i^\pm}\ \text{for the group size},\qquad
P^{c_i^\pm}\ \text{for the count of groups},\qquad
H_i^\pm=a_i^\pm+c_i^\pm,
```

all up to subpowers. The number of legs at this position and assigned row, using the groups in the count, is $`\asymp_* P^{H_i^\pm}`$. We do not require $`q`$ prime to the denominator in these upper lists. We have $`H_i^\pm\le J=5/3`$.

Let $`M_i`$ be the total number of distinct assigned rows in position $`i`$, including systems. Then

```math
M_i P^{H_i^++H_i^-}\asymp_*P^n. \tag{11}
```

Indeed the lower bound follows from two prescribed legs determining a cycle up to subpowers. For the upper bound at least a fixed fraction of the counted pairs of legs have distinct final labels $`h`$. To see this, at a given fraction at most one group at each $`h`$ satisfies (7). If the two size bands differ they are disjoint. In the same band at least two groups occur because the cycle has distinct labels, and their weights are comparable across the entire band by its dyadic choice.

At a fixed $`u`$ take any two legs with distinct final labels $`h,h'`$. The two congruences cut out a lattice of index $`hh'`$ by the Chinese remainder theorem. The ellipse has $`\lesssim 1+V/(hh')\lesssim P^g`$ primitive points there, by triangulation or primitivity. Summing over pairs gives the upper bound in (11), since

```math
2+k+2J+g=n.
```

In particular $`M_i\lesssim P^{2+k+2+g}`$ by counting all fractions, so

```math
H_i^++H_i^-\ge4/3. \tag{12}
```

We can also prescribe the forward leg at $`i`$, transport the assignment across it, then prescribe the forward leg at $`i+1`$. The same two-leg completion bound applies to the two remaining legs. Thus $`H_i^-\le H_{i+1}^+`$ by (11), and reading backwards gives

```math
H_i^-=H_{i+1}^+. \tag{13}
```

## 3. Counting after a shift

We claim

```math
c_{i+1}^+\ge a_i^-. \tag{14}
```

This time at the assigned row $`i`$ prescribe the forward leg and only the **group** of the backward leg. At the reached assigned row $`i+1`$ prescribe only the group of its forward leg. These choices determine the cycle up to subpowers.

Indeed at either end of the prescribed leg let the assigned numerator be $`b`$ modulo $`d`$ and the specified group have final label $`h`$ and residue $`z`$. For any leg in that group used in the cycle, with as yet unknown first label $`q`$, the assigned numerator at its other end is

```math
q h^{-1} b\bmod d
```

by (5). The inverse exists because $`h`$ is a cycle label. Thus at the two ends of the missing leg the numerators are $`q_1 b_1^*,q_2 b_2^*`$ modulo $`d`$, with known units $`b_1^*,b_2^*`$. If that last leg has labels $`l_1,l_2`$, we have

```math
l_1 q_1 b_1^*\equiv l_2 q_2 b_2^*\bmod d.
```

The two coprime products and their labels have only subpower many possibilities, exactly as in [Transport §3](transport.md#3-two-prescribed-legs). In each group its first label now determines the leg up to subpowers, and the final leg has fixed labels and endpoints.

The resulting upper bound is $`M_i P^{H_i^+ + c_i^- + c_{i+1}^+}`$ up to subpowers. Comparison with (11) proves (14).

A separate intersection count gives, for either sign,

```math
2c_i^\pm\le J-a_i^\pm. \tag{15}
```

Use a lifted $`u`$ with at least $`M\gtrsim P^{2J+g-H_i^+-H_i^-}`$ assigned fractions from position $`i`$, possible by (11). Write $`a_*=a_i^\pm`$, $`c_*=c_i^\pm`$. Each fraction selects $`\asymp_*P^{c_*}`$ groups from at most $`\lesssim P^{J-a_*}`$, and two different fractions share $`\lesssim1`$ groups. Indeed any shared $`h`$ divides their nonzero cross determinant of polynomial size, and at each such $`h`$ at most one group can be shared. Cauchy–Schwarz gives

```math
M^2 P^{2c_*}\lesssim P^{J-a_*}(M P^{c_*}+M^2).
```

The first term saves a power since $`M\gtrsim P^{J+g-H_i^\pm}`$ and $`g>0`$, giving (15).

## 4. Largest degree

Suppose the largest of the $`H_i^\pm`$ is $`H>2/3`$. By (13) we can take $`H_i^-=H_{i+1}^+=H`$. For each of these two positions the group size exponent must be at least $`2/3`$.

Indeed for the first one, apply (9) at each lifted row with only its legs in the size band, $`\kappa=a_i^-`$ and $`\sigma=5/3`$. Each of the $`M_i`$ fractions from (11) has $`\gtrsim P^H`$ legs satisfying (7) in this sublist. This counts before subtracting the mean, so the argument applies also to the upper lists of §2. Consequently

```math
P^n\lesssim M_i P^{2H}
  \lesssim P^{2+k+2+g+2/3+a_i^-}.
```

As $`n=2+k+2J+g`$, this gives $`a_i^-\ge2/3`$. The same proof gives $`a_{i+1}^+\ge2/3`$.

Now $`c_{i+1}^+\ge2/3`$ by (14), whereas (15) gives $`c_{i+1}^+\le1/2`$, a contradiction. Thus all $`H_i^\pm`$ are $`2/3`$ by (12). The band argument, or taking a worst subsequence of simultaneous maximizing bands, proves Lemma 3.
