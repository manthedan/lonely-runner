# Wave 69D · One arbitrary start at eight

**THM_W69D_DEFECT1_EIGHT is AUDITED.** For eight distinct positive integer speeds, seven zero starts and one arbitrary start give clearance at least 1/9. Common time translation is allowed. There is no residual height or valuation range in this argument.

The proof works at both the zero and half corners. A ninth-grid test forces a stationary multiple of 9 in any failure. The proof sorts on the number of remaining speeds nonzero modulo 9. With five or six such speeds, a shared list of small multipliers links the phase-box test to a two-dimensional return problem. With seven, changing the anchor and lifting the signed slopes leaves 189 boxes at modulus 243 in the deep case. All 137781 tripling preimages pass. This last step handles the configurations that escape tests on a single grid.

The inputs are the audited seven-speed result THM_W58E_ONE_SEVEN and the audited fold THM_W39B_ONE_DEFECT_FOLD. The argument adapts Wave 68D’s signed phase boxes to powers of three. It does not depend on the Wave 67E height bound. No existing card is modified.

Run `python3 -OB verify.py` and `sha256sum -c manifest.sha256` from this directory. The standalone replay needs Python 3.9+ and a GCC- or Clang-compatible C++17 compiler named `c++` with thread support. It compiles the fixed integer mask search in a temporary directory and removes it on exit. Ten workers divide the finite search by first row, and results are read in index order. The proof supplies the reductions to these exact checks.
