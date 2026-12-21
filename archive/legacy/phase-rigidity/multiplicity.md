# Bounding coincidences among the products

[Exchange](exchange.md) · [Concentration](concentration.md) · [Results](README.md)

## 1. Lattices at the sampled positions

Use the [exchange (6)](exchange.md#2-the-two-samples). In the common rational space of the tested coset use the [lattices and dual norms](../phase-spans/lattice.md#1-an-ordinary-estimate-at-a-prime) associated to the compact real body $`K_\infty`$ and the finite local modules $`K_\ell`$. Write $`\Gamma`$ for the lattice of rational vectors belonging to the local modules at all finite places. Put subscript $`0`$ on the objects of $`X_0`$ and primes on those of the target.

Here are the simultaneous comparisons we use. Apply [the subproduct lemma](../phase-lists/windows.md#1-the-array) to the list $`I_*`$, with its slightly smaller invariant sublist $`I`$. At any ordinary component, except on a set of probability tending to zero, the following hold.

* For a prime $`t\in I`$ the exceptional place $`l_X(t)`$ is defined, $`t\in J_{l_X(t)}`$, where the invariant list $`J_\ell`$ has at most $`r`$ members, and the place is a prime asymptotic to $`t`$, uniformly. For each squarefree product $`v`$ of primes in $`I`$ coprime to $`t`$ one has

```math
t K_\ell(D_v X)\subseteq K_\ell(D_{tv} X),\qquad
[K_\ell(D_{tv} X):t K_\ell(D_v X)]=\ell^{1_{\{\ell=l_X(t)\}}}. \tag{8}
```

The exceptional place is unchanged when computed at $`D_v X+b`$ with $`b`$ an integer finite translation.
* One has $`K_\infty(D_v X)=vK_\infty(X)`$ for every such product including those containing $`t`$. This follows by successive restrictions since every prime used lies outside the [invariant list for the low places](../prime-layers/choices.md#1-lists-fixed-throughout-the-process), including the real place. Also for fixed $`B\ge1`$, simultaneously at all $`t\in I`$ the [overlap statistic](../prime-layers/short.md#1-phase-and-lattice) satisfies $`a_B(D_t X)\ge a_B(X)-o(1)`$.

Use these conclusions both at $`X'_q`$ and at $`X_0`$. For the former, uniform absolute continuity in [Exchange §3](exchange.md#3-the-target-measure) applies. For the latter use [(3) of Exchange](exchange.md#1-agreement-estimates) on the **source**, excluding primes $`p`$ at which they fail at $`D_{1/p}(X-j_0)`$. Indeed for fixed $`p,j_0`$ and ordinary component law this has ordinary component distribution. Thus (3) and the bound on the coefficient of each prime in (4) of Exchange give vanishing loss. Also require $`p\in I`$ at the source and all $`q_j\in I`$ at the target. The omitted primes have reciprocal sum $`o(1)`$ by construction, so this again costs vanishing mass by the same estimate at the two ends. The list is invariant under the changes.

Since integral finite translations leave the modules and body unchanged, we now have

```math
\begin{split}
&p\Gamma_0\subset\Gamma,\qquad
[\Gamma:p\Gamma_0]=l=l_{X_0}(p)\sim p,\qquad q\Gamma_0\subset\Gamma',\\
&K_\infty=pK_{\infty,0},\qquad K_\infty'=qK_{\infty,0}.
\end{split} \tag{9}
```

Here the lattice index follows by Chinese remaindering. In particular the [digit rule](../phase-digits/place.md#2-the-digit-at-a-pair) succeeds with this $`l`$. The kernel of $`\gamma_p`$ at that place is $`pK_{l,0}`$.

## 2. No marked prime nearby

Fix a constant $`B\ge1`$ for the norms of the target rows. Given any desired small upper bound on lost mass, require $`a_B(X'_q)\ge2a_*`$ for sufficiently small fixed $`a_*>0`$. This is possible by positivity of the statistic and uniform absolute continuity. At a component $`X'`$ mark $`t\in I`$ if

```math
a_B(D_t X')\ge a_*,\qquad
\exists\, 0\ne w\in\Gamma^*(D_t X'):
  \quad \|w\|_{*,D_t X'}\le B,\quad |wu|\le B/t,
```

where $`u`$ denotes the drift of the coset. The [small pairing estimate](../prime-layers/short.md#2-a-count-in-a-time-interval) gives probability $`O_{B,a_*}(1/t)`$ at each prime in ordinary component law, by invariance under $`D_t`$.

For the $`h`$-th prime of the product in Exchange §2, put $`b_0=0`$ and

```math
L_h=10k J^{b_{h-1}}\qquad(1\le h\le k).
```

At the target require that there be **no** marked prime $`t`$ with

```math
|\log t-\log q_h|\le L_h \tag{10}
```

for any $`h`$.
This costs vanishing mass. Indeed for a prescribed prime $`s`$ in the range of $`q_h`$, $`\log s\gg J^{a_h}`$ and the reciprocal sum of primes in the indicated interval around it is $`O_k((1+L_h)/\log s)=o(1)`$ uniformly. Sum over dyadic intervals using the prime upper bound. Thus the probability in ordinary component law that there is a mark in this interval is $`o(1)`$ uniformly. The target assertion follows from (7) and (3) of Exchange.

## 3. A bound for each pulled row

Fix the source data, $`i,p`$. At each product $`q`$ choose any one translation $`b=b_q`$, and keep only targets meeting §§1–2. For any nonzero rational row $`d`$ the number of different remaining products $`q`$ with

```math
d=(q/p)w_q,\qquad
w_q\in(\Gamma'_q)^*,\qquad \|w_q\|_{*,X'_q}\le B \tag{11}
```

is at most $`(1+kr)^k`$. Here $`\Gamma'_q`$ is the lattice of the target with product $`q`$.

For two such products $`q,v`$ let $`g=(q,v)`$, $`Q=q/g`$, $`V=v/g`$. The argument for [repeated characters](../phase-lists/exchange.md#3-counting-repeated-frequencies) gives that each prime $`t\mid V`$ either belongs to

```math
\bigcup_{s\mid q,\ s\ {\mathrm{prime}}}J_{l_{X_0}(s)}
\tag{12}
```

or is marked at $`X'_q`$.
Indeed suppose $`t`$ lies outside (12) and put $`l'=l_{X'_q}(t)`$. Away from $`l'`$, the row $`w_q/t`$ is integral on $`K_\ell(D_tX'_q)=tK_\ell(X'_q)`$. At $`l'`$ none of the prime divisors of $`Q`$ has exceptional place $`l'`$ in $`X'_v`$, since its place is unchanged from $`X_0`$ whereas $`t\in J_{l'}`$. By (8),

```math
(V/t) K_{l'}(D_t X'_q)\subseteq K_{l'}(D_V X'_q)
  =K_{l'}(D_Q X'_v)=Q K_{l'}(X'_v).
```

Use $`w_q/t=(V/t)w_v/Q`$ to get integrality here too. Its norm in $`D_t X'_q`$ is at most $`B`$ by the real scaling, and its pairing with $`u`$ is bounded by $`B/t`$. The overlap estimate now gives the mark.

Arrange the products satisfying (11) in a tree by reading their primes in order $`k,k-1,\ldots,1`$. At any occupied node with $`h`$ the next index, choose one product $`q`$ below the node. Any other product $`v`$ below it with $`v_h\ne q_h`$ satisfies $`v_h\mid V`$ since the factor ranges are disjoint. Moreover

```math
|\log v_h-\log q_h|
  \le \log 2 + 2\sum_{j<h}J^{b_j}\le L_h
```

because the higher primes are identical. By (10), $`v_h`$ is unmarked at the chosen target. Thus it belongs to (12), of size at most $`kr`$. This bounds branching by $`1+kr`$ throughout and proves the assertion.
