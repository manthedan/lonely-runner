# Large gaps under Poisson pair correlations

For every strictly increasing sequence of positive reals with mean spacing
one and ordered Poisson pair correlations, Lean proves

```math
1.51004 < \frac12+\sqrt{1+\frac{2023}{100224}}
\ \le\ \limsup_{i\to\infty}(x_{i+1}-x_i).
```

This improves the $3/2+10^{-9}$ bound of
[Altman and Chase](https://arxiv.org/abs/2210.17466).
Gaps above $1.51$ also have lower frequency greater than $4\cdot10^{-10}$.
For a cyclic perfect difference set of size $k\ge100000$ in
$\mathbb Z/(k^2-k+1)$, some cyclic gap exceeds $1.51k$.

The nine unconditional results in [Solution.lean](Solution.lean) formalize
[the lower bound](https://github.com/manthedan/lonely-runner/blob/e4b151d79e15347245a821ada9ef32e9377e03df/poisson-gaps/lower.md)
and [the cyclic application](https://github.com/manthedan/lonely-runner/blob/e4b151d79e15347245a821ada9ef32e9377e03df/poisson-gaps/applications.md).
The analytic results apply to each sequence individually. They require no
existence or computability result about an optimum.

## Reading the statements

`UnitSpacing x` means that every term is positive, the sequence is
strictly increasing and $x_n/n\to1$ in one-based notation. Lean counts from
zero, so it writes $x(i)/(i+1)\to1$. The gap `gap x i` is $x(i+1)-x(i)$.
The limsup is the limit of the suprema of all tails of this gap sequence.
It lives in the extended reals to allow $+\infty$. The radical in the
display is `threshold`.

For a set $S$ of real numbers, `pairRate x S n` counts the ordered pairs
$i,j<n$ with $i\ne j$ and $x(j)-x(i)\in S$, divided by $n$.
`PoissonPairs x` requires this rate to tend to $b-a$ on every $(a,b]$ with
$a\le b$. The equivalent version in `interval_conventions` allows any set
between $(a,b)$ and $[a,b]$. This includes either choice at each endpoint,
signed intervals, singletons and intervals starting at zero. Arbitrarily
short positive differences count.

The following quantities use the first $n$ gaps, hence $n+1$ points.
Each sum is divided by $n+1$. Write $g_i=x(i+1)-x(i)$.

* `longMass x G n` sums $g_i-1/2$ over the gaps strictly above $G$.
* `tail x T n` sums the excess $\max(g_i-T,0)$ over all gaps.
* `frequency x G n` counts gaps strictly above $G$.

A cyclic perfect difference set is a set $A$ of $k$ residues modulo
$v=k^2-k+1$ such that every nonzero residue occurs exactly once as $b-a$
for an ordered pair in $A^2$ (`PerfectDifferences A`). A cyclic gap
`CyclicGap A a d` starts at $a\in A$, ends at $a+d\in A$ and has no
point of $A$ at steps $1,\ldots,d-1$. The step $d$ is a positive integer
at most $v$. All additions of steps to residues wrap modulo $v$.

## Theorems in `PoissonGaps`

| Declaration | Conclusion |
| --- | --- |
| `poisson_gap` | Gap limsup at least the exact threshold |
| `threshold_numeric` | Threshold strictly above $151004/100000$ |
| `arbitrarily_late` | For any smaller cutoff and any starting index, some later or current gap exceeds the cutoff |
| `long_gap_mass` | For $G\ge3/2$, lower limiting mass at least $1/2-(G-1/2)^2/2+2023/(48\cdot4176)$ |
| `mass_at_151` | Lower limiting mass above $1/25000$ at $G=1.51$ |
| `cs_tail` | Upper limiting excess at most $1/(1+T)$ for every $T>0$ |
| `positive_frequency` | At $G=1.51$, lower frequency exceeds $(1/25000-1/50001)/(50000-1/2)>4\cdot10^{-10}$ |
| `perfect_difference_gap` | A cyclic step $d$ with $100d>151k$ for $k\ge100000$ |
| `interval_conventions` | Half-open and arbitrary bounded interval laws are equivalent |

## Proof guide

1. [Knots](PoissonGaps/Knots.lean) checks all autocorrelation values of
   the 36 integer heights by kernel reduction. [Kernel](PoissonGaps/Kernel.lean)
   integrates products of translated unit boxes and proves linear
   interpolation. The resulting even kernel has $K(0)=573$, $K(1/2)=0$
   and $\int_0^{1/2} K=-2023/48$. [Bounds](PoissonGaps/Bounds.lean)
   integrates a square to prove positivity on any marked subset.
2. [Charges](PoissonGaps/Charges.lean) marks both ends of every gap
   $g\le7/24$. Each such gap can pay for at most one missing pair in
   each orientation. The linear allowance $(4176(1/2-g)-866)/2$ per
   orientation leaves $573+293$ for diagonal and adjacent terms.
   [Finite](PoissonGaps/Finite.lean) adds these inequalities to prove (3).
3. [Ramps](PoissonGaps/Ramps.lean) writes the test as a sum of integrated
   steps and one jump. [Integration](PoissonGaps/Integration.lean) and
   [Limits](PoissonGaps/Limits.lean) apply dominated convergence to the
   finite counting functions, bounded on each interval by the right endpoint
   count. [Threshold](PoissonGaps/Threshold.lean) varies $G$ below the root.
4. [Cover](PoissonGaps/Cover.lean) clips each length-$T$ interval at the
   next start to compute covered length. The quadratic Cauchy–Schwarz
   inequality with multiplier $1+T$ gives the tail bound.
   [Frequency](PoissonGaps/Frequency.lean) takes $T=50000$.
5. [Period](PoissonGaps/Period.lean) repeats a list on the line.
   [Grid](PoissonGaps/Grid.lean) bounds the grid count error by one
   and sums the resulting variation costs. [Cyclic](PoissonGaps/Cyclic.lean)
   applies the bound to a periodic lift. [Residues](PoissonGaps/Residues.lean)
   constructs that lift by sorting least representatives of a finite set.

## Verification

Use Lean and Mathlib v4.37.0. The [manifest](lake-manifest.json) pins
[Mathlib at b19a33db3379b26e9dd8e640ee93c4f0548fca0a](https://github.com/leanprover-community/mathlib4/commit/b19a33db3379b26e9dd8e640ee93c4f0548fca0a).
With Python 3.10+, PyYAML, jsonschema, LeanExport and Nanoda available,
run the following from this directory.

```sh
lake exe cache get
lake build
python3 verify.py
```

The only expected warnings are nine deliberate theorem placeholders in
[Challenge.lean](Challenge.lean). The challenge imports only Mathlib.
[verify.py](verify.py) validates [formalization.yaml](formalization.yaml)
against the [official v0.4 schema](https://raw.githubusercontent.com/mathlib-initiative/formalization.yaml/main/schema/v0.4.schema.json)
and accepts a local schema file as an optional argument. It also runs these checks.

* [CheckStatements.lean](CheckStatements.lean) tests the statements in
  a fresh directory with only the challenge and its dependencies. Examples
  exercise tiny differences, the diagonal exclusion, strict cutoffs and wraparound.
* [CheckSignatures.lean](CheckSignatures.lean) loads separate environments
  and compares universe parameters, all nine elaborated theorem types and
  all ten definition bodies by exact expression equality. It rejects a
  solution importing the challenge.
* [CheckAxioms.lean](CheckAxioms.lean) prints the transitive axioms of each
  export. The script requires exactly `propext`, `Classical.choice` and `Quot.sound`.
* Nanoda checks the proof closure of the nine exports and then repeats the
  check with public supporting theorems and generated equation lemmas added.

Run `lake comparator` separately in a fresh checkout on a Linux host with
Bubblewrap support. [comparator.json](comparator.json) compares the nine
exported theorems with `definition_names: []` and `enable_nanoda: true`.
Definition-body comparison belongs to the separate signature check.

The proofs were written from Mathlib. The Lake configuration and audit
tools adapt the [two-groups verification tooling](https://github.com/manthedan/lonely-runner/tree/3dd6930914d905f034d01e70746031659ac1d16f/two-groups/lean).

## License

The [MIT license](LICENSE) covers both the checked-in Lean code and the
checked-in documentation in this directory, including this README, as well
as the scripts and configuration. Separately hosted manuscripts carry
their own terms.
