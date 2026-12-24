# Wave 72A results

**At C=3, limsup γ₀/N ≤ 743/936 < 773/972.** The cover uses 18 bins, residues modulo 12
and the congruence of 3N on two exceptional Farey lines. The odd and even bounds hold
without a totient hypothesis.

The lower bounds use interval sums of the clipped weights relative to their class means.
Step 9 defines the maximum discrepancy Δ. The conclusions below require Δ=o(N), which
allows linear absolute deviations from the Wave 71A profiles. For example, bin profiles
with arbitrary period 12M work when gcd(M,6N)=1 and M≤N^(1−ε) for fixed ε>0.

| Regime | Sharp rank-zero ratio under Δ=o(N) | Rank-one liminf under Δ=o(N) |
|---|---:|---:|
| φ(N)/N → 0 | 253/324 | 1015/1296 |
| Totient ratio bounded below, N odd | 743/936 | 5923/7452 |
| Same, N≡0 mod 4 | 257/324 | 8753/11016 |
| Same, N≡2 mod 4 | 257/324 | 515/648 |

Thus any rank-one sequence with mass γ₀+o(N) must have Δ=Ω(N). The unrestricted gap remains open.

## Finite certificates

At C=3 the new lower bound is **γ₁(13) ≥ 40370/3587 > 45/4**. The audited
BARRIER_W68A_RANK_ONE supplies the upper bound 12. The exact value remains open.

| C | N | γ₂ at least | Threshold N−1 |
|---|---:|---:|---:|
| 4 | 11 | 10 | 10 |
| 4 | 12 | 3093/293 | 11 |
| 3 | 14 | 12428/969 | 13 |
| 3 | 15 | 1825/136 | 14 |

At (4,11) a survivor must have mass one on {11,22,33} and nine on the complement.
The verifier also gives a barrier to the first outer zero in every case. Even allowing
arbitrary loads on earlier inner zeros, successive single deletion tests cannot prove
the required bound. This does not exclude other rank-two cuts. All four first crossings
remain in rounds two or three by the audited THM_W71A_EXCHANGE_TREES.

Both new theorem cards are AI-audited. Run `python3 -OB verify.py` and
`sha256sum -c manifest.sha256` from this directory. Replay uses only the standard library.
