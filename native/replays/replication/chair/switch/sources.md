# Inputs, boundaries and reproduction

[Graph proof X](blueprint.md) → [two thresholds Y](even.md) → [six as the maximum multiplier Z](menu.md). All three are new research drafts in this dossier. They need external challenge before adoption. The logical arrows are one-way. X stands independently of the two asymptotic calculations, and Y is a binary theorem even if the comparison with further multipliers fails.

## Comparisons

* The project at revision 311a8c1e already gives an [exact single-sum grid formula](https://github.com/manthedan/lonely-runner/blob/311a8c1e104ea1952b50edcd6faf5d4ad3b5f253/native/blueprints/THM_GRID_EDGE.md) when each assigned multiplier divides every hole. Its radius and strip geometry are ours. It permits a larger depth range for that hypothesis. The present argument keeps the additional interactions when the common factor is smaller, and gives an optimization over all binary assignments. In particular multiples of three need not divide all the holes of Y. Neither result implies the other at the stated parameters.
* [Alvarez's classification](https://github.com/Gusanidas/lonely-runner-classification/tree/05bdb432f9f07084948ce632e833b5ee309d1049) addresses equality versus strict clearance for sufficiently few changes using the inverse of a residue at a missing speed. This is related geometry and an important scope check. It does not compute a least positive length here. We did not build that Lean repository.
* Graph representation of submodular binary quadratic costs is classical. See [Kolmogorov and Zabih, §4 and Theorem 4.1](https://www.robots.ox.ac.uk/~cvrg/trinity2005/kolmogorov_zabih_pami04.pdf#page=4) and the [Cornell record](https://ecommons.cornell.edu/entities/publication/ecb4fdf6-8b52-4d60-856b-5db3764fb8b1). The proposed contribution here is the arithmetic restriction giving at most one active label per common choice, together with the resulting application and sharp obstructions. X builds the graph directly and uses no outside theorem about graph representation. The finite checker constructs a flow and a cut of equal value, so weak duality suffices for that check.
* [The group comparison](../../references/METHODS.md) was the prompt for counting how much simultaneous work a common operation can do. No group theorem, probabilistic independence of contacts, sparse conjecture, quadratic isolation, or previous sprint theorem is a mathematical premise. The calculations in Y use the classical Euler product at 2 only to write the total normalization via $`\pi`$. It cancels from (10). No claim of priority or project status is intended.

## Exact replays

Use Python 3.10 or later from this directory with the supplied relative location of the project's oracle. No external packages. Run under the local CPU wrapper where required. SHA-256 covers all direct files other than the manifest itself.

~~~sh
python3 -OB ../../../../check_verifier_ast.py --strict verify.py menu.py
python3 -OB -S verify.py | cmp - results.txt
python3 -OB -S menu.py | cmp - menu.txt
(cd ../.. && sha256sum -c manifest.sha256)
~~~

1. [verify.py](verify.py) compares the cell partition with the independent union of all bad intervals in the project's oracle on 144 races, and checks closed optima on both zero-length cases. Ten graph minima also match full enumeration. The mixed-sign example at 23 and the improvement $`11/634452`$ at 182 use actual lists. The mixed difference is checked at 109 sizes and the degree-four coefficient on four examples. The larger graphs use the arithmetic decomposition with rational flow and cut certificates. Those large rows do not enumerate the original intervals.
2. [Results](results.txt) show four graph optima with $`N=2(40m+1)`$ for a finite comparison only. The last six checks instead use $`N=2(40m^2+1)`$, in the asymptotic regime. The exact ratio enclosures in Y use the power series for $`\log x=2\sum_{i\ge0}u^{2i+1}/(2i+1)`$ at $`u=(x-1)/(x+1)`$ for $`x\ge1`$. After 24 terms the omitted positive tail is at most $`2u^{49}/(49(1-u^2))`$. Interval bisection keeps both signs strict. The final integrals increase in the root, so the rational endpoints bound the savings. Parts per million in the separate empirical rows are truncated for display.
3. [menu.py](menu.py) tests Z with distinct simultaneous blockers using interval clipping. It compares against the full independent oracle on 43 races, evaluates 1,170 assignments on six instances and checks the prime construction up to 512 missing speeds, using the divisibility conditions only for those large instances. [Results](menu.txt). This checker imports the first one. All execution uses explicit tests under optimization. The finite tests do not verify asymptotic estimates by themselves.
4. Before freezing, the strict arithmetic guard required explicit rational divisions in two diagnostic output expressions. A preliminary test instance with $`N=65,L=5,T=4`$ hit equality in the strict size hypothesis. It was changed to $`N=67`$ and all controls were rerun. The examples at N=212 and with a fourth-order coefficient are retained even though they rule out simpler extensions. No assertion of binary optimality at finite m follows from Z.
