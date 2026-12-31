# Sharp distinctions in the replacement rule

## E1. One exceptional speed

Use either [the even family](blueprint.md) or [the consecutive family](../consecutive/blueprint.md). Write $`g=2`$ or 1 for the spacing and $`P=N^2p_N/(2m^2)`$. Put $`Q=2,\ q=2^m,\ N=q+gm`$. At all depths except $`gm`$ insert the predicted speeds. At depth $`gm`$, replace the predicted double by the integer speed 1. The race is primitive, with exactly $`N-1`$ moving speeds.

In Q units 1 has numerator 1, and no other insertion is divisible by q once $`q>3g(m-1)`$. Indeed those other normalized labels have shape $`t(q+g j),\ 1\le j\le m-1,\ t=2,3`$, so their residues are positive and below q. Therefore (A7) and its consecutive version give

```math
P-P_*=\frac{Ng}{qm}\sum_{\substack{gm\le F<N\\ F\ {\mathrm{odd}}}}1/F+O(1/m)
\ \longrightarrow\ \frac g2\log 2.
```

The sum is $`\tfrac12\log(N/(gm))+O(1)`$ by the ordinary harmonic estimate. Taking $`q=2^{m^2}`$ instead makes the extra normalized price diverge. The same example works at $`Q=1`$ using the integral insertion $`N+1`$ whose residue is $`gm+1`$, below q for large m. A count of changed sites cannot replace the second condition in A2. This also rules out unconditional leading-order stability under arbitrary edits of $`o(m)`$ inserted labels.

[The finite tests](results.txt) use doubles at the other sites and compare the **central term** to its formula for 13 cases, retaining a small counterexample to dropping the size qualification. At $`m=3,g=2,N=14,q=8`$, the normalized double of 12 is divisible by 8. This was caught in the initial test, so the final control requires the overlap at 14. The proof above about the predicted choices has its own factor 3 in the displayed size restriction.

## E2. A single five

Even with bounded heights, exact binary reduction fails arbitrarily far along the family. See [Z8](../switch/menu.md). At N of the form $`2+\prod_{p\le6m}p`$ the first site has no unit supporting its extra length but has an outgoing contact on the second site available to multiplier 5 alone among 2,3,5. The discrepancy is real in exact integer races, and costs a vanishing amount on the scale of A1. The replay at $`N=212,m=2`$ checks the improvement $`107/23150400`$ over the best binary assignment.

## E3. Strict versus closed

At $`N=8,q=6`$, doubling that single deleted entry gives zero strict length and a closed solution at $`1/8`$. This is also the small boundary in [Alvarez's classification](https://github.com/Gusanidas/lonely-runner-classification#the-classification). The positive limiting constants in A1 and D1 pertain to growing m in the stated patterns. They imply neither a finite threshold for every pattern nor a resolution of unrestricted Lonely Runner.
