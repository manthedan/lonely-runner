# Wave 71A results

At C=3 the explicit fractional covers give **limsup γ₀/N ≤ 773/972 < 4/5**.
The construction uses 18 speed intervals of width N/6 and six residues per interval.
Grid speeds receive mass one. When φ(N)/N tends to zero we can also price all speeds
coprime to N at one for sublinear cost. This covers two exceptional Farey families.

Let D(x) be the sum of absolute deviations from the nearest such 108-class profile.
The following asymptotic bounds apply to D(x)=o(N). The rank-zero values are sharp
within that class and give upper bounds for the unrestricted fractional problem.

| Sequence of N | Rank-zero optimum ratio | Rank-one liminf at least |
|---|---:|---:|
| φ(N)/N → 0 | 253/324 | 127/162 |
| Odd, φ(N)/N bounded below positively | 343/432 | 229/288 |
| Even, φ(N)/N bounded below positively | 773/972 | 4090/5139 |

In fact the odd and even covers work at every N of the given parity.
For every large N and every rank-one feasible x, the sum of D(x) and its excess
mass above γ₀ is at least a fixed positive multiple of N. Thus any sublinear gap
would require linear variation within classes. The unrestricted gap remains open.

## First round with γᵣ>N−1

| C | N | First round | Forced zeros in upper certificate |
|---|---:|---:|---:|
| 4 | 10 | **2** | 19 |
| 4 | 11 | 2 or 3 | 24 |
| 4 | 12 | 2 or 3 | 24 |
| 3 | 14 | 2 or 3 | 20 |
| 3 | 15 | 2 or 3 | 11 |

The upper certificates combine paths of coefficient transfers with successive
zero deductions at one fixed rank. All five integral minima are N.
The C=4 first-round survivors are checked against unrestricted integer normals.
The two C=3 survivors are imported from audited Wave 70A. The four undecided
round-two tests and the exact C=3 value γ₁(13) remain open.

Both new theorem cards are AUDITED. Run `python3 -OB verify.py`
and `sha256sum -c manifest.sha256` here. Replay uses eight worker processes.
