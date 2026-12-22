# Wave 55E · Contact and line tests

Gemini Neon (xhigh) returned ACCEPT on Part 1 and MINOR_REVISION on Part 2. Both cards are AUDITED with the following specifications.

1. In Part 1 the citation of THM_W28B_COPRIME_BUDGET imports only the signed-remainder formalism. No odd-fullness hypothesis is assumed. The necessary bound in the second sentence of THM_W54E_UNIFORM_CONTACT applies in Case 1.
2. Step 10 uses the ray and repair framework of THM_ALL_RAYS and THM_W45C_REPAIR. The line variables have width 1/112 with 0 ≤ i < 252. Step 12 checks odd saturation on bins 186–224 of this grid. The binary masks use width 1/224.
3. Step 14 uses THM_W36B_MARGINAL_SATURATION and THM_W38D_P2_NONCOPRIME for the near-unit and left-pressure checks. Odd fullness in the stated range supplies the former and makes the latter vacuous. Cite THM_W34B_MOD6_PRESSURE here for the numerical tests and in Step 16 for the failed strict mixed M row.
4. Step 15 takes 0 < η < 1/5, for instance η=1/2048. On width-1/224 odd bin 448 the product runs over primes p>5 dividing the mark. Above 1−η use units modulo 15, otherwise translate by one. Independence from the mod-15 residue gives the same mass in either branch. This switch defeats local detection while retaining the mixed-row and budget failures.
