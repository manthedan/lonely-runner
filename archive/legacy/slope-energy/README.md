# Many short modular slopes force near-maximal additive energy

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

Let three lists of comparable positive integers support many equations of the form

```math
B y-C z=a x,\qquad aBC\ne0.
```

At the threshold where the number of solutions has the same exponent as the number of pairs times the coefficient height, one can sometimes recover $`C`$ from $`x,y`$. We prove that this recovery forces near-cubic additive energy. The main step produces a comparable number of solutions at an arbitrarily small positive height exponent by grouping points of planar lattices by their directions modulo primes.

## 1. The prescribed coefficient theorem

Take lists $`V_i`$ of at most $`N`$ distinct positive integers each, all bounded by a fixed power of $`N`$. The lists can overlap. Throughout $`[m]`$ denotes a uniform limit of $`\log_N|m|`$. A subpower bound means $`N^{o(1)}`$. The additive energy is

```math
E(V)=\#\{(u,v,w,t)\in V^4:u+v=w+t\}.
```

Use distinct records $`x,G,y,z`$ where $`x\in V_0,y\in V_1,z\in V_2`$, with a common positive divisor $`G`$. Write $`X=x/G,Y=y/G,Z=z/G`$. Fix $`\mu>2`$ and $`0<h\le1`$. On every record choose nonzero integers $`B,C,a`$ satisfying

```math
\begin{gathered}
[X]=[Y]=[Z]=\mu,\qquad B Y-C Z=a X,\qquad [B]=[C]=h,\\
(X,Y),(X,Z),(BC,X),(B,C)\le N^{o(1)}.
\end{gathered} \tag{1}
```

Here parentheses denote gcds. The size comparisons already give $`|a|\le N^{h+o(1)}`$. We make no assumption on $`(Y,Z)`$.

**Theorem 1.** Suppose that for each $`x,y`$ a list of subpower size contains all occurring $`C`$. If there are at least $`N^{2+h-o(1)}`$ records, then

```math
\max(E(V_1),E(V_2))=N^{3-o(1)}. \tag{2}
```

The same conclusion holds with $`B`$ prescribed at $`x,z`$ in place of $`C`$ at $`x,y`$.

## 2. No prescribed coefficient

**Theorem 2.** Suppose (1) holds and

```math
\mu>2+h\qquad \text{or}\qquad
\big(\mu>5/2\ \text{and}\ 2h<\mu-1\big).
```

Then at least $`N^{2+h-o(1)}`$ records imply (2), even without either prescription.

Indeed the [short-slope count](../prime-pairs/short-slopes.md) and [its equality case](../one-anchor/saturation.md) give a family of the same exponent with both prescriptions. The [argument below](degrees.md) checks the first range too. Consequently, if both energies are at most $`N^{3-\kappa}`$ for fixed $`\kappa>0`$, there is a power saving in the count relative to $`N^{2+h}`$ in these ranges. In particular $`N^{2+h-o(1)}`$ on a subsequence would contradict the theorem.

For instance, take $`N`$ comparable integers of polynomial size, with every pair having reduced height $`N^{\mu+o(1)}`$, and the gcd of the whole list comparable up to a subpower to the gcd of each pair. Use relations with all three coefficient magnitudes $`N^{h+o(1)}`$ and $`(B,C)\le N^{o(1)}`$. Dividing by the common gcd gives (1), since any common divisor of $`B,X`$ divides $`C Z`$, with the analogous statement for $`C,X`$. Thus for the ranges above a list with a fixed power saving in additive energy has a power saving in the unweighted count.

## 3. Scope and proof

The requirement $`a\ne0`$ matters. For $`h<1`$ choose $`H=\lfloor N^h\rfloor`$ and $`K=\lfloor N/H\rfloor`$. One may take $`y=j t,z=k t`$ with $`1\le j,k\le H`$ coprime, from the same one of $`K`$ short grids. Then $`B=k,C=j`$ work with $`a=0`$. [An example](shrinking.md#4-why-the-anchor-must-participate) gives $`N^{2+h-o(1)}`$ records with both prescriptions and a power saving in both energies in this case.

1. [Degrees after changing the anchor](degrees.md) gives the second prescription from the first. In particular very few prescribed records can have excessive multiplicity at the other endpoint.
2. [Planar cells](cells.md) gives many incidences between anchors and points in integral parallelograms of area $`N^{h+o(1)}`$. We remove points on one line and those with excessive coordinate gcd. Then we change the anchor, so that most pairs in these cells occur together for at most $`N^{h+o(1)}`$ different anchors.
3. [Shrinking the coefficients](shrinking.md) uses many primes of size $`N^{h-\eta}`$ for an arbitrarily small fixed $`\eta>0`$. In every cell, points in a common direction modulo such a prime have all pair determinants divisible by that prime. This gives at least $`N^{2+\eta-o(1)}`$ distinct triples admitting relations of height $`N^{\eta+o(1)}`$. The energy estimate follows by Cauchy–Schwarz.

The results are about short relations. A general almost cover need not supply the hypotheses by any argument given here.

## 4. Finite checks

Run with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_cells.py
python3 -IB check_directions.py
```

The first script tests 38,858 normalizations, 69,540 changes of anchor and 10,285 determinant strips. The second tests 18,000 projected triples in grids and 9,994 in cells with a translated interval for their labels. These checks address finite identities and counting steps. The asymptotic arguments require independent review.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
