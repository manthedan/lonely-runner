# Wave 41C — Independent Cross-Audit of Wave 38D Phase 2

AI-assisted adversarial review (PROTOCOL v3.0, zero Astra). Pinned repo:
`manthedan/lonely-runner` @ `5a10dce83fff97820237d5167186a5e2fdaee17f`.
Target: Astra's Wave 38D Phase 2 (`wave38d_p2/`). Upstream Phase 1 (`wave38d/`)
was audited in Wave 40C and is not re-edited here.

**Verdict.** `THM_W38D_P2_NONCOPRIME`: **SOUND** (`AUDITED`). `THM_W38D_P2_STRIP`: **SOUND** (`AUDITED`).
`BARRIER_W38D_P2_INTEGRATED`: **AUDITED-WITH-REPAIR** (`AUDITED`, scope repaired):
`EX_W38D_P2_MASK` passes against the **packing subset** of Step 1's pure rows (Low all
$`s`$, High all $`s`$, Middle odd $`s`$), but **fails** full eq. (19) on **even** marks
in $`(1/2, 3/4)`$ (21/28 bins fail in integral average; bins 60, 62, 70, 71 are 0).

## 1. Bundle integrity and replay of `wave38d_p2/`

* All 6 SHA256 digests in `wave38d_p2/manifest.json` match byte-for-byte.
* Copied into `./w38d_p2_audit/` with a read-only sibling `./wave38d`, `reproduce.sh`
  passes `check_verifier_ast.py`, `lint_math.py --check`, `verify.py` (`python3 -OB`),
  and `query_graph.py --validate --assurance`. (Without sibling `wave38d/`, its `graph()`
  helper reports dangling refs to Phase 1 and Wave 36B.)
* `wave38d_p2` was pinned to `2f5b80e1`; at `5a10dce8`, `THM_W34B_MOD6_PRESSURE` is
  already `AUDITED` (unconditional).

## 2. Per-claim and per-object verdicts

| Card / Object | Prior | Wave 41C | Assurance at `5a10dce8` |
| --- | --- | --- | --- |
| `THM_W38D_P2_NONCOPRIME` | `PROVED_UNAUDITED` | `AUDITED` | unconditional |
| `THM_W38D_P2_STRIP` | `PROVED_UNAUDITED` | `AUDITED` | unconditional |
| `BARRIER_W38D_P2_INTEGRATED` | `PROVED_UNAUDITED` | `AUDITED` (repaired) | unconditional (with `wave40c`) |
| `EX_W38D_P2_MASK` | counterexample | confirmed (scoped) | object |

With `wave40c` included, all three Phase 2 cards are **unconditional** at `5a10dce8`.

## 3. Audit of `THM_W38D_P2_NONCOPRIME`

**Pure rows (`THM_ALL_RAYS` Steps 8–9).** Zero-extending $`V_N\subset[1,CN]`$ to $`9/4`$
preserves $`p_N(V_N)\to0`$ and total mass $`M\le1`$.

* For $`0<x<3/8`$, take shear $`t=0`$ and $`z\in(9/4+2x,3)`$ (nonempty since $`2x<3/4`$).
  Then $`|Y|=|m|/z\le1\implies|m|\le2`$. For $`m=0`$, $`z>9/4`$ excludes all $`n\ne0`$.
  For $`m\in\{1,2\}`$ and $`n\ne0`$, $`|mx+nz|\ge z-2x>9/4`$. Only $`L_1=(1,0)`$ with
  multiples $`k\in\{1,2\}`$ fits. A single ray gives $`b_1=0`$, hence $`f(x,s)+f(2x,2s)\ge1`$
  a.e. (pushforward $`a\mapsto(2a/N,2a)`$ preserves measure since $`2\cdot(1/2)=1`$).
* For $`1/2<x<1`$ (excluding boundary points $`9/16,3/4`$), take shear $`t_0=-1/x_0`$
  and $`z\in(1,2)`$ on a small open neighborhood of $`x_0`$. At $`t=-1/x`$,
  $`Y=(m+t(mx+nz))/z=-n/x`$, so $`|Y|\le1\implies n=0`$. Boundedness of $`|X|\le9/4+\varepsilon`$
  and $`z>1`$ restricts to finitely many $`(m,n)`$, so the cell stays strict on an open
  box around $`(x_0,z,t_0)`$ with multiples $`k=1,\dots,K=\lfloor9/(4x)\rfloor`$.
  Positive-measure primitive partners follow from $`\rho(s)>0`$ a.s. and Fubini.

**Noncoprime packing.** For odd $`r`$, $`E=\{s:(s,r)\ne1\}`$ has $`m(E)=D=1-\rho(r)`$.
Multiplication by $`k\ge1`$ maps $`E`$ into $`E`$ and $`T_k(x,s)=(kx,ks)`$ is injective
and measure-preserving on $`\mathbb R_+\times\widehat{\mathbb Z}`$ ($`k\cdot(1/k)=1`$).
If $`D=0`$, $`B=b=0`$ and $`B-b/2\ge(29/48)D`$ is trivial. For $`D>0`$:

* Low: $`\bigcup_{n\ge0}(3/16,3/8)4^{-n}`$ has input measure $`\frac{3/16}{1-1/4}D=\frac14 D`$.
  The $`k=1,2`$ images lie in $`(3\cdot4^{-n-2},3\cdot4^{-n-1})`$ (strictly disjoint across $`n`$),
  contained in $`(0,3/4)`$ with only even marks in $`(3/8,3/4)`$.
* High: $`(3/4,1)`$ has $`K=2`$, input measure $`\frac14 D`$, doubles even in $`(3/2,2)`$.
* Middle: odd inputs in $`(1/2,3/4)`$ have measure $`\frac18 D`$. For $`k=1`$ (odd in $`(1/2,3/4)`$),
  $`k=2`$ (singly even in $`(1,3/2)`$), $`k=3`$ (odd in $`(3/2,9/4)`$), $`k=4`$ (even in $`(2,9/4)`$).
  No two image families overlap by interval and parity separation. Only $`k=3`$ with
  $`x\in(1/2,2/3)`$ and $`3s\equiv j\bmod4`$ lands in $`(3/2,2)\times\{t\equiv j\bmod4\}`$.
  Since $`r`$ is odd, $`E`$ is independent of $`s\bmod4`$, so the halved subset has measure
  $`\frac16\cdot\frac14 D`$, reducing the middle contribution by $`\frac12\cdot\frac1{24}D=\frac1{48}D`$
  to $`\frac5{48}D`$.

Total: $`B-b/2\ge(\frac14+\frac14+\frac5{48})D=\frac{29}{48}D`$.
**Verifier hardening:** `wave38d_p2/verify.py` checked `mark in range(24)` on the $`1/48`$ grid,
missing the true period $`\mathrm{lcm}(4,8,12,16)=48`$ for $`j=3,4`$. Our `verify.py` checks
all 48 residues with explicit `j == 3` halving: zero load violations.

**Algebraic combination.** For $`2<C\le9/4`$, $`a=(3-C)/3\ge1/4`$, so $`(7/4,2)\subseteq(2-a,2)`$
and $`(2y-2,2)\subset(3/2,2)`$. Multiplying `THM_UNIT_PRESSURE` Step 6 (5) by $`\rho(r)`$ yields
$`M-B-\rho(r)\ge\frac12(\mu_j(y)/4-b)`$ for a.e. omitted pair $`(y,r)`$ with $`j=r\bmod4`$.
Adding $`B-b/2\ge\frac{29}{48}D`$ and substituting $`\rho(r)=1-D`$ gives

```math
\frac{\mu_j(y)}{8}\le M-(1-D)-\frac{29}{48}D=\frac{19}{48}D-(1-M)
  \quad\Longrightarrow\quad
\mu_j(y)\le\frac{19}{6}D-8(1-M).
```

Since $`M\le1`$, Fubini and independence of $`r\bmod4`$ from $`\rho(r)`$ yield
$`f_j(y)\ge G(6\mu_j(y)/19)`$ a.e. on $`(7/4,2)`$. Zero hidden assumptions found.

## 4. Audit of `THM_W38D_P2_STRIP`

If class $`j`$ has average $`\ge u`$ on $`(3/2,2)`$, then as $`y\downarrow7/4`$,
$`\mu_j(y)\uparrow\int_{3/2}^2 f_j(z)\,dz\ge u/2`$. By monotonicity and left-continuity
of $`G(\tau)=\mathrm{Haar}\{r\ \text{odd}:1-\rho(r)<\tau\}/\mathrm{Haar}\{r\ \text{odd}\}`$,
$`G(3u/19)>v`$ forces $`f_j(y)>v`$ a.e. on some right neighborhood $`(7/4,7/4+\delta')`$.

Independent exact `int`/`Fraction` DP replay (upward reciprocal weights, floor DP,
Markov tail $`\sum_{p>p_2}p^{-2}`$ with $`\sum_{p>999983}p^{-2}\le1/999983`$) gives:

```math
\begin{array}{c|rrrr}
  1000u & 252 & 310 & 327 & 331 \\
  10^6 G(3u/19)\ \text{at}\ (18\mathrm{k},4\mathrm{k}) & 316613 & 331363 & 333234 & 333471 \\
  10^6 G(3u/19)\ \text{at}\ (24\mathrm{k},6\mathrm{k}) & 316798 & 331499 & 333367 & 333587 \\
  10^6 G_{\mathrm{up}}(3u/19)\ \text{at}\ (18\mathrm{k},4\mathrm{k})\ (\text{ceil}) & 318460 & 333648 & 344686 & 345417 \\
  v & 310/1000 & 327/1000 & 331/1000 & 1/3
\end{array}
```

Every band satisfies $`G_{\mathrm{lo}}<G_{\mathrm{up}}`$ and strictly exceeds $`v`$
(at $`u=331/1000`$, $`3\times333471=1000413>10^6`$). Together with `THM_W36B_STRIP_KILL`
on $`(0,63/250]=(0,252/1000]`$, every constant in $`(0,1/3]`$ is excluded with zero
endpoint gaps. At $`t=0`$, `THM_THIRD_PAYMENT` (1) gives full odd near-unit labels on
$`(5/3,2)`$; truncating at a large prime $`P`$ leaves positive Haar mass in a cylinder
$`U\subset\{r\equiv j\bmod4\}`$ with $`\sum_{p>P}p^{-2}`$ tail controlled by Markov,
forcing $`\int_{7/4}^2 f_j>0`$ and contradicting $`f_j=0`$. This excludes $`(1/2,0)`$.
If both half-unit averages are $`\ge331/1000`$, intersecting their right neighborhoods
forces $`f_{\mathrm{odd}}=(f_1+f_3)/2>1/3`$ a.e. near $`7/4`$.

## 5. Audit of `BARRIER_W38D_P2_INTEGRATED` and `EX_W38D_P2_MASK`

`mask.json` has shape $`2\times252`$ in $`[0,1000]`$ with sum $`78618+143413=222031`$.
On bin $`i=\lfloor112x\rfloor`$, $`U(x)=\{112x\}`$ for $`x\ge1`$ and $`1-U(2x)`$ for $`x<1`$;
descending induction on $`i\ge1`$ and dyadic preimages of bin 1 on $`i=0`$ make $`U(x)`$
uniform on every bin. Filling odd 3-units on bin 225 ($`[225/112,226/112)`$) breaks divisor
independence and yields exact mass $`(222031/1000+2/3)/224=668093/672000<1`$,
hence $`T(f)=\varnothing`$ by `OBJ_PROFINITE_LIMIT`.

* **Passing tests (all independently verified in exact `Fraction` arithmetic):**
  * 182 `THM_BINARY_CONTACT` Q/D/L rows (19 Q, 53 D, 110 L; 1139 terms), both without
    and with bin 225: Q min $`2001/2000`$, D min $`1`$, L min $`28003/28000`$.
  * 57 Wave 34B rows: 8 P rows pass pointwise (min $`\ge1`$); 49 O/M rows have min
    $`7001/7000`$ (O) and $`3501/3500`$ (M). Below 2 every parity cell is binary and
    independent of $`2^2,3`$, so $`h=k=D=f`$ and both Step 13 prices ($`S\ge750/763,1`$) pass.
    Heavy bounds: $`H_6=H_{12}=221031/224000\gg78/2695\gg351/344960`$.
  * Odd bins 186–224 are all 1000, covering $`[5/3-1/168,2+1/168)`$: near-unit rows
    hold for small constants, omitted-pair saturation rows are vacuous on $`(7/4,2)`$,
    the odd mean on $`(3/2,2)`$ is $`39863/56000>1/3`$, and Phase 1's strip hypothesis fails.
  * Strict pointwise O-triple failure at $`112x\in(70,70+\varepsilon)`$,
    $`112y\in(113,113+\varepsilon)`$, $`112(x+y)<184`$:
    $`x+y<184/112<2`$, $`2x+y>253/112>9/4`$, $`x+2y>296/112>9/4`$, and
    `mask[0][70]=mask[1][113]=mask[1][183]=0`.
* **Repair required (real defect caught by Wave 41C):**
  `delta_claims.jsonl` wrote "pure rows of Step 1", whereas `EX_W38D_P2_MASK` passes only
  the **packing subset** (Low bins 0–41 both parities, High bins 84–111 both parities,
  Middle bins 42–83 **odd** parity only). Against the **full** Step 1 eq. (19) pure row
  $`\sum_{k=1}^{\lfloor9/(4x)\rfloor}f(kx,ks)\ge1`$ on **even** marks in $`(1/2,3/4)`$
  (bins 56–83), `EX_W38D_P2_MASK` **fails on 21 of 28 bins even in integral average**
  (and 24/28 pointwise), with bins **60, 62, 70, 71** identically **0** across all $`k\le K`$.
  `BARRIER_W38D_P2_INTEGRATED` and `EX_W38D_P2_MASK` are therefore repaired to state
  this exact packing-subset restriction explicitly.
