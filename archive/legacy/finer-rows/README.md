# Two graphs on finer rows and an explicit multiplier range

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

## 1. Results

**Theorem.** [Theorem 1 and Corollaries 2–3 of Active Lifts](../active-lifts/README.md#1-results) hold with every fixed

```math
\frac4{11}<\alpha<\frac{10}{27}.
```

In particular the following graph estimate holds. Allow uniform factors $`N^{o(1)}`$ in $`\lesssim,\gtrsim,\asymp_*`$, and take

```math
1\le P,h\le N^{\alpha+o(1)},\qquad
K=hP^2,\qquad Y=Nh,\qquad X=YP.
```

Use $`\asymp_*K`$ points $`x`$ on the circle with spacing $`\gtrsim1/X`$. Require for some fixed $`c_0>0`$ and every finite family of positive integers $`e`$ and real $`U\ge1`$, indexed by pairs $`(e,U)`$, that

```math
\#\{x:\ |x-b/e|\le U/X\text{ for some }(e,U),\ b\in\mathbb Z\}
  \lesssim N^{-c_0}\left(K+\sum_{(e,U)}eU\right). \tag{1}
```

Use $`\lesssim h\ell^2`$ chosen bins in a partition into equal intervals of width $`\asymp_*1/Y`$, with $`1\le\ell\lesssim P`$. Suppose each point has $`\gtrsim\ell`$ different positive integer multipliers $`p\asymp_*P`$ taking it into a chosen bin, modulo one. Then $`\ell\lesssim1`$.

For the first corollary, use [Double Angles, Transfer](../double-angles/transfer.md) with $`H^{1/\alpha}\le N\le H^C`$ for fixed $`C>3`$. Its graph applications have $`h,P\le H`$ and a squared occupancy condition implying (1), as detailed in [Active Lifts §1](../active-lifts/README.md#1-results). Its scale requirements use $`1/\alpha>2.6`$ and the strict savings in $`H^2/N`$, $`H^5/N^2`$, all holding here. In particular if $`V\subseteq[1,N^{1+\alpha}]`$ consists of at most $`N`$ distinct positive integers with at most $`N^{3-\kappa}`$ ordered solutions to $`a+b=c+d`$ for some fixed $`\kappa>0`$, use uniform time $`t\bmod 1`$ and hits $`|vt-n|\le1/N`$. The expected number of ordered triples of hits with distinct centers $`n/v\bmod1`$ is $`(2|V|/N)^3+o(1)`$, and the probability of no hit stays bounded below.

For the second corollary use the [one-list reduction](../prime-paths/README.md#2-graph-form) for the same weighted records as in [Active Lifts, Corollary 3](../active-lifts/README.md#1-results), with coefficient exponent $`\gamma>0`$ and reduced height exponent $`1+\gamma<\mu\le1+\alpha`$. The graph is needed only for $`\lim\log_N h\le\mu-1`$ and $`\lim\log_N P\le\gamma`$, and the remaining strict comparisons in that reduction use $`\gamma<1/2`$. This gives a power saving against $`N^2`$ in total weight.

The unrestricted single-grid and exact Lonely Runner questions remain open.

## 2. Proof idea

The [initial ranges](ranges.md) give two alternatives for the label count exponent. In both we use the [four-step argument](../active-lifts/candidates.md) on lifted graphs. From one middle vertex $`u`$ follow an edge of label $`q`$ and branch $`I`$ to $`v`$, then back along an edge of label $`p`$ and branch $`J_p`$ to an endpoint $`u_*`$. A rational candidate at $`u`$ matches this leg if it reduces to

```math
z=(I-J_p)/q\bmod p.
```

When a single candidate matches many legs, the assignment method gives a contradiction.

* At [the lower degree range](graphs.md) the two edges come from different graphs. After [counting the paths](counts.md), we [compare candidates at the right vertex](pairing.md). A popular value there must obey congruences from many edges, and two primes constrain it more strongly than one. Counting two such values at a single leg forces the single-candidate conclusion.
* At [high degree](dense.md) both edges come from the same graph. Count matches on the actual paths that provided the candidates. This shows that if the single-candidate conclusion fails then many legs are in large groups with a common $`(p,z)`$. Using the nonpositive representative of $`z`$, each group gives a [finer row](lift.md) $`w=(u-z)/p`$. Two graphs on these rows use the maps $`w\mapsto q w`$ and $`w\mapsto p w`$ modulo one, recovering $`u_*`$ and $`u`$ at the old resolution. After allowing for repeated rows and edges, at least one graph admits enough paths for a second four-step argument. Its assignments transfer to the old graph.

## 3. Finite checks

With Python 3.10 or later and assertions enabled, run

~~~sh
python3 -IB check.py
python3 -IB check_pairing.py
~~~

The [lift checks](check.py) exercise 2,040 legs including 1,768 nonzero residues, 48,960 projections and 510 merged edges. At 2,160 further legs in 629 groups they test 60,661 cross determinants and the count of 562,928 ordered triples of a leg and two candidates. The exponent checks use 1,944 cases selecting graph $`Q`$, 324 selecting graph $`B`$, 636 with few right vertices and 2,064 mixed path cases. In 24 cases the count of possible endpoint approximants has an upper bound with positive exponent.

The [pairing checks](check_pairing.py) test 694 legs, 1,018 matches including 98 denominator cancellations, 236 legs with repeated values, 15,219 two-prime classes, 63,133 pairs and 321 matches at a third prime. These are finite diagnostics. The limiting estimates use the proofs.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
