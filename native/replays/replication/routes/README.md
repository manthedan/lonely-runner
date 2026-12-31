# If one proof breaks, which results can we still use?

This small checker is an independent illustration of a [workflow from the group project](../references/METHODS.md). It models the opening wave only. It does not change project records. Run in this folder.

~~~sh
python3 -OB -S check.py | cmp - results.txt
python3 -OB -S check.py --without A6_8
python3 -OB -S check.py --without W4
python3 -OB -S check.py --without W4 --without S1
(cd .. && sha256sum -c manifest.sha256)
~~~

Every row in [the input](opening.json) has a proof name, the conclusion it supports and a list of prerequisites. Multiple rows can support the same conclusion. Starting with nothing, repeatedly add conclusions with at least one permitted proof whose prerequisites are already reached. This is the least fixed point. No cycle can start itself. A prerequisite-free row means **assume this argument and its stated outside inputs for this rehearsal**. It does not mean that we proved or checked it. Fingerprints cover 11 mathematical source files. Tags refer to numbered sections in those files. This is a coarse map, with bundled steps and conservative dependencies. It never upgrades mathematical status.

* [W4](../chair/interval/blueprint.md) controls the fraction of lifts under a particular conditioning. [S1](../chair/interval/survival.md) reaches a larger range for existence in short windows. Both give strict existence when $`s\le1/N`$ within W3's smaller budgets and the fixed positive fraction of good base times required in W5. Removing either proof separately leaves this last conclusion. Losing both leaves it unsupported by the listed routes.
* [A6–8](../chair/farey/blueprint.md) control off-center contacts and repeated orders. Removing them drops the new allocation result. The [original central approximation](../r1/audit/blueprint.md) still has a separate proof under its original small budget. Its extension to every sublinear budget, labeled strong_h3, stays rejected. The [new calculation](../chair/farey/allocation.md) includes an extra term, so it is a different conclusion.
* [Divisor interval D1](../chair/interval/multiples.md) supplies lower constructions at a sharp exponent. [Missing order D2–4](../chair/farey/deficit.md) is a different argument. The latter is conservatively routed through the prefix inverse because the large m proof as written invokes A11. The small m bound is direct. A6–8 include all the earlier Farey geometry they use.
* The [translated tests](../r1/obstruction/blueprint.md) invalidate the necessity of the original price with repeated orders at rank two. They still permit a subdivided version under its own hypotheses. The [product draft](../r1/product/blueprint.md) has branches for matroids and graphs with separate inputs. The graph branch assumes its cited independent-set inequality. The displayed graph and matroid targets mean the proposed limiting prices, including the step relating integral and fractional prices.

Run names are mnemonic and do not override the formulas in the texts. The nine automated removal exercises test bookkeeping only. No route in this opening map reaches ordinary Lonely Runner for arbitrary speed lists.
