# Wave 55B · Half starts and exceptional lifts

Claude Opus 5.6 (xhigh) returned ACCEPT for all four Wave 54B results. The referee reported an independent C++ check of all 42,578,721 primitive five-sets through height 90 across all 32 half starts and independent canonical-hash trees for E1–E4 at q=12. This replay checks the population by gcd inversion and reruns the original lifting trees. The unrestricted proof uses the relation descent. It settles part (ii) of OPEN_W31A_HALF_RANGE, leaving (i) and (iii) open.

1. Step 4 only needs equivalent representatives. In E2/E3, norm need not be canonical under all equivalences. Redundant keys increase work, and union of transformed boxes preserves failures.
2. Step 10 has 3a_i ≤ 3√A < 2A since A ≥ 3.
3. In Step 12 reduce c modulo b first in projection onto the orthogonal complement of a. Since b* = b−(h/A)a is orthogonal to a, subsequent reduction by a leaves that projected coefficient unchanged. Sign reversal preserves the centered bounds.
4. Step 15 counts directions with multiplicity, including degenerate directions passing the grid. Only distinct nonzero absolute speeds require resolution after a grid miss.
5. The fold uses Step 16. The card citation is singular.
