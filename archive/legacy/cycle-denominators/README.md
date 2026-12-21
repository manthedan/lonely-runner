# Which denominators occur on assigned cycles?

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

At the limiting high-degree graph, solving a pair of path equations gives an assignment of full denominator exponent four. Could a small list of denominators suffice in each system? We show that the denominators occupy the full range in the exponent sense. We count hits at neighboring rows jointly, using the branch congruences to control resonances.

## 1. A distribution bound

Use [Cycle Digits, §§1–2](../cycle-digits/README.md#1-the-graph-and-a-move), with $`\beta=1/3`$, $`2\le k\le3`$ and $`0<t\le1/6`$. Keep the notation there. Thus $`\lesssim,\gtrsim,\asymp_*`$ allow uniform subpower factors, and

```math
\begin{gathered}
t\le1/8,\quad 8/3+2t\le k,\qquad
j=1-2t,\quad \rho=2/3+2t,\quad J=j+\rho=5/3,\\
g=10/3-k,\quad 1/3\le g<2/3,\quad
T\asymp_*P^{6-g},\quad X=T/P,\quad K\asymp_*P^k.
\end{gathered}
```

A system consists of the two ordered primes $`(r,p)`$ of a move.

**Theorem 1.** In this graph there are $`\gtrsim P^6`$ triples $`(r,p,d)`$ with $`d\asymp_*P^4`$ for each of which there are $`\gtrsim P^{8/3}`$ distinct transfers from [Cycle Digits](../cycle-digits/README.md#2-forced-structure). These use exactly that system and denominator. We can take the transfers so that at one of the four positions the number of distinct assigned first-projection rows used per triple is $`\asymp_*P^{4/3}`$.

More precisely we can retain $`\gtrsim P^{26/3}`$ transfers of Cycle Digits with their original cyclic ordering so that

```math
\sum_{r,p,d} n_{r,p}(d)^2\lesssim P^{26/3}, \tag{1}
```

where $`n_{r,p}(d)`$ counts these distinct assigned rows in that position. The position is common to the transfers and can be chosen on subsequences. Any list of at most $`P^{4-\eta}`$ allowable denominators per system, for fixed $`\eta>0`$, then misses all but a power-saving fraction of the retained transfers.

The proof is conditional on the graph hypotheses. It makes no assertion of existence of such graphs.

## 2. Ideas of the proof

Use the regularized graphs and cycles of [Cycle Digits](../cycle-digits/cycles.md#1-parameters-and-paths). A lifted row $`m`$ has two-edge legs going to lifted rows $`u`$ via right vertices $`v`$. On one leg write

```math
q m-h u=C+O(P^{o(1)}/X) \tag{2}
```

with distinct primes $`q,h`$ of size $`\asymp_*P`$. Here $`C`$ is the branch difference. The row $`m`$ and the endpoint $`u`$ have resolution $`T`$ and the right vertex has resolution $`X`$.

* [Choosing the incoming legs](legs.md) uses the shifted group counts in Cycle Digits to keep one position at which typical assigned rows have $`\gtrsim P^{5/3}`$ incoming legs in small groups. We remove legs where $`m`$ admits a very short rational approximation, and legs matching certain congruences at $`m`$.
* [Counting resonances](resonance.md) controls the number of pairs of such legs at a common $`m`$ with $`\|n u-n'u'\|\lesssim P^{-4}`$. The integers $`n,n'`$ may have size $`P^{2-g+o(1)}`$. Here $`\|\cdot\|`$ is distance to the nearest integer. The count reduces to a planar sieve for primitive points in thin strips. Common factors and repeated end labels require separate bounds.
* [Summing the moments](moments.md) applies that count to Fourier majorants, handles repeated first labels using the shared right vertex, and proves the theorem.

## 3. Finite checks

Run the [checks](check.py) with Python 3.10 or later, assertions enabled.

~~~sh
python3 -IB check.py
~~~

* On rational inputs of denominator up to 50, the script checks 35,604 legs. Of the 4,024 matches, 3,452 allow both congruences at the right vertex. The remaining 572 involve a denominator divisible by the first label. Each of the 31,580 nonmatches retains its end label in the reduced denominator.
* In 56,044 exact resonances the script tests 51,212 cases where the two frequencies are determined by $`B`$ at fixed legs. There are 11,488 cases with $`B=0`$. For nonzero $`B`$ the tests include 23,000 cases with distinct end labels and a cross coincidence of labels, and 17,444 with equal end labels and different residues.
* At common first edges 110,400 trials give 1,379 hits of the form (10). For 720 ordered pairs with different end labels the script checks both congruences on the shared primitive pair.
* A mesh of denominator 120 gives 375 settings. It checks 15,375 bounds of the first kind in (9) and 19,880 of the second kind, as well as 119,805 instances of the last deletion inequality.

These tests cover arithmetic identities and parameter margins. The asymptotic bounds require the proofs.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
