# Low conductors in a large family of direction tests

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

When a high count saturates the cubic tail bound, a projective direction modulo one integer predicts an extra prime digit. We reduce the modulus of that direction to an arbitrarily small fixed power. This yields the joint high-count inverse theorem up to label heights $`N^{2-\epsilon}`$.

## 1. The enlarged range

Use $`\lesssim,\gtrsim,\asymp_*`$ for comparisons allowing uniform subpower factors in $`N`$, and $`[d]`$ for a limiting exponent $`\lim\log_N|d|`$ after passing to a subsequence.

**Theorem 1.** Theorem 1, Proposition 3 and Corollary 4 of [Cluster Heights](../cluster-heights/README.md#1-the-result) hold with two additional alternatives for the table there.

| Bound on $`h_i`$ | Bound on $`L_i`$ |
| --- | --- |
| $`N^{11/14}`$ | $`N^{5/14-\epsilon}`$ |
| $`N^{1-\epsilon}`$ | $`N^{6/17-\epsilon}`$ |

Thus one may use the first line here in place of the original first line. All logarithmic scale constraints in the table are unchanged by uniform subpower factors.

The table now replaces the blanket $`h_i\le N^{2/3-\epsilon}`$ next to the original variable definitions as well. The larger height allowance is per role, subject to the corresponding bound on $`L_i`$.

## 2. Proof

* [Reduction](reduction.md) uses the graph estimate with five or six edges and chooses a saturated list of small additive growth. The second path argument of Cluster Heights controls large common divisors also on its signed sumsets.
* [Projection](projection.md) represents each original hit as a difference in many ways. Summing the squared Fourier contributions over directions leaves only conductors up to $`N^{\epsilon/20}`$. The product bounds for those smaller moduli give a centered progression for a signed sumset.
* [Centering](centering.md) applies the result a second time to a translated piece and compares the two coordinate systems. This proves the individual concentration statement on the original labels.

Now apply [Cluster Heights, Boxes](../cluster-heights/boxes.md) using the enlarged individual statement. Every role still has $`L_i\lesssim N^{3/8}`$, so the second-center error, the multiplier length requirement in the paired peak test, the short-axis deletion and the denominator ratio $`Q/I`$ in the converse all have the same savings. The other inputs there use only polynomial heights. This proves the enlarged Theorem 1.

The argument for [additional central roles](../cluster-heights/axis.md) also applies, since its first error after the two widths are compared costs a relative factor $`\lesssim L/I+L/(AN)`$, and its second residue calculation allows arbitrary ratios of polynomial heights. Finally [the smooth cubic proof](../cluster-heights/fourier.md) uses the height bounds only for the joint inverse at $`L=D/A\lesssim D/B`$ and the additional central roles. All center subtractions and tail estimates already allow polynomial heights. This proves the two other assertions.

The unrestricted single-grid assertion and the Lonely Runner conjecture remain open.

## 3. Exact checks

With Python 3.10 or later and assertions enabled run

```sh
python3 -IB check.py
```

The [script](check.py) tests 5,835 settings of the two congruences, including 5,512 with nonzero contributions above the conductor cutoff, and checks the summed identity underlying (4). It tests 65,042 predicted residues after division, including 7,002 where the prime divides the reduced modulus. It also verifies coordinate recovery on 2,506 sections of translated progressions with nontrivial denominators. The checks address finite formulas. The limiting estimates use the proofs.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
