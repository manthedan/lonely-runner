# Check before import: sprint10_fixed_cutoff

Done on 31 December 2026 by an AI reader (Claude Fable) that had not written the proof. It compared the final text of each proof with its claim card and with the cards it relies on. No human mathematician has reviewed this package.

## OPEN_FIXED_CUTOFF_TRIPLES
Passed after corrections (every step rebuilt).
The question was checked for precision and for being genuinely open. The quantifiers were made explicit (every fixed K≥4, every sequence, ordered quadruples) and the sentence on the density barrier was reworded, because 'energy bounded below' misdescribed it: the barrier shows failure when energy o(N³) is weakened to energy at most ηN³. Simple families were tried and none settles it: lacunary and random sparse lists give non-positive excess, sublists of o(N) speeds contribute o(1) by the pair bound, and every fixed three-term linear relation has o(N²) solutions under the energy condition.
Card fields corrected: hypotheses, conclusion.

## THM_S10_CUTOFF_THREE
Passed as written (every step rebuilt).
Step 1a was rebuilt in full: (Z)_3·1_{D≤3}≤(Z)_2, each hit center is charged to its smallest speed, a speed cannot hit two of its own centers, and for two speeds the g-fold grid of center differences with the decreasing overlap function gives at most (2b_v/N)(2b_w/N). The inequality T_3≤E[Z(Z−1)]≤r_N² was then tested exactly on the 13 control races and on 1500 random lists, 150 of them with saturated speeds. The verifier's closing line claimed r_N² where its code checks r_N³; that line was corrected.
Card fields corrected: source.
Proof corrected in verify.py: model_checks.py checks moments[0]<=second<=cube, that is T_3≤E[Z(Z−1)]≤r_N³, not ≤r_N². The printed summary must say what the run checks. (The stronger inequality does hold on these races; it was tested separately in the audit.)
Proof corrected in results.txt: results.txt records the output of verify.py and must change with it.

## BARRIER_S10_PAIR_MEASURES
Passed after corrections (every step rebuilt).
The five-outcome law was recomputed by hand: the probabilities sum to one, E D=2, E D(D−1)=4, the conditional moments of Z are 4d/5 and 16d(d−1)/25 at every d including the modified law at d=4, hence slots are uniform and pairs independent, and the gap is exactly 8779/156250. The card claimed the obstruction without naming the cutoffs; it holds for K≥4 only, since at K=3 the pair measure alone proves the bound, and the text now says so.
Card fields corrected: conclusion, source.
Proof corrected in blueprint.md: The example says nothing at K=3, where the pair measure alone does give the bound (Step 1a).

## BARRIER_FIXED_CUTOFF_DENSITY
Passed after corrections (every step rebuilt).
Every step was rederived by hand: the passage to affine phases, the concentration and the energy count 2/(3f), the Poisson limit for f→∞, the lattice area bound, the conditional law of the middle index (Step 8), the trapezoid bound |δ−1|≤1/(2x) (Step 10), the deficit integrals, the collinear masses, the waiting-time form of the cutoff, the exchange of limits (Step 15), both sides of bound (1) and the constant 53/10000. Independent numerics agree: the deficit sum lies in the stated interval for f=1, 2, 5, the collinear sums match their limits to six digits, and a Monte Carlo of the model at N about 100 falls inside bound (1) for f=1, 2, 4. No mathematical change; the card's wording 'energy bounded below' was replaced by the correct statement and the order of limits was added. The screen of 32 examples supports no statement of the card.
Card fields corrected: hypotheses, conclusion, source.
Proof corrected in blueprint.md: Step 19 would otherwise still say that Steps 8, 10 and 15 were not rederived.
