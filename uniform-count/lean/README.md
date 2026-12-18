# Uniform kernel sums and the rank-three Davenport constant

This Lean 4.37.0 project proves the sharpness example and several special
cases of [the paper](https://github.com/manthedan/lonely-runner/blob/7f55c62bd64c8ba499829fa2367e935d21c255ba/uniform-count/README.md).
**The general forms of Theorems 1 and 2 remain open in this formalization.**
The two reductions in [Solution.lean](Solution.lean) take an explicit
projection hypothesis. No axiom supplies it.

## Proved results

All names below are in the namespace `UniformCount`. Write
$B=2\cdot10^{114}$ and $D(n,q)=D(C_n\oplus C_n\oplus C_{nq})$.
The input is a tuple indexed by positions. A mark is a residue $c$ whose
image under the kernel injection equals the sum on a nonempty set of
positions. Witness sets for different marks may overlap.

| Declaration | Result |
| --- | --- |
| `kernel_sums_sharp` | For every positive $n$ and $1\le m\le q$, the standard extension has a zero-sum-free tuple of length $(m+2)n-3$ with exactly the marks $1,\ldots,m-1$. |
| `davenport_lower` | $D(n,q)\ge nq+2n-2$ for all positive $n,q$. |
| `davenport_prime_powers` | Equality when $n=p^k$ and $q=p^j$, including zero exponents. |
| `short_vector_zero` | At least $Bn$ terms in $C_n^3$ force an exact $n$-term zero sum for every positive $n$. |
| `kernel_sums_linear` | Length at least $(m-1+B)n$ gives zero or at least $m$ marks in every extension. |
| `davenport_linear` | $D(n,q)\le(q-1+B)n$. |
| `kernel_sums_one` | Theorem 2 at $m=1$ for every kernel order, uniformly in the extension. |
| `davenport_shared_power` | Theorem 1's inequalities whenever $p^k\mid n$ is sufficiently large in terms of $\varepsilon$ and $q=p^j$, uniformly in $p,k,j,n$. |
| `davenport_cube` | $D(C_n^3)=3n-2+o(n)$ through all positive integers. |
| `kernel_sums_prime_kernel` | With $n=p^k$ and kernel order $p$, length $(m+2)n-2$ suffices for zero or $m$ marks, including nonsplit extensions. |
| `exchange_growth` | A translate of the subset sums of $m$ shifts outside the $(m-1)!$-torsion contains at least $m$ elements. |
| `exchange_exponent` | The pair, triple and generator comparisons in the exchange argument imply annihilation by $b$ on the kernel and by $bn$ on the generated subgroup. |

## What remains for Wave 2

[PaperIndex.lean](UniformCount/PaperIndex.lean) records the single remaining
input `ProjectionInput`. Its field is precisely the common hypothesis of
`kernel_sums_exact_sequence_of_projection` and
`davenport_uniform_asymptotic_of_projection`. The conclusion of each has
one threshold depending only on the positive real error tolerance. In
particular it is uniform over unbounded $q$, with no coprimality condition.

For each fixed $2\le m<B$, [ProjectionCase](UniformCount/Defs.lean)
asks to exclude a specific configuration for all sufficiently large
$n=p^k$ and every $q\ge m$ with $q\ne p$. This allows other multiples
of $p$. The length is greater than $(m+2+\varepsilon)n$. Every nonempty
projected zero has more than $(1+\varepsilon/2)n$ positions. Exactly
$m-1$ marks occur, none zero. Their translation stabilizer is trivial
and every mark survives every deletion of up to $(1+\varepsilon/2)n$
positions. These properties follow from the smaller counts in
[Induction.lean](UniformCount/Induction.lean).

The outstanding work includes the small-subgroup estimates and projection
construction in [Groups](https://github.com/manthedan/lonely-runner/blob/7f55c62bd64c8ba499829fa2367e935d21c255ba/uniform-count/groups.md),
the disjoint pools and Fourier argument in [Projection](https://github.com/manthedan/lonely-runner/blob/7f55c62bd64c8ba499829fa2367e935d21c255ba/uniform-count/projection.md),
and the full-rank and planar arguments in [Limits](https://github.com/manthedan/lonely-runner/blob/7f55c62bd64c8ba499829fa2367e935d21c255ba/uniform-count/limits.md).
These use [supported cyclic selection](https://github.com/manthedan/lonely-runner/blob/7f55c62bd64c8ba499829fa2367e935d21c255ba/cyclic-selection/README.md)
and [translated planar counts](https://github.com/manthedan/lonely-runner/blob/7f55c62bd64c8ba499829fa2367e935d21c255ba/cyclic-colors/README.md).

## Proof details

* [Carry.lean](UniformCount/Carry.lean) lifts each coordinate generator.
  On a projected zero, the binomial coefficient of order $p^k$ recovers
  the corresponding carry modulo $p$. Multiplication by one linear
  factor per forbidden mark then gives Boolean cancellation in
  [PrimeKernel.lean](UniformCount/PrimeKernel.lean).
* [Marks.lean](UniformCount/Marks.lean) appends a deleted block to every
  residual witness, including the empty set. Unless the residual tuple
  already has a zero sum, including the empty set adds a distinct mark.
  This proves the induction for large $m$ without spending any surplus.
* [Transfer.lean](UniformCount/Transfer.lean) compresses disjoint blocks
  and tests their sums in a pullback extension. Every sufficiently large
  integer has a large prime-power divisor, since an integer greater than
  $D!$ has a prime-power divisor greater than $D$. This gives the passage
  to arbitrary moduli with a uniform length allowance.
* The Davenport basics, Boolean differences and prime Alon–Dubiner proof
  are adapted locally from the [rank-three development](https://github.com/manthedan/lonely-runner/tree/31be2205ece1d880a08ac7554599544f142490cd/rank-three/lean).
  This package has no build dependency on that checkout.

## Verification

Run from this directory with Lean and Mathlib v4.37.0. The manifest pins
[Mathlib](https://github.com/leanprover-community/mathlib4/commit/b19a33db3379b26e9dd8e640ee93c4f0548fca0a).

```sh
lake exe cache get
lake build
lake env lean --run CheckSignatures.lean
lake env lean CheckAxioms.lean
```

The only expected warnings are the 14 deliberate placeholders in the
Mathlib-only [Challenge.lean](Challenge.lean). The signature check loads
separate environments, checks all 14 theorem types and four definition
bodies, and rejects a solution importing the challenge. The Comparator
configuration keeps `definition_names` empty. A blind review of the final
challenge recovered the same uniform quantifiers and conditional scope.

With matching LeanExport and Nanoda executables on the path, run

```sh
lake env leanexport Solution -- $(python3 -c 'import json; print(*json.load(open("comparator.json"))["theorem_names"])') > .lake/exports.jsonl
cat > .lake/nanoda.json <<'JSON'
{
  "export_file_path": ".lake/exports.jsonl",
  "num_threads": 8,
  "stack_size_bytes": 268435456,
  "permitted_axioms": ["propext", "Quot.sound", "Classical.choice"],
  "unpermitted_axiom_hard_error": true,
  "nat_extension": true,
  "string_extension": true,
  "pp_to_stdout": true,
  "print_success_message": true
}
JSON
lake env nanoda_bin .lake/nanoda.json
```

The independent check covered 38,391 declarations with zero errors.
