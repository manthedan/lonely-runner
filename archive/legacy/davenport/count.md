# Exact counting near the exponent

[Main results and proof index](README.md)

Let $`T`$ be a fixed finite abelian group of order $`t`$ and exponent $`m`$. Let $`Z(G,d)`$ count ordered zero-sum-free tuples of length $`d`$, including tuples with repetitions. Put $`e=mq`$ and $`G_e=C_e\oplus T`$ as in the main paper.

**Theorem.** Fix any integer $`k`$. There is an effectively computable modulus $`P`$ such that on each residue class of $`q\bmod P`$, for all sufficiently large $`q`$,

```math
\frac{Z(G_e,e+k)}{\varphi(q)}
  =\sum_{\lambda} f_\lambda(q)\lambda^{e}.
\tag{1}
```

The finite set of nonzero $`\lambda`$ and the polynomial coefficients are computable in the field of $`m`$th roots of unity. Each $`\lambda`$ is a sum of at most $`t`$ such roots, allowing repetitions. Consequently on each class the normalized count satisfies an eventual linear recurrence with constant coefficients. Equivalently, starting at $`q\ge1`$ with $`e+k\ge0`$, its ordinary generating function is rational. The modulus, threshold and recurrence may all depend on $`T,k`$.

## 1. A finite alphabet and boundedly many exceptions

In the proof of Lemma 3 in the main paper use $`K=2R+|k|+1`$ where $`R=mt`$. The argument is unchanged once $`q\ge100K`$. Indeed the block count $`b`$ has $`q-b\le R+|k|/m<K`$, and discarding the indicated blocks and singletons costs at most $`C=m(2R+3K)`$ labels. Thus all but at most $`C`$ entries have $`mx=c`$ for a generator $`c`$ of $`mG_e`$. This $`c`$ is unique since more than half the entries have this value. Each generator can be carried to $`(m,0)`$ by multiplying the first coordinate by a unit modulo $`e`$, using surjectivity onto the units modulo $`q`$. Thus the factor $`\varphi(q)`$ in (1) accounts for all choices, and we assume $`c=(m,0)`$.

The regular alphabet is indexed by $`W=C_m\oplus T`$, with letter $`(j,z)`$ representing the element $`(1+qj,z)`$. Write $`n_w`$ for the number of occurrences of each regular letter, and write $`(x_i,y_i)`$ for the ordered list of $`r\le C`$ exceptions, where $`x_i\not\equiv1\bmod q`$. There are $`\binom{e+k}{r}`$ choices of positions for the exceptions. The regular word has length $`l=e+k-r`$.

Record each $`n_w`$ exactly below $`m`$ and otherwise record only that $`n_w\ge m`$ and its residue modulo $`m`$. Call this record the pattern. We show that the permitted exceptional tuples depend only on the pattern, and their number is eventually polynomial on residue classes of $`q`$.

## 2. What can the regular letters sum to?

For each $`w`$ fix $`a_w`$ between zero and $`\min(n_w,m-1)`$ as the residue of its selected multiplicity. The numbers of selected letters are exactly

```math
J\equiv S\pmod m,\qquad S\le J\le l-U,\qquad
S=\sum_w a_w,\quad U=\sum_w ((n_w-a_w)\bmod m).
\tag{2}
```

Use least nonnegative residues. This follows by adding integer intervals after subtracting $`a_w`$ and dividing by $`m`$ at each letter. The subset sum at such a $`J`$ equals

```math
(J+q b,z),\qquad (b,z)=\sum_w a_w w\in W.
```

These data use only the pattern and $`l`$. For a given subset $`I`$ of the exceptional positions with $`\sum_{i\in I}y_i=-z`$ the forbidden condition is

```math
J\equiv -qb-\sum_{i\in I}x_i\pmod e
  \quad\text{for some }J\text{ in (2)}.
\tag{3}
```

When $`I`$ is empty and $`S=0`$ raise the lower endpoint to $`m`$, to omit the empty choice. In the rest of this argument use this adjusted lower endpoint $`S_0`$, and $`S_0=S`$ otherwise.

Fix $`q\bmod m`$ and $`x_i\bmod m`$. If the residues in (3) disagree modulo $`m`$, there is no restriction. Otherwise, avoiding (3) means that its right side modulo $`e`$ must be represented by some integer $`j`$ with

```math
k-r-U < j < S_0,\qquad j\equiv S_0\bmod m.
```

Indeed the forbidden interval runs from $`S_0`$ through $`e+k-r-U`$, and $`m\mid e`$. Its complement among the given residues has precisely the representatives displayed for large $`e`$, including the possibility of an empty complement. All these $`j`$ are bounded independently of $`q`$.

Choose one such $`j`$ for each applicable condition. Distinct choices for a given condition are disjoint once $`e`$ is large. Impose that each $`x_i`$ is exceptional by inclusion-exclusion on the finitely many equalities $`x_i\equiv1+qj'\bmod e`$, $`0\le j'<m`$. Thus it suffices to count solutions to systems

```math
A x\equiv b_0+q b_1\pmod{mq},\qquad x\equiv v\pmod m
```

of fixed dimension and fixed integer data. Inconsistent reductions modulo $`m`$ give zero. Otherwise put $`x=v+m u`$ and use Smith normal form for the resulting equations in $`u\bmod q`$. Each zero row requires $`mq\mid c_0+q c_1`$ for fixed integers $`c_0,c_1`$, eventually equivalent to $`c_0=0`$ and $`m\mid c_1`$. Each nonzero diagonal $`s`$ costs a divisibility test $`m\gcd(s,q)\mid c_0+q c_1`$, and gives $`\gcd(s,q)`$ choices when soluble. Each free variable contributes a factor $`q`$. Thus the count is eventually polynomial on residue classes as claimed. This includes systems with no exceptional positions.

## 3. At most $`t`$ letters can have multiplicity at least $`m`$

Write $`W_0=\{w:n_w\ge m\}`$. For large $`q`$ there is a letter $`w_0`$ in $`W_0`$ by pigeonhole. Let $`u`$ be its element of $`G_e`$ and let $`H`$ be the subgroup generated by the differences between elements represented by $`W_0`$ and $`u`$. It lies in $`G_e[m]`$, the kernel of multiplication by $`m`$.

If the order of $`u`$ modulo $`H`$ is less than $`e`$, it is at most $`e/2`$, so some multiple $`J`$ of that order lies in $`[e/4,3e/4]`$. Express $`-Ju`$ as a sum of the generating differences with coefficients between zero and $`m-1`$. Use those coefficients as selected multiplicities of the corresponding letters, and enough copies of $`w_0`$ to reach $`J`$ modulo $`m`$. This gives values $`a_w`$ in (2) with $`S\le R(m-1)`$ and $`U\le R(m-1)`$. Thus $`J`$ itself is possible for large $`e`$. Its sum is zero by construction, impossible.

Consequently the order of $`u`$ modulo $`H`$ is $`e`$, so $`|H|\le |G_e|/e=t`$. The elements of $`W_0`$ lie in one translate of $`H`$ under the letter embedding, giving $`|W_0|\le t`$. This argument eliminates the other patterns regardless of the exceptional terms.

## 4. Word counts

For a remaining pattern, the letters outside $`W_0`$ have fixed multiplicities. Choose their positions in polynomially many ways by multinomial coefficients with a fixed number of selected positions. For $`w\in W_0`$ enforce $`n_w\ge m`$ by inclusion-exclusion on its one forbidden small count in the prescribed residue class. Further fixed small counts again cost a polynomial. With a remaining alphabet $`A\subseteq W_0`$ and remaining length $`l'`$ equal to $`e`$ plus a constant, the specified residues $`c_w`$ have word count

```math
m^{-|A|}\sum_{(\xi_w)_{w\in A}:\ \xi_w^m=1}
  \left(\prod_{w\in A}\xi_w^{-c_w}\right)
  \left(\sum_{w\in A}\xi_w\right)^{l'}.
```

This follows by the roots-of-unity filter. Terms with zero base vanish for large $`e`$. Absorb the fixed shifts of the exponent into the coefficients. Summing over the finite patterns and the bounded exceptions proves (1). Polynomial multiples of geometric sequences have rational generating functions on each progression of $`q`$, and combining finitely many progressions preserves rationality. $`\square`$

## 5. Where the largest exponential base disappears

**Corollary.** For each fixed $`k\le D(T)-2`$,

```math
\lim_{q\to\infty} Z(G_e,e+k)^{1/e}=t.
```

For each fixed $`k\ge D(T)-1`$ the upper limit is at most $`\lfloor t/2\rfloor`$. Thus any zero-sum-free lengths at or beyond $`e+D(T)-1`$ have strictly smaller exponential growth.

*Proof.* The upper bound $`t`$ follows from (1). For the lower bound in the first case take $`\max(0,k+1)`$ terms in $`\{0\}\oplus T`$ forming a zero-sum-free tuple, and all others freely in $`\{1\}\times T`$. There are at most $`e-1`$ of the latter.

Suppose $`k\ge D(T)-1`$ and a contributing pattern has $`|W_0|>t/2`$. The case $`t=1`$ is immediate from the cyclic bound $`D(C_e)=e`$, so assume $`t>1`$. By §3 the subgroup $`H`$ has order dividing $`t`$, since $`G_e/H`$ has an element of order $`e`$. Thus $`|H|=t`$, and $`G_e=\langle u\rangle\oplus H`$ with $`H\simeq T`$. Use these coordinates from now on. The elements represented by $`W_0`$ are the letters $`(1,a)`$ for a set $`A\subseteq H`$ of size greater than $`t/2`$, and each occurs at least $`m\ge2`$ times. Let $`N`$ count all terms in this alphabet. There are $`O_{T,k}(1)`$ others, including the original exceptions.

Since $`A+A=H`$, every $`J`$-term sum fiber $`Ju+H`$ is full from those $`N`$ terms when $`2\le J\le N-2`$. Indeed reserve two copies of each letter, take any $`J-2`$ from the rest, then use two reserves to obtain any value for $`J\le N-2|A|+2`$. Use complements for the rest, since $`N`$ tends to infinity. Consequently $`N\le e+1`$ and the first-coordinate residue of every subset of the other terms has a representative in $`[-1,e-N+1]`$, or it could be canceled. There are boundedly many such terms and the interval is bounded, so their representatives add as ordinary integers in this interval for large $`e`$.

There is at most one negative term, with first coordinate $`-1`$. Write $`n\in\{0,1\}`$ for their number, $`Z`$ for the $`z`$ terms with first coordinate zero and $`P`$ for all positive terms. Then

```math
e+k-n-z=|P|\le\sum_{i\in P}x_i\le e+1,
```

where $`x_i`$ are the chosen integer first coordinates. Put $`D=D(T)`$. We have $`z\le D-2`$. Indeed $`D-1`$ zero-coordinate terms would have subset sums covering $`H`$, since otherwise one could append an element without creating a zero sum. At least $`e`$ terms would remain, so a nonempty subset with first-coordinate sum zero modulo $`e`$ could then be canceled. Therefore $`D-3\le k-n-1\le z\le D-2`$.

Let $`S`$ be the subset sums of $`Z`$ in $`H`$, including zero, and $`\sigma`$ their underlying tuple's total. Thus $`\sigma-S=S`$. Any zero-sum-free tuple of length $`D-2`$ has at least $`t/2`$ subset sums. Either they cover $`H`$ or one can extend it to length $`D-1`$, which at most doubles that number and gives all $`H`$. Write $`p`$ for the sum of the second coordinates in $`P`$, and $`g`$ for the second coordinate of the negative term if present.

* If $`z=D-2`$ and $`n=1`$, a negative and a regular term together force $`A`$ disjoint from $`-g-S`$, impossible.
* If $`z=D-2`$ and $`n=0`$, we have $`|P|=e+1`$ and all its first coordinates equal one. Omitting one regular term from $`P`$ forces $`A`$ disjoint from $`p+S`$, also impossible.
* If $`z=D-3`$ we must have $`n=1`$, again $`|P|=e+1`$ and all those coordinates equal one. Thus $`A`$ avoids both $`-g-S`$ and $`p+S`$. Also $`p+g\notin-S`$, by taking $`P`$ and the negative term. Hence $`Z`$ extended by $`h=-(\sigma+p+g)`$ is zero-sum-free, using $`\sigma-S=S`$. Its subset sums $`S\cup(h+S)`$ are the union of the two avoided sets translated by $`-p`$. This union has size at least $`t/2`$, a contradiction.

All patterns contributing to (1) therefore have $`|W_0|\le\lfloor t/2\rfloor`$, proving the corollary by §4. $`\square`$
