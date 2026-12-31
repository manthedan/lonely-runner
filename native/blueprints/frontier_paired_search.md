# Exact optimization for a fixed number of replacements

**1. What the search optimizes.** Start with $`Q,2Q,\ldots,(N-1)Q`$. Remove m terms and insert m distinct positive integers outside that progression. The cost is $`P=N^2p_N`$, where $`p_N`$ is the fraction of times when every speed has distance strictly greater than $`1/N`$ from the nearest integer. Assume $`N>4m\ge4`$.

A depth d means removing $`Q(N-d)`$. A paired search gives each such removal a replacement $`Qt(N-d)`$ with integer $`t\ge2`$ and $`2td<N`$. The [exact algorithm](../replays/frontier_paired_search/search.py) finds the minimum over these choices and one list of pairs $`(d,t)`$. Multiplying every speed by Q preserves the cost.

**2. When this solves the unrestricted problem.** Write L for the number of binary digits of N and l for the number of binary digits of L. Under the following sufficient conditions every unrestricted minimizer is paired, and the paired minimum is the unrestricted infimum.

```math
L\ge64,\qquad L\ge512l^2,\qquad L>131072\,m l.
```

The [proof, E3–9](../replays/frontier_paired_search/blueprint.md) shows how an unpaired omission forces a large contribution even when replacements can have arbitrary height or lie outside $`Q\mathbb Z`$. At fixed m the test passes for all sufficiently large N. The number of bit operations on indices is at most $`(2+m+L)^{O(m\log(2m))}`$. This dependence on m makes some searches impractical. The [platform checks](../replays/frontier_paired_search/isolated/blueprint.md) also document memory and array indexing limits in CPython. [E10–13](../replays/frontier_paired_search/blueprint.md) bound the finite search and give examples.

**3. Try a finite example.** Run this from the repository root.

~~~sh
python3 -OB -S native/replays/frontier_paired_search/search.py 13 2 --mode exact
~~~

The paired minimum is $`13/9`$. Removing indices 10 and 12 and inserting indices 20 and 36 attains it. The size test does not certify unrestricted optimality here. A zero cost always certifies the unrestricted infimum by nonnegativity. At $`N=5,Q=2,m=1`$ the unrestricted competitor replacing 8 by 18 costs $`10/9`$, below the paired minimum $`5/4`$.

**4. Other modes.** The [order calculations](../replays/frontier_paired_search/orders.md) return the first m depths of two specified orders. They need only polynomial time in m and L and carry no guarantee of finite optimality. For the minimum use `--mode exact`. See [input formats and limits](../replays/frontier_paired_search/sources.md) for large integers.

**5. Evidence.** The proof of `THM_FRONTIER_PAIRED_SEARCH` uses the existing cell theorem. It is independent of the asymptotic calibration. The [audit](../replays/frontier_paired_search/audit_report.md) covers the mathematical checks and the repair to the program layout. For the current status see the [graph](../claims.jsonl).

~~~sh
python3 -OB native/reproduce_all.py --wave frontier_paired_search --timeout 300
~~~
