# Wave 57D · Defect bounds and grid delay

1. Gemini Helium (`xhigh`) returned **ACCEPT** on [Wave 56D](../wave56d/blueprint.md) Steps 1–26. The review independently checked the six-subtriangle tiling with exact Fraction arithmetic for all 953 pairs and swept contacts for all five survivors of `adapt`. THM_W56D_SECTION and THM_W56D_TWO_FIVE become AUDITED.

2. The review checked the full 343-lift and 49-heavy/light cases. THM_W56D_HALF_SIX and THM_W56D_ONE_SIX become AUDITED. Folding gives clearance at least 1/7 for one arbitrary defect at six speeds. Two arbitrary defects at five speeds give at least 1/6. These resolve parts (i) and (ii) of OPEN_W39B_DEFECT_NUMBER at the respective sizes only.

3. The E1–E4 delay checks covered p = 5, 7, 11, 13. The companion repeats these tests and checks the projected-length split of the 953 pairs. EX_W56D_DELAY witnesses the obstruction to a uniform grid depth. It supports the AUDITED barrier BARRIER_W56D_DELAY, whose killed_by list is therefore empty.
