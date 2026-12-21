# Counting bins with several assigned denominators

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

A rational approximation at a row passes to a bin under each of the row's prime labels. The same denominator can serve many rows. Here we restrict the set of labels available at one denominator, by first comparing assignments on pairs of labels and then following paths that keep a label fixed.

## 1. Statement

Use the graph of [Rational Assignments §§1–2](../rational-tags/README.md#1-two-levels-of-bins) through (2), with the conventions of [Agreement of rational values](../coherent-labels/README.md#1-unrestricted-common-neighbors). In particular

```math
\begin{gathered}
8/3\le k\le3,\qquad 1/4\le t\le1/3,\qquad
K\asymp_*P^k,\quad \ell\asymp_*P^{1-t},\quad R=K(\ell/P)^2,\\
Q\asymp_*P^{k-1/3},\qquad Y=P Q,\qquad X=P Y,\qquad T=P X,\\
t\le c\le c'\le c+1/3-t,\quad 0\le e\le D,\quad \rho=t+c+D.
\end{gathered}
```

All exponents in this paper allow uniform subpower factors as $`P\to\infty`$, written with $`\lesssim,\gtrsim,\asymp_*`$. We may pass to subsequences.

**Theorem 1.** Suppose

```math
c+3t+2D-e>4/3. \tag{1}
```

Then

```math
k\ge 2+\rho,\qquad 5c+D\le7/3. \tag{2}
```

**Corollary 2.** Without (1) we have

```math
c\le \max\{4/3-3t,\min(7/15,k-2-t)\}.
```

At $`t=1/3`$ this gives $`c=c'\le\min(7/15,k-7/3)`$, and if $`k=8/3`$ we must have $`D=e=0`$. Indeed when (1) fails use $`e\le D`$, and when it holds apply (2). This improves the bound $`1/2`$ at $`t=1/3`$ in [the previous estimate](../coherent-labels/README.md#1-unrestricted-common-neighbors). The graph with $`c=1/3`$ and $`D=e=0`$ is still allowed by these estimates.

[Assigned edges](edges.md) retains information about which labels and denominators can occur together in the exact assignments. [Two lower bounds](lower.md) uses the simultaneous occurrence of distinct denominators and the number of assigned values at a product bin. [Three and four steps](paths.md) proves the two inequalities in (2).

## 2. Finite checks

Run the [diagnostics](check_bins.py) using Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_bins.py
```

* At denominators $`8,9,12,19`$ the script tests $`1{,}920`$ three-edge paths and $`3{,}840`$ four-edge paths. The displacement strip has nonzero error in $`5{,}376`$ tests. There are $`3{,}252`$ determinant comparisons between product pairs at the same endpoints.
* At denominators $`29,31,37,41`$ there are $`4{,}688`$ ordered pairs of labels. The script checks the two branches and congruences in (10), then groups consecutive numerators in fours to test membership counting with repeated vertices. It finds $`1{,}003`$ vertices with $`1{,}071`$ memberships, including $`31`$ bins with more memberships than vertices.
* In $`27`$ examples with more than one assigned value, the script counts $`11{,}607`$ ordered pairs, including diagonals, that agree on the value at one link. In all $`27`$ cases the upper bound using the label sets and incidence counts is strict.
* With mesh denominator $`60`$ the script checks $`20{,}601`$ settings of $`t,c,D,e`$ with $`\rho\le1`$. Among the $`121{,}135`$ extensions by $`u`$ after imposing (1), $`4{,}611`$ pass the necessary four-step comparisons. Three reach equality in $`5c+D\le7/3`$.

The checks test the finite identities and numerical implications. They do not establish the asymptotic bounds.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
