# How many proofs would fail together?

This follows the [public group's workflow](../references/METHODS.md) by treating a shared argument as a single possible point of failure, even if it is printed twice. [The program](check.py) checks the 24 source fingerprints, disables one or two named arguments, closes the remaining implications under all recorded proofs, and reports minimal sets of failures of size up to two. This is a test of the **declared dependencies**. It does not test a mathematical sentence for truth. Read it with [the corrections](../checked3/REVISIONS.md).

## What the substitutions mean

* The candidate about **even gaps and arbitrary Q** uses [A3–7](../chair/beyond/blueprint.md) for the unbounded reduction, and a fixed bound T result. One proof of the latter is [B](../chair/beyond/contacts.md) with [C](../chair/beyond/certificate.md). Another uses [H1–9](../r3/switchcheck/heights.md). To make this substitution, fix T first, so $`2it_i<N`$ eventually. If a fixed positive fraction of multipliers disagree with the predicted choices, either a positive fraction change in H's projection to two choices or a positive fraction of the projected choices are still wrong. In the first case discard an initial fraction of the indices and sites with tiny W, using the bounded mean of $`-\log W`$. Inequality (H) then gives a strictly positive price independent of T. In the second case [Y5](../chair/switch/even.md) gives this price on the projected choices, and H loses only a vanishing error. Thus H supplies precisely the qualitative input B1 needed by A. This substitution does not recover every numerical inequality in H or B.
* At **Q equal to one**, [the other reduction](../r3/switchcheck/arbitrary.md) also works with either fixed-bound argument for the qualitative threshold result, for the same reason. With the weaker B input, use comparison with the optimal binary rule and a gap on positive fractions, rather than the explicit H coefficient. Both reductions count nonzero residuals. Both bounded proofs need the low-range cancellation in [the corrected Z6](../checked3/REVISIONS.md), which is a comparison of lengths on different intervals. A shared error there would remove both proofs.
* [Consecutive omissions D](../chair/consecutive/blueprint.md) and the [placement comparison P](../chair/placement/blueprint.md) use neither this cancellation nor the binary thresholds. D uses the same projection A, modified in D8, and its own [F inequalities](../chair/consecutive/bounds.md). F and C share a utility for rational logarithms. The model treats the analytic inequalities as separate propositions. A defect in the utility should be tested by disabling both C and F. The [finite placement examples](../chair/placement/sources.md) survive loss of D.
* The [finite additive comparison L](../chair/layers/blueprint.md) uses X for geometry and U4–5 for costs. [The numerical transition](../chair/layers/transition.md) needs the corresponding integral result and J's arithmetic evaluation. The program uses the labels T1 and T2 for the two specializations of the additive asymptotic, and eval1 and eval2 for their conditional numerical versions. Loss of J leaves the finite minimization over prime assignments available. The prime and totient estimates are treated as common knowledge here. The price map does not model the window or abstract hypergraph questions.

## Try a failure

Run from this folder with Python 3.10+ and the relative tree intact.

~~~sh
python3 -OB -S check.py | cmp - results.txt
python3 -OB -S check.py --without B
python3 -OB -S check.py --without B --without H
python3 -OB -S check.py --without low
python3 -OB -S check.py --without A
python3 -OB -S check.py --without C --without F
(cd .. && sha256sum -c manifest.sha256)
(cd .. && sha256sum --check routes3/texts.sha256)
~~~

[Output](results.txt) includes eleven built-in checks. A plus sign inside a group of names means both must fail to remove that conclusion by that route. The labels X and U4 denote the mathematical counts themselves, regardless of how many places they are printed. The label mean denotes the shared average control of small prime densities, only where listed. This is a conservative map of the cited proof chains. Omitted alternative arguments and all other sufficient conditions for ordinary loneliness lie outside it.
