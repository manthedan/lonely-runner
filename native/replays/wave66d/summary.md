# Wave 66D Summary — Composite-$`q`$ Protected-Fiber Sieve

## Core Results

For any size-$`k`$ set $`V \subset \mathbb{Z}_{>0}`$ ($`k \ge 4`$), $`\delta = \frac{1}{k+1}`$, and integer $`2 \le q < \frac{k+1}{2}`$, averaging $`t_a = a/q + u`$ over $`a \in (\mathbb{Z}/q\mathbb{Z})^\times`$ for $`u \in G_\delta(V_q)`$ (with $`V_q = \emptyset`$ imposing no constraint) yields the exact unit-coset hierarchy

```math
E_q(V; u) \le S_q^{\mathrm{sharp}}(V; u) \le S_q(V; u) \qquad (u > 0),
```

where $`E_q(V; u) = \sum_{v \in V \setminus V_q} I_q(v, u)/\varphi(Q_v)`$ ($`Q_v = q/\gcd(v, q)`$), $`S_q^{\mathrm{sharp}}`$ uses the exact per-speed protection threshold $`vu < 1/Q_v - \delta`$, and $`S_q`$ uses the coarse cutoff $`v < 1/((k+1)u)`$.

Integrating $`1 - E_q^{\mathrm{strict}}(V; u)`$ over $`G_\delta^{\mathrm{strict}}(V_q) \cap [0, T]`$ via the shifted-origin measure bound (Step 3) and the exact piecewise-linear kernel $`h_Q(X)`$ (Step 4: $`h_Q(X) < \frac{Q}{\varphi(Q)}X`$ and $`h_Q(X) \le X + 1 - \frac{1}{Q} - \delta < X + 1`$, with equality in the weak bound at $`Q = 2, \delta = 1/7, X = 9/14`$) produces a master composite-$`q`$ integral law (`THM_W66D_INTEGRAL_LAW`) together with structural collapse theorems and exact barriers:

1. **Qualitative Structural Collapse (`THM_W66D_STRUCTURAL_COLLAPSE`):**
   - **Composite-$`q`$ Multi-Grid Strict LRC:** Every size-$`k`$ subset $`V \subset \mathcal{G}_q(M) = \bigcup_{d \mid q} d[1, M]`$ ($`2 \le q < \frac{k+1}{2}`$) with $`1 \le M < \frac{(k+1)(k+1-q)}{3k+1-2q}`$ (in particular $`M \le \frac{k+1}{4}`$ for every $`q < \frac{k+1}{2}`$; the special case $`M = \lfloor k/4 \rfloor`$ unites $`\tau(q)`$ dilated grids with height $`q\lfloor k/4 \rfloor \le k^2/8`$, while the wider bound permits e.g. $`k = 90, q = 45, M = 23`$ with $`qM = 1035 > k^2/8`$) satisfies strict LRC $`L(V) > \frac{1}{k+1}`$ with explicit positive measure $`p_{k+1}(V) > 0`$. With an arbitrary-height outsider set $`B = V \setminus \mathcal{G}_q(M)`$, either $`V_q = \emptyset`$ or the combined budget on $`(M, |V_q|, B \setminus V_q)`$ strictly below $`1`$ yields $`L(V) > \frac{1}{k+1}`$ and $`p_{k+1}(V) > 0`$.
   - **Polynomial-Height & Sparse-Divisibility Quantile Spread:** Via self-contained elementary Chebyshev/Bertrand primorial bounds ($`2^{x/13} \le \prod_{p \le x} p < 2^{2x}`$ for all real $`x \ge 2`$), any set $`V`$ with $`L(V) \le \frac{1}{k+1}`$ and height $`H = \max V`$ must satisfy, for every $`\beta \in [0, 1/2)`$ ($`\eta = \frac{1-2\beta}{4}`$, $`P_0 = 2`$ if $`\beta = 0`$ else $`\max(2, \lceil 1 + 2\beta/\eta \rceil)`$),

```math
\frac{v^{(k - \lfloor \beta k \rfloor)}}{v^{(1)}} > \frac{\eta^2 (k+1)}{(1+\eta)\left(13\log_2 H + (26 P_0 + 1)\eta\right)},
```

This forces $`\Omega((1-2\beta)^2 k / (A \log k))`$ spread at polynomial height $`H \le k^A`$. Independently of $`H`$, $`N(P_0, P_1) = \#\{p \text{ prime} : P_0 \le p \le P_1\} < \max_{v \in V}\omega(v)/\eta`$, and when every prime $`p \ge P_0`$ divides at most $`\eta(k+1)`$ speeds (e.g. pairwise-coprime sets when $`\eta(k+1) \ge 1`$), Bertrand at $`n = P_0 - 1`$ forces linear spread $`\frac{M_\beta}{v^{(1)}} > \frac{\eta(k+1)}{2(1+\eta)(P_0 - 1)}`$.

2. **Exact Barriers & Singer-Lift Separation (`BARRIER_W66D_PROTECTED_FIBER`):**
   - **Linear-Height Split-Block (`EX_W66D_SPLIT_BLOCK`):** $`V_{\mathrm{split}}(k, M) = [1, \lfloor k/2 \rfloor] \cup \{M+1, \dots, M+\lceil k/2 \rceil\}`$ ($`M = Ck - \lceil k/2 \rceil`$, every $`C \ge 2`$) keeps $`S_q(V; u) \ge \tau(q)-1 \ge 1`$ and $`S_q^{\mathrm{sharp}}(V; u) \ge 1`$ simultaneously for all $`2 \le q < (k+1)/2`$ and all $`u \in G_\delta(V_q) \cap (0, \infty)`$. At $`k = 60`$ and $`C \in \{3, 4, 6, 10, 20\}`$, the smooth 2-grid consisting of $`[1, 30]`$ together with the first $`30`$ multiples of $`2C`$ strictly above $`30`$ keeps coarse $`S_q \ge 15/14 > 1`$ yet collapses to $`S_2^{\mathrm{sharp}}(u_{\min}) = 0`$.
   - **Polynomial-Height Two-Tier Prime Tail (`EX_W66D_TWO_TIER_PRIME`):** For every $`k \ge 12`$, $`V = A \cup B`$ with $`A = (\lfloor k/4 \rfloor, \lfloor k/2 \rfloor]`$ and $`B`$ a pigeonhole-selected set of $`k - |A| \ge (3k-2)/4`$ primes in $`[k^3, 2k^3]`$ satisfies $`\gcd(V) = 1`$, $`\max V \le 2k^3`$, and $`L(V) \ge 1/4`$, while simultaneously for every $`2 \le q < (k+1)/2`$:
     - $`S_q(V; u) \ge S_q^{\mathrm{sharp}}(V; u) \ge \frac{3}{2} - \frac{1}{k} > 1`$ for all $`u \in G_\delta(V_q) \cap (0, \infty)`$;
     - $`\frac{\int_0^T E_q(V; u)\,du}{\mathrm{meas}(G_\delta(V_q) \cap [0, T])} > \frac{(3k-2)(k-1)}{2k(k+1)} > 1`$ for every $`T > 0`$ with positive denominator;
     - $`\mathbb{E}[E_q(V; u) \mid G_\delta(V_q) \cap [0, 1]] > \frac{3k-2}{2(k+1)}(1 - \frac{k+1}{2k^2}) > 1`$.
   - **Singer-Lift Separation (`EX_W52C_SINGER`):** On `{5, 8, 9, 23, 28, 30}` ($`k = 6, \delta = 1/7`$), pointwise sums at $`u_{\min}`$ fail ($`S_2 = 2`$, $`S_3 = S_2^{\mathrm{sharp}} = S_3^{\mathrm{sharp}} = E_2 = E_3 = 1`$), while conditional integration clears both moduli: $`\mathbb{E}[E_3 \mid G_{1/7}(V_3) \cap [0, 4/189]] = \frac{1025}{1288} < 1`$ and $`\mathbb{E}[E_2 \mid G_{1/7}(V_2) \cap [0, 1]] = \frac{10796}{12397} < 1`$. Across all 14 Wave 52C `level>=2` Singer lifts for $`r \in \{3, 4, 5\}`$, testing the two windows $`T \in \{1, \min(1, (1/q - \delta)/\min V_q)\}`$ per modulus $`2 \le q \le \lfloor k/2 \rfloor`$ clears 10 of 14 (including both $`r = 5`$ lifts).

3. **Open Bridge (`OPEN_W66D_COMPOSITE_JOINING`):** `BARRIER_W66D_PROTECTED_FIBER` blocks pointwise envelopes $`S_q, S_q^{\mathrm{sharp}}`$, the unrestricted-numerator outer ratio $`\int_0^T E_q / \mathrm{meas}(G_\delta(V_q) \cap [0, T])`$, and the full-circle conditional expectation $`\mathbb{E}[E_q \mid G_\delta(V_q) \cap [0, 1]]`$ on `EX_W66D_TWO_TIER_PRIME`, whereas short-window restricted conditional averages $`\mathbb{E}[E_q \mid G_\delta(V_q) \cap [0, T]]`$ are not ruled out (e.g. $`k = 12, A = \{4, 5, 6\}, B = \{1733, 1747, 1759, 1783, 1831, 1867, 1877, 1879, 1889\}`$ has $`L \ge 1/4`$ at $`1/12`$, and at $`q = 2, T = 1/52 + 1/181688`$ achieves $`E_2 = 0`$ on measure $`1/181688 > 0`$). Possible ways to bypass the barrier on rough high tails include restricted short-window conditional averages, multi-modulus fiber joining, or second-moment correlation between $`G_\delta(V_q)`$ and $`I_q(v, u)`$.

## Deliverables & Verification
- `blueprint.md` — self-contained 12-step proof DAG (including self-contained Chebyshev/Bertrand proofs).
- `delta_claims.jsonl` — 4 typed cards (`THM_W66D_INTEGRAL_LAW`, `THM_W66D_STRUCTURAL_COLLAPSE`, `BARRIER_W66D_PROTECTED_FIBER`, `OPEN_W66D_COMPOSITE_JOINING`).
- `delta_objects.yaml` — 2 proto-definitions (`OBJ_W66D_FIBER_SIEVE`, `OBJ_W66D_MULTIGRID`) and 2 witness families (`EX_W66D_SPLIT_BLOCK`, `EX_W66D_TWO_TIER_PRIME`).
- `verify.py` — self-contained exact `Fraction`/`int` verifier passing `--strict` AST check and isolated execution under `python3 -OB`.
- `manifest.sha256` — SHA-256 checksums for the 5 companion files.
