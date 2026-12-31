# Replay notes

1. The archived startup lint, graph summary, topic queries, exact card queries, graph assurance and standard oracle all passed. The oracle includes EX_F_KILL, EX_239_240, EX_G2_BARRIER and EX_COPRIME_1347. The independent [verifier](verify.py) imports the pinned oracle by relative search, with PYTHONPATH as fallback. [Results](results.txt) are deterministic and use no random seed. All tests are finite.

2. For old and new strict sets A and B the directed gain is N²(|B|−|A∩B|), and the intersection uses the union of physical labels. The code forms each of the three new races, checks the counts of changed omissions and insertions, evaluates all three directional bounds and tests the total. It also checks the principal lower bound for every subset by summing positive parts, the upper bound and the weighted denominator estimate in the location proof. Correlated divisibility is integrated by inclusion-exclusion with lcm denominators. The tests include nested and coprime denominators and both assignments for a numerator divisible by multiple retained sites.

3. To add one physical speed w at arbitrary height to a list Q times a finite base, write w/Q=a/b reduced. For X=Qx mod 1 the failing fraction of the Q lifts is almost everywhere

       (floor(aX+b/N)−floor(aX−b/N))/b.

   Indeed each integer j in the strip selects one residue of k mod b by ak+j=0 mod b. Distinct j cannot coincide mod b since 2b/N<b. All lifts are counted exactly, even at b>N. For H(z)=floor(z) z−floor(z)(floor(z)+1)/2, an antiderivative in X is (H(aX+b/N)−H(aX−b/N))/(ab). This computes the exact loss over each base interval with no height loop. The formula also holds for negative arguments of H.

4. To obtain the intervals needed in 3, take the **least** failing original q, orient X=(h+z/N)/q and count both signs by reflection. A common factor of h,q would force a smaller failure. Test the base and every smaller original at midpoints after cutting at all |N(vh−qj)+vz|=q in 0<z<1. Their summed length is checked against oracle.exact_p_N for every base. For modest w and Q the final integral is also checked directly on the physical lists. For N|b the loss is exactly 2/N of the base length, independently checked with a giant denominator. The largest examples use the exact lift primitive rather than generating all bad intervals up to the height. The code prints integer brackets for very long rationals, retaining exact values for all comparisons.

5. In addition to the equality controls, N=13 gives a net stage-one rise from 7561/2310 to 52/15 in P units, with directed gain 273/110. Thus strengthening to price monotonicity would be false. A separate N=13 race uses 20 and 36 and beats every two-double choice. Moving one doubled depth to 18 at N=89 tests loss in the other direction. The small examples are not evidence for a rate of convergence.

6. Rank checks use the two rational envelopes ρ=1 and ρ=(51/50)V at primes through 7, varying N, missing highest ranks and selecting the cheapest weights. These test residue counting and the inequalities only. They do not evaluate the true fixed point. The replay does not enumerate global optima at unbounded heights, certify a tower limit or validate the conditional arithmetic certificate. No failed inequality for the stated implication was observed.

7. Run from this directory. The strict checker and both optimized runs are required. Use the archived directory layout or set PYTHONPATH for the oracle.

~~~sh
python3 -OB ../../base/native/check_verifier_ast.py --strict verify.py
python3 -OB -S verify.py | cmp - results.txt
python3 -OB -S verify.py | cmp - results.txt
sha256sum -c manifest.sha256
~~~
