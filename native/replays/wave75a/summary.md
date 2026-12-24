# Wave 75A results

**At (3,13), γ₁ lies in [32650/2901, 859/72].** The lower endpoint is from
THM_W73A_JOINT_PRICING. Decreasing coordinate 36 of the Wave 74A point
by 1/72 gives the new upper endpoint. The replay checks the additional
tight cuts through RHS six as well as both strict auxiliary budgets.

**At (4,11), any mass-ten P₂ survivor needs 27 positive coordinates.**
These are 1 through 23 except 5, 15 and 20, plus 26, 27, 29, 30, 31, 33 and 40.
Joint pricing excludes the zero faces at 21, 23 and 40 even though every
order of single-leaf deletions stalls there. The unrestricted crossing
remains open. No mass-ten P₂ point is certified.

**At C=3, limsup γ₀/N ≤ 3360235/4234464 < 746741/940992.**
Under the old upper cap on individual class means and sublinear discrepancy,
on odd sequences with φ(N)/N bounded away from zero, contacts force the exact
fine profile as a coordinatewise lower bound up to o(1). The sharp ratios
at 24 and 12 bins per N are 3360235/4234464 and 1680137/2117232 respectively.
Without those assumptions, a common triangle forces linear positive signed
interval excess over the old prices in P₁ on some residue mod 288. The
unrestricted asymptotic mass gap remains open.

Both theorems are AI-audited. Run `python3 -OB verify.py` and
`sha256sum -c manifest.sha256` in this directory.
