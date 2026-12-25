# Wave 79E · Conductor-Free Unit-Mean Extension, $`S_r^\perp`$ $`\rho`$-Cliff Transport, and Middle-Mass Laws

*Exact rational constants throughout. New claims are `AUDITED` (one `OPEN` bridge). Zero finite-conductor or support assumptions in §§A–D.*

## A. `THM_W79E_UNIT_MEAN_EXT` — Unit-Mean Strip Extended to $`2 < C \le 23/8`$

**Step 1 [setting, THM_UNIT_MEAN, THM_UNIT_PRESSURE].**
Fix $`2 < C \le 23/8`$. For $`C \le 9/4`$ retain `THM_UNIT_MEAN` verbatim on $`(7/4, 2)`$.
For $`9/4 < C \le 23/8`$, put $`a = (3 - C)/3 \in [1/24, 1/4)`$ and $`W_C = (2 - a, 2)`$.
Let $`V_n \subset [1, Cn]`$, $`|V_n| \le n + o(n)`$, $`p_n(V_n) \to 0`$, with Case 1 weak profile $`f \in [0, 1]`$ on $`[0, C] \times \widehat{\mathbb Z}`$ (extended by zero).
Write $`B = \mathbb Z_2 \times \mathbb Z_3`$, $`G = \prod_{p \ge 5} \mathbb Z_p`$, $`F(q, r) = \int_G f(q, r, u)\,du`$.
`THM_UNIT_PRESSURE` (1) holds for all $`2 < C < 3`$, so the essential infimum $`\beta`$ of $`F`$ on $`W_C \times B^\times`$ satisfies $`\beta > 0`$.

**Step 2 [1, THM_PIVOT_PRICE, THM_ALL_RAYS, THM_FOUR_RAYS, THM_TERNARY_CARRY].**
For $`q = 2 - d \in W_C`$ ($`0 < d < a`$), $`r \in B^\times`$, $`m = F(q, r)`$, put $`Z(v, s) = F(v, s) + F(q - v, r - s) + F(q + v, r + s)`$ on $`0 < v < q/2`$, $`s \in B`$.
Since $`3q/2 > 3 - 3a/2 > 3 - 3a = C`$, $`\int Z\,dv\,ds \le 1`$, and $`2q - v > 3q/2 > C`$, so unshifted frames at $`(q, v)`$ give $`Z(v, s) \ge 1 - \epsilon_3(m)`$, $`\epsilon_3(m) = (m/0.546)^{40}`$.
For $`0 < h < d`$, $`x = (q - h)/2`$, every open inequality of `THM_UNIT_MEAN` Steps 4–5 holds on $`9/4 < C \le 23/8`$:
$`q + 2h < 2 + a \le C`$; $`q - 2h > 2 - 3a > 1`$; $`2(q - h) - h > 4 - 5a > C`$; $`q + x = (3q - h)/2 > 3 - 2a > C`$; $`3x > 3 - 3a = C`$; $`C + 2h < 3 - a < 3`$.
Hence `THM_UNIT_PRESSURE` Steps 2–5 and `THM_ALL_RAYS` yield $`Z(h, s) + Z(2h, 2s) + Z(x, t) \ge 4 - \epsilon_5(m)`$, $`\epsilon_5(m) = (m/0.486)^{40}`$ (for $`s`$ odd at $`2`$).

**Step 3 [2].**
Put $`\ell = \max(d, a - d) \ge a/2`$ and take $`0 < h < \ell/2 \le a/2`$ with $`3 \mid s`$, $`\nu_2(s) \in \{2, 4, \ldots\}`$.
Then $`C + 4h < 3 - a < 3`$ gives $`F(h, s) + F(2h, 2s) \ge 1`$, so one slot has $`F \ge 1/2`$, and choosing $`q + v`$ (if $`d \ge a - d`$) or $`q - v`$ keeps both hits in $`W_C`$.
If $`\beta < 5/12`$, the `THM_FOUR_RAYS` and `THM_TERNARY_CARRY` argument of `THM_UNIT_MEAN` Steps 6–7 gives $`Z(v, w) \ge 1 + \beta/5`$ on that slot.
Since $`x > 1 - a > 2a > 2d`$, all five slots are disjoint, giving $`1 \ge q/2 + d/2 + \ell\beta/180 - d\epsilon_5(m)/2 - \epsilon_3(m)`$.
As $`\ell \ge d`$ and $`\ell \ge a/2 \ge 1/48`$, letting $`m \downarrow \beta`$ yields $`\beta/180 \le \epsilon_5(\beta)/2 + (2/a)\epsilon_3(\beta) \le \epsilon_5(\beta)/2 + 48\epsilon_3(\beta)`$.
Since the right side divided by $`\beta`$ increases in $`\beta`$ and fails at $`\beta = 5/12`$ (exact check in `verify.py`), $`F(q, r) \ge 5/12`$ a.e. on $`W_C \times B^\times`$.
Hence $`U_C := \int_{W_C,\,6\text{-units}} f \ge 5a/36`$, giving $`U_{7/3} \ge 5/162`$, $`U_{5/2} \ge 5/216`$, $`U_{8/3} \ge 5/324`$, $`U_{23/8} \ge 5/864`$.
Obstruction-first check: `EX_F_KILL_TWO_SIDED` at $`C = 14/5 \in (8/3, 23/8)`$ ($`\varepsilon = 1/60`$, mass $`59/60 < 1`$) fills $`(7/5, 2) \supset (29/15, 2)`$, so $`F = 1 \ge 5/12`$ on $`W_C`$ and it passes.

## B. `THM_W79E_ORTHO_CLIFF` — Conductor-Free $`S_r^\perp`$ $`\rho`$-Cliff Law

**Step 4 [THM_ALL_RAYS].**
Let $`f : [0, C] \times \widehat{\mathbb Z} \to [0, 1]`$ ($`C > 2`$) be an actual weak profile.
In addition to the retained primes, require d_i to be a unit at 2 for parity and at 2 and 3 for mod 6. Signs ±1 suffice.
Take any strict `THM_ALL_RAYS` $`m`$-hit frame $`(x_0, \ldots, x_{m-1})`$ of **singleton rays** (each hit is a distinct non-multiple ray carrying an individual value $`f(x_i, \ell_i(r, s))`$; $`m = 3`$: $`O, M, X, F_3`$; $`m = 4`$: $`F`$) with primitive inputs $`(r, s)`$ and partner marks $`\ell_i(r, s) = c_i r + d_i s`$ where each $`d_i`$ is a unit on $`G`$ (and $`d_i \in \{\pm 1\}`$ when preserving a single mod-$`2`$ or mod-$`6`$ target class without density inflation; in particular all $`d_i = \pm 1`$ for $`O, M, X, F_3`$ on any pivot and for $`F`$ on pivots $`x, q`$).
By `THM_ALL_RAYS`, for a.e. $`(x_0, \ldots, x_{m-1})`$ in the strict shear cell and a.e. primitive $`(r, s)`$, either some $`f(x_i, \ell_i(r, s)) = 1`$ or $`\sum_{i=0}^{m-1} f(x_i, \ell_i(r, s)) \ge 2`$.
Hence $`f(x_0, r) < 1`$ implies $`\sum_{i=1}^{m-1} f(x_i, \ell_i(r, s)) \ge 1`$ for a.e. $`s \in S_r^\perp := \{s : (r, s) = 1\}`$.

**Step 5 [4].**
Write $`g_a(x) = \mathbb E[f(x, r) \mid r \equiv a \pmod 6]`$, $`\mu_0 = E`$, $`\mu_1 = O`$, $`\rho_{\mathrm{odd}}(r) = \prod_{p \mid r,\, p \ge 3}(1 - 1/p)`$, $`\rho_{\ge 5}(r) = \prod_{p \mid r,\, p \ge 5}(1 - 1/p)`$.
Fix $`a, b \in \mathbb Z/6\mathbb Z`$ with $`\gcd(a, b, 6) = 1`$. Given $`r \equiv a \pmod 6`$, the event $`\{s \equiv b \pmod 6,\, \gcd(r, s, G) = 1\}`$ has conditional probability $`\rho_{\ge 5}(r)`$ inside $`\{s \equiv b \pmod 6\}`$.
Since $`s \mapsto c_i r + d_i s`$ preserves Haar measure on $`G`$ and maps $`b`$ to $`c_i a + d_i b \pmod 6`$, integrating Step 4 and dropping the coprimality cap gives

```math
\rho_{\ge 5}(r) \le \sum_{i=1}^{m-1} g_{c_i a + d_i b}(x_i) \quad (f(x_0, r) < 1).
```

For the mod-$`2`$ **parity projection**, fix a primitive parity pair $`(a \bmod 2, b \bmod 2) \neq (0, 0)`$ with partner coefficients $`d_i`$ that are **units at all odd primes**; integrating over $`\{s \equiv b \pmod 2,\, \gcd(r, s, \prod_{p \ge 3}\mathbb Z_p) = 1\}`$ yields $`\rho_{\mathrm{odd}}(r) \le \sum_{i=1}^{m-1} \mu_{c_i a + d_i b \bmod 2}(x_i)`$ when $`f(x_0, r) < 1`$.
Averaging over $`x_1`$ in any open slice $`I`$ (by Fubini) replaces the right side by its $`I`$-average $`T_{a,b}(x_0)`$.
Writing $`\Phi_5(\tau) = \Pr_{G}(\rho_{\ge 5} \le \tau)`$ and $`\Phi_3(\tau) = \Pr_{\mathrm{odd}}(\rho_{\mathrm{odd}} \le \tau) = 1 - G(1 - \tau)`$ (`OBJ_W36B_UNIT_LAW`), we obtain

```math
1 - g_a(x_0) \le \Phi_5(T_{a,b}(x_0)), \qquad 1 - \mu_{a \bmod 2}(x_0) \le \Phi_3(T_{a \bmod 2,\, b \bmod 2}(x_0)).
```

**Step 6 [5, verify.py].**
Exact integer DP over primes $`\le 499`$ ($`K = 1000`$, scale $`10^{12}`$, degree-$`5/6`$ Taylor bounds on $`\exp`$, telescoping tail $`\mathbb E[1 - \rho_{>499}] \le \sum_{p>499} 1/(p(p-1)) \le 1/998`$) yields certified upper bounds (verified in `verify.py`):
$`\Phi_3(1/2) \le 13/200`$, $`\Phi_3(3/5) \le 19/100`$, $`\Phi_3(2/3) \le 19/50`$, $`\Phi_3(7/10) \le 2/5`$, $`\Phi_3(3/4) \le 43/100`$;
$`\Phi_5(1/2) \le 11/1000`$, $`\Phi_5(3/5) \le 11/500`$, $`\Phi_5(2/3) \le 11/200`$, $`\Phi_5(7/10) \le 19/250`$, $`\Phi_5(3/4) \le 13/100`$, $`\Phi_5(4/5) \le 7/25`$.
Inverse-moment products over $`p \le 97`$ with exponential tails give $`\mathbb E[\rho_{\mathrm{odd}}^{-4}] \le 4`$ ($`\Phi_3(\tau) \le 4\tau^4`$) and $`\mathbb E[\rho_{\ge 5}^{-6}] \le 5/2`$ ($`\Phi_5(\tau) \le (5/2)\tau^6`$).
Chaining product-Markov bounds over $`p \le 1999`$ proves $`\Phi_5(\tau) \le \tau`$ on $`[0, 499/500]`$, hence $`\Phi_5(\tau) \le \tau + 1/500`$ for all $`\tau \in [0, 1]`$.

## C. `THM_W79E_C94_MIDDLE_SPREAD` — Upgraded $`C = 9/4`$ Middle Mass & Mod-6 Spread

**Step 7 [5, 6, THM_UNIT_MEAN, BARRIER_W58A_TRIPLES, THM_W76B_MIDDLE].**
At $`C = 9/4`$ in Case 1 ($`M \le 1`$, $`U = U_{9/4} \ge 5/144`$), pay deficits on $`(0, 1)`$ in three bands:
(i) On $`(0, 1/2)`$ apply Step 5 to $`M`$-triples $`y \in (9/8, (3 - x)/2)`$ ($`L(x) = (3 - 4x)/8 \ge 1/8`$, images in $`(9/8, 7/4)`$).
For $`x \ge 1/4`$, the $`y`$ and $`x + y`$ ranges are disjoint ($`1/L \le 8`$); for $`x < 1/4`$, $`L \ge 1/4`$ and multiplicity $`\le 2`$ ($`2/L \le 8`$).
Set $`G_b = \int_{(9/8, 7/4)} g_b`$, $`m_o = (G_1 + G_3 + G_5)/3`$, $`m_e = (G_0 + G_2 + G_4)/3`$, $`M_{\mathrm{mid}} = (m_e + m_o)/2`$.
Averaging $`s`$ odd gives $`\rho_{\ge 5}(r) \le 8m_o`$ for $`a \in \{2, 4\}`$ (since $`3 \nmid r`$), $`\rho_{\mathrm{odd}}(r) \le 8m_o`$ and $`\rho_{\ge 5}(r) \le 8\min(G_1, G_5)`$ for $`a = 0`$; averaging $`s`$ even gives $`\rho_{\ge 5}(r) \le 8M_{\mathrm{mid}}`$ for $`a \in \{1, 5\}`$ and $`\rho_{\mathrm{odd}}(r) \le 8M_{\mathrm{mid}}`$ for $`a = 3`$.
Pointwise in Step 5, for **every** $`a, b \in \mathbb Z/6\mathbb Z`$ with $`\gcd(a, b, 6) = 1`$, we also have $`1 - g_a(x) \le \Phi_5(8(G_b + G_{a+b}))`$ (and $`\Phi_5(8G_b)`$ for $`a = 0`$, $`b \in \{1, 5\}`$) throughout $`(0, 1/2)`$.
Thus $`\int_{(0, 1/2)} (1 - f) \le \frac{1}{12}\sum_{a=0}^5 \min\big(\text{avg}_a,\, \min_{\gcd(a,b,6)=1} \Phi_5(8(G_b + G_{a+b}))\big)`$ (with $`8G_b`$ at $`a = 0`$), and in particular $`\le \frac{1}{12}[\min(\Phi_3(8m_o), \Phi_5(8G_1), \Phi_5(8G_5)) + 2\Phi_5(8m_o) + 2\Phi_5(8M_{\mathrm{mid}}) + \Phi_3(8M_{\mathrm{mid}})]`$.
(ii) On $`(1/2, 5/8)`$ split by parity ("Way B"): for odd $`r`$ use pure $`(1, 2, 3)`$, giving load $`1`$ on $`2 \bmod 4`$ in $`(1, 5/4)`$ and $`1`$ on $`3 \bmod 6`$ in $`(3/2, 15/8)`$; for even $`r`$ use `THM_W76B_MIDDLE` Step 3 at $`z = 21/16 + 3x/2`$ with $`s`$ odd $`3`$-unit ($`k = 4`$ above $`3`$), giving load $`2`$ on odd $`(1, 17/16)`$, $`2`$ on odd $`(25/16, 13/8)`$, and $`1`$ on odd $`3`$-units in $`(33/16, 9/4)`$.
(iii) On $`(5/8, 1)`$ drop even $`(5/8, 2/3)`$ at cost $`1/48`$ and use pure sums as in `THM_W76B_MIDDLE` Step 6.

**Step 8 [7, verify.py].**
The exact mod-$`12`$ load table on $`(1, 9/4)`$ (verified atom-by-atom in `verify.py`) avoids $`U`$ completely, has load $`\le 1`$ outside odd $`(1, 17/16) \cup (25/16, 13/8)`$, and total excess over $`1`$ bounded by

```math
G_{\mathrm{exc}} := \int_{(1,17/16),\,\mathrm{odd}} f + \int_{(25/16,13/8),\,1,5\bmod 6} f + 2\int_{(25/16,13/8),\,3\bmod 6} f \le 2\int_{(1,17/16)\cup(25/16,13/8),\,\mathrm{odd}} f,
```

while $`G_{\mathrm{disj}} := \int_{(17/16,3/2),\,\mathrm{odd}} f + \int_{(13/8,7/4),\,1,5\bmod 6} f + \int_{(1,5/4),\,0\bmod 4} f`$ has load $`0`$.
Since $`U - 1/48 = 5/144 - 1/48 = 1/72`$ and $`M \le 1`$, combining the Step 7 per-residue minimum with the load table gives

```math
G_{\mathrm{exc}} + \frac{1}{12}\sum_{a=0}^5 \min\!\Big(\text{avg}_a,\,\min_{\gcd(a,b,6)=1}\Phi_5(8(G_b + G_{a+b}))\Big) \ge \frac{1}{72} + G_{\mathrm{disj}}
```

(with $`8G_b`$ for $`a = 0`$, $`b \in \{1, 5\}`$), and in particular with $`\frac{1}{12}[\min(\Phi_3(8m_o),\Phi_5(8G_1),\Phi_5(8G_5)) + 2\Phi_5(8m_o) + 2\Phi_5(8M_{\mathrm{mid}}) + \Phi_3(8M_{\mathrm{mid}})]`$.
Consequences (all conductor-free):
(a) **$`G_{\mathrm{all}} := \int_{(1, 7/4)} f \ge 1/144`$** ($`2.5\times`$ `THM_W76B_MIDDLE`'s $`1/360`$):
let $`H := G_{\mathrm{all}} - \int_{(25/16,13/8),\,3\bmod 6} f`$ be the mass in $`(1, 7/4)`$ outside the sole double-excess cell, so $`G_{\mathrm{exc}} \le 2(G_{\mathrm{all}} - H) + H = 2G_{\mathrm{all}} - H`$.
For every $`a \in \mathbb Z/6\mathbb Z`$, choose a coprime partner pair $`(b, a+b)`$ avoiding residue $`3`$ — namely $`(1,1)`$ for $`a=0`$ (single-class bound $`8G_1`$), $`(1,2)`$ for $`a=1`$, $`(5,1)`$ for $`a=2`$, $`(1,4)`$ for $`a=3`$, $`(1,5)`$ for $`a=4`$, $`(2,1)`$ for $`a=5`$ — giving threshold $`\le 8(6H) = 48H`$.
Using the per-residue minimum from Step 7, if $`G_{\mathrm{all}} \le 1/144`$ then $`48H \le 1/3`$ and $`\int_{(0,1/2)}(1-f) \le \frac{1}{2}\Phi_5(48H) \le \frac{5}{4}(48H)^6 = 60(48H)^5 H \le \frac{20}{81}H`$, whence $`\frac{1}{72} \le (2G_{\mathrm{all}} - H) + \frac{20}{81}H \le 2G_{\mathrm{all}}`$ and $`G_{\mathrm{all}} \ge 1/144`$.
(b) Restricting $`M`$-triples on $`(0, 15/32)`$ to $`y \in (9/8, 13/8 - x)`$ (splitting at $`3/8`$) and taking $`y = 11/8 - x/2`$ on $`(15/32, 1/2)`$ yields $`4G + \frac{3}{16}(\Phi_3(8G) + \Phi_3(16G)) + \frac{3}{64}(\Phi_3(32G) + \Phi_3(64G)) \ge 1/72`$, upgrading $`G = \int_{(1, 13/8)} f`$ directly to **$`G \ge 1/300`$** ($`1.2\times`$ $`1/360`$).
(c) **Mod-$`6`$ spread:** whenever $`G_{\mathrm{exc}} \le 1/120`$ (e.g. odd $`(1, 17/16) \cup (25/16, 13/8)`$ empty), no residue pair $`\{i, j\}`$ among the $`9`$ forbidden pairs $`(0,1),(0,2),(0,3),(0,4),(0,5),(1,4),(2,3),(2,5),(3,4)`$ (in particular, **no** pair containing $`0`$ and **no** single class alone) can carry $`M_{\mathrm{mid}}`$ with all $`G_b \le 1/128`$ outside $`\{i, j\}`$, since the Step 7 per-residue minimum gives every $`a \in \mathbb Z/6\mathbb Z`$ a coprime small pair $`(b, a+b)`$ with $`8(G_b + G_{a+b}) \le 1/8 \le 1/2`$ ($`8G_b \le 1/16`$ at $`a = 0`$), forcing LHS $`\le 1/120 + \Phi_5(1/2)/2 \le 83/6000 < 1/72`$.
(Only the $`6`$ pairs $`(1,2),(1,3),(1,5),(2,4),(3,5),(4,5)`$ escape.)
Also if $`G_{\mathrm{even},(9/8,7/4)} = 0`$ and odd $`(1, 17/16)`$ is empty, then $`G_{\mathrm{odd},(9/8,7/4)} > 1/200`$.

## D. `THM_W79E_C73_MIDDLE` — First Conductor-Free Middle-Mass Bound at $`C = 7/3`$

**Step 9 [3, 5, 6, verify.py].**
At $`C = 7/3`$ ($`a = 2/9`$, $`W = (16/9, 2)`$, $`U_{7/3} \ge 5/162`$), let $`G_{7/3} = \int_{(1, 16/9)} f`$.
Since $`16/27 > 7/12`$, pure $`(1, 2, 3)`$ holds on $`(16/27, 7/9)`$ and pure $`(1, 2)`$ on $`(7/9, 1)`$.
Pay deficits on $`(0, 1)`$:
Choose $`R`$ just above $`(1+x)/(y+2x)`$ and set $`S=(1-yR)/x`$. At the threshold $`S=2R-1`$ and $`2/3<R<1`$ by $`x+2y<3`$ and $`x+y>1`$. A small increase gives $`R,S \in (0,1)`$, $`R+S>1`$ and $`2R-S>1`$.
(i) On $`(0, 16/27)`$, take $`M`$-triples with $`y \in (7/6, \min((3 - x)/2, 16/9 - x))`$: since $`y > 7/6 = C/2`$ and $`x + 2y < 3`$, every pair is a strict $`M`$-triple, and both $`y, x + y`$ stay strictly inside $`(7/6, 16/9)`$. Its length is $`(2 - 3x)/6 \ge 1/18`$ for $`x \le 5/9`$ and $`11/18 - x > 1/54`$ for $`5/9 < x < 16/27`$; the ranges are disjoint for $`x \ge 2/9`$ ($`1/L \le 54`$) and have $`L > 2/9`$, multiplicity $`\le 2`$ for $`x < 2/9`$ ($`2/L < 9`$). Thus $`\int_{(0, 16/27)}(1 - f) \le \frac{8}{27}(\Phi_3(54G_{7/3}) + \Phi_3(108G_{7/3}))`$.
(ii) On $`(16/27, 2/3)`$ odd, pure $`(1, 2, 3)`$ hits $`2 \bmod 4`$ in $`(32/27, 4/3)`$ and $`3 \bmod 6`$ in $`(16/9, 2)`$ (load $`1`$, disjoint from $`U_{7/3}`$ and $`(2/3, 1)`$ pure).
(iii) On $`(16/27, 2/3)`$ with $`r \equiv 0 \pmod 6`$, drop at cost $`1/81`$.
(iv) On $`(2/3, 1)`$, pure hits even $`(4/3, 2)`$ and $`3 \mid r`$ in $`(2, 7/3)`$ (load $`1`$, disjoint from $`U_{7/3}`$ and $`(7/6, 32/27)`$).
Let $`P`$ be the disjoint pure-payment mass from (ii) and (iv).
(v) Put $`\delta = 1/54`$; drop $`r \equiv 2, 4 \pmod 6`$ on $`(35/54, 2/3)`$ at cost $`\delta/3 = 1/162`$.
By Fubini and pigeonhole pick a good $`y_0 \in (7/6, 127/108) \subset (7/6, 32/27)`$ with $`O(y_0) \le (4/\delta) G_{\mathrm{tiny}} = 216G_{\mathrm{tiny}}`$, where $`G_{\mathrm{tiny}} = \int_{(7/6, 127/108),\,\mathrm{odd}} f \le G_{7/3}`$.
For a.e. $`x \in (16/27, 35/54)`$, $`x + 2y_0 < 3`$ and $`x + y_0 \in (95/54, 11/6) \subset (32/27, 2)`$ (strict $`M`$-triple).
Define $`\rho^*(x) = \max(\operatorname{ess\,sup}_{r \equiv 2, f < 1} \rho_{\ge 5}(r), \operatorname{ess\,sup}_{r \equiv 4, f < 1} \rho_{\ge 5}(r))`$, setting each essential supremum to $`0`$ on an empty (null) omission fiber.
Taking $`s \equiv 5, 3 \pmod 6`$ for $`r \equiv 2`$ and $`s \equiv 3, 1 \pmod 6`$ for $`r \equiv 4`$ in Step 5 yields $`g_1(x + y_0) + g_5(x + y_0) \ge 2\rho^*(x) - 3O(y_0)`$.
Let $`T`$ be the transported $`6`$-unit mass on $`\{x + y_0 : x \in (16/27, 35/54)\}`$, and $`U_{\mathrm{rem}}`$ the unused $`6`$-unit mass on $`W \setminus \{x + y_0\}`$ (length $`\ge 2/9 - (1/18 - \delta/2) = 19/108`$, so $`U_{\mathrm{rem}} \ge (19/108)(5/36)`$).
Since $`2\rho^* - 2\Phi_5(\rho^*) \ge -1/250`$ by Step 6, $`\int_{(16/27,35/54),\,2,4\bmod 6}(1 - f) \le T + \frac{1}{6}\cdot\frac{1}{250}\cdot\frac{1}{18} + \frac{1}{36}O(y_0) \le T + \frac{1}{27000} + 6G_{\mathrm{tiny}}`$.
Because $`P`$, $`T`$, $`U_{\mathrm{rem}}`$, and $`G_{\mathrm{tiny}}`$ are pairwise disjoint in $`(1, 7/3)`$, $`M \le 1`$ gives $`P + T + U_{\mathrm{rem}} + G_{\mathrm{tiny}} \le M_{\mathrm{high}} \le \int_{(0,1)}(1 - f)`$; cancelling $`P + T`$ leaves

```math
S_{7/3} := \left(\frac{2}{9} - \frac{5}{108}\right)\frac{5}{36} - \frac{1}{81} - \frac{1}{162} - \frac{1}{6}\cdot\frac{1}{250}\cdot\frac{3}{54} = \frac{2857}{486000} \le 5G_{\mathrm{tiny}} + \frac{8}{27}(\Phi_3(54G_{7/3}) + \Phi_3(108G_{7/3})),
```

and hence $`7G_{7/3} + \frac{8}{27}(\Phi_3(54G_{7/3}) + \Phi_3(108G_{7/3})) \ge S_{7/3}`$, certifying **$`G_{7/3} \ge 1/1600`$** via $`\Phi_3(\tau) \le 4\tau^4`$ in `verify.py`.
For this payment geometry, the $`M`$-triple endpoint $`3 - C`$ meets the pure-triple edge $`(2 - a)/3 = (3 + C)/9`$ at precisely $`C = 12/5`$.

## E. `THM_W79E_4BAND_COLLAPSE` & `OPEN_W79E_UNIT_TILING_C94`
The exclusion applies only to actual Case 1 weak profiles. The list [1,n] gives the Case 2 profile (1,1,0,0).
**Step 10 [THM_ALL_RAYS, THM_ODD_TRIPLES, THM_FOUR_RAYS, THM_UNIT_MEAN, verify.py].**
Consider the **parity-only** 4-band model at $`C = 9/4`$: $`f(x, r)`$ equals $`E_1, O_1`$ on $`(0, 1)`$ (even/odd $`r`$), $`E_2, O_2`$ on $`(1, 2)`$ (even/odd $`r`$), and $`0`$ on $`(2, 9/4)`$, independent of all odd primes (hence automatically mod-$`3`$-invariant, so conditioned triple, unit-strip, and four-ray inequalities transfer directly to $`(E_1, O_1, E_2, O_2)`$).
Pure doubling gives $`P_{0a}: E_1 \ge 1/2`$, $`P_{0b}: E_1 + O_1 \ge 1`$, $`P_1: E_1 + O_1 + 2E_2 \ge 2`$.
Strict $`M`$- and $`O`$-triples (`THM_ODD_TRIPLES`) give $`S + \max \ge 2`$ on $`T_1:(E_1, O_2, O_2)`$, $`T_2:(O_1, E_2, O_2)`$, $`T_3:(O_1, O_1, E_2)`$, $`T_4:(E_1, O_1, O_2)`$.
We claim $`E_1 + O_1 + E_2 + O_2 \ge 2`$ (mass $`\ge 1`$):
- If $`O_2 \ge E_2`$: $`E_1 + O_1 + E_2 + O_2 = P_1 + (O_2 - E_2) \ge 2`$.
- Else $`E_2 > O_2`$: (a) if $`E_1 \ge O_2, O_1 \ge E_2`$, take $`\frac{1}{2}T_1 + \frac{1}{2}T_2 + \frac{1}{2}(E_2 - O_2) \ge 2`$; (b) if $`E_1 \ge O_2, E_2 \ge O_1`$, take $`\frac{1}{2}T_1 + \frac{1}{2}T_3 \ge 2`$; (c) if $`O_2 \ge E_1`$, then $`E_2 > O_2 \ge E_1 \ge 1/2`$, so $`P_{0b} + 2P_{0a} + (O_2 - E_1) + (E_2 - E_1) \ge 2`$.
(Farkas-checked over all 12 total orders with $`E_2 \ge O_2`$ and on $`O_2 \ge E_2`$ in `verify.py`.)
Equality holds strictly on Families A $`(s, 1 - s, s, 1 - s)`$ and B $`(s, s, 1 - s, 1 - s)`$ ($`s \in [1/2, 1]`$):
indeed in $`O_2 = E_2`$, $`T_1, T_2, T_3`$ with $`P_1`$ force $`E_1 = O_1 = 1 - E_2`$; in Case (b) with $`E_2 > O_2`$, $`E_1 + O_2 = O_1 + E_2 = 1`$, $`T_2`$ gives $`E_2 \ge E_1`$, and $`T_4`$ gives $`E_1 \ge E_2`$ (if $`O_1 \ge E_1`$, $`T_4`$ forces $`2O_1 \ge 1`$, contradicting $`E_2 \ge O_1`$, $`O_1 + E_2 = 1`$, $`E_2 > O_2`$, $`E_1 = 1 - O_2 \ge O_1`$).
`THM_UNIT_MEAN` ($`O_2 \ge 5/12`$) kills $`s \in (7/12, 1]`$; `THM_FOUR_RAYS` on $`(E_1, O_2, O_2, 0)`$ (e.g. $`q = 19/10, x = 3/10`$) kills $`s \in [1/2, 2/3]`$, including `EX_W79E_HALF` $`(1/2, 1/2, 1/2, 1/2)`$ ($`S = 3/2 < 8/5`$).
(In the numerical relaxation without `THM_FOUR_RAYS` or pointwise 3-hit tests, `EX_W79E_HALF` passes `THM_W60A_PRODUCTS` Step 3 with budget cost $`3/32 \le 1/8`$, while failing Wave 60A Step 8 and the strict 3-hit test at $`x = 7/10, y = 9/10, z = 8/5`$.)
For a general profile not assumed independent of odd primes, the four-ray kill additionally requires conditioning on $`\mathbb Z_2 \times \mathbb Z_3`$ and determinant primes.

**Step 11 [3, 8, 9, 10, THM_W60A_PRODUCTS, THM_W62E_TRANSFER, BARRIER_W76B_JOINT].**
`OPEN_W79E_UNIT_TILING_C94`: advance `OPEN_CASE1_ALL_CN` past the proved exclusion endpoint $`C = 2 + 1/256`$ of `THM_W62E_TRANSFER` by proving either exclusion or a global unit-tiling dichotomy forcing the signed tiling identity $`\sum_{j \in \mathbb Z} F(x + 2j, r + js) = 1`$ a.e. in $`(x, r)`$ (where $`F(x, r) = f(x, r) + f(-x, -r)`$) for some profinite unit $`s \in \widehat{\mathbb Z}^\times`$.
At $`C = 9/4`$: empty middle intervals are excluded ($`G_{\mathrm{all}} \ge 1/144`$, $`G \ge 1/300`$), the 9-of-15 mod-$`6`$ pair reduction applies under $`G_{\mathrm{exc}} \le 1/120`$ and $`G_b \le 1/128`$ outside the pair (leaving $`(1,2),(1,3),(1,5),(2,4),(3,5),(4,5)`$), and parity-only 4-band mixtures are excluded; remaining mixed profiles must be ruled out using `THM_W60A_PRODUCTS`, `THM_W62E_TRANSFER` Step 9, `THM_W79E_ORTHO_CLIFF`, `THM_FOUR_RAYS`, and `THM_W79E_UNIT_MEAN_EXT`.
At $`C = 7/3`$: $`U_{7/3} \ge 5/162`$ and $`G_{7/3} \ge 1/1600`$ hold unconditionally, while exterior folded-doubling laws (`THM_W60A_PRODUCTS` and `THM_W62E_TRANSFER` Step 9, currently proved only for $`2 < C \le 9/4`$) require a new extension before applying them at $`C = 7/3`$.
