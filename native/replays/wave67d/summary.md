# Wave 67D · Protected windows

**The starting point matters.** With the same three low speeds and nine cubic-height primes, the original Wave 66D example has a zero-cost prefix at modulus 2. A second tail keeps every prefix average above one at all five admissible moduli. The smallest average is 196754020007506184584/161689645981462706231 at modulus 3. Both examples have clearance at least 1/4 at time 1/12.

**BARRIER_W67D_PREFIX** also gives an infinite primitive family. For every prime n at least 2^40 the speeds from 2 through n have strict clearance at time 1/(n+2), yet every admissible modulus has prefix infimum strictly above one. The proof counts intervals with two simultaneous hits before each possible loss. The infinite family has linear height. The prime-tail obstruction itself is a finite example.

**THM_W67D_JOINED_WINDOWS** supplies explicit translated windows. The original base with any odd tail clears by a missing denominator. For a wider class, the proof chooses a rational center and a short interval of perturbations. A tail hit would force an integer near the scaled perturbation to have the same gcd with a fixed modulus R as the speed. Excluding those integers protects every unit translate at once.

Step 12 gives disjoint windows for moduli 2 through Q, with the same offsets in its second regime. It covers bands of rough speeds mixed with multiples of R, even when every denominator through k+1 divides a speed. Step 13 constructs such families in the exact band from k³ to 2k³. The general size threshold is large. Step 11 separately verifies an occupied example at k=12 and gives a conditional average bound for additional speeds.

**OPEN_W67D_MIXED_BAND** asks for arbitrary tails in a factor-two band with the Wave 66D base. Free choice of the offset at modulus 2 is equivalent to strict clearance, so existence alone gives no general shortcut. The unrestricted polynomial-height problem remains open.

Both self-contained proofs are AI-audited. Run `python3 -OB verify.py` and `sha256sum -c manifest.sha256` here. The exact sweep certifies every prefix for the finite examples. Samples of the infinite constructions are regression checks, with their general proofs in the blueprint.
