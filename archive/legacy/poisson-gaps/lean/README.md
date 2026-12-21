# Large gaps under Poisson pair correlations

For a strictly increasing sequence of positive reals with mean spacing one
and ordered Poisson pair correlations, let $`g_i=x_{i+1}-x_i`$. Lean proves

```math
1.52016235 < \theta \le \nu \le \limsup_{i\to\infty} g_i,
  \qquad
\theta = 47h + \sqrt{2(1-47h+Ch^2)}.
```

Here $`\nu`$ is the infimum of these gap limsups over all such sequences.
The same $`\theta`$ works for every sequence, so taking the infimum preserves
the strict improvement over $`1.52016235`$. Gaps above this cutoff have
lower frequency greater than $`8.7\cdot10^{-18}`$.

For a cyclic perfect difference set of size $`k\ge100000`$ modulo
$`k^2-k+1`$, some consecutive step $`d`$ satisfies
$`250000d>380037k`$, or equivalently **$`d>1.520148k`$**.

[Challenge.lean](Challenge.lean) gives the statements using Mathlib alone.
[Solution.lean](Solution.lean) proves all fourteen results. The package
includes the complete integer certificate.

## Definitions and conventions

* `UnitSpacing x` means that every term is positive, $`x`$ is strictly
  increasing and $`x(i)/(i+1)\to1`$. Lean indexes the first point by zero.
  `gap x i` is $`x(i+1)-x(i)`$.
* `pairRate x S n` counts ordered pairs $`i,j<n`$ with $`i\ne j`$ and
  $`x(j)-x(i)\in S`$, divided by $`n`$. `PoissonPairs x` says this rate tends
  to $`b-a`$ for every $`(a,b]`$ with $`a\le b`$. The interval can be signed
  or touch zero. Arbitrarily small nonzero differences count.
* `nu` takes the infimum described above. Each limsup is the limit of
  suprema over successive tails of the gap sequence. Extended reals allow
  unbounded gaps.
* `meshWidth` is $`h=30403247/2500000000`$, so $`125h=1.52016235`$ exactly.
  `gain` is $`C`$, the negative integral of the interpolated kernel on
  $`[0,47]`$ in mesh units. `threshold` is the radical $`\theta`$ above.

```math
C = \frac{4896826549288930661258554473371211114091453407}
{33709591772181140349752654465382941414391808}.
```

The following statistics use the first $`n`$ gaps and divide by the number
of points, $`n+1`$. Strict cutoffs exclude equality.

| Definition | Numerator |
| --- | --- |
| `longMass x G n` | Sum of $`g_i-1/2`$ over $`g_i>G`$ |
| `tail x T n` | Sum of $`\max(g_i-T,0)`$ over all gaps |
| `frequency x G n` | Number of gaps with $`g_i>G`$ |

`PerfectDifferences A` means every nonzero residue occurs exactly once as
$`b-a`$ for an ordered pair in $`A^2`$. In `CyclicGap A a d`, the start $`a`$
and end $`a+d`$ belong to $`A`$, and none of $`a+1,\ldots,a+d-1`$ do. The
integer step is positive and at most the modulus. Addition wraps around.

## Theorems in `PoissonGaps`

For any cell width $`w`$ with $`47w\ge1/2`$ and cutoff $`G\ge125w`$, write

```math
M(w,G)=1-47w-\tfrac12(G-47w)^2+Cw^2.
```

| Declaration | Conclusion |
| --- | --- |
| `poisson_gap` | Each gap limsup is at least $`\theta`$ |
| `threshold_numeric` | $`1.52016235<\theta`$ |
| `poisson_gap_numeric` | Each gap limsup exceeds $`1.52016235`$ |
| `nu_numeric` | $`\nu>1.52016235`$ |
| `arbitrarily_late` | For every $`G<\theta`$ and index $`N`$, some $`i\ge N`$ has $`g_i>G`$ |
| `long_gap_mass` | Lower limiting mass is at least $`M(w,G)`$ |
| `mass_at_151` | At $`G=1.51`$ the lower limiting mass exceeds $`0.0095`$ |
| `mass_at_152016235` | At $`G=1.52016235`$ it exceeds $`5.9\cdot10^{-9}`$ |
| `cs_tail` | Upper limiting tail is at most $`1/(1+T)`$ for every $`T>0`$ |
| `frequency_bound` | Lower frequency is at least $`(M(w,G)-1/(1+T))/(T-1/2)`$ for $`T>1/2`$ |
| `frequency_at_151` | Lower frequency above $`1.51`$ exceeds $`1/45000`$ |
| `positive_frequency` | Lower frequency above $`1.52016235`$ exceeds $`87/10^{19}`$ |
| `perfect_difference_gap` | Some cyclic step exceeds $`1.520148k`$ for $`k\ge100000`$ |
| `interval_conventions` | The pair law is equivalent to convergence on every set between $`(a,b)`$ and $`[a,b]`$, including singletons |

## How the proof works

**Kernel.** [Knots](PoissonGaps/Knots.lean) checks all autocorrelations
of the 189 integer heights. With $`D`$ the denominator and the heights
extended by zero, the value at $`j`$ is $`K(j)=\sum_i a_i a_{i+j}/D`$.
[Kernel](PoissonGaps/Kernel.lean) integrates products of translated unit
boxes. This gives linear interpolation and a nonnegative marked quadratic
form by integrating a square. [Certificate](PoissonGaps/Certificate.lean)
checks the integer inequalities, including all $`79\cdot48`$ vertices of
the two-gap comparison. [Spare](PoissonGaps/Spare.lean) interpolates on
triangles and uses the smaller one-sided value at the jump.

**Finite lists.** In mesh units the test equals $`K(t)`$ through 47,
$`t-47`$ through $`L\ge125`$, and zero afterwards. For
$`e(g)=\delta+\max(13-g,0)/2`$ and $`\delta=(34-K(0))/2`$,
[Selection](PoissonGaps/Selection.lean) selects gaps at most 13 and both
members of each neighboring pair with sum at most
$`47-\max(e(a),e(g))`$. Mark the endpoints of these gaps.

[Missing](PoissonGaps/Missing.lean) bounds the cost of a pair with an
unmarked endpoint. [Charges](PoissonGaps/Charges.lean) assigns at most
one charge per gap side. [Transfer](PoissonGaps/Transfer.lean) splits
each long marked adjacency between its two neighboring pairs.
[Blocks](PoissonGaps/Blocks.lean) partitions the selected gaps into
singles, pairs and triples, including the possible interior charge on a
short gap. [Finite](PoissonGaps/Finite.lean) sums the inequalities. The
sum of the test over forward pairs dominates the sum of $`g_i-47`$ over
gaps at most $`L`$.

**Limit.** [Scale](PoissonGaps/Scale.lean) returns to physical lengths.
[Ramps](PoissonGaps/Ramps.lean) and [Integration](PoissonGaps/Integration.lean)
integrate the cumulative pair counts against the slopes, adding the jump
at $`G`$. [Limits](PoissonGaps/Limits.lean) obtains the mass bound by
dominated convergence. Centering at $`1/2`$ instead of $`47w`$ only increases
the long-gap contribution. [Threshold](PoissonGaps/Threshold.lean) varies
$`G`$ up to the positive root. [Cover](PoissonGaps/Cover.lean) proves the
Cauchy–Schwarz tail bound. [Frequency](PoissonGaps/Frequency.lean)
converts it into a frequency bound, used at $`T=210`$ and $`T=340000000`$.

**Circle.** [Residues](PoissonGaps/Residues.lean) sorts least representatives.
[Period](PoissonGaps/Period.lean) repeats a list on the line.
[Cyclic](PoissonGaps/Cyclic.lean) scales steps by $`1/k`$, so perfect
differences give one copy of each grid distance below the circumference.
With $`G=1.520148`$ and $`w=G/125`$, [Grid](PoissonGaps/Grid.lean) uses
$`r=ku-\lfloor ku\rfloor`$ to compute the integrated grid count exactly,

```math
\int_0^u\lfloor kt\rfloor\,dt
  =\frac{ku^2}{2}-\frac{u}{2}+\frac{r(1-r)}{2k}.
```

The remainder lies in $`[0,1/800000]`$ for $`k\ge100000`$. Summing the
segment errors costs at most $`71/800000`$ before division by $`k`$.
Keeping the linear endpoint correction leaves a strictly positive margin
even at $`k=100000`$.

## Verification

The [toolchain](lean-toolchain) and [manifest](lake-manifest.json) pin
Lean v4.37.0 and [Mathlib v4.37.0 at b19a33db3379b26e9dd8e640ee93c4f0548fca0a](https://github.com/leanprover-community/mathlib4/commit/b19a33db3379b26e9dd8e640ee93c4f0548fca0a).
With Python 3.10+, PyYAML, jsonschema, LeanExport and Nanoda available,
run these commands from this directory.

```sh
lake exe cache get
lake build
python3 -IB certificate.py
python3 verify.py
```

The only expected build warnings are the fourteen deliberate theorem
placeholders in the challenge. [certificate.py](certificate.py) independently
recomputes the integer correlations and rational margins with the Python
standard library. Lean checks the certificate internally.

[verify.py](verify.py) validates [formalization.yaml](formalization.yaml)
against the [official v0.4 schema](https://raw.githubusercontent.com/mathlib-initiative/formalization.yaml/main/schema/v0.4.schema.json)
and accepts a local schema file as an optional argument.

* [CheckStatements.lean](CheckStatements.lean) tests the challenge in a
  fresh directory with its dependencies alone. It checks all statements
  and exercises strict cutoffs, tiny differences, diagonal exclusion and
  cyclic wraparound.
* [CheckSignatures.lean](CheckSignatures.lean) loads separate environments,
  rejects a solution importing the challenge and compares universe
  parameters, all fourteen elaborated theorem types and all thirteen shared
  definition bodies by exact expression equality.
* [CheckAxioms.lean](CheckAxioms.lean) reports the transitive axioms.
  Each export must use exactly `propext`, `Classical.choice` and `Quot.sound`.
* Nanoda checks the proof closure of all exports and then a larger set
  including supporting theorems and generated equation lemmas.

Run `lake comparator` separately from a fresh checkout on a Linux host with
Bubblewrap support. [comparator.json](comparator.json) checks the fourteen
theorem targets with `"definition_names": []` and `"enable_nanoda": true`.
The separate signature audit checks definition bodies. On the verification
host Bubblewrap reported `setting up uid map: Permission denied`.
The local Comparator run used `lake comparator --inadvisably-no-sandbox`
with cached dependencies and a fresh project build. This disables process
isolation. The isolated statement audit ran separately.

## Sources and license

The selected-block argument and integer data come from sections 2–3 of
*A lower bound above 1.52016235 and a test for excess at critical height*.
The [earlier kernel](../lower.md) and [cyclic application](../applications.md)
describe the preceding bounds. [Altman and Chase](https://arxiv.org/abs/2210.17466)
provide background on the gap problem. The audit scripts and Lake configuration
adapt the [two-groups tooling](https://github.com/manthedan/lonely-runner/tree/3dd6930914d905f034d01e70746031659ac1d16f/two-groups/lean).

The [MIT license](LICENSE) covers this directory, including the Lean code,
documentation, scripts and configuration.
