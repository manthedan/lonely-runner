# Wave 74D · Single starts at ten speeds

THM_W74D_TEN_REDUCTION is AI-audited. Both corners pass at 1/11 whenever the primitive set has zero or at least three multiples of 25, or at most six units modulo 11. The fold then gives every real single start in these cases.

OPEN_W74D_TEN_LIGHTS keeps eight or nine speeds outside 25ℤ. Failure also requires stationary multiples of 8, 9, 55, 121 and 125, possibly coinciding, at least seven units modulo eleven and primitive maximum at most 15,487,963,315,898. The card records the additional unit, gcd and tenth-grid exclusions. The unrestricted conjecture at ten speeds remains open.

The proof intersects independent lifts over twice and three times each base modulus. For six units at eleven it checks whether three changing heavy rows can jointly account for every required class across ten multipliers. For five to seven lights at 25 it retests surviving slopes after choosing a new time for the fixed heavy rows alone.

Run `python3 -OB verify.py` and `sha256sum -c manifest.sha256` here. The replay uses Python and an integer C++17 kernel compiled by GCC in a temporary directory.
