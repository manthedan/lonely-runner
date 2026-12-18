# Choosing root patterns

[Main results and proof index](README.md)

Use [the root classes and the subsequence](cells.md#1-smooth-multiples). Write $`I`$ for a class, $`\omega(u)`$ for the original pattern and $`\theta(u)`$ for any choice of replacement pattern contained in $`I`$ at each root $`u`$ in this class. We suppress the dependence on $`N`$. A sufficient condition for preserving almost coverage is that for each fixed class

```math
\lim_{\eta\downarrow0}\limsup_N
  \frac1N\#\{u\text{ in class }I: g_{I,\theta(u)}(u)<\eta\}=0. \tag{4}
```

Indeed, restrict first to the retained region in [the calculation on cells](cells.md#2-cells). This uses fixed $`\xi,D`$ and hence only finitely many classes. In these classes the roots in (4) account for at most $`D`$ indices each and each index is a candidate for measure at most $`2/N`$. Thus we can make the upper limiting measure of their candidate times arbitrarily small by taking $`\eta`$ sufficiently small. At every remaining retained time where the new list has no hit of multiplicity at most $`T`$, each $`w_i(u_i)`$ in [the product (3)](cells.md#3-replacing-each-line-by-its-conditional-probability) is at least $`\eta`$. Hence this set has measure at most $`\eta^{-(p+1)}o(1)`$ for fixed $`\eta`$. First send $`N`$ to infinity, then $`\eta`$ down to zero, then $`D`$ to infinity and $`\xi`$ to zero. The discarded regions have vanishing cost, so the new list almost covers.

The original pattern itself satisfies (4). In the limiting root law the probability of observing $`\omega`$ when $`g_{I,\omega}=0`$ is zero, by the conditional mean identity. Use the closed inequalities $`g_{I,\omega}\le\eta`$ and then send $`\eta`$ down to zero.

## 1. A structured selection

Order each class's patterns by increasing size with a fixed tie rule. Choose, in the root limit, the first pattern with positive conditional probability. Implement this with a sufficiently slowly decreasing positive threshold on the $`g_{I,\omega}(u)`$, falling back to the empty pattern if necessary. To justify this implementation, use thresholds tending to zero with no limiting atoms in any of the countably many classes or coordinates. At each fixed threshold the choices are structured of degree at most $`p-1`$. Indeed the tests on the structured variables are approximable by continuous functions and then by Lipschitz functions. The choices converge almost surely in the limit model as the threshold decreases. Diagonalize on the finite lists so that the slowly moving choices have the prescribed limiting law jointly with all fixed tests and fixed-threshold choices. Thus (4) holds and at each fixed class the choices remain structured, by approximation with fixed thresholds.

For each fixed $`D`$ this gives structured selections of degree at most $`p-1`$ at the original indices of all groups with $`\max I\le D`$. Pull back by $`u\mapsto m u`$ for each fixed multiplier, using a divisibility condition and polynomial substitution $`u=j/m`$ in the coordinates of the nilsequence, which preserves degree. Errors in index counts transfer under the injection. [The bound (2)](cells.md#1-smooth-multiples) shows that ignoring the remaining groups costs at most $`\epsilon_D`$ in normalized squared error. Therefore the entire selection is structured.

The limiting pattern size at each class is at most the original conditional mean size. Multiplying by root mass, summing over any fixed cutoff and then using (2), we find that the size of the selected list exceeds $`|H|`$ by at most $`o(N)`$. Remove any such excess. This preserves structure and costs $`o(1)`$ in coverage. The last trimming uses no claim about the support of the trimmed patterns.

## 2. Minimal lists

If a fixed class has two patterns $`\omega'\subsetneq\omega`$ with jointly positive conditional probabilities on a set of positive root measure, choose $`\eta>0`$ avoiding limiting atoms such that the event

```math
\omega(u)=\omega,\qquad g_{I,\omega'}(u)>\eta
```

has positive limiting measure in this class. Replace $`\omega`$ by $`\omega'`$ just there. Distinct root groups are disjoint, so this saves a positive fraction of $`N`$ by deletions. Condition (4) holds by the original-pattern observation and the lower bound on the new choices. This contradicts minimality by deletion. The same proof with $`|\omega'|<|\omega|`$ and no containment contradicts minimality in size.

Thus under deletion minimality, the event of a nonempty pattern equals the event of zero conditional probability for the empty pattern in the root limit. Under size minimality the pattern size equals its conditional mean there. Both assertions give degree at most $`p-1`$ approximations on each fixed class by threshold approximation or continuous functions of the $`g`$ variables.
