# Reciprocal differences in a small prediction list

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

Suppose $`a x+b y+c z=0`$ with three nonzero coefficients of comparable size. At every fixed pair of speeds we have upper bounds on weights with a prescribed divisor of the remaining coefficient. If $`c`$ can be predicted from $`y,z`$ up to subpower multiplicity, we show in two ranges that both the $`x`$ and the $`z`$ lists must avoid large sets of small additive doubling.

## 1. Statement

Use the [weighted assumptions in Own Slope](../own-slope/README.md#1-the-statement). Thus there are at most $`N`$ distinct positive integers of polynomial size in each list. Use $`\lesssim,\gtrsim,\asymp_*`$ for bounds allowing uniform $`N^{o(1)}`$ factors. Fix $`0<\alpha\le1`$ and $`\mu>1+\alpha`$. Put $`H=N^\alpha`$. The records have primitive signed integer coefficients, with $`a>0`$, and satisfy

```math
\begin{gathered}
a x+b y+c z=0,\qquad |a|,|b|,|c|\asymp_* H,\\
G=\gcd(x,y,z),\qquad
\max(x,y,z)/G\asymp_*N^\mu,\qquad
(x,y),(x,z),(y,z)\lesssim G.
\end{gathered} \tag{1}
```

Parentheses on integers denote gcd. The weights $`w`$ are nonnegative. Require at fixed $`x,y`$ for every integer $`d\ge1`$

```math
\sum_{z,a,b,c:\ d\mid c}w\lesssim1/d, \tag{2}
```

and the corresponding estimates in the other two positions. A family is large if its total weight is $`\gtrsim N^2`$.

**Theorem 1.** Suppose

```math
\alpha>1/2\qquad\text{or}\qquad
0<\alpha<1/2,\quad \mu<1+2\alpha. \tag{3}
```

At each $`y,z`$ offer a list of signed values of $`c`$, using at most $`\lesssim N^2`$ entries in total. On the records with $`c`$ on its list, there is no large subfamily even on a subsequence such that the set of its labels in the first position has at most $`\lesssim N`$ differences. The same holds for the third position.

A useful consequence concerns the additive energy

```math
E_+(X)=\#\{x_1+x_2=x_3+x_4:\ x_i\in X\}.
```

After discarding negligible weight in any large family of predicted records, both the first and third lists can be taken to have energy at most $`N^{3-\delta}`$ for some fixed $`\delta>0`$. Here and in the theorem one may fix a common polynomial bound and take sufficiently small fixed power tolerances in place of subpower bounds. Indeed the theorem at subpower losses gives a power saving by diagonal choice. Thus for some $`\xi>0`$ neither position can have a subset with $`\le N^{1+\xi}`$ differences carrying weight above $`N^{2-\xi}`$. Remove all labels carrying weight less than $`N^{1-\xi/4}`$ at either position, testing in the original family. This costs $`\le2N^{2-\xi/4}`$. Were the remaining list at either position to have energy $`\gtrsim N^3`$ on a subsequence, the [additive energy lemma](../common-residues/tools.md#3-additive-energy) would give $`\gtrsim N`$ of those labels with $`\lesssim N`$ differences. Their weight in the original family contradicts the bound just proved.

## 2. Proof guide

* [Rows](rows.md) produces sets of $`\asymp_*N/H`$ classes at each of $`\gtrsim N`$ labels $`y`$. Each class has a representative $`r`$ and $`\gtrsim H`$ denominators $`a`$ giving a label $`x`$ close to $`r/a`$ both in the real metric and modulo $`y`$.
* [Differences](differences.md) estimates the distribution of $`1/a-1/b`$ in a given residue and interval. Applied inside just one class, this gives the theorem for $`\alpha>1/2`$.
* [Longer reciprocal sums](triples.md) uses the variation of the labels $`y`$ to handle the critical scales in a local concentration bound.
* [A random ratio](ratio.md) uses a product of a real parameter and a residue parameter. Four sums of reciprocals realize the ratio to sufficient accuracy. Applied to the classes, the same ratio must have many collisions because the list has few differences. Averaging the latter collisions forces concentration on arithmetic progressions.
* [Steps](steps.md) puts the resulting many steps on a common grid and finishes the proof.
* [Finite checks](checks.md) test the local arithmetic and the passage from approximating sums to collisions.

The bounds also apply to any permutation of the positions, allowing both signs after reorientation. The [application in Incident Lists](../incident-lists/README.md#3-interfaces) explains how the shorter records from the almost-cover problem give (1) and (2) in their strict range. These estimates leave the one-grid assertion and the Lonely Runner conjecture open.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
