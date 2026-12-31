# Replication sprint evidence

The [numbered proof guide](../../blueprints/replication.md) gives the main claims. The [42-runner example](Example.md) shows why the location of a missing speed can reverse the effect of tripling its replacement. The live record is [the claim graph](../../claims.jsonl). This directory keeps the evidence at integration.

## 1. What to check

From the repository root run

```sh
python3 -OB native/query_graph.py --topic OPEN_REPLICATION_LIMIT
python3 -OB native/reproduce_all.py --wave replication --timeout 300
```

For the small example alone run

```sh
cd native/replays/replication
python3 -OB -S example42.py | cmp - example42.txt
```

[reproduce.sh](reproduce.sh) checks [file hashes](manifest.sha256), checks the Python sources for inexact operations and runs [verify.py](verify.py). Two workers replay 30 jobs in separate Python processes. Each job compares its output byte for byte with its adjacent saved text. [results.txt](results.txt) lists the expected passes. The example and the other arithmetic checks use integers and rational numbers. A successful run verifies the finite calculations, including the partitions for the inequalities, and checks the declared proof dependencies. The limiting arguments still require mathematical review.

## 2. Independent review map

The papers were drafted and reviewed by AI systems. No human or formal verification is claimed. Historical statements about pending review refer to the date of a draft. The table identifies the scope accepted after review. Sections beyond that scope, including new arguments by reviewers, remain proposals unless a later review explicitly covers them.

| Subject | Argument | Independent reconstruction or objection |
|---|---|---|
| Common divisor payments | [Four-page source](references/previous/Copies.typ), [earlier interval estimate](references/earlier-divisors.md) | [Cover review `2–13](r1/audit/blueprint.md) restates the quantifiers and rederives the interval estimate. |
| Weighted payments | [Product `10a–14](r1/product/blueprint.md) | [Rounding review](r2/spread/blueprint.md) covers fixed-price rounding. The matroid argument and proposed optimal general rate lie outside this grade. |
| Windows and lifts | [W4](chair/interval/blueprint.md) and [S1](chair/interval/survival.md) | [Independent review](r3/windows/audit.md) keeps the distinct hypotheses for relative measure and existence. |
| Terminal orders and the punctured prefix | [Farey inverse](chair/farey/blueprint.md), [deficit](chair/farey/deficit.md), [allocation](chair/farey/allocation.md) | [Inverse review](r2/inverse/blueprint.md) and [allocation `1–13](r2/allocation/blueprint.md). The latter gives an additive estimate. |
| Arbitrary omissions | [U](chair/scattered/blueprint.md), [J](chair/scattered/optimum.md), [second proof](chair/scattered/recovery.md) | [Price review](r3/pricecheck/blueprint.md) covers U1–9, U11, J and corrected R. U10 needs a separate project input. |
| Finite graph and two thresholds | [X](chair/switch/blueprint.md), [Y](chair/switch/even.md), [Z](chair/switch/menu.md) | [Switch review](r3/switchcheck/blueprint.md) identifies the error term required for the low-contact comparison. |
| All heights for even omissions | [A](chair/beyond/blueprint.md), [B](chair/beyond/contacts.md), [C](chair/beyond/certificate.md) | [Even review](r4/even/blueprint.md) checks both bounded proofs, including [H](r3/switchcheck/heights.md). Both rely on corrected Z6. |
| Consecutive omissions and varying the sites | [D](chair/consecutive/blueprint.md), [F](chair/consecutive/bounds.md), [P](chair/placement/blueprint.md) | [Terminal review](r4/terminal/blueprint.md) covers D1–8, F1–3 and P1–4. This branch avoids Z6. |
| Specifying the count of insertions outside the grid | [L](chair/layers/blueprint.md), [S](chair/layers/sharp.md), [T](chair/layers/transition.md) | [Additive review](r4/additive/blueprint.md) covers L1–6, corrected S1, S2 and T1–4. T uses both stability results. |

The [first corrections](checked3/REVISIONS.md) and [closing corrections](checked4/REVISIONS.md) are applied in the reading copies. In particular, Z6 compares lengths only up to a vanishing error, A2 needs one bounded partner **at every site** for the automatic implication, and S1 excludes odd residuals by parity. The [17 finite optima](r4/additive/results.txt) exhibit both signs of the error in the additive estimate. The [terminal tests](r4/terminal/results.txt) disprove exact all-double optimization.

## 3. Questions left open

* [Free positions](chair/windowtest/limit.md) proposes a limiting price under a growth hypothesis. The [truncation argument](chair/windowtest/compact.md), [common orbit calculation](chair/windowtest/orbits.md) and [transfer inputs](chair/windowtest/sources.md) were outside the closing assignments. A useful next test compares the exact costs for multipliers 2, 3 and 4 with the finite pattern reduction, including coincident slopes.
* [Moving residues](r1/obstruction/blueprint.md), [regular incidence](r2/spread/growth.md) and [rate obstructions](r2/spread/obstructions.md) explore limits of the shared-payment argument. The unrestricted exponential rate remains open.
* The [stronger inverse](r2/inverse/rigidity.md), [small-count optimizers](r2/allocation/extensions.md), [prime cutoff](r3/pricecheck/support.md) and [larger window budgets](r3/windows/blueprint.md) are separate research drafts. The [window examples](r3/windows/examples.md) address isolated lifts.
* The [method and source notes](references/METHODS.md) explain the copying analogy. [Pezzullo, Theorem 1.1](https://hexagonmath.org/pdf/2612.11205v1#page=1) already addresses strict existence for the consecutive case in range. The claims here concern measure and stability. Nothing forces a general counterexample into the reviewed families.

## 4. Reproduction and provenance

The 31 December 2026 delivery used the same [oracle](../../oracle.py) as the sprint base `5d5344fa` and the integration base `15d383ef`. All scripts now import it from the checkout or the isolated replay. The historical two-export identity check was removed. The corresponding window log omits the old oracle digest. The canonical examples and arithmetic assertions remain. The [package manifest](manifest.json) records the files actually integrated, including corrected pages formatted for GitHub. The two [claim](delta_claims.jsonl) and [object](delta_objects.yaml) snapshots reflect the integration date.

The [opening](routes/README.md), [second](routes2/README.md), [reviewed](routes3/README.md) and [provisional](routes4/README.md) dependency checks disable named steps and follow their consequences. Their local fingerprints refer to this edition, replacing historical patch inputs with the corrected pages and reviews. They model alternate paths and shared risks beyond the single sufficient proof recorded on a card. A reachable target in a provisional model carries no assurance grade.
