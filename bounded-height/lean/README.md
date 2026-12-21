# Lonely runners near arbitrary dilates of consecutive speeds

This Lean package proves the theorem in
[sections 1–7 of the replacement manuscript](https://github.com/manthedan/lonely-runner/blob/e4b151d79e15347245a821ada9ef32e9377e03df/bounded-height/replacement.md).
One absolute constant $`α>0`$ works for every runner count $`n≥2`$ and
every positive integer dilation $`g`$. If at most $`αn`$ speeds lie outside
$`g\{1,\ldots,n-1\}`$, there is a real time at which every moving runner
is at least $`1/n`$ from the stationary observer. If any speed is
indivisible by $`g`$, all the distances can be made strictly larger than $`1/n`$.

The insertions can be arbitrarily large. The proof uses Mathlib alone,
with no numerical certificate or classification hypothesis. It leaves
the translated-progression application in sections 8–9 outside the scope.

## Statements

[Challenge.lean](Challenge.lean) contains the six definitions and the
statements. [Solution.lean](Solution.lean) proves all five theorems in
the namespace `Replacement`.

* The count $`n`$ includes the stationary observer. The moving speeds form a
  finite set $`V`$ of $`n-1`$ distinct positive integers.
* `distance x` is $`\lVert x\rVert=|x-\mathrm{round}(x)|`$, the distance to the
  nearest integer. Time ranges over all real numbers.
* `template n g` is $`P=g[1,n-1]=\{g,2g,\ldots,(n-1)g\}`$. An **insertion**
  is a speed in $`V\setminus P`$. A **hole** is an index $`1≤q<n`$ with $`gq∉V`$.
* `Near α n g V` requires the stated count, positivity, $`n≥2`$, $`g≥1`$ and
  $`r=|V\setminus P|≤αn`$. There are exactly $`r`$ holes.
* `Clear n V t` means $`\lVert vt\rVert≥1/n`$ for every $`v∈V`$ at the same
  time $`t`$. `Strict n V` means there exists a time when every one of these
  inequalities is strict.
* `Matched n g V` means that each hole admits a replacement
  $`gq\mapsto gk_q q∈V\setminus P`$ with integer $`k_q≥2`$ and
  $`2k_q(n-q)<n`$. The inequalities force distinct holes to use distinct
  insertions.

| Theorem | Conclusion |
| --- | --- |
| `lonely` | Under the proximity bound, some real time gives clearance at least $`1/n`$. |
| `strict_off_lattice` | Under the same bound, one speed outside $`gℤ`$ suffices for strict clearance. |
| `replacement` | One constant gives either strict clearance or matching, divisibility of every speed by $`g`$, and clearance at $`1/(gn)`$. |
| `matching_time` | Matching alone gives clearance at $`1/(gn)`$ for $`n≥2`$, $`g>0`$, and $`\lvert V\rvert=n-1`$. |
| `matching_bijection` | With $`g>0`$ and $`\lvert V\rvert=n-1`$, the pointwise matches can be chosen to give a bijection from holes to insertions. |

In particular, failure of strict clearance forces matching under the
proximity bound. Matching does **not** assert that strict clearance fails.
For the explicit time, each inserted speed divided by $`g`$ is
$`k_qn-k_q(n-q)`$, whose remainder modulo $`n`$ is nonzero.

## Proof guide

1. [Base](Replacement/Base.lean) and [Matching](Replacement/Matching.lean)
   give the counting identities, injectivity and the explicit time.
   [Tests](Replacement/Tests.lean) uses $`UF≡1\pmod q`$ and
   $`t=(x-nU)/(gnq)`$. This negates the manuscript's lift. The retained
   speeds clear strictly throughout the test interval.
2. [Residues](Replacement/Residues.lean) counts nonzero errors modulo
   $`gq`$. The number of solutions per error and the spacing of possible
   errors contain the same gcd, which cancels.
   [Cover](Replacement/Cover.lean) sums the lengths of the resulting strips.
3. [Active](Replacement/Active.lean) bounds the total zero-residue weight
   by twice the number of fractional insertions in template units.
   [Avoid](Replacement/Avoid.lean) proves the product lower bound by
   counting preimages under multiplication modulo $`g`$.
   [Lifts](Replacement/Lifts.lean) gives both the exponential bound and
   a loss of at most $`2\sqrt{2r+1}`$ by avoiding one prime per active denominator.
4. [Sieve](Replacement/Sieve.lean) counts coprime integers in intervals.
   [Growth](Replacement/Growth.lean) supplies a common error bound $`W`$
   of order $`n^{1/4}`$. [Euler](Replacement/Euler.lean) truncates a divisor
   expansion and [Moment](Replacement/Moment.lean) proves a second-moment
   bound for $`q/φ(q)`$ and sums it over doubling intervals.
5. [Windows](Replacement/Windows.lean) shows that a failed match forces
   $`r≥DW`$ for any fixed $`D≥1`$ once $`n`$ is sufficiently large in terms of
   $`D`$. [Outliers](Replacement/Outliers.lean) bounds the number of
   insertions left after pairing low-weight holes with multipliers at
   most $`K`$ by an absolute constant times $`r/K`$.
6. [Inverse](Replacement/Inverse.lean) sieves out all primes up to $`K`$.
   Here $`F≥n-q`$ suffices. At a short matched insertion the congruence
   becomes an equality forcing $`0<h<k`$ and $`k∣h`$, a contradiction.
   [Contradiction](Replacement/Contradiction.lean) applies the tail bound
   to all eligible holes. With $`u=r/K`$ and $`D=K2^K`$, their count is at
   least $`(K-10)u`$ and at most an absolute constant times $`\sqrt K\,u`$.
   Choosing $`K`$ first makes these incompatible. The proof takes $`α`$ to
   be the reciprocal of the maximum of the large-$`n`$ threshold and the
   two constants needed for the moment bounds. For smaller $`n`$ the
   proximity condition forces zero insertions.

## Verification

Use Lean and Mathlib v4.37.0. Both [lakefile.toml](lakefile.toml) and
[lake-manifest.json](lake-manifest.json) pin
[Mathlib commit b19a33db3379b26e9dd8e640ee93c4f0548fca0a](https://github.com/leanprover-community/mathlib4/commit/b19a33db3379b26e9dd8e640ee93c4f0548fca0a).
From this directory, with Python 3.10+, PyYAML, jsonschema, LeanExport
and Nanoda available, run

```sh
lake exe cache get
lake build
python3 verify.py
```

The only expected build warnings are the five deliberate theorem
placeholders in [Challenge.lean](Challenge.lean). The solution has no
placeholders. The script accepts an optional path to a local copy of the
[official v0.4 schema](https://raw.githubusercontent.com/mathlib-initiative/formalization.yaml/main/schema/v0.4.schema.json)
for validating [formalization.yaml](formalization.yaml).

* [CheckStatements.lean](CheckStatements.lean) runs in a fresh directory
  with only the challenge and its dependencies. It checks the five
  statements and exercises the observer convention, the inclusive
  proximity cutoff and the strict matching endpoint.
* [CheckSignatures.lean](CheckSignatures.lean) imports the two modules
  into separate environments. It compares universe parameters, elaborated
  types and all six definition bodies by exact expression equality.
* [CheckAxioms.lean](CheckAxioms.lean) prints the transitive axioms.
  Each export must depend on exactly `propext`, `Classical.choice`
  and `Quot.sound`.
* Nanoda checks the proof closure of the five exports, then repeats the
  check with public supporting theorems and generated equations.

For the sandboxed Lake Comparator check, run `lake comparator` in a
fresh checkout on Linux with Bubblewrap support. [comparator.json](comparator.json)
compares the five exported theorems with `definition_names: []` and
`enable_nanoda: true`. Definition-body comparison is part of the
separate signature check.

The audit tools and Lake configuration adapt the
[Poisson gaps package](https://github.com/manthedan/lonely-runner/tree/f582f68313343e6fb711a07e80ce583a6e96ee09/poisson-gaps/lean).
The mathematical modules were written directly from Mathlib.

## License

The [MIT license](LICENSE) covers both the checked-in Lean code and
the checked-in documentation in this directory, including this README,
as well as the scripts and configuration. Separately hosted manuscripts
carry their own terms.
