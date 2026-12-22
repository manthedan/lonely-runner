# Wave 51 · Dependency integrity and a mean clearance below 32/99

Base commit `1b7a178d`. For a finite set $`V`$ of $`k`$ distinct positive integers put $`f_V(t)=\min_{v\in V}\|vt\|`$ and $`\bar L(V)=\int_0^1 f_V(t)\,dt`$. Part A gives an exact counterexample. Part B records repairs to the claim graph and makes no mathematical claim.

## A. The value 32/99 is not the infimum

`OPEN_W22B_MEAN_WINDOW` asked whether $`\inf_V k\bar L(V)=32/99`$ over $`k\ge2`$. The value $`32/99`$ belongs to $`\{1,3,4,5,7\}`$, the smallest found in Wave 22B. Let

```math
V=\{1,6,7,10,11,13,16,17,19,23,27,29\},\qquad k=12.
```

1. **Step 1 [breakpoints].** On $`[0,1]`$ each $`\|vt\|`$ is linear between consecutive points of $`\frac1{2v}\mathbb Z`$. If $`\|ut\|=\|vt\|`$ then $`(u-v)t\in\mathbb Z`$ or $`(u+v)t\in\mathbb Z`$. Let $`B`$ be the set of $`t`$ with $`2vt`$, $`(u-v)t`$ or $`(u+v)t`$ integral for some $`v\in V`$ or some $`u\ne v`$ in $`V`$.
2. **Step 2 [uses 1].** Between consecutive points of $`B`$ every $`\|vt\|`$ is linear and no two of them cross. So one speed attains the minimum on the whole cell and $`f_V`$ is linear there. The trapezoid rule on $`B`$ is exact.
3. **Step 3 [uses 2].** By $`f_V(t)=f_V(1-t)`$ it suffices to sum over $`[0,1/2]`$, where $`B`$ has 356 points. Exact rational arithmetic gives

```math
12\,\bar L(V)=\frac{6409391227}{19884636200}=\frac{32}{99}-\frac{161693357}{178961725800}<\frac{32}{99}.
```

4. **Step 4 [second method].** `verify.py` also builds the graph of $`f_V`$ by adding one speed at a time and solving for each crossing inside a cell. It never uses the set $`B`$. The two integrals agree.
5. **Step 5 [conclusion].** The statement $`\inf_V k\bar L(V)=32/99`$ over $`k\ge2`$ is false (`FALSE_W51_MEAN_32_99`, witness `EX_W51_MEAN_BELOW_32_99`).

**Consequences.** The upper end in `OPEN_W22B_MEAN_WINDOW` drops to $`6409391227/19884636200\approx0.32233`$. The route $`L\ge2\bar L`$ of `THM_W22B_PAR_GE_2` can give at most $`L(V)\ge\frac{6409391227}{9942318100}\cdot\frac1k`$, with constant about $`0.64466`$. This is still above $`0.5355`$, so the route is not capped below the wall.

**What stays open.** The value is above $`0.26775`$, so `OPEN_W22B_MEAN_FLOOR` is untouched. The set came from a search. Its minimality among 12-sets was not checked, and no lower bound improves here.

**Checks on known values.** Both methods agree with the closed sum of `THM_W22B_FAREY_MEAN` on $`\{1,\dots,k\}`$ for $`k\le12`$.

| Set | $`k`$ | $`k\bar L`$ | Position |
|---|---:|---|---|
| $`\{1,2,3,4,5\}`$ | 5 | $`185/504\approx0.36706`$ | above $`32/99`$ |
| $`\{1,3,4,5,7\}`$ | 5 | $`32/99\approx0.32323`$ | old record |
| $`\{1,5,6,7,8,11,13,19\}`$ | 8 | $`337642/1044225\approx0.32334`$ | above $`32/99`$ |
| $`V`$ | 12 | $`6409391227/19884636200\approx0.32233`$ | below $`32/99`$ |

Replacing the speed 29 by 30 raises $`k\bar L`$ above $`32/99`$. Also $`L(V)=4/43`$, attained at $`t=11/43`$.

## B. Repairs to the claim graph

**Restored dependencies.** Each edge below was stated in the card source or in the audit of that card, but missing from `depends_on`.

| Card | Added | Evidence |
|---|---|---|
| `THM_POLYNOMIAL_HEIGHT_MAJORITY` | `THM_SHORT_SPAN_INPUT`, `THM_TORUS_THIN`, `THM_DISPLACEMENT` | card source, [Wave 38B](../wave38b/blueprint.md) Step 12 |
| `THM_POLYNOMIAL_HEIGHT_MAJORITY` | `THM_TORUS_COMMON`, `THM_CUBIC_CONDITIONING` | Wave 38B Step 12 |
| `INPUT_RAY_MARKS` | `INPUT_AFFINE_COLORS` | [Wave 40B](../wave40b/blueprint.md) §2 Step 1, which left it out on purpose |
| `THM_RECORD_MASS` | `THM_FIRST_HEIGHT_MASS` | card source |
| `THM_CODIMENSION_THREE` | `THM_CONTACT_COMPRESSION` | card source |
| `THM_CODIMENSION_SPECTRUM` | `THM_RECORD_HEIGHT` | card source |
| `THM_W22A_PSI_SURVIVOR` | `THM_W19A_AFFINE_COUNT` | card conclusion, part (ii) |

Only the first two rows change a computed tier. `THM_POLYNOMIAL_HEIGHT_MAJORITY` and 20 of its descendants become conditional, because four of its five inputs are unaudited drafts. This is a statement about the audit record. No error was found in any of these proofs.

| Summary | Before | After |
|---|---:|---:|
| unconditional | 702 | 682 |
| conditional | 97 | 117 |
| conditional with an audited card | 54 | 75 |
| invalid | 0 | 0 |

The restored edges move 21 cards to conditional. The status change of `INPUT_SZEMEREDI` moves one card back. `THM_PRIME_DILATIONS` and `THM_RATIONAL_DILATIONS` stay conditional through `INPUT_TWELVE_SPEEDS`.

**Source check.** `query_graph.py` now fails when a card source says the proof uses another card that `depends_on` omits. It reads only the `source` field, so it would not have found the Wave 40B omission.

**External inputs.** `LITERATURE` is for published theorems from outside the project. `INPUT_SZEMEREDI` is the only card that has it. `INPUT_TWELVE_SPEEDS` cites a preprint and stays `PROVED_UNAUDITED`.

**Verifier check.** `check_verifier_ast.py` now rejects integer division and inexact `math` functions, and scans every replay script. No existing script breaks the new rules. Its `LEGACY` table lists older files with assertions or float literals. Two of them, in [Wave 10A](../wave10a/reproduce.sh), run with `-O`, which removes their 156 assertions. Both pass when run without it.
