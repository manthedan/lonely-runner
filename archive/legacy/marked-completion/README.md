# A selected progression count against a sparse pair at large common divisors

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

We prove a mixed third moment in limiting laws. The result permits an arbitrary selection in one progression and any fixed polynomial bound on speeds. We impose two hypotheses on divisibility, one for the sparse list and one comparing it to the progression.

## 1. The theorem

Take the observations of [the conditional first moment with line colors](../free-colors/README.md#1-substitution-lemma). Use one progression presentation in horizontal dimension at least two. Its horizontal indices $`j`$ in one fixed layer give speeds

```math
v_N(j)=s_N j+h_N
```

with integer row $`s_N`$ and integer $`h_N`$. Use fixed windows, all principal levels, and the original integral indices. Require polynomial bounds on the speeds in fixed windows.

Take $`W=W_N`$ of at most $`N`$ distinct positive integers bounded by a fixed power of $`N`$, with additive energy $`o(N^3)`$. Elect the smallest speed at each rational center of $`W`$. At a winning hit from $`w`$ with numerator $`n`$ use any interval $`I_w`$ in a fixed bounded range for $`N(wt-n)`$, possibly empty. Write $`X_I`$ for this count, $`m_I`$ for its limiting mean and

```math
Y_{I,J}=X_I X_J-X_{I\cap J}
```

for the ordered count on distinct centers. Use uniform time, lifted to a period $`N!`$ as usual.

1. Require [bounded groups](../dilation-groups/groups.md#1-statement) for the election. Thus partition $`W`$ into groups $`b_c A_c`$ with $`A_c`$ contained in a fixed finite set of positive integers. The expected number of winning hits changed by electing in each group separately tends to zero by (1) there.
2. Take a set of primes $`\mathcal P`$ and fixed positive integers $`a_p`$ on that set. Require

```math
\limsup_{x\to\infty}\frac{\sum_{p\in\mathcal P,\ p\le x}1/p}{\log\log x}=1.
```

For each $`p\in\mathcal P`$ assume $`p^{a_p}`$ divides every entry of $`s_N`$ and $`h_N`$ eventually. On the sparse list require

```math
\lim_{\substack{p\to\infty\\p\in\mathcal P}}
  \limsup_{N\to\infty}
  \frac1N\#\{c:p^{a_p}\mid b_c\}=0. \tag{1}
```

For example $`a_p=1`$ applies when the progression is multiplied by a growing primorial and the sparse bases have limiting divisibility proportions $`O(1/p)`$.

Both hypotheses are allowed in approximation. For each $`\epsilon>0`$, on a further subsequence of every subsequence, one may discard $`\epsilon N`$ speeds to meet them, with parameters depending on $`\epsilon`$. The counts still use the original election.

Let $`T_f`$ be the raw count on any selection among positive labels of the indicated progression layer in a fixed window, with bounded horizontal weights and arbitrary bounded deterministic error intervals as above. One may impose any fixed divisibility $`m\mid n`$ on its numerator. We also allow a winner count from electing within such a selection, using finitely many layers if each meets the assumptions.

**Theorem.** In every joint limit,

```math
\mathbb E[Y_{I,J}T_f]=m_I m_J\,\mathbb E T_f. \tag{2}
```

This gives an instance of (5) of [the mixed covering argument](../mixed-subcover/setup.md#2-counts-and-conditioning) beyond the height range of [the single-grid estimates](../relative-grid/README.md#2-bounds-under-a-pair-hypothesis). We do not impose a lower bound on reduced pair heights. The argument leaves the unrestricted mixed estimate and the sparse third factorial moment open.

## 2. Method

* [The incidence and its operator](incidence.md) represents the discrepancy by a contraction. A physical bound makes the discrepancy small on simultaneous real dilations. We seek commutation with these dilations.
* [The sparse valuation profiles](profiles.md) first reduces to two parts of the sparse list whose base valuations have a common typical value at each relevant prime. Excess valuations can vary considerably over the groups.
* [The prime projections](projections.md) use three alternatives per prime. An excess valuation forces one alternative. [The logarithms of subset products](aliases.md) controls the frequency coincidences this can cause.
* [Completing the choices at forced primes](completion.md) inserts terms whose physical contributions are negligible. This makes the matrix governing all choices a tensor product.
* [The trace estimate](trace.md) uses permutation symmetry twice, before and after averaging over ordinary prime choices. [The numerical bound](rate.md) gives strict exponential decay for every size of the set of excess valuations.

The proof uses the [rational incidence and affine Gram argument](../relative-allocation/application.md), its [prime projections](../relative-allocation/channels.md), and [conditional moments for arbitrary affine copies](../slope-colors/affine.md). We include the finite matrix argument here.

## 3. Checks

Run the scripts with Python 3.10 or later and assertions enabled.

* [The tensor check](check_tensor.py) expands the inserted terms on small sets and checks the projected trace algebra.
* [The numerical certificate](check_rate.py) uses rational arithmetic to check the strict inequality of the last step. The displayed elementary bounds there give the same comparison without numerical optimization.
