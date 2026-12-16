# Verifying the result

The main proof uses Lean v4.34.0 and Mathlib v4.34.0 at [commit `5ed2965`](https://github.com/leanprover-community/mathlib4/tree/5ed2965256430c3649e86755f9576b54eca72435). The exact revisions are recorded in [lean-toolchain](../lean-toolchain) and [lake-manifest.json](../lake-manifest.json). No Python, C++ or external arithmetic preprint is needed for this proof.

## Reproduction

Use a clean checkout with Git, Bash, and [Elan](https://github.com/leanprover/elan) on the path. From the repository root, choose one command.

```sh
bash scripts/verify.sh             # build and check all four statements and axiom lists
bash scripts/verify.sh --replay    # also replay each local module against its imports
bash scripts/verify.sh --fresh     # instead replay the whole imported environment from scratch
```

The first run needs network access for the toolchain, dependencies and Mathlib cache. The [script](../scripts/verify.sh) requests only the cache entries for the Mathlib imports used here and their dependencies. Allow several GB of storage for the toolchain and build products. Add `--skip-cache` to omit this fetch when the dependencies are ready. The script defaults to two Lean threads. On Linux x86-64 a two-thread build and replay reached about 7.2 GiB of resident memory. A one-thread build and replay took about eight minutes and reached about 3.8 GiB on the same machine with cached dependencies. The workflow uses one thread to limit peak usage. For the same setting run `LEAN_NUM_THREADS=1 bash scripts/verify.sh --replay`.

With the dependencies in place, the underlying commands are

```sh
lake build
lake env lean Verify.lean
lake env leanchecker -v LonelyRunner DoubleGap IntegerRace
```

The last command rechecks declarations in the 68 local modules against their imports. For a deeper check run `lake env leanchecker -v --fresh IntegerRace`. The [race file](../IntegerRace.lean) imports the main result, with all 68 modules reachable. The [bundled Lean checker](https://github.com/leanprover/lean4/blob/293d5d0c0c3f3dded4688b3ccd6a33939ac5102b/src/LeanChecker.lean) replays the imported environment, including the required Mathlib declarations, into a new kernel environment. This can take several minutes with little output. Both procedures use Lean's own kernel.

## What success means

[Verify.lean](../Verify.lean) repeats the four statements in terms of standard types and functions. Two use the absolute difference from the nearest integer. The race statements quantify over **every** integer translate. For the simultaneous version `R` contains all velocities and `S` is the subset isolated at the same time. All start together.

Each `#guard_msgs` block checks the output of `#print axioms`. A successful invocation of `lake env lean Verify.lean` is silent. The expected axiom list for each theorem is `[propext, Classical.choice, Quot.sound]`. The checks reject an unexpected axiom, including a proof placeholder. The [GitHub workflow](../.github/workflows/lean.yml) runs the same local module replay when Lean proof or build files change and on manual dispatch.

## Proof map

Suppose the times at which everyone clears a chosen radius have tiny positive measure. The estimates below rule this out uniformly for radii between $`0.5/n`$ and $`0.51/n`$. Dilation preserves positivity when increasing the radius by a sufficiently small step. Iterating 20,000 times gives the stated measure bound.

| Paper section | Main files | Role in the proof |
| --- | --- | --- |
| §§1–2 | [Setup](../DoubleGap/Setup.lean), [Small](../DoubleGap/Small.lean), [TwoRadius](../LonelyRunner/TwoRadius.lean) | Set up the measure estimates and exclude small populations in the contradiction. |
| §§2–4 | [Grid](../DoubleGap/Grid.lean), [Tents](../DoubleGap/Tents.lean), [Expansion](../DoubleGap/Expansion.lean), [DenseGeom](../DoubleGap/DenseGeom.lean) | Bound changes in overlap when expanding intervals of the faster runners. |
| §5 | [Audit](../DoubleGap/Audit.lean), [AuditCell](../DoubleGap/AuditCell.lean), [AuditCert](../DoubleGap/AuditCert.lean) | Extract a large subset of controlled spread and certify the scalar inequalities by subdivision. |
| §6 | [Shift](../DoubleGap/Shift.lean), [ArithDivisor](../DoubleGap/ArithDivisor.lean), [Common](../DoubleGap/Common.lean), [Normalize](../DoubleGap/Normalize.lean) | Average over prime-power translations and extract a common divisor from most speeds. |
| §§7–8 | [Moment](../DoubleGap/Moment.lean), [AuditPrimes](../DoubleGap/AuditPrimes.lean), [Large](../DoubleGap/Large.lean), [Middle](../DoubleGap/Middle.lean), [DenseParity](../DoubleGap/DenseParity.lean) | Exclude large scales by the multiplicative moment and the remaining scales by direct estimates. |
| §§1, 9 | [DoubleGap](../DoubleGap.lean), [IntegerRace](../IntegerRace.lean) | Iterate the measure gap, pass to signed velocities, and integrate the number of isolated runners. |

The kernel verifies these propositions. The exposition and historical comparisons require separate review.

## Rebuilding the paper

The [manuscript](../paper/two-percent.md) is the source for the [PDF](../paper/two-percent.pdf). [The PDF builder](../scripts/build_paper.py) uses Pandoc, Typst, the [Typst template](../paper/style.typ), a fixed timestamp and bundled fonts. The pinned Python dependencies are in the script header. With Python 3.11 and [uv](https://docs.astral.sh/uv/) installed, run

```sh
uv run --script scripts/build_paper.py --check
```

Omit `--check` to regenerate the PDF. Alternatively, install `pypandoc-binary==1.17` and `typst==0.15.2` in a virtual environment and use `python scripts/build_paper.py --check`. The byte comparison was tested on Linux x86-64. The PDF build is independent of the mathematical verification.
