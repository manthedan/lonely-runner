# Exact placement comparison

The [asymptotic proof](blueprint.md) needs the uniform penalty of [D7–8](../consecutive/blueprint.md) and the classical estimates cited in P4. The following finite comparison needs only [the original interval equations X2–3](../switch/blueprint.md). It tests the particular policy of doubling every omitted speed. [Pezzullo §6.1](https://hexagonmath.org/pdf/2612.11205v1#page=12) supplies the antecedent with consecutive omissions.

Let H be the set of omitted **depths**, $`7L<N,\ H\subseteq[1,L]`$, and $`q_d=N-d`$. Rescale the common step to one. For singles at d the exact contribution of a unit F in $`[d,2d)`$ is

```math
\frac{2}{Nq_d}(d/F-1/2)
```

unless F is even and $`i=d-F/2\in H`$, in which case it vanishes. Indeed the only other possible contact has $`j=1`$ in X3, giving exactly this i. It blocks the interval
$`[d/(2(N-i)),(2N-d)/(2(N-i))]`$ in z. This contains the whole candidate interval $`(1/2,d/F)`$, since the upper comparison reduces to $`2(F-d)(N-d)\ge0`$.

For an unordered coprime pair $`e<d`$, use d positive. The two own tests give $`1/2<z<(N+d)/(2(N-e))`$, inside the pair cell since $`7L<N`$. The only remaining possible contact has $`j=1`$ from the midpoint $`(d+e)/2`$. Its lower endpoint is below one half and its upper endpoint is at least one. Thus a midpoint in H cancels the contribution. Otherwise both signs together give exactly

```math
(d+e)/(Nq_d q_e).
```

These are all the terms in [the finite calculation](verify.py).

[Results](results.txt) include the exact gain at $`N=100`$, replacing the omitted depth 11 by 12 in the set of depths 1 through 11. The saving is about 2.79 percent of the old strict length. At 45 and 81 all the tested single changes cost more. The small cases use the independent full interval union, including 77 nonempty sets across three counts. The four larger runs use the exact formulas just given. No claim of global optimality for those finite placements follows.

With Python 3.10+ in this directory and the original relative tree, run

~~~sh
python3 -OB ../../../../check_verifier_ast.py --strict verify.py
python3 -OB -S verify.py | cmp - results.txt
(cd ../.. && sha256sum -c manifest.sha256)
~~~
