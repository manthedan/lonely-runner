# A documented second proof changes what fails together

The [opening exercise](../routes/README.md) lost five important conclusions when the original geometric count was removed. The [new inverse residue proof](../chair/scattered/recovery.md) makes this a real example of the [group repository's proof-management idea](../references/METHODS.md). It gives a second calculation of the prefix law and the punctured allocation via arbitrary deletions. We record the shared inputs explicitly. This is a hypothesis test on logical bookkeeping. It has no authority to promote a result.

Run from this folder with Python 3.10 or later.

~~~sh
python3 -OB -S check.py | cmp - results.txt
python3 -OB -S check.py --without A6_8
python3 -OB -S check.py --without A6_8 --without U2_5
python3 -OB -S check.py --without residues
python3 -OB -S check.py --without X
(cd .. && sha256sum -c manifest.sha256)
(cd .. && sha256sum --check routes2/texts.sha256)
~~~

The [program](check.py) imports the existing least-fixed-point solver, retains the frozen opening map, checks 27 source fingerprints and runs ten failure scenarios. The last two lines for each scenario report recovery relative to the first wave and losses in the expanded map. Blank lists mean none. It makes these distinctions.

* A6_8 disables only that implementation, retaining its underlying nonzero-residue argument. U2_5 remains available, with R1 and R2_3 giving the separate proof. The prefix law, its inverse, the count lower bound, the allocation and the limiting optimum still follow under the remaining assumptions. No alternative proof of every auxiliary proposition in the original file is presumed.
* Removing the shared estimate called residues loses both approaches. The proof is repeated in U4, but a flaw in the underlying estimate would carry over. Removing harmony, the shared harmonic averaging estimate, preserves the finite additive allocation. The new X uses a different local exact identity and has no such prerequisite.
* J and K are [the usual price](../chair/scattered/optimum.md) and [the finite transition](../chair/scattered/transition.md). V refers to [the rare-regime bound V1–6](../chair/scattered/rare.md), using the definitions and elementary prime count reprinted in K3. Disabling K means losing its variational theorem alone. V7 requires both. The [graph argument X](../chair/switch/blueprint.md), [two thresholds Y](../chair/switch/even.md) and [larger set of choices Z](../chair/switch/menu.md) form an independent chain. No model here yields unrestricted Lonely Runner.
* Rejections include exact finite greedy optimality at [allocation §22](../r2/allocation/extensions.md), pointwise fixed prime support at V8, omission of the common divisor at X5 and replacing every exact minimizing choice by a binary one at Z8. These are specific false statements. Their weaker hypotheses and leading-order versions have separate outcomes.

The map treats each surviving proof and any named outside facts as assumed, as in the original exercise. It models the main implications only, including conservative dependencies of B8. The delivery should preserve the relative paths in both maps.
