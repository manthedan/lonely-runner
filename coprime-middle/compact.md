# Equality at density one third and above, for three tests

[Back to the results](README.md) · [The three-prime theorem](../coprime-three/)

References to the numbered arguments of the three-prime theorem are
to its [fiber estimates](../coprime-three/levels.md),
[grid theorem](../coprime-three/grid.md),
[punctured estimates](../coprime-three/punctured.md),
[two-row estimates](../coprime-three/mixed.md),
[Section 5](../coprime-three/type-I.md) and
[Section 6](../coprime-three/type-III.md), respectively.
We use their proofs including the
[finite checks](../coprime-three/check.py).

Let $`K`$ be a compact metrizable abelian group with all its continuous
finite quotients cyclic of order coprime to six. Let $`\mathcal P`$
be a set of three primes for which $`K`$ has quotients of these orders.
Define $`\lambda=1/l_0`$ for the least prime two modulo three among
**all** the finite quotient prime divisors, or zero if none. Let
$`A\subseteq K`$ be Haar measurable with almost no additive triples
primitive on $`\mathcal P`$. This means the Haar measure of the
pairs $`x,y`$ with $`x,y,x+y\in A`$ and with at least one of
$`x,y`$ nonzero in each tested prime quotient is zero. Then

```math
|A|\le(1+\lambda)/3
```

in normalized Haar measure. At equality the following is true up
to null sets.

* For $`\lambda>0`$, $`A`$ is the inverse image of a maximum ordinary
  sum-free set in $`\mathbf F_{l_0}`$.
* For $`\lambda=0`$, $`A`$ is the inverse image of the middle third
  under a continuous surjective circle character.

The same conclusions for fewer than three tests are proved at
the end. In particular in a finite cyclic group of order prime
to six, with at most three distinct prime factors and at least
one two modulo three, the maximum coprime-sum-free sets are
exactly the ordinary lifts from $`l_0`$.

## 1. Compact versions of the inequalities

Each finite quotient of an open subgroup of $`K`$ is cyclic with
prime divisors as above, by taking the quotient of $`K`$ by the
same kernel. Any two quotient maps can be compared in their
common finite cyclic refinement. In particular an open subgroup
of specified finite index, when it exists, is unique. Where
the finite-group proof uses $`pG`$ for a tested prime $`p`$ we use
this subgroup of index $`p`$. More generally every reference to
a prescribed subgroup of index dividing the product of the
tested primes has the same interpretation.

Take a common sequence of shrinking neighborhoods in the kernel
of the three labels, along which the densities of $`A`$ at almost
every point of $`A`$ tend to one. This follows by continuity of
translations in $`L^1`$ and passage to a subsequence. Keep only
such points $`a`$ for which almost no tested primitive pair $`(a,b)`$
with $`b\in A`$ gives $`a+b\in A`$. This removes a null set. A remaining
primitive triple would give positive overlap by the density property
at $`b,a+b`$, so no such triple survives.

Use [compact Kneser, Griesmer, Proposition 1.1](https://arxiv.org/pdf/1112.6403#page=1).
For three nonempty sets of total density strictly above one in a
forbidden relation the sum of any two signed inputs has inner measure
at most the complement of the third. It is therefore invariant
under its open stabilizer. The projected counts and aperiodicity
of the projected inputs in §1.1 of the paper apply verbatim. The
comparison with a second period works in the common cyclic quotient.

Here are details ensuring strict subadditivity whenever that argument
is needed.

* In §1.1, either elementary estimate is immediate when the total
  density is at most one. In §1.2 an assumed failure gives
  $`v(B)<\theta u\le u+3\lambda`$ and
  $`v(C)+v(D)<2u/\gamma\le u+3\lambda`$. Both relations therefore
  have total density above one. Enlarging the common input preserves
  this property. In §3.1 the total signed sizes are already positive.
* Every other finite counting argument of §§1–4 and 6 still works
  with Haar measure. When indices $`m,N`$ occur together in §6,
  take $`N`$ as there and use $`m`$ for the measure of the kernel of
  the three labels. All counts of translations then mean Haar
  measure of their parameter sets and all integrations in finite
  label spaces are unchanged.
* In §5 one may use Haar measure in the same manner. When the sum
  of densities is at most one in §5.2, use $`1/d=0`$ in the inequality
  there. Every ordinary sum-free set of density above a third is
  handled by compact Kneser on its ordinary sumset, just as before.
  For §5.4, failure of the pair estimate (7) gives a total of the
  three $`X`$ values exceeding $`3M/5>3/(l-1)`$. Thus the underlying
  three relative densities in the group containing all $`l`$ labels
  total more than one. At $`l=5,N=77,M>3/2`$ a failure of the
  replacement bound gives a total of the three $`X`$ values above
  one, again sufficient. All rectangle and shift arguments are
  finite additions of measures. For the forced rectangle positions
  the set $`B_a`$ is defined by finitely many translated measurable sets.

This proves the upper bound. We analyze equality next.

## 2. Equality on a two-prime quotient

Use the grid of §2 with $`p,q\ge7`$. Assume that if either tested
prime is two modulo three then it is **strictly larger** than
$`l_0`$. Suppose the grid fibers have zero total signed size and
there is no triple primitive on these two primes. Then every
fiber has exactly the threshold density.

Indeed suppose there is a high label. The corner argument of
§2.1 works with weak inequalities. At $`(7,11)`$ the case of a
high corner now requires $`b\ge4,c\ge8`$, still sufficient. At
$`p=7,q\ge13`$ weak inequalities change none of the lower bounds
needed there. When $`p\ge11`$ the comparison with $`p+q-1`$ was
already strict. Thus the corner is not high.

There must be a high unit. Otherwise with the corner absent,
$`r\ge(p-1)q/5`$ already exceeds $`p+q-2`$ at $`p\ge11`$, and
$`r\ge6q/4`$ suffices at $`(7,11)`$. At $`p=7,q\ge13`$ we would
have $`b+c\ge6q/5`$ on the two axes, hence $`b\ge4,c\ge10`$.
Their intersections would have total deficit at least $`cU/2`$
and at least $`bV/2`$ in the notation there, a strict contradiction.

In particular the corner has strictly negative signed size by
the repeated high unit in $`0+x=x`$. This makes §2.2 strict if a
symmetrized axis contains a triple, since the corner was omitted
from its calculation. Thus the symmetrized high axes are sum-free.
The numerical bound (6) of §2 remains valid with weak bounds in
(4) by the same integer checks. All the level inequalities of
§2.3 hold, and equality of the integrated inequality requires
equality in every sufficiently small positive level.

At such a level $`K=L=I`$ and $`W`$ is the set of nonnegative signed
labels. In fact no forbidden relation through a high label can
have both other signed values nonnegative. The strict positivity of the total signed size forces
$`d\lambda<1`$ in §1.1 and hence $`d\equiv1\bmod3`$. All three
projected integers would each be at least two. Thus all
$`B_i`$ of §1.3 are strictly positive.

If $`\lambda=0`$, the finite inequality for the punctured grid in
§2.3 gives $`|W|+2|I|\le pq-1`$, a contradiction since $`0\notin W`$.
If $`\lambda>0`$, equality would imply
$`|W|+2|I|>pq`$. In the case of an axis configuration the axis
prime $`P`$ would have to be two modulo three, and the saving of
at least two in §2.3 is now strict because $`\lambda>1/P`$.
In ordinary avoidance (9) there must have $`w+k+l=d+1`$ in that
notation. Again the saving of at least one is strict, since
$`d`$ is either a prime greater than $`l_0`$ or the product of both
primes with one of them greater than $`l_0`$. This proves the claim.

## 3. Equality with all three tests

If a tested prime is two modulo three, take the least such $`l`$.
The proof of Section 5 uses strict exclusions for every case
where the center at $`l`$ contains a triangle primitive on the
other two primes. Indeed the inequalities for $`c\ge2/3`$ are
strict, so $`t<N`$ and a positive nonzero slice is still needed.
Both §§5.3 and 5.4 give strict contradictions to even
$`t+\sum s_a\ge zN`$. Therefore the set obeys the grid restrictions
on the two remaining primes and §2 above applies.

Now suppose all three tested primes are one modulo three. If any
center lacks a primitive triangle on the other two primes, apply
§2 above to that grid. Hence assume all three centers have one,
and suppose there is a high label on the full three-prime grid.

The high unit argument in §6.5 is strict even with weak total
inequality. In particular when one count equals one there,
the final numerical comparison $`(p-3)(w-B)/5>B`$ is strict. Thus
$`Z<0`$. A center having only type D triangles is still impossible
by §6.6. Every center has signed excess $`E_i\ge0`$.

For any type A or B center we actually have $`E_i>0`$. Otherwise
all nonzero slices have $`s=0`$. In type A the separate upper
bounds for $`E,D`$ in §6.2 then give $`E,D\le0`$, inconsistent
with $`Z<0`$. In type B the sum over nonzero shifts and $`D_0`$
are likewise nonpositive by §6.4, with the same contradiction.

The exclusions needed in §6.7 still hold. For $`i\ge19`$ the
type A bound $`14`$ is strictly below $`i-1`$. For type B one can
take a constant strictly smaller than 18. At $`Q=7`$ the actual
bound is $`15+(6+5/(P-3))/4<18`$. At $`Q=13`$ it is less than
$`2.5\cdot6.17+(6+5/4)/10<18`$. The remaining cases already
have strict room. For $`i=q=13`$, §6.2 gives a strict improvement
over 12 when $`Z<0`$ in the seven-row calculation or when all three
shifts are available. In the former calculation start with
$`t\ge12s>0`$. We still get $`E>10s`$, both $`R_c>7s/3`$,
$`E\le75s/7`$ and $`D>s`$, so all further estimates apply.
The final pair $`E\le11s+r_0`$ and $`D\le s-r_0`$ suffices by
strict negativity of $`Z`$. The $`(P,Q)=(7,19)`$ bound in §6.4 is
strictly below 12, as is the bound at $`Q\ge31`$.

Consequently the largest-prime center is clean and all assertions
in §6.7 persist. In particular $`D_p+D_q>0`$ follows already from
$`E_r\ge0`$ since $`Z<0`$, and the estimate $`S_q+2D>E_q\ge12S_q/9`$
is still strict where needed. The final contradiction is strict
as well. Hence the case with high labels is impossible.

We have shown that on either the full grid or an applicable
two-prime grid all fibers have density $`(1+\lambda)/3`$.

## 4. Uniform fibers

Write $`M`$ for the product of the primes of this grid, $`H`$ for
its kernel, $`A_i`$ for the translated fibers, and index them by
$`i\bmod M`$. The relations $`1+i=i+1`$ are all primitive on the grid.

If $`\lambda>0`$, then $`l_0\nmid M`$. Each such relation gives
a compact Kneser quotient of index $`d\le l_0`$. A smaller $`d`$
would be one modulo three and each projected size would be at
least $`(d+2)/3`$, impossible. At $`d=l_0`$ each projected size
is $`(d+1)/3`$ and each fiber fills those classes almost everywhere.
The quotient of order $`l_0`$ in $`H`$ is the restriction of the
one on $`K`$, by cyclicity and $`(l_0,M)=1`$. Use actual residues
modulo $`l_0`$ and write $`B_i`$ for these sets of size $`c=(l_0+1)/3`$.
We have

```math
B_1+B_i=\mathbf F_{l_0}\setminus B_{i+1}
```

by Cauchy–Davenport. By Vosper the two summands are progressions
of common step. The step of $`B_1`$ is unique up to sign, since
an interval of length $`c\le(l_0-1)/2`$ overlaps a nontrivial
translate in $`c-1`$ points only at shifts $`\pm1`$. The field means
of these progressions satisfy $`m_{i+1}=m_1+m_i`$, since means add
for such a sum and the complement has the same mean. Summing
gives $`M m_1=0`$, hence all means vanish and all $`B_i`$ are the
same centered progression. It is ordinary sum-free by the relation.

If $`\lambda=0`$, all finite indices are one modulo three.
The repeated unit relation gives $`(A_1-A_1)\cap A_0=\varnothing`$
on choosing the zero representative of label zero. The inner
measure of the difference set is exactly $`2/3`$ as strict
subadditivity contradicts the three projected sizes. Apply
[Griesmer, Theorem 1.3](https://arxiv.org/pdf/1112.6403#page=2)
to $`A_1,-A_1`$. Periodicity and extension are impossible since
neither $`1/3`$ nor $`2/3`$ is an integer multiple of the measure
of any open subgroup. In the extension case use compact Kneser
on the enlarged inputs. For a quasiperiodic pair the unique
partial cosets would be opposite, but their sum of zero is
also obtained from a full pair. Full cosets occur since the
index of any proper open subgroup is at least seven. The trivial
quotient is excluded by the required nonempty full part on at
least one side. Thus $`A_1`$ is an arc fiber of length $`1/3`$
under a surjective character $`\chi`$ of $`H`$. The arc alternative
cannot use a proper open subgroup since its measure is below
$`1/3`$.

Apply the same argument to $`A_1+A_i`$ with the forbidden output
a translate of $`A_{i+1}`$. Quasiperiodicity is excluded immediately
since $`A_1`$ now has relative density $`1/3`$ on every open subgroup
coset. Indeed the image of an open subgroup under $`\chi`$ has
finite index in the circle and thus is the circle. The common
arc character is $`\chi`$ up to sign, since the largest nonconstant
Fourier coefficients of an arc fiber in absolute value occur
exactly at the character and its negative by integrating
exponentials.

With representatives $`r_i`$ in $`K`$, $`r_0=0`$, write the actual
fibers up to null sets as

```math
r_i+\chi^{-1}(c_i+(1/3,2/3)).
```

The sum of two such fibers contains the open arc sum up to
the translations, since each interior point has positive
overlap between the corresponding translated sets. Thus

```math
c_{i+1}=c_i+c_1+\chi(r_i+r_1-r_{i+1}).
```

Hence $`\widetilde\chi(r_i+h)=\chi(h)-c_i`$ is a character on $`K`$.
Indeed $`c_0=0`$ and the identity gives additivity for translation
by $`r_1`$. Translation by $`H`$ is immediate and together these
generate $`K`$. This character is continuous on the finitely many
open cosets and surjective on $`H`$, proving the assertion.


## 5. Fewer tests

If necessary, take a direct product with extra prime cyclic groups
of orders one modulo three not occurring among the finite quotients,
until there are at least three available primes. This step only
needs extra primes when fewer than three are available. Every finite
quotient of the resulting group is still cyclic because the added
primes are distinct and coprime to the orders of all finite quotients
of the original group. Enlarge the set of tests to three and pull
back $`A`$. Almost-everywhere avoidance persists and $`\lambda`$ is
unchanged, so the result applies.

At $`\lambda>0`$ the quotient of order $`l_0`$ is already on the
original group. At $`\lambda=0`$ a middle-third inverse image under
a surjective character cannot agree almost everywhere with any
nontrivial translate in the circle direction. Thus the character
vanishes on every added factor, since the pulled-back set is
invariant under such translations. Both equality statements
therefore descend.
