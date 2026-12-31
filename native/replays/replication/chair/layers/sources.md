# What the additive formula uses

* [L1–6](blueprint.md) uses [X2](../switch/blueprint.md) and [U3–5](../scattered/blueprint.md). The older [scaled replacement proof](https://github.com/manthedan/lonely-runner/blob/5d5344fa8a36202d880a752c02ae01cbb322809e/archive/legacy/bounded-height/replacement.md) already separates small nonzero residuals. The key extra operation is to preserve the assigned obstruction at every unchanged site in both directions of the comparison. Only changed rows incur a new error. There is no appeal to independence between sites.
* [S1–2](sharp.md) uses the same interval arithmetic, the mean density argument [A4](../beyond/blueprint.md) for the growing examples, and a separate finite sufficient condition. The finite certificate applies to integral replacements. The sign and the size of the error in a specific race require the true contacts.
* [T1–4](transition.md) uses the integral optimization in [A](../beyond/blueprint.md) and [D](../consecutive/blueprint.md). Its arithmetic evaluation uses [J](../scattered/optimum.md) with the changes in T3–4. See [Pricecheck](../../r3/pricecheck/blueprint.md) for J in its original domain. K7 and V8 are not used. The transition combines two leading prices when neither can be thrown away. The asymptotic prime list is conditional on the growth of k relative to the triple logarithm and on the stated scale. See [the arithmetic source ledger](../scattered/sources.md) and [prior progression results](../beyond/sources.md).

## Replay

Use Python 3.10+ from this folder. [verify.py](verify.py) imports the common lift check under the neighboring beyond directory. The [results](results.txt) record 585 and 288 directed comparisons, 450 full oracle calls and checks of the local sufficient criterion for four sizes. Both signs occur in the raw list comparisons. These directed tests do not compute an infimum over unbounded integers. S1 gives the separate proof in its domain.

~~~sh
python3 -OB ../../../../check_verifier_ast.py --strict *.py
python3 -OB -S verify.py | cmp - results.txt
(cd ../.. && sha256sum -c manifest.sha256)
~~~
