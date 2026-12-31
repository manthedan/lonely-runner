# Dependencies, comparisons and verification

## Logic

[Main proof A](blueprint.md) uses its own version of U3–4 for nonzero residuals and positive association for zero residuals, the [contact estimates B](contacts.md), and the [two-threshold result Y](../switch/even.md). B uses [the geometry X](../switch/blueprint.md) and the [certificate C](certificate.md). The upper estimate from B3 includes each source once at its chosen multiplier. B7 uses cancellation only up to the explicit endpoint errors. Neither the six-multiplier result Z nor the separate high-speed arguments are prerequisites. The [independent proof for Q equal to one](../../r3/switchcheck/arbitrary.md) takes a different route through the bounded comparison. The two proofs share X, Y and the residue bound, so this is partial corroboration. Neither new extension has yet received a full independent review.

* [Pezzullo, 29 December 2026, Theorems 1.1–1.2 and §6](https://hexagonmath.org/pdf/2612.11205v1#page=1) already treats near-progressions at arbitrary scale and unbounded insertion heights. His v1 states ordinary existence under $`700m\le N`$, strict if there is an outside speed, and an inverse bound with a subpower remainder. The present question is the least positive length and the arrangement of the minimizing insertions at two prescribed sets of positions. The doubled terminal construction is already in [his §6.1](https://hexagonmath.org/pdf/2612.11205v1#page=12). The one-hole formula in Proposition 6.1 and the separation in Lemmas 2.2–2.3 overlap the underlying methods. These are comparisons, with no claim of priority.
* [Alvarez, version 2 statement](https://github.com/Gusanidas/lonely-runner-classification#the-classification) treats actual replacements from the undilated progression and gives equality criteria for $`29m\le N`$, an extension of the earlier [version 1](https://github.com/Gusanidas/lonely-runner-classification/tree/05bdb432f9f07084948ce632e833b5ee309d1049) used in the opening comparisons. We read the current statement. We did not build Lean or independently verify the whole proof. [Dumitru–Nacu v1, Theorems 1.2–1.3](https://hexagonmath.org/pdf/2612.01658v1#page=2) distinguish proximity at height two from recovery with a height restriction. A and D start by prescribing the missing indices.
* [The project's scaled replacement proof](https://github.com/manthedan/lonely-runner/blob/5d5344fa8a36202d880a752c02ae01cbb322809e/archive/legacy/bounded-height/replacement.md) contains the residual argument. The [grid formula](https://github.com/manthedan/lonely-runner/blob/5d5344fa8a36202d880a752c02ae01cbb322809e/native/blueprints/THM_GRID_EDGE.md) applies when each multiplier divides every hole. Its off-diagonal terms vanish under that condition. The interaction analysis here is necessary without it. [The project's quadratic isolation argument](https://github.com/manthedan/lonely-runner/blob/5d5344fa8a36202d880a752c02ae01cbb322809e/native/blueprints/THM_QUADRATIC_ISOLATION.md) already contains the harmonic cost of failing to pair. Its final bound is not used here.
* The [group work](../../references/METHODS.md) suggests measuring simultaneous execution. Here that means grouping all possible hits of one row by the prime factors of the index difference, then charging a single interval width in B3. No group theorem is an input. This also explains why independent hit probabilities would give the wrong comparison.

## Tests

In this directory with Python 3.10+ and the distributed relative tree, run the following. The local heavy-work wrapper was used on the research machine. Neither a successful replay nor a checksum certifies a mathematical reduction.

~~~sh
python3 -OB ../../../../check_verifier_ast.py --strict *.py
python3 -OB -S bounds.py | cmp - bounds.txt
python3 -OB -S verify.py | cmp - results.txt
(cd ../.. && sha256sum -c manifest.sha256)
~~~

* [bounds.py](bounds.py) checks the entire analytic comparison of C. [Certificate output](bounds.txt).
* [cells.py](cells.py) clips intervals from $`x=(h+z/N)/q`$ on each of Q individual lifts, with no assumed assignment to missing labels. It computes the central contribution separately and checks the total noncentral bound. [verify.py](verify.py) compares with the full project's independent bad-interval union in 416 small cases, and also uses an independently written multiplier formula in nine higher cases through 15. It checks 9,216 incoming width bounds, the isolated equality at 8, the finite failure of binary reduction at 212, and [the exceptional tail](boundary.md). [Results](results.txt). One strict-syntax flag on an unannotated rational quotient was corrected before the successful certificate runs.
* The main dossier retains the original frozen base 311a8c1e for replay. The upstream revision used for this phase is 5d5344fa. Both the oracle and the strict checker matched byte for byte.
