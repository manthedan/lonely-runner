# Progression tests on every power of five

**AI-assisted computational preprint for independent review, 16 December 2026.** We give sufficient conditions in the [finite weighting problem](../README.md#a-finite-question) for bounded-height Lonely Runner. They apply at every power of five. The certificates are integer inequalities for paths of arbitrary length.

Let $`G=\mathbf Z/5^j\mathbf Z`$, $`j\ge1`$, and let $`E\subseteq G`$ be the set of available sums. A first class means a residue class modulo five. Put $`x=|E|/|G|`$. The law of parameter $`\lambda`$ puts mass $`\lambda`$ uniformly on the multiples of five and $`1-\lambda`$ uniformly on the units.

| Hypothesis | Feasible $`\lambda`$ | Proof |
| --- | ---: | --- |
| Every nonzero first class is represented and $`\lvert E\cap G^\times\rvert>(5/8)\lvert G^\times\rvert`$ | $`3/11`$ | [One configuration of units](unit-history.md) |
| Every first class is represented and $`x>78/125`$ | $`4/15`$ | [Nested residue grids](cells/) and [six-term test](six/) |
| Every first class is represented and $`x>16/25`$ | $`4/15`$ | [Paired progressions](pair-history.md), [profile 01331](residual-01331.md) and [profile 01223](descent/) |
| Each first class has more than $`3/5`$ of its elements in $`E`$ | $`4/15`$ | [Projection criterion](transversal.md) and [path inequalities](history.md) |

In particular, if $`x>3/5`$ and $`E`$ avoids the multiples of five, the first line applies. The [projection criterion](transversal.md) gives two further sufficient conditions below $`17/25`$. The path tests themselves only require a few short configurations, which can also be present at lower densities.

The result at $`78/125`$ sharpens the earlier threshold of $`16/25`$. If any of the eight progressions needed by the path test is absent, the omissions must concentrate in eight or nine classes modulo 25, apart from one pattern that gives a direct path test. The concentrated case admits a simultaneous lift of a six-term progression or the unit configuration. The lift gives the stronger $`3/11`$ in that case.

The proof at $`16/25`$ starts with eight possible patterns of missing sums. [Two configurations with a common point](pair-history.md) reduce the list to two. For [01331](residual-01331.md) we alternate the rounding of input and output counts. For [01223](descent/) we retain a third variable in the root-of-unity reduction, then use the carries between successive grids.

The [counting theorem](../five-counts/) handles missing first classes above $`17/25`$ and gives stronger weights for larger sets. The parameters in this note are for one set $`E`$ at a time. These theorems alone do not prove that arbitrary choices at all ranks admit a uniform average, or remove the remaining hypotheses in [the runner application](../application.md).

## Verification

Use Python 3.10 or later with its standard library and a C++ compiler from this directory. These checks require no optimizer or GPU.

```sh
python3 -IB check_transversal.py
python3 -IB check_history.py
python3 -IB check_unit_history.py
python3 -IB check_pair_history.py
python3 -IB check_01331.py --replay
```

The first checker tests 1,007 small exponent vectors. The second checks 491,520 local inequalities for the eight progressions and verifies the required normalization, nonnegativity and monotonicity conditions in [history.gz](history.gz). The third checks 2,780 digit patterns, 46 finer tests and 61,440 local inequalities for the unit configuration in [unit-single.gz](unit-single.gz). The paired test checks another 983,040 local inequalities in [pair-history.gz](pair-history.gz). The last command checks the 11 tables for [01331](residual-01331.md). Run the [two C++ checks for 01223](descent/#replay) as well. They verify the coefficient tests and exclude the remaining grid assignments. For $`78/125`$ also run the [six-term checks](six/#replay) and [two longer grid checks](cells/#replay). These include 245,760 path inequalities, 10,934,248 row arrays and 100,310,000 transversal assignments. The reduction to these checks, the path argument and the interpretation of the tables are written proofs.

OpenAI Codex and collaborating AI agents developed the argument and integer certificates under human direction. The code is covered by the [project code license](../../../../LICENSE). The written mathematics is excluded from that license.
