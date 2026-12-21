# Wave 40C — Independent Cross-Audit of Wave 38D Phase 1

AI-assisted adversarial review (PROTOCOL v3.0, zero Astra). Pinned base:
`manthedan/lonely-runner` @ `2f5b80e11d036dc9e946b8d60220c715ace3fde2`.
Target: Astra's Wave 38D Phase 1 (`wave38d/`), ignoring `wave38d_p2/`.

**Verdict.** `THM_W38D_ODD_EVEN_PRICE` is **SOUND** and promoted
`PROVED_UNAUDITED -> AUDITED`. Its transitive assurance remains **conditional**
on `THM_W34B_MOD6_PRESSURE [PROVED_UNAUDITED]` at the pinned commit. Wave 38D's
audit qualifications on Wave 36B (`THM_W36B_MARGINAL_SATURATION`,
`THM_W36B_STRIP_KILL`, `BARRIER_W36B_SAT_WINDOW`, `OBJ_W36B_UNIT_LAW`,
`EX_W36B_NAIVE_SATURATION`) are confirmed.

## 1. Per-claim and per-object verdicts

| Card / Object | Prior | Wave 40C | Assurance at pin |
| --- | --- | --- | --- |
| `THM_W38D_ODD_EVEN_PRICE` | `PROVED_UNAUDITED` | `AUDITED` | conditional (`THM_W34B_MOD6_PRESSURE`) |
| `THM_W36B_MARGINAL_SATURATION` | `AUDITED` | `AUDITED` | unconditional |
| `THM_W36B_STRIP_KILL` | `AUDITED` | `AUDITED` | unconditional |
| `BARRIER_W36B_SAT_WINDOW` | `AUDITED` | `AUDITED` | conditional (`BARRIER_W34B_PARITY`) |
| `OPEN_W36B_SATURATED_WINDOW` | `OPEN` | `OPEN` | open (`OPEN_CASE1_ALL_CN`) |
| `OBJ_W36B_UNIT_LAW` | `audited` | `audited` | object |
| `EX_W36B_NAIVE_SATURATION` | counterexample | confirmed | object |

No new `W38D` objects appear in `wave38d/delta_objects.yaml`.

## 2. Audit of `THM_W38D_ODD_EVEN_PRICE`

**Step 1 [Forced residues; uses `THM_W36B_MARGINAL_SATURATION`, `OBJ_W36B_UNIT_LAW`].**
Assume $`2<C\le9/4`$, so $`a=(3-C)/3\ge1/4`$. For $`7/4<q<44/25`$, we have
$`q\in(2-a,2)`$ and $`(2q-2,2)\subset(3/2,2)\subseteq(2-2a,2)`$.

* Equal case: $`(f_1,f_3)=(t,t)`$ a.e. on $`(2-2a,2)`$ with $`63/250<t<1/3`$.
  Then for a.e. $`q\in(7/4,44/25)`$ and both odd $`j\in\{1,3\}`$,

```math
\frac{\mu_j(q)}{8}=\frac{t(2-q)}{4}>\frac{(63/250)(6/25)}{4}=\frac{189}{12500}>\frac{3}{200}
```

  By `THM_W36B_MARGINAL_SATURATION`, $`f(q,r)=1`$ a.e. on
  $`S=\{r\ \text{odd}:1-\rho(r)<3/200\}`$. Since $`3\mid r\implies1-\rho(r)\ge1/3>3/200`$,
  every $`r\in S`$ is coprime to $`3`$. By Haar symmetry $`r\mapsto-r`$, $`S`$ splits
  equally between $`r\equiv1,2\bmod3`$. Relative to $`\{r\ \text{odd}:r\equiv k\bmod3\}`$
  (odd density $`1/3`$), the forced fraction for $`k\in\{1,2\}`$ is
  $`\frac32 G(3/200)>\frac32\cdot\frac{63}{250}=\frac{189}{500}`$ by exact DP replay.
  Since $`Q_0+Q_1+Q_2=3t<1`$ and $`Q_k\ge0`$, every $`k\in\{0,1,2\}`$ misses at least one
  unit residue $`k'\in\{1,2\}`$, giving $`Q_k\le 3t-Q_{k'}<1-189/500=311/500<5/8`$.
* Imbalanced case: $`(f_1,f_3)=(1/2,0)`$ a.e. on $`(2-2a,2)`$ with $`t=1/4`$.
  Here $`f(q,r)=0`$ a.e. for $`r\equiv3\bmod4`$. Independence of $`r\bmod4`$ and
  $`r\bmod3`$ yields $`Q_k=\frac12\mathbb E[f(q,r)\mid r\equiv1\bmod4,\,r\equiv k\bmod3]\le1/2<5/8`$
  for all $`k\in\{0,1,2\}`$, and $`Q_0+Q_1+Q_2=3/4=3t`$. (No forced cylinder is needed;
  $`(0,1/2)`$ works symmetrically.)

**Step 2 [Exact 3-ray frame; uses `THM_ALL_RAYS`].**
Let $`x,y>0`$, $`q=x+y\in(7/4,44/25)`$, and $`q+\min(x,y)>9/4`$.
Set shear $`t_{\mathrm{shear}}=0`$ and inputs $`(x,q)`$ in `THM_ALL_RAYS` Step 8:

```math
X=mx+nq,\qquad Y=\frac{m+t_{\mathrm{shear}}X}{q}\qquad (m,n\in\mathbb Z)
```

At $`t_{\mathrm{shear}}=0`$, $`|Y|\le1\iff|m|\le q<44/25<2`$, so $`m\in\{-1,0,1\}`$ and
$`|Y|\le1/q<4/7<1`$ strictly. Up to sign:

* $`m=0,n\ge1`$: $`X=nq`$. Only $`n=1`$ satisfies $`|X|\le9/4`$, since $`2q>7/2>9/4`$.
* $`m=1,n\in\mathbb Z`$: $`X=x+nq`$. For $`n=0`$, $`X=x\in(49/100,127/100)`$;
  for $`n=-1`$, $`X=-y\in(-127/100,-49/100)`$. For $`n\ge1`$, $`X\ge q+x>9/4`$.
  For $`n\le-2`$, $`X\le-(q+y)<-9/4`$.

No ray has a double: $`(0,2)`$ fails $`|X|\le9/4`$, while $`(2,0)`$ and $`(-2,2)`$
fail $`|Y|\le1`$ since $`2/q>25/22>1`$. Thus the cell is strict at $`C\le9/4`$,
persists for $`|t_{\mathrm{shear}}|\le1/20`$ on $`[351/400\pm1/500]^2`$, and contains
precisely three primitive rays $`L_1=(1,0)`$, $`L_2=(-1,1)`$, $`L_3=(0,1)`$ with
pairwise determinants $`\pm1`$ and positions $`(x,y,q)`$. Changing basis to
$`(u,v)=(L_1(a,b),L_2(a,b))`$ gives forms $`(u,v,u+v)`$.

**Step 3 [Local lemma; Wave 34B Steps 6–11, `THM_FOUR_RAYS`, `THM_TERNARY_CARRY`].**
For every $`(i,j)\in(\mathbb Z/3\mathbb Z)^2\setminus\{(0,0)\}`$, fix
$`u_0\equiv1\bmod2,\ u_0\equiv i\bmod3`$ and $`v_0\equiv0\bmod2,\ v_0\equiv j\bmod3`$.
Then $`(u_0,v_0)`$ is primitive mod $`2`$ (since $`(1,0)\not\equiv(0,0)`$),
primitive mod $`3`$ (since $`(i,j)\ne(0,0)`$), hence primitive mod $`6`$ by CRT.
The third coordinate satisfies $`u_0+v_0\equiv1\bmod2`$ and
$`u_0+v_0\equiv i+j\bmod3`$. The three conditional means are $`X_i,Y_j,Q_{i+j}`$.

Spot-check of Wave 34B Steps 6–11 confirms: (i) deficit tail
$`\prod_{5\le p\le10^5}(1+(2p-1)/(p(p-1)^2))<1.26<3`$; (ii) binary digit test at
$`p=2`$ with $`H=9999/10000`$, $`T=1539/1000`$, and sibling bounds; (iii) mod-$`4`$
carry contradiction $`X_i+Y_j\equiv Z_{i+j\bmod2}\pmod4`$ has zero lifts; (iv) backward
induction from $`k=M-1`$ down to $`k=1`$ gives $`S\ge3/2`$ whenever no row is $`\ge H`$.
Since $`Q_{i+j}<5/8<H`$, every $`(i,j)\ne(0,0)`$ obeys

```math
X_i\ge H\quad\text{or}\quad Y_j\ge H\quad\text{or}\quad X_i+Y_j+Q_{i+j}\ge\tfrac32
```

for a.e. $`(x,y)`$ (via unit-Jacobian map $`(x,y)\mapsto(x,x+y)`$ and Fubini).
Note: `THM_W34B_MOD6_PRESSURE` itself is **not** upgraded here because Wave 34B
Steps 12–15 were not audited in Wave 40C; hence `THM_W38D_ODD_EVEN_PRICE` remains
graph-conditional on `THM_W34B_MOD6_PRESSURE`.

**Step 4 [Row summation and exact arithmetic].**
Assume $`f_{\mathrm{odd}}(x)\le1/3`$, i.e. $`X_0+X_1+X_2\le1`$. Since $`2H>1`$,
at most one $`X_i`$ is $`\ge H`$. We have $`t\in[1/4,1/3)`$.

* For $`j\in\{1,2\}`$: if $`Y_j\ge H`$, then $`H>11/12\ge7/6-t`$. If $`Y_j<H`$ and
  no $`X_i\ge H`$, sum over $`i\in\{0,1,2\}`$:
  $`3Y_j\ge9/2-1-3t\implies Y_j\ge7/6-t`$. If $`Y_j<H`$ and one $`X_i\ge H`$, sum
  over the two $`i'\ne i`$ (whose $`X`$ sum is $`\le1-H`$ and $`Q`$ sum is $`\le3t`$):
  $`Y_j\ge(3-(1-H)-3t)/2\ge7/6-t`$.
* For $`j=0`$: if $`Y_0\ge H`$, then $`H>5/8\ge1-3t/2`$. If $`Y_0<H`$ and neither
  $`X_1,X_2\ge H`$, sum over $`i\in\{1,2\}`$:
  $`2Y_0\ge3-1-3t\implies Y_0\ge1-3t/2`$. (If $`X_0\ge H`$, this strengthens since
  $`X_1+X_2\le1-H`$.) If $`Y_0<H`$ and one of $`X_1,X_2`$ is $`\ge H`$, the other
  has $`X\le1-H`$ and $`Q<5/8`$, giving $`Y_0\ge3/2-(1-H)-5/8=8749/10000>5/8\ge1-3t/2`$.

All comparisons are affine in $`t`$ and hold strictly at $`t=1/4`$ and $`t=1/3`$.
Averaging over $`j\in\{0,1,2\}`$ gives

```math
f_{\mathrm{even}}(y)=\frac{Y_0+Y_1+Y_2}{3}\ge\frac{2(7/6-t)+(1-3t/2)}{3}=\frac{10}{9}-\frac{7t}{6}=1-t+\frac19-\frac t6\ge1-t+\frac1{18}
```

(non-tight: on the simplex vertex grid at $`t=1/3`$, the minimum is $`5/6>13/18`$).

**Step 5 [Open-set kill and scope].**
The closed square $`[351/400-1/500,\,351/400+1/500]^2`$ has positive Lebesgue measure
and lies strictly inside both $`\{x,y>0:7/4<x+y<44/25,\ x+y+\min(x,y)>9/4\}`$ and
$`(4/5,19/20)^2`$. Any profile retaining Wave 34B's parity means $`(t,1-t)`$ a.e. on
$`(4/5,19/20)`$ (including the imbalanced strip $`(1/2,0)`$ with $`t=1/4`$,
arbitrary prime-level rebalancing, and arbitrary changes above $`2`$) yields
$`1-t\ge1-t+1/18`$ a.e. on that square, impossible. Unrestricted strip exclusion
(allowing $`f_{\mathrm{odd}}(x)>1/3`$ or $`f_{\mathrm{even}}(y)\ge10/9-7t/6`$ on
$`(4/5,19/20)`$) is **not** claimed; `OPEN_W36B_SATURATED_WINDOW` remains `OPEN`.

## 3. Spot-check of Wave 38D's Wave 36B audit

* `g_lower`, `g_upper`, and `tail_bound` in `w36b_src/verify.py` are exact outward
  integer DPs with valid Markov tail $`\sum_{p>10^6}p^{-2}\le1/999983`$ and valid
  upper cap $`-\log(1-\tau)\le\tau/(1-\tau)`$. Even weight $`w=0`$ preserves soundness.
* `G(1/36)<3/10` (replay: $`\le294917/10^6`$) repairs Wave 36B's barrier check for the
  entire range $`t\in[3/10,1/3)`$ since $`ta/4<t/12<1/36`$.
* Fixed-point existence in $`(63/250,27/100)`$ follows from monotonicity and left
  continuity of $`G`$ at the infimum of passing points, with uniqueness left unproved.
* `EX_W36B_NAIVE_SATURATION` properly requires symmetry on $`1,2\bmod3`$ and
  independence from higher binary (and, for full 3-adic conditioning, higher ternary)
  digits; its sharp-frame violation is $`S+m=2-(t-u)/2<2`$.
* `reproduce.sh` of `w38d_copy/` exits `0` under `python3 -OB`, passes
  `check_verifier_ast.py`, and passes `lint_math.py --check`.
