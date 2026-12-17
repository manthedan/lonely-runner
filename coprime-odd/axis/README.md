# A prime direction in the Fourier spectrum of coprime-sum-free sets

[Main results and proof index](../README.md)

## 1. Statements

Let $`G=\mathbf Z/n`$ and $`A=-A\subseteq G`$. A triple $`x,y,x+y\in A`$ is primitive when $`\gcd(x,y,n)=1`$, including repeated summands. Normalize all measures and Fourier coefficients by group order. Fix a prime divisor $`p\ge31`$ of $`n`$. We consider characters nontrivial on the subgroup of order $`p`$, equivalently characters whose order contains the full power of $`p`$ dividing $`n`$.

**Theorem 1.** Suppose $`7\mid n`$ and every prime divisor of $`n`$ is one modulo three. Suppose $`A`$ has no primitive triples. If

```math
|\widehat{1_A}(\chi)|\ge .14
```

for some such character, then $`|A|\le(n-1)/3`$.

**Theorem 2.** Suppose $`7\mid n`$, $`n\to\infty`$, $`p\ge31`$ fixed, with each fixed prime two modulo three and the prime three eventually absent. Suppose $`A`$ has density at least $`1/3-o(1)`$ and $`o(n^2)`$ primitive triples. Suppose there are characters as above with

```math
\liminf |\widehat{1_A}(\chi)|\ge .14.
```

Then there exist surjections $`\psi:G\to\mathbf Z/m`$ with $`m\to\infty`$ and containing the full power of $`p`$ dividing $`n`$ in $`m`$, such that

```math
\mu\big(A\mathbin\triangle\psi^{-1}(I_m)\big)\to0,\qquad
I_m=\{j\bmod m:m/3<j<2m/3\}.
```

The [last step](../all-primes/vacancy.md#4-the-case-of-a-growing-or-absent-comparison-prime) identifies the quotient character with the original character up to sign, eventually.

## 2. Proof through the angular estimate

In Theorem 1 assume for contradiction that $`\mu A\ge1/3`$. In Theorem 2 first use [primitive removal](../../coprime-finite-primes/primitive-removal.md) and intersect with negatives, retaining symmetry and deleting $`o(n)`$ points to obtain a set with no primitive triples. In sequential arguments pass to subsequences as needed to take limits of finitely many scalar parameters. The inequalities having slack hold eventually.

Write $`p=3k+1`$, and let $`\pi:G\to H`$ be the quotient by the subgroup of order $`p`$. In all row coordinates use a single vertical generator, with origins allowed to vary. At a simple prime take the ordinary residue modulo $`p`$ in the Chinese remainder coordinates. After any subsequent translation the exceptional point is still the original point divisible by $`p`$. In the sequential case fix simplicity or repetition on a subsequence. Apply the rank implications to limiting conditional frequencies before splitting at any equality threshold. For $`x\in H`$ write $`r(x)`$ for its row size in $`A`$. Here is the sequence of estimates.

1. [Rank profile](profile.md). Using the character on each row, the sorted list of row sizes and a symmetric averaging estimate over seven gives $`\mathbb E(r-k)_+<1.43`$.
2. [Progressions](marker.md). For a large row, sum pair bounds over cycles of translation by its label. At excess two the possible gains through the single exception are controlled by the drift of the endpoints of gaps. Together with reciprocal prime tails this gives $`\mathbb E(r-k-1)_+<10^{-5}`$. A sumset argument forces progression rows of size $`k+1`$.
3. [Orientation](orientation.md). Choosing orientations of these progressions and using another averaging estimate gives $`\mathbb E(k-r)_+<.244`$. Two different progression directions sum to all of $`\mathbf F_p`$. This gives a common direction, and intervals of length at most $`k+3`$ containing most rows.
4. [Centers](center.md). The sum of the three centered errors on a primitive triangle has a representative of magnitude at most $`7.5<p/4`$. This makes the coboundary on a tetrahedron vanish. A least-squares argument gives a real lift and then a homomorphism $`\phi:G\to\mathbf R/p\mathbf Z`$ with $`\phi(v)=1`$ for a generator $`v`$ of the kernel of $`\pi`$.
5. [Angles](angles.md). Counting holes from the two ends separately lets the total hole count cancel on averaging. The result is $`\|\phi(g)/p\|\ge1/4`$ for all $`g\in A`$ lying over an admissible label.

Here admissibility of $`x\in H`$ means that the sum of reciprocals of primes $`r\ge13`$ dividing $`\gcd(x,|H|)`$ is at most $`.145`$ if $`7\nmid x`$ and at most $`.087`$ otherwise. The inadmissible labels have density below $`.0032`$. The [common vacancy proof](../all-primes/vacancy.md) uses only the angular and row estimates at this stage. It gives the contradiction in Theorem 1 and the inverse assertion in Theorem 2.

## 3. Replaying the checks

The following commands use Python 3.10 or later with only the standard library, and a C++ compiler. The certificates are included with the source.

`python3 -IB rank.py`

`python3 -IB profile.py`

`python3 -IB tail.py`

`python3 -IB orientation.py`

`python3 -IB margin.py`

`c++ -std=c++17 -O2 triangle.cpp -o triangle`

`./triangle`

The finite checks use integer and rational arithmetic. No linear programming solver is required to check the supplied multipliers.
