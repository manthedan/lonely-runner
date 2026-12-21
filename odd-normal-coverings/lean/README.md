# Normal coverings of alternating groups of odd degree

[Challenge.lean](Challenge.lean) states six results using only Mathlib.
[Solution.lean](Solution.lean) proves them in the `OddNormalCoverings` namespace.
Five are unconditional. Only `alternating_liminf` assumes the classification
statement `PrimitiveTypes` below.

## Primitive sums

Let $`n`$ be any positive odd integer and let $`A`$ be any subset of
$`\mathbb Z/n\mathbb Z`$. There is no symmetry assumption. An ordered primitive
triple is $`(x,y,x+y)`$ with all three entries in $`A`$ and
$`\gcd(\gcd(x,y),n)=1`$, using least nonnegative representatives for the gcd.
Zero and repeated entries are allowed. The summands need not individually be
units. For instance, $`3+5=8`$ gives a primitive triple modulo 15.

`triples A` records each such ordered pair $`(x,y)`$ once, since the sum is
determined. Swapping distinct summands gives a second pair. `Free A` means
there are no such triples. `multiples n p` selects residues whose representatives
are divisible by $`p`$. When $`p`$ divides $`n`$ these form the subgroup of multiples
of $`p`$.

* **`odd_bound`** proves $`15|A|\le 7n`$ whenever $`A`$ is free.
* **`odd_equality`** says that being free and satisfying $`15|A|=7n`$ is
  equivalent to $`15\mid n`$ and $`A`$ consisting of exactly the residues divisible
  by 3 or 5. The union includes zero. The bound is sharp on these orders.
* **`odd_sparse`** gives, for each real $`\varepsilon>0`$, a single real
  $`\delta>0`$ for all positive odd orders. At most $`\delta n^2`$ primitive
  ordered triples imply $`|A|\le (7/15+\varepsilon)n`$. Thus a sequence with
  $`o(n^2)`$ such triples has density at most $`7/15+o(1)`$.

## Normal covers

A `NormalCover` is a finite set of proper subgroups such that every group
element is conjugate inside the group to an element of one of them.
`gamma n` takes the infimum of their cardinalities for the alternating group
$`A_n`$ on $`n`$ letters. This is the minimum when covers exist. Lean's natural
number infimum of the empty set is zero. The upper bounds below use actual
covers, and the lower-bound argument takes place in degrees greater than 36.

* **`alternating_upper`** proves $`15\gamma(A_n)\le 4n+30`$ for every odd
  multiple of 15, equivalently $`\gamma(A_n)\le 4n/15+2`$.
* **`alternating_upper_frequently`** proves that for every $`\varepsilon>0`$
  there are arbitrarily large odd $`n`$ with
  $`\gamma(A_n)\le (4/15+\varepsilon)n`$.
* **`alternating_liminf`**, assuming `PrimitiveTypes`, proves
  $`\liminf_{n\to\infty,\ n\text{ odd}}\gamma(A_n)/n=4/15`$.
  The filter intersects the tails of the natural numbers with the odd degrees.
  The quantitative lower-bound error $`O(n/\log n)`$ in Theorem 5 of the
  [manuscript](https://github.com/manthedan/lonely-runner/tree/5c6508b15b8e45370cb6f8c4d587cb47aa301081/odd-normal-coverings)
  is outside this formalization.

### The classification hypothesis

`PrimitiveTypes` states the following implications from
[Eberhard and Mellon, Lemma 3.2, cases 1–5](https://arxiv.org/abs/2410.06999).
For **every** degree $`n>36`$, take a primitive permutation subgroup $`H\le S_n`$
that does not contain $`A_n`$. Here primitive means transitive with no nontrivial
invariant partition. For every permutation in $`H`$, count each fixed point as
a cycle of length one. Cycle lengths form a multiset, so equal lengths retain
their multiplicities.

* If there are two lengths $`x,y`$ with $`\gcd(x,y)=1`$, then $`n`$ or $`n-1`$
  is a prime power and the multiset is $`\{1,n-1\}`$.
* If there are three lengths $`x,y,z`$ with $`\gcd(\gcd(x,y),n)=1`$,
  `PrimitiveThree` requires at least one of the following possibilities.

  1. $`n`$ is an odd prime power and the lengths are
     $`\{1,(n-1)/2,(n-1)/2\}`$.
  2. $`n=p^2`$ for an odd prime $`p`$ and the lengths are
     $`\{1,p-1,p(p-1)\}`$.
  3. For a prime power $`q`$ and positive coprime integers $`a,b`$,
     $`n=(q^{a+b}-1)/(q-1)`$ and the lengths are
     $`\{(q^a-1)/(q-1),(q^b-1)/(q-1),(q^a-1)(q^b-1)/(q-1)\}`$.

This proposition is an explicit argument of the last theorem. The proof
uses the three-cycle implication. The two-cycle implication is retained
for correspondence with the earlier development.

## Proof guide

The [coprime-thirds development](https://github.com/manthedan/lonely-runner/tree/a5a21f0a76832d0f82b9ef3a2f4143af9191d45a/coprime-thirds/lean)
supplies the local support proofs. This package has no sibling package or
certificate-file dependency.

1. [Fifteen](OddNormalCoverings/Fifteen.lean) retains the 3 and 5 coordinates
   during prime descent. [UnionProfile](OddNormalCoverings/UnionProfile.lean)
   forces every class outside the union to have zero density once the total
   reaches the threshold. Counting the union gives both the bound and rigidity.
   For general odd $`n`$, reduction from order $`15n`$ to order $`n`$ preserves
   primitivity of pairs and has 15 points per fiber. Equality already forces
   divisibility by 15 by integer arithmetic.
2. [DirectedRemoval](OddNormalCoverings/DirectedRemoval.lean) deletes at most
   $`\varepsilon n`$ points at the original order to leave a free subset.
   Applying the exact bound there proves the uniform sparse estimate.
3. [AltUpper](OddNormalCoverings/AltUpper.lean) constructs a cover using two
   prime divisors. [ThreeCells](OddNormalCoverings/ThreeCells.lean) proves the
   imprimitive restriction used internally. For three cycle lengths with
   common gcd one in a transitive imprimitive group, they can be reordered as
   $`c,u,v`$ so that some $`1<b<n`$ divides both $`n`$ and $`c`$, and $`(n-c)/b`$
   divides both $`u`$ and $`v`$. This is a necessary condition.
4. [CoverLowerSparse](OddNormalCoverings/CoverLowerSparse.lean) bounds
   primitive pairs of missed sizes by $`54n\lfloor\sqrt n\rfloor`$ under the
   classification hypothesis. [CountCoverSparse](OddNormalCoverings/CountCoverSparse.lean)
   gives a set of missed sizes with $`n+1\le |A|+2\gamma(A_n)`$. The sparse
   estimate gives the eventual lower bound on the ratio. The unconditional
   cofinal upper bound supplies the other direction.

## Verification

Use Lean and Mathlib v4.37.0. The [manifest](lake-manifest.json) pins Mathlib
to [b19a33db3379b26e9dd8e640ee93c4f0548fca0a](https://github.com/leanprover-community/mathlib4/commit/b19a33db3379b26e9dd8e640ee93c4f0548fca0a).
Run from this directory with Python 3.10+, PyYAML, jsonschema, `leanexport`
and `nanoda_bin` available.

```sh
lake exe cache get
lake build
python3 verify.py
```

The six deliberate placeholders in the challenge are the only expected
build warnings. [comparator.json](comparator.json) configures Comparator
to compare the six exported theorems with `definition_names: []` and
Nanoda enabled. [verify.py](verify.py) runs the following separate checks.

* Validate [formalization.yaml](formalization.yaml) against the official
  v0.4 schema. A local schema file can be passed as the first argument.
* Compile the challenge afresh with only dependencies on the search path.
  [CheckStatements.lean](CheckStatements.lean) imports only the challenge,
  tests the quantifiers and boundary examples, and prints the classification
  hypothesis for inspection.
* [CheckSignatures.lean](CheckSignatures.lean) loads separate environments
  and compares elaborated theorem types, universe parameters, and shared
  definition bodies, including the generated matcher.
* [CheckAxioms.lean](CheckAxioms.lean) prints transitive dependencies.
  Each theorem must use exactly `propext`, `Classical.choice` and `Quot.sound`.
* Export the six proofs and their dependencies for Nanoda, then repeat with
  the public theorem declarations of the support modules added as roots.

## License

The [MIT license](LICENSE) covers the Lean code, scripts, configuration and
checked-in documentation in this directory, including this README.
Separately hosted manuscripts carry their own terms.
