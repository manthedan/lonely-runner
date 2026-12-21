# Wave 46A — Independent Cross-Audit of Wave 45C

AI-assisted adversarial review (PROTOCOL v3.0, Zero Astra).
Base commit: `827062d6bb99073b388c0fcd572a280de9407eff`.
Target: Astra's `wave45c/` (`BARRIER_W45C_PURE`, `THM_W45C_REPAIR`, `EX_W45C_BITS`).

**Verdict.** Both cards are **SOUND** and upgraded to `AUDITED` (unconditional at
`827062d6`):

| Card / Object | Prior | Wave 46A | Assurance at `827062d6` |
| --- | --- | --- | --- |
| `BARRIER_W45C_PURE` | `PROVED_UNAUDITED` | `AUDITED` | unconditional |
| `THM_W45C_REPAIR` | `PROVED_UNAUDITED` | `AUDITED` | unconditional |
| `EX_W45C_BITS` | counterexample | confirmed | object |

No mathematical falsifications or scope defects were found. This audit adds
tighter independent checks for exact $`K=\lfloor C/x\rfloor`$ pure rows across
all six heights, full lattice exclusion on all 17 O-frame rows, pairwise cell
disjointness, exact dual tightness, and the absolute-continuity chain.

## 1. Bundle integrity and replay of `wave45c/`

- Copied `wave45c/` to a local audit directory; all 5 SHA256 digests in
  `wave45c/manifest.json` match byte-for-byte.
- `check_verifier_ast.py`: pass (0 AST violations).
- `scripts/lint_math.py --check`: pass (1 Markdown file, 42 math expressions).
- `reproduce.sh` under `python3 -OB`: pass (exit 0); prints
  `mass 223/224 band 1420 failures 54 [(68, 115, 1)]`,
  `mass 223/224 band 1420 failures 0 []`, and
  `heights 9/4 11/5 17/8 19/9 21/10 41/20 added >= 17/224 removed >= 1/14`.

## 2. Audit of pure rows and `BARRIER_W45C_PURE`

Step 1 [uses `THM_ALL_RAYS` Steps 8–9]. For $`2<C\le9/4`$, zero shear with
$`K<z<K+1`$ and $`z>C+Kx`$ forces $`|m|\le K`$ and $`n=0`$ (since
$`|mx+nz|\ge z-Kx>C`$ for $`n\ne0`$), leaving $`k=1,\dots,K`$. The interval
$`(C+Kx,K+1)`$ is nonempty for $`K=2`$ when $`x<(3-C)/2`$ and for $`K=3`$ when
$`x<(4-C)/3`$; since $`C\le9/4`$ gives $`(4-C)/3\ge7/12>1/2`$, the entire band
$`[3/8,1/2)`$ is covered. For $`1/2<x<1`$ and $`t=-1/x`$, $`Y=-n/x`$ excludes
$`n\ne0`$, leaving $`K=\lfloor C/x\rfloor`$ (which equals $`2`$ on $`(3/4,1)`$
since $`2<C/x<3`$). Local strictness persists off endpoints and integral ratios
because for $`n\ne0`$, $`|Y|\ge|n|(|t|-|1+tx|/x)-|1+tx|(C+\varepsilon)/(xz)>1`$
once $`|1+tx|`$ is sufficiently small. For Haar-a.e. $`s\in\widehat{\mathbb Z}`$
(including even marks), $`\sum_{p\mid s}p^{-1}<\infty`$ since
$`\sum_p p^{-2}<\infty`$, so the primitive-partner Euler product
$`\prod_{p\mid s}(1-p^{-1})`$ is strictly positive. Fubini yields
$`\sum_{k=1}^K f(kx,ks)\ge1`$ a.e. for both parities.

Step 2 [exact replay of `OLD` and `NEW`]. Both masks have shape $`2\times252`$,
binary entries, and mass $`223/224`$ (105 even + 118 odd for `NEW`; 110 even +
113 odd for `OLD`). Max occupied bin index is $`224`$ for `NEW`
($`225/112<41/20`$) and $`227`$ for `OLD` ($`228/112<41/20`$), so both fit all
six heights $`C\in\{9/4,11/5,17/8,19/9,21/10,41/20\}`$ (note $`11/5=22/10`$).
Our `verify.py` checks:

- Pure rows on 672 sixth-bins (`top=3` on $`[56,75)/112`$, `top=2` elsewhere),
  plus exact $`K=2/3`$ on $`(0,1/2)`$ and $`K=\lfloor C/x\rfloor`$ on
  $`(1/2,1)`$ across 1344 twelfth-bins (so $`k=1,\dots,4`$ are constant) at all
  six heights: zero failures for both `OLD` and `NEW`.
- All 182 numerical `Q`/`D`/`L` rows from `oracle.py` (`Q:19, D:53, L:110`):
  every `reflected_interval_weights` sum equals $`1`$ exactly, and every row
  achieves $`\ge1`$ (exact minimum $`1`$ on each kind for `NEW`).
- All 8 `P` rows from Wave 34B pointwise on sixth-bins, and all 49 `O`/`M` rows
  (`M:19, O:30`) with exact minimum $`1`$ for `NEW` (`M:1, O:15/14` for `OLD`).
  Since cells are binary below $`2`$, $`h=k=D=f`$ and both Step 13 prices reduce
  to $`1526S\ge1500`$ and $`1539S\ge1539`$.
- Odd bins $`186..224`$ (39/39) are full, covering
  $`[186/112,225/112)\supset[5/3,2]`$. Even at $`C=41/20`$,
  $`2-a=101/60>186/112`$, so near-unit requirements hold for small constants,
  omitted-pair saturation on $`(7/4,2)`$ is vacuous, and
  $`f_j(y)=1\ge G(6\mu_j/19)`$. Heavy mass below $`2`$ is $`221/224`$ (`NEW`)
  and $`55/56`$ (`OLD`), both exceeding $`78/2695>351/344960`$.
- Odd mean on $`(2-2a,2)`$ ranges from $`51/71`$ ($`C=41/20`$) to $`47/56`$
  ($`C=9/4`$) for `NEW` (and $`47/71`$ to $`43/56`$ for `OLD`), so neither
  constant-strip antecedent of `THM_W38D_ODD_EVEN_PRICE` holds.
- Wave 41C triple $`(70,113,183)`$ passes for both `OLD` and `NEW`.

Step 3 [pointwise O triangles]. On $`56\le i<84,\ 100\le j<140,\ d\in\{0,1\}`$
with $`2i+j+d\ge252`$ and $`i+j+d<224`$, we confirm $`i+2j+d\ge252`$ and
$`i+j+d+1\le224`$, giving strict $`x+y<2,\ 2x+y>9/4,\ x+2y>9/4`$ on every open
triangle. Count is exactly $`1420`$. `OLD` fails $`54`$ (including
$`(68,116,0)`$ with sum bin $`184`$; lexicographically first is $`(68,115,1)`$);
`NEW` passes all $`1420`$ with a full ray on each.

## 3. Audit of the 17 disjoint O-frames and `THM_W45C_REPAIR`

Step 4 [measure construction]. At $`p=2`$, independent Haar lifts of the
prescribed primitive parity $`(a,b)\in\{(0,1),(1,1)\}`$ are supported on
$`\mathbb Z_2^2\setminus2\mathbb Z_2^2`$ with density $`3`$ relative to
uniform primitive $`\nu_2`$. At each odd prime $`p\ge3`$, the three kernel lines
of $`x,y,x+y`$ are distinct; assigning weight $`1/p`$ to each and
$`(p-3)/(p(p-2))\ge0`$ to each of the remaining $`p-2`$ lines yields exact Haar
marginals on all three forms (checked for $`p=3,\dots,23`$) and total variation
distance

```math
\mathrm{TV}(\mu_p,\nu_p)=\frac{3}{p(p+1)}=O(p^{-2}).
```

Truncations with $`\nu_p`$-tails are $`\ll\nu`$ (primitive Haar) and converge
in total variation by summability of $`\sum_p 3/(p(p+1))`$. Thus
$`\mu\ll\nu\ll\text{product Haar}`$. Since every strict O-frame has $`d_i=1`$
on its three rays, `THM_ALL_RAYS` gives $`\min_i(1-f_i)=0`$ or
$`\sum_i f_i\ge2`$, hence $`\sum_i f_i\ge1`$ $`\mu`$-a.e. Local translation
continuity in $`L^1`$ after trimming endpoints yields
$`u_i+u_j+(u_{i+j}+u_{i+j+1})/2\ge1`$ for every actual profile with $`0\le f\le1`$,
mass $`M\le1`$, and zero extension for all $`2<C\le9/4`$.

Step 5 [O-frame validity, disjointness, and LP]. For all 17 pairs in `PAIRS`
(first two with parity $`(0,1)`$, remaining 15 with $`(1,1)`$):

- Direct lattice enumeration on $`(X,Y)=(mx+ny,(m-n)/(x+y))`$ at interior
  points confirms strictly $`\{(1,0),(0,1),(1,1)\}`$ inside $`|X|\le9/4,\ |Y|\le1`$.
- All $`17\times4=68`$ parity cell indices are **distinct** (pairwise disjoint
  rows) and empty in `NEW`. (Across the full domain $`2i+j\ge252,\ i+j+2\le224`$,
  `NEW` has 386 full-line O violations: 8 with $`(0,1)`$ and 378 with $`(1,1)`$.)
- `oracle.verify_lp_dual_exact(A, [1]*17, [1]*504, [1]*17)` returns exact $`17`$,
  matching the primal witness picking the first cell of each row. Dropping any
  single selected primal cell violates feasibility, and raising any dual entry
  to $`1001/1000`$ fails dual feasibility.
- Adding at least $`17/224`$ off `NEW` forces removing at least
  $`17/224+223/224-1=16/224=1/14`$ on `NEW` (valid for all $`2<C\le9/4`$,
  including $`C<225/112`$, since zero extension only adds to removed mass), so
  $`\|f-\mathbf{1}_{\mathrm{NEW}}\|_{L^1}\ge33/224`$.

## 4. Transitive DAG assurance

Merged `827062d6` with `wave46a/delta_*` in a temporary directory and ran
`query_graph.py --validate --assurance`: 0 dangling references, 0 cycles,
`invalid=0`. All dependencies of `BARRIER_W45C_PURE` and `THM_W45C_REPAIR` are
already unconditional, so both cards are **unconditional** at `827062d6`.
