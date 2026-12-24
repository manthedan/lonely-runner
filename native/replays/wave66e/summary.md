# Wave 66E results

All three theorems are **AUDITED**.

**Half shifts.** THM_W66E_DYADIC_DEFECT proves the following sufficient conditions. Divide by the common gcd before applying the table. The divisibility test concerns only the runners that start at zero.

| Speeds | Prescribed half starts | No zero-start speed divisible by |
|---|---|---|
| 7 | 2 | 64 |
| 8 | 0 or 1 | 32 |
| 8 | 2 | 8 |
| 9 or 10 | 1 | 8 |

The proof reduces unbounded heights to the first departure from a proportional residue pattern. A cyclic gap test can discard one stationary row even with unknown phase. Step 9 gives real-start corollaries. The separate exact screen found no failures among 92,660 singleton and 398,065 pair tests, including smooth and even-grid replacement families through 20 speeds. The universal questions remain open. OPEN_W66E_DEEP_DEFECT isolates the next two cases.

**Case 1.** THM_W66E_ORBIT_TEST excludes both mass-223/224 parity profiles at height 9/4 on a common open family of translated orbits. At orders 2, 3, 4, 5, 6, 8 and 12 the total hit count exceeds the order while the same time is uncovered. Exact fixed-center collisions alone allow both profiles. The full pointwise digit test regroups ordinary strict frames, so this does not settle general Case 1. Earlier frame tests had already excluded the individual masks.

**Shifted separation.** THM_W66E_PACKET_DEFECT uses the threshold-96 replacement data of Wave 52B to produce a shifted cover below height 2. Resetting the phases exposes a positive measure of whole order-120 orbits above the LRC threshold. Even reaching that threshold from above requires defect proportional to the number of speeds in this family.

Run `python3 -OB verify.py` and `sha256sum -c manifest.sha256` in this directory. The verifier is standalone. It replays the finite certificates, while the reductions to finite tests and the limiting estimates are in the numbered proof.
