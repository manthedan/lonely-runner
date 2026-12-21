# Exact avoidance for systems of linear forms

[Main results and proof index](README.md)

## 1. Statement

Fix $`C>0`$. A system consists of the following fixed data.

* A bounded nonempty open convex polytope $`D\subset\mathbb R^d`$, $`d\ge1`$, and a nonempty list of nonzero integral linear forms $`L_i`$ with $`0<L_i(x)<C`$ on $`D`$. All forms are homogeneous. Repetitions are allowed.
* A set of allowed residues of the input vector modulo a fixed integer $`b\ge1`$. Optionally, when $`d\ge2`$, require also that the input be primitive, meaning its coordinates have gcd one.

At size $`N`$, count inputs $`z\in\mathbb Z^d`$ meeting the arithmetic conditions with $`z/N\in D`$. Each gives the word of membership bits of $`L_i(z)`$ in the chosen set $`V_N\subseteq[1,CN]\cap\mathbb Z`$. Use counts divided by $`N^d`$. A test specifies one such word and may weight it by a continuous function of $`z/N`$ on $`\overline D`$. We call the all-zero word an absence.

For a table $`T`$ as [defined in the main results](README.md#1-exact-tables), write $`T(x,r)`$ for its bit at real position $`x`$ and residue $`r`$. A modulus may always be enlarged to a multiple, with the bits copied. Call the table **certified for a system** if its modulus $`Q`$ is a multiple of $`b`$ and the following test passes. Take

```math
x\in\overline D,\qquad 0<L_i(x)\le C,\qquad
r\in(\mathbb Z/Q)^d
```

with the allowed residues modulo $`b`$. For a primitive system take only $`r`$ nonzero as a vector modulo every prime dividing $`Q`$. Then require

```math
T(L_i(x),L_i(r))=1\quad\text{for some }i. \tag{1}
```

The real vector and the residues here may be chosen independently. This condition implies absence is impossible at every size, including on the boundary when all tested labels are positive.

**Theorem 2.** Fix a finite list of systems and designate any of them for exact avoidance. Suppose along a sequence $`N\to\infty`$ we have sets $`V_N`$ such that the normalized unweighted absence count tends to zero in each designated system. Fix a finite list of tests with limits along that sequence. For every $`\eta>0`$ there is a single table with rational internal breakpoints certified for every designated system, with limiting test values within $`\eta`$ of the given limits.

The limits for any one fixed table exist. With only finitely many congruences the formula is a Riemann integral over the real domain with an independent uniform residue vector. Cell boundaries have measure zero since the forms are nonzero. For a primitivity test truncate to primes at most $`P`$. The normalized tail error is

```math
O\left(N^{-d}+\sum_{p>P}p^{-d}\right).
```

Indeed apart from the origin a relevant prime is $`O(N)`$, and each contributes $`O((N/p)^d)`$ points. The same estimate applies uniformly to all the input sets.

The one-form test $`L(z)=z`$ records mass. Splitting at the endpoints and residues of fixed tables gives symmetric differences. Additive energy counts solutions to $`a+b=c+d`$ in the set, using the four forms $`a,b,c,a+b-c`$ in three variables. Use the open region where all four are in $`(0,C)`$ after scaling. The boundary costs $`O(N^2)`$ solutions.

## 2. Reducing the proportional forms

Write each group of proportional forms in an individual system as $`mL`$ with $`m`$ a positive integer and $`L`$ an integral row of content one. Orient $`L`$ to be positive on $`D`$. Let $`S`$ be the finite set of prime divisors of all multipliers $`m`$ over all systems. Fix a large integer $`T_0`$. Include in the final table every speed divisible by any $`p^{T_0}`$ with $`p\in S`$. In computing test values we can ignore inputs where such a speed occurs, both originally and finally, with cost tending to zero as $`T_0\to\infty`$. Indeed for $`L`$ of content one the limiting fraction in the domain having $`p^k\mid L(z)`$ is $`p^{-k}`$ before any other restrictions. Use $`k=T_0-\nu_p(m)`$. Fix $`T_0`$ so the total lost accuracy, with weights, is below $`\eta/2`$.

Put $`\mathcal B=\{\prod_{p\in S}p^{e_p}:0\le e_p<T_0\}`$, with $`\mathcal B=\{1\}`$ if $`S`$ is empty. On the remaining inputs fix for each group the exact $`S`$-part $`a_L`$ of $`L(z)`$. This means its prime-power factor supported at $`S`$. We need only $`a_L`$ and $`ma_L`$ in $`\mathcal B`$. Use the full lattice

```math
A\mathbb Z^d=\{z:a_L\mid L(z)\text{ for all groups}\}.
```

Its index has prime factors only in $`S`$ since it contains $`(\prod_{p\in S}p^{T_0})\mathbb Z^d`$. Substitute $`z=Ay`$. The new forms, one per group, are

```math
u_L(y)=L(Ay)/a_L. \tag{2}
```

Impose the original finite residue conditions on $`Ay`$, the condition that each $`u_L(y)`$ is prime to every member of $`S`$, and, if testing primitivity, that $`Ay`$ is nonzero modulo each $`p\in S`$. This is one fixed residue restriction on $`y`$. Outside $`S`$ test primitivity on $`y`$ itself when required. Use the open domain $`A^{-1}D`$ with the weight pulled back by $`A`$. The integer parametrization is bijective onto the specified inputs, so we still divide by $`N^d`$.

Discard specifications for which the finite residue restriction is impossible. Each remaining $`u_L`$ has **content one**. At a prime in $`S`$ the restriction itself gives a witness and at any other prime $`A`$ is invertible. The new rows are pairwise nonproportional. Both properties will be used.

## 3. One color on each primitive form

Color each $`1\le j\le CN`$ by the vector

```math
c_N(j)=(1_{\{a j\in V_N\}})_{a\in\mathcal B}.
```

In (2) the bit at $`ma_L`$ is precisely the bit that was needed for $`mL`$. Hence each original test on the remaining inputs is a sum of finitely many color-word tests. In a designated system, every color word giving absence has normalized count tending to zero on that reduced specification. **None of its slots has the all-ones color**. We will only need this property of the forbidden words.

The [color argument](colors.md), [fiber lemma](fibers.md) and [table construction](choice.md) prove the following assertion for these reduced tests. Pass to a subsequence for any additional finite test limits.

**Color assertion.** Use any fixed finite alphabet with a distinguished spare color and systems of pairwise nonproportional integral forms of content one. Allow the specified finite residue restrictions and optional primitivity outside $`S`$. Designate finitely many forbidden words in each system, none using the spare color in any slot. If their normalized counts tend to zero, then one finite color table approximates the limiting test values to any desired accuracy and avoids all forbidden words in the sense of (1). For the optional primitivity test require nonzero residues only at primes dividing the table modulus outside $`S`$.

## 4. Decoding the table

Apply the assertion with the all-ones spare color, with errors sufficiently small that summing the finite lists costs less than $`\eta/2`$. Write $`Q_0`$ for its modulus, enlarged to include every original residue modulus and those of all reductions. For the speed table use

```math
Q=Q_0\prod_{p\in S}p^{T_0}.
```

A residue $`r\bmod Q`$ either prescribes automatic inclusion as above or determines the exact $`S`$-part $`a\in\mathcal B`$ and $`r/a\bmod Q_0`$. In the second case at position $`x`$ read bit $`a`$ of the color at $`(x/a,r/a\bmod Q_0)`$. This uses a finite subdivision, multiplying rational breakpoints by integers.

To verify (1) suppose it fails on a real vector and an allowed residue vector modulo $`Q`$. No form gives automatic inclusion, so the residues determine a specification as in §2. Lift the residue vector to any integer vector $`z`$. It belongs to $`A\mathbb Z^d`$. The residue of $`y=A^{-1}z`$ modulo $`Q_0`$ meets all required finite conditions, including the primitivity restrictions at primes outside $`S`$ dividing $`Q_0`$ when these are tested. The real vector transforms independently by $`A^{-1}`$ and lies in the closure of the new domain, with all tested values positive. The decoded absences give a forbidden word, impossible by the color assertion. The same decoding holds on actual integer inputs, so the prescribed test errors follow from §2 and the accuracy for the color words. This proves Theorem 2.
