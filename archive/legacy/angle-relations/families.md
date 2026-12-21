# Exact conditions on a tested family

[Main results and proof index](README.md)

For an arbitrary sequence of allowed families $`\mathcal T`$ of triples, one row from each list and in three distinct directions, ask whether [comparison (1)](angular-raw.md) holds for **every** choice of the indicated tests and scores with fixed constants. Other triples may always be given weight zero.

A planar box of size at most $`C N`$ means the image of

```math
\{(x,y)\in\mathbb Z^2:|x|\le L,\ |y|\le M\},
  \qquad L\ge M\ge1,\qquad LM\le C N
```

under an injective rational linear map from $`\mathbb Q^2`$ to $`\mathbb Q^d`$. The side bounds can be taken integral. Only integral rows in the image are used.

**Family criterion.** The comparison holds exactly when both conditions below hold.

1. For each fixed nonzero integer triple of coefficients with all entries nonzero, only $`o(N^2)`$ members of $`\mathcal T`$ satisfy the corresponding linear relation.
2. For each fixed $`C`$, uniformly over planar boxes of size at most $`C N`$, only $`o(N^3)`$ members of $`\mathcal T`$ have all three rows in the box.

For instance the first condition alone asks about the actual triples in the family, and can be vacuous even on many triples in the second obstruction. For the full family of triples the [box lemma](box-density.md) implies condition 2 from condition 1.

## 1. Sufficiency

Use [the argument for bounded relations](criterion.md), now retaining in the central argument only the given family. Condition 1 is exactly what that step needs. In §§2–3 of that proof we obtained a common integer box carrying $`\gg N^3`$ of the **retained** triples, so condition 2 rules out both cases directly in dimension two. The box is symmetric under sign change, so reflecting individual rows makes no difference.

To check condition 2 during reduction to the plane, choose the projection to preserve all relations of length three with coefficients bounded by $`N^2`$ in both directions. If the projected rows violate condition 2, fix two independent projected rows among the retained triples. Take the linear map from the box coordinates of these two rows to their original vectors. This is injective over the rationals. Every other projected row in the box from the lists satisfies the relation to those two rows given by the three signed determinants of their integer coordinates. These coefficients have magnitude at most $`2LM\ll N`$, allowing zeros. The same relation therefore holds before projection. Since the determinant of our two basis labels is nonzero, every such original row equals the image of the indicated integer vector. This contradicts condition 2 in the original dimension.

## 2. Many large primitive relations inside a box

Necessity of condition 1 is exactly the [bounded-coefficient obstruction](criterion.md). Suppose condition 2 fails. Take a fixed $`C`$ and planar boxes along a subsequence containing $`\gg N^3`$ tested triples. Thus $`LM\asymp N`$. For a triple write $`q_i=(x_i,y_i)`$ for its integer coordinates in the box and $`A_i=\det(q_j,q_k)`$ cyclically. We claim that $`\gg N^3`$ of these triples satisfy

```math
\max_i|A_i|\gg N,\qquad \gcd(A_1,A_2,A_3)\ll1. \tag{1}
```

All constants in this argument may depend on $`C`$ and the lower density.

It suffices to show that both bad fractions are small in the full box, counting only triples with distinct directions. Sample the three coordinates independently and uniformly there. The event $`y_1=y_2=y_3=0`$ is excluded by distinct directions. Thus we can assume $`\max |y_i|\gg M`$ at arbitrarily small loss, by choosing the constant sufficiently small. For this $`i`$, conditioning on all $`y`$ and $`x_i`$, a bound $`|x_i y_j-x_j y_i|\le\epsilon LM`$ costs $`O(\epsilon+1/L)`$ for $`j\ne i`$. This proves the first assertion of (1).

For the second assertion first exclude primes $`p>P`$ dividing all three determinants. The probability that $`p`$ divides every $`y_i`$ with some $`y_i\ne0`$ is $`O(p^{-3})`$ for $`p\le M`$ and zero otherwise. For $`p\le L`$ with $`p\nmid y_i`$ for some $`i`$, fixing $`y`$ and $`x_i`$ forces the other two $`x`$ coordinates into prescribed residues, at cost $`O(p^{-2})`$. Sum over $`p>P`$. For $`p>L`$, take a fixed nonzero $`y_i`$, expose $`x_i`$ and one other $`x_j`$. The nonzero determinant on this pair has magnitude at most $`2L^2`$, hence at most two prime factors above $`L`$ for large $`L`$. For each such prime the remaining $`x`$ must lie in one prescribed residue, at cost $`O(1/L)`$.

Finally for fixed $`p\le P`$ exclude $`p^{2k}`$ dividing all determinants. The chance that $`p^k`$ divides every $`y_i`$ with some $`y_i\ne0`$ is $`O(p^{-3k})`$ as before. Otherwise choose $`p^k\nmid y_i`$ and fix $`x_i`$. Each other $`x_j`$ must lie in a single residue modulo $`p^k`$, giving joint cost $`O((p^{-k}+1/L)^2)`$. Taking $`P`$ and then $`k`$ sufficiently large proves (1).

## 3. Signed tests at a nonzero level

For every triple from (1), let $`a=A/\gcd(A_i)`$, so $`H=\max|a_i|\asymp N`$. Permute roles within this construction to make $`|a_3|=H`$. Use weight one and the intervals in scaled signed errors

```math
[-\epsilon,\epsilon],\qquad [-\epsilon,\epsilon],
  \qquad -N/a_3+[-2\epsilon,2\epsilon].
```

They are all in a common fixed bounded window. Use zero weights off these triples.

Score the hits at integer level $`\sum a_i m_i=1`$. Given the first two phases within the specified windows, one of the $`H`$ equally likely branches for the third phase has scaled error

```math
(-N-a_1 e_1-a_2 e_2)/a_3,
```

where $`e_1,e_2`$ denote the first two scaled errors. This is in its prescribed interval. Hence the expected score is at least $`4\epsilon^2/(H N^2)`$ per triple, while the independent charge is $`16\epsilon^3/N^3`$. Choosing $`\epsilon>0`$ sufficiently small gives a positive constant total excess.

To verify the cap, at a fixed time choose a common real lift and write the form associated to $`q`$ as $`q\cdot u`$ for one $`u\in\mathbb R^2`$, using the rational linear map defining the box. All relevant hits give points in a fixed bounded region of the lattice

```math
\{(x/L,y/M, N((x,y)\cdot u-m)): x,y,m\in\mathbb Z\}
\subset\mathbb R^3.
```

Its covolume $`N/(LM)`$ is bounded below. Any one scored triple gives three independent lattice vectors, since their determinant is

```math
-\frac N{LM}\sum_i A_i m_i\ne0.
```

Then there are only boundedly many lattice points in the region. Indeed each of the three determinants replacing one of these basis vectors by another point is bounded and is a multiple of the covolume. Together they determine the point. Thus, whenever any score is nonzero, there are boundedly many possible labels in each list for the scores at that time. The required cap holds for a fixed constant. This finishes the converse.
