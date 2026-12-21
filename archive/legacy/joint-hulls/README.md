# Simultaneous short vectors in two directions

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

In a stationary model for covering the line, two different families of recurrent displacements give lattices. We show that both families can have short vectors at the same time. The lattices from the two families can be related, so we allow a common algebraic action in the proof.

## 1. Empty windows

We use [the setting and observations for residue classes](../residue-phases/README.md#1-setting-and-observations). Thus the process on

```math
G=\mathbb R\times F,\qquad F=\mathbb A_f,\qquad K=\widehat{\mathbb Z}
```

is stationary and invariant under all simultaneous dilations $`D_d`$ with $`d`$ positive rational. It has finite positive intensity and product factorial pair intensity. The two ordered lists consist of the occupied cosets of the points with recurring real displacements and those with recurring finite displacements, respectively. Write $`Y_R,Y_F`$ for the unions, and $`Z`$ for the remaining points outside both. Take the full ordered extension. For a bounded interval $`I`$ let $`U_R(I),U_F(I)`$ be [the two sums (1)](../residue-phases/README.md#1-setting-and-observations) of upper bounds on the probabilities of a point in $`I\times K`$, computed in the respective translation components.

**Theorem 1.** On every positive event of the ordered law invariant under all positive rational dilations,

```math
\operatorname*{ess\,inf}\big(U_R(I)+U_F(I)\big)=0.
\tag{1}
```

The numbers of cosets in the two lists can be infinite.

**Corollary 2.** In [the interval covering setting](../residue-phases/README.md#2-conditional-bounds), with lengths $`0<\ell(x)\le b`$ and almost sure coverage using the cell $`K`$, the invariant rate $`z`$ of total length from $`Z`$ satisfies

```math
z\ge1
```

almost surely. Indeed [the conditional inequality (13)](../residue-phases/joint.md#3-a-necessary-inequality) gives $`1\le z+U_R(I)+U_F(I)`$ almost surely for $`I=[-b/2,b/2]`$. The event $`z\le1-\epsilon`$ for any $`\epsilon>0`$ is dilation invariant. Apply (1) if this event has positive probability.

**Multiple coverings.** More generally, take [measurable covering sets](../recurrence-weight/README.md#1-coverings) $`D_x`$ with finite mean volume, allowing any value of $`m`$. If almost surely at least $`k`$ points cover zero, for a fixed positive integer $`k`$, then $`w(Z)\ge k`$ almost surely.

Indeed use [the rescaling and conditional estimates](../recurrence-weight/counts.md#2-a-bounded-part-and-a-small-tail) for $`\epsilon>0`$. Rescaling the shapes preserves the hypothesis and all the weights. Given the observation $`\mathcal A`$, the expected contribution from $`Z`$ is $`w(Z)`$, and the expected contribution from outside the chosen box $`I\times K`$ is at most $`\epsilon`$. Inside the box the conditional probability of any point from either recurrent list is at most $`U_R(I)+U_F(I)`$. Truncating the total count at $`k`$ gives

```math
k\le w(Z)+\epsilon+k\big(U_R(I)+U_F(I)\big).
```

Apply (1) on $`w(Z)\le k-2\epsilon`$ to see that this event is null. Let $`\epsilon`$ decrease to zero.

## 2. A lattice assertion

For the real list take finitely many indices in distinct [real blocks](../real-hulls/README.md#1-the-law). For each use the normalized real lattice $`\Delta^{-1/r}\Lambda`$ there. For the finite list take finitely many indices in distinct [finite blocks](../finite-frames/README.md#1-a-product-law), using the normalized lattice there from the centered window $`[-h/2,h/2)`$, with $`h>0`$. Normalization gives covolume one, and all dimensions are at least two. The two tuples may include points from the same process and the same point may occur in both lists. Either tuple may be empty.

Use the ordered law times $`dh/h`$. Restrict to a positive set invariant under

```math
(\omega,h)\mapsto(D_d\omega,dh), \tag{2}
```

where $`\omega`$ is the sample and $`d`$ ranges over the positive rationals. Fix the indices, their dimensions and positive lower bounds for the selected rates and their class rates as in the two cited statements. These conditions are invariant. Include any countable list of [additional real observations](../real-hulls/README.md#1-the-law), together with their invariant finite exceptional prime lists.

**Theorem 3.** On this restriction, given $`h`$ and the additional real observations, for every $`\epsilon>0`$ there is positive conditional probability that **every** specified normalized lattice has a nonzero vector of length below $`\epsilon`$. The assertion is almost sure for the conditioning parameters, using any equivalent finite weighting by the width.

## 3. Proof

1. [Real flows](flows.md) extends the conditional Haar law of real lattices to factors indexed by the continuous group of time changes.
2. [The joint action](action.md) compensates the real frames by the time parameter. Two primes let us study repeated changes of finite bases while keeping that parameter in a bounded interval.
3. [Changes at the other primes](cost.md) bounds the total cost of recording many of the bases. The endpoints need not be comparable by an integer dilation. We project both to a common descendant and compare information there.
4. [Finding a unipotent symmetry](returns.md) uses the coding argument for real lattices in a finite-place direction. The physical form in a finite block gives the arithmetic test.
5. [Algebraic actions](groups.md) proves Theorem 3. For real blocks we use the extended Haar result, and for finite blocks a local algebra argument. A common rational Lie algebra may link the two types. Its split directions still drive the lattices together out of every compact set.
6. [Windows](windows.md) deduces Theorem 1.

## 4. Finite checks

Run from this directory under Python 3.10 or later with assertions enabled.

~~~sh
python3 -IB check.py
~~~

The [script](check.py) checks the following finite steps, separately from the limiting arguments.

* 1,536 periodic histories give 7,680 shifts and 21,504 partial moves with unchanged observations.
* From 228 initial widths the exact clocks give 20,748 comparisons at common descendants, 62,244 unit checks and 65 branch words counted separately by prime pair.
* 12,485 nonempty intersections include 4,116 with neither module containing the other. There are 2,500 congruence checks, 3,072 tests of gaps in block selections and 6,262 checks of the adjacent endpoint averaging factor.
* For 144 choices of a basis change, direct and dual actions together give 432 integer rows with negative weight and 1,296 contractions.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
