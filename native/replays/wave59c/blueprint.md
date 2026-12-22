# Wave 59C · Six-speed projection

Gemini Helium (xhigh) and Claude Sonnet 5.6 (high) accepted BARRIER_W58C_AP and requested minor revisions to THM_W58C_SIX. Both are DOUBLE_AUDITED.

1. The first signed-gap invariant concerns three faster **zero-phase** trains. Their translated phases come from the same integer m.
2. In Step 12 the routine named check rejects a box if any remaining stretch after a,b has length ≥ 10/c_min or after a,b,c has length ≥ 4/256. Here c_min is the current lower speed bound. Equality suffices because bad intervals are open.
3. In Step 14 closure gives A₀₅ ≤ A₀ᵢ Aᵢ₅ ≤ Aᵢ₅. Every late jump has u ≥ 8 > 6, so 6/(u Aᵢ₅) < 1/A₀₅. The lower endpoint is exactly 1/A₀₅. The upper endpoint and strict inequalities are unchanged. The chain replay checks 140876 nodes and 9935 late projections. The supremum is 55/42 and remains unattained.
