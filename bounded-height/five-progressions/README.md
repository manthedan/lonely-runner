# Progression tests on every power of five

**AI-assisted computational preprint for independent review, 16 December 2026.** We give sufficient conditions in the [finite weighting problem](../README.md#a-finite-question) for bounded-height Lonely Runner. They apply at every power of five. The certificates are integer inequalities for paths of arbitrary length.

Let $`G=\mathbf Z/5^j\mathbf Z`$, $`j\ge1`$, and let $`E\subseteq G`$ be the set of available sums. A first class means a residue class modulo five. Put $`x=|E|/|G|`$. The law of parameter $`\lambda`$ puts mass $`\lambda`$ uniformly on the multiples of five and $`1-\lambda`$ uniformly on the units.

| Hypothesis | Feasible $`\lambda`$ | Proof |
| --- | ---: | --- |
| Every nonzero first class is represented and $`\lvert E\cap G^\times\rvert>(5/8)\lvert G^\times\rvert`$ | $`3/11`$ | [One configuration of units](unit-history.md) |
| Every first class is represented and $`x>17/25`$ | $`4/15`$ | [Projection criterion](transversal.md) and [path inequalities](history.md) |
| Each first class has more than $`3/5`$ of its elements in $`E`$ | $`4/15`$ | [Projection criterion](transversal.md) and [path inequalities](history.md) |

In particular, if $`x>3/5`$ and $`E`$ avoids the multiples of five, the first line applies. The [projection criterion](transversal.md) gives two further sufficient conditions below $`17/25`$. The path tests themselves only require a few short configurations, which can also be present at lower densities.

The parameters are for one set $`E`$ at a time. These theorems alone do not prove that arbitrary choices at all ranks admit a uniform average, or remove the remaining hypotheses in [the runner application](../application.md).

## Verification

Use Python 3.10 or later from this directory. The checkers use only the standard library. They need neither an optimizer nor a GPU.

```sh
python3 -IB check_transversal.py
python3 -IB check_history.py
python3 -IB check_unit_history.py
```

The first checker tests 1,007 small exponent vectors. The second checks 491,520 local inequalities for the eight progressions and verifies the required normalization, nonnegativity and monotonicity conditions in [history.gz](history.gz). The third checks 2,780 digit patterns, 46 finer tests and 61,440 local inequalities for the unit configuration in [unit-single.gz](unit-single.gz). The polynomial descent, path argument and interpretation of the tables are written proofs.

OpenAI Codex and collaborating AI agents developed the argument and integer certificates under human direction. The code is covered by the [project code license](../../LICENSE). The written mathematics is excluded from that license.
