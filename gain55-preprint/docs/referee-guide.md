# Referee guide

[Manuscript](../gain55.md) · [PDF](../gain55.pdf) · [Run the primary checks](../gain55/README.md) · [Second implementation](../review/README.md)

The question for review is whether the reductions below prove the claimed measure bound for every set of distinct positive integer speeds. All runners start together. The count $`n`$ excludes the stationary observer. The scale $`N=200n/211`$ is usually nonintegral. A set of speeds has mass equal to its cardinality divided by $`N`$.

## Dependency map

| Step | Input | Output | Where to check |
|---|---|---|---|
| §2 | Assume uncovered measure $`\delta\le 10^{-14}`$ | Excess $`0.055+\delta`$, charge identities (1), $`n\ge9`$ | [Small cases](../lean/Gain55/Small.lean) and [accounting](../lean/Gain55/Setup.lean) |
| §§3 and 9 | Interval tests (4), exterior estimates (36)–(38), finite line arrangements | Error (4a), symmetric lower bound (5), kernel bounds (6), (7), (16), (18) | [Profiles](../gain55/profiles.py), [bounded regions](../gain55/profiles.cpp) and the [Lean proofs](../lean/README.md#interval-pairing-and-profile-estimates) of all these steps |
| §4 | Translate by units modulo prime powers | A common divisor on most speeds, residual charge (11), shift bounds (10) and (13) | [Formal statement](../lean/Gain55.lean) and [second proof of (13)](overlap.md) |
| §5 | Pairing at selected centers and the shift bounds | Caps $`\alpha_p`$ on weighted prime multiples | `joint`, `unselected` and `pcap` in [scalar.py](../gain55/scalar.py) |
| §§6 and 10 | Profile bounds on the integers after division | Low and mixed estimates (20a,b), $`h>1/2`$, $`\ell<0.46`$, weighted graph bound (26) | [Low rows](../gain55/low.cpp), [mixed rows](../gain55/grids.cpp), `prelim` in [scalar.py](../gain55/scalar.py) |
| §7 | Select a subset of high speeds, pay for each pair with shared prime powers | Euler product bound (34) | [Pair prices](../lean/Gain55/LocalCost.lean), [cost summation and tilts](../lean/Gain55/ProductBound.lean), [Euler comparison](../lean/Gain55/EulerProduct.lean) |
| §8 | Lower bound (29), upper bound (34), parameter choices | Contradiction on every rectangle | [Parameters](../gain55/boxes.txt), [primary checks](../gain55/scalar.py), [Arb recheck](../review/arb_check.py) |

The [Lean proof](../lean/README.md#general-bound) applies (34) to the selection on each of the 463 nonempty rows. [Verify.lean](../lean/Verify.lean) checks the measure statement for arbitrary finite sets of at least two positive integer speeds and guards the axiom lists of `productBound` and `general`.

## Points worth trying to break

1. **Unpaid mass in (4a).** The proof drops zero displacements only after restricting to points unpaid by the applicable rule. At a repeated center each interval except the slowest is contained in a slower one. Check this separately for the right-endpoint rule and for the slower-partner rule. The factor $`r`$ in the transported density matters for the whole-interval test.
2. **Normalizations in (8), (9) and (16).** The pairing grid uses units of $`1/(2L)`$, whereas the overlap formula uses $`1/L`$. For a primary speed of higher valuation than its partner, divisibility of the center numerator is equivalent to divisibility of the displacement index. In the other case exactly one in $`p`$ of the lifts qualifies. The shifted correction (9) needs level $`i=1`$. The exceptional pairs in (17) are bounded separately.
3. **Mixed pairs in (24).** The low and mixed grids concern regular speeds after division by $`G`$. The exceptional speeds can have additional common factors with a divided speed. The proof uses the full row bounds for them. In (24), check that the union bound is taken with the unique-hit weights and that the discarded part $`C_L`$ is charged only once.
4. **Selecting the subset.** In (30) an ordered edge disappears when either endpoint is removed, which explains the maximum of the two logarithms. In (31), distinguish a gcd with several prime divisors from a power of just one prime. Verify both the position cutoff and the discounted middle price in the latter case.
5. **From a product to distinct integers.** In (33), subtract the constant $`D_{j-1}`$ from $`E_j(x)`$. Subtracting $`E_{j-1}(x)`$ could destroy monotonicity. Check the integral comparison separately for every term of the expansion. The initial product is finite, and the tail in (35) controls the later extension to all primes.
6. **The finite reductions.** A cell vertex check alone would miss potential maxima along rising edges. In §10, check the displacement and mass of the transport of half squares and that the continuous regime begins at $`N=2100`$. In §8, distinguish the comparison of two rounded bounds from a direct estimate of the separation radius.

## A worked entry in the certificate

Line 234 of [boxes.txt](../gain55/boxes.txt) has the smallest final margin. Its first ten entries give

```math
\begin{aligned}
  [J_0,J_1]&=[0.023125,0.023437],\qquad [\ell_0,\ell_1]=[0.020,0.025],\\[0pt]
  \lambda&=0.415,\quad T=25,\quad d_0=1.42,\quad Y=192,\quad P_s=107,\quad \xi=0.300.
\end{aligned}
```

The remaining 28 entries specify the small-prime exponents in thousandths. For this row $`\gamma=397671/119002`$. The four small-prime caps, in prime order, are 0.235386, 0.182400, 0.160397 and 0.143389. The interval used for $`s`$ is $`[0.626428,0.948437]`$.

Equation (29) requires a value at least 0.132445. The upper bound from (34) divided by $`T`$ rounds up to 0.132355. The [transcript](../gain55/results.txt) records this as `132445 132355 90`. To recompute the row by real-ball arithmetic, run

```bash
uv run --no-project review/arb_check.py --row 234
```

The second calculation gives 0.132354497824… before the final upward rounding. This cross-check takes the analytic reductions as inputs. It cannot detect an incorrect implication shared by both implementations.
