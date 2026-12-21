# Wave 38A · Adversarial Cross-Audit of Wave 37A Phase 1 (Wall 3 to Strict LRC)

Base pin: `2f5b80e11d036dc9e946b8d60220c715ace3fde2` (`manthedan/lonely-runner`). Target: Wave 37A Phase 1 (`wave37a/` only; `wave37a_p2/` excluded). Upstream replay SHA256 hashes verified intact; `w37a_copy/reproduce.sh` passes under `python3 -OB`, `check_verifier_ast.py`, and `lint_math.py --check`.

## 1. Per-claim audit scorecard

| ID | W37A status | W38A verdict | Assurance tier | Key check summary |
| --- | --- | --- | --- | --- |
| `OBJ_W37A_BURST` | `proved_unaudited` | **`audited`** | object | $`T(j)=((j-1)(j-4)+2)1_{j\ge5}=(j-2)(j-3)1_{j\ge5}`$, nondecreasing on $`\mathbb Z_{\ge0}`$, vanishes on $`\{0,\dots,4\}`$, $`T(j)\le j^2`$. |
| `THM_W37A_TWO_TIME` | `PROVED_UNAUDITED` | **`AUDITED`** | `unconditional` | Exact endpoint charge, factor-of-2 reduction, LP dual $`(3/2,1/2,1/2)`$, integer and positivity hypotheses necessary. |
| `THM_W37A_CLOCK_BURST` | `PROVED_UNAUDITED` | **`AUDITED`** | `conditional_audited` | Unit $`h=1/(3m)`$, variable-length DCT, and `THM_JOINT_REMOVAL` top-shift all satisfy every Step 2 moment identity. |
| `THM_W37A_BURST_BRIDGE` | `PROVED_UNAUDITED` | **`AUDITED`** | `conditional_audited` | $`\limsup Q_N\le1/8`$ (centered) / $`<1/3`$ (translated) $`\implies\liminf p_N(V)>0`$; exact Fatou, UI, and rank-1 conditioning verified. |
| `THM_W37A_ENERGY_BURST` | `PROVED_UNAUDITED` | **`AUDITED`** | `conditional_audited` | `THM_SPARSE_MEDIAN` Steps 3–6 yield $`a(r-2)^2+(2a-1)_+/3>0`$ for all $`r\in(1,2]`$, $`a\in[r-1,1]`$. |

In `query_graph.py --validate --assurance`, `THM_W37A_TWO_TIME` is `unconditional`, `THM_W37A_CLOCK_BURST` is `conditional_audited` via `THM_JOINT_REMOVAL -> INPUT_CLUSTER_RIGIDITY [DRAFT_MAIN_REPO]`, and both `THM_W37A_BURST_BRIDGE` and `THM_W37A_ENERGY_BURST` are `conditional_audited` via `INPUT_DISTINCT_UI [PROVED_UNAUDITED]` (already a dependency of `DOUBLE_AUDITED` `THM_AFFINE_PAIRS` and `THM_PACKET_PAIRS`). No claim fails, no constant has a factor-of-2 error, and no proof step requires modification.

## 2. `OBJ_W37A_BURST` — Definition, boundaries, and zero center

- **Exact values:** $`T(0)=\cdots=T(4)=0`$, $`T(5)=6`$, $`T(6)=12`$, and for $`j\ge5`$, $`(j-1)(j-4)+2=j^2-5j+6=(j-2)(j-3)`$. Hence $`T`$ is nondecreasing on $`\mathbb Z_{\ge0}`$, strictly increasing for $`j\ge4`$, and satisfies $`T(j)\le j^2`$.
- **Distinct centers vs least-speed election:** For $`w<v`$ sharing a rational center $`c=a/v\pmod1`$, $`|t-c|_{\mathbb T}\le1/(Nv)\implies|t-c|_{\mathbb T}\le1/(Nw)`$. Thus the distinct hit-center count $`Z`$ equals the count of centers hit by their smallest-speed owner in $`V`$. For any sublist $`W\subset V`$ retaining the original election, $`Z_W\le Z`$, and monotonicity gives $`T(Z_W)\le T(Z)`$.
- **Open vs closed & `0` deletion:** Window endpoints $`a/v\pm1/(Nv)\pmod1`$ form a finite null set. Deleting center $`0`$ alters $`Z`$ only on $`[-1/(Nv_{\min}),1/(Nv_{\min})]`$, of measure at most $`2/N\to0`$, so `INPUT_DISTINCT_UI` bounds its contribution to $`Q_N`$ by $`\mathbb E[Z^2\mathbf1_{\{0\text{ hit}\}}]\to0`$.
- **Weak hypothesis:** $`\Pr(Z\ge5)=o(1)`$ gives $`Q_N\le\mathbb E[Z^2\mathbf1_{Z\ge5}]\to0\le1/8`$ by `INPUT_DISTINCT_UI`.

## 3. `THM_W37A_TWO_TIME` — Exact combinatorial & moment check

For integers $`Z_0,Z_1\ge1`$ with $`\mathbb EZ_i=m`$, $`\mathbb E(Z_i)_2=m^2`$, and $`Z_1-Z_0=B-A`$ for nonnegative integers $`A,B`$ with $`\mathbb EA=\mathbb EB=u`$, $`\mathbb E(A)_2=\mathbb E(B)_2=\mathbb EAB=u^2`$:

1. **Integrality bound:** Put $`D=|B-A|`$. If $`A=0`$ or $`B=0`$, equality holds in $`D\ge A+B-2AB`$. If $`B\ge A\ge1`$, then $`(B-A)-(A+B-2AB)=2A(B-1)\ge0`$. *(Negative control: fails at $`A=B=1/2`$.)* Thus $`\mathbb ED\ge2u-2u^2`$.
2. **Second moment:** $`\mathbb ED^2=\mathbb EA^2+\mathbb EB^2-2\mathbb EAB=(u^2+u)+(u^2+u)-2u^2=2u`$.
3. **Endpoint charge:** Let $`H=\mathbb Z_{\ge1}\setminus\{1,4\}=\{2,3\}\cup[5,\infty)`$. For $`i,j\ge1`$ and $`d=|i-j|`$, $`d(3-d)\le0`$ for $`d=0`$ or $`d\ge3`$, while for $`d\in\{1,2\}`$ one has $`d(3-d)=2`$ and $`i,j`$ cannot both lie in $`\{1,4\}`$ (since $`|4-1|=3`$), so $`\mathbf1_H(i)+\mathbf1_H(j)\ge1`$.
4. **No factor-of-2 error:** $`2(\Pr(Z_0\in H)+\Pr(Z_1\in H))\ge3\mathbb ED-\mathbb ED^2\ge4u-6u^2`$, so $`\Pr(Z_0\in H)+\Pr(Z_1\in H)\ge2u-3u^2`$. Since $`T(j)=(j-1)(j-4)+2\mathbf1_H(j)`$ for all $`j\ge1`$ *(fails at $`j=0`$, where $`T(0)=0\ne4`$; positivity $`Z_i\ge1`$ is essential)*, $`\mathbb E[(Z_i-1)(Z_i-4)]=m^2-4m+4=(m-2)^2`$, giving

```math
\tfrac12\bigl(\mathbb ET(Z_0)+\mathbb ET(Z_1)\bigr)\ge(m-2)^2+2u-3u^2=(m-2)^2+\tfrac13-3(u-\tfrac13)^2.
```

Certified by exact LP dual $`(3/2,1/2,1/2)`$ in `verify.py`. Notably, the unique zero-penalty single-time law $`\Pr(Z=1)=2/3,\ \Pr(Z=4)=1/3`$ achieves $`m=2,\ \mathbb E(Z)_2=4,\ \mathbb ET(Z)=0`$, and is ruled out at $`u=1/3`$ since $`0<1/3`$.

## 4. `THM_W37A_CLOCK_BURST` — Three verified instantiations

- **Full-dilation unit cover (`OPEN_W35A_DIL_EXISTENCE`):** `THM_W35A_HARMONIC_COLLAPSE` (`AUDITED`) yields exact $`\alpha^{(2)}=m^2(dx\,dn)^{\otimes2}`$. Coverage gives $`m\ge1`$, so $`h=1/(3m)\in(0,1/3]`$. Thus $`[0,h)`$ and $`[1,1+h)`$ are disjoint, with $`A=N([0,h))`$, $`B=N([1,1+h))`$ satisfying mean $`mh=1/3`$ and second/mixed factorial moments $`1/9`$. Fixed point boundaries are null by stationarity. Hence $`\mathbb ET(Z)\ge(m-2)^2+1/3`$, ruling out $`B\le4`$ and forcing $`\Pr(Z=5)\ge((m-2)^2+1/3)/6`$ for $`B=5`$ ($`547/7200`$ at $`m=33/20`$, $`1/18`$ at $`m=2`$).
- **Single stationary variable-interval cover:** For intensity $`dc\,\lambda(d\ell)`$ with $`m=\int\ell\,\lambda(d\ell)\in[1,\infty)`$ and product second factorial measure, the exclusive sets $`I_0\setminus I_1`$ and $`I_1\setminus I_0`$ for $`I_0=\{|c|\le\ell/2\}`$, $`I_1=\{|c-b|\le\ell/2\}`$ are disjoint with $`dc`$-length $`\min(b,\ell)`$. Since $`\min(b,\ell)\le\ell\in L^1(\lambda)`$, DCT gives continuity of $`u(b)=\int\min(b,\ell)\,\lambda(d\ell)`$ from $`0`$ to $`m\ge1>1/3`$, so some $`b>0`$ yields $`u(b)=1/3`$ and $`\mathbb ET(Z)\ge(m-2)^2+1/3`$.
- **`THM_JOINT_QUARTER` Step 3 gate law:** In `THM_JOINT_REMOVAL` (`DOUBLE_AUDITED`), top-class packets have common center $`c=-z/x`$ and longest $`K`$-letter interval length $`2/x`$; a packet meets the ordinary gate $`|z|\le1,n\in K`$ iff this longest interval covers $`0`$. Distinct tight scales share no packet (`THM_CLOCK_REMOVAL` Step 3). Shifting top time by $`b>0`$ while fixing slower data preserves the law by joint stationarity, with exclusive top-class means $`u(b)\to\mu\ge1+c_0>1/3`$, and exact $`\kappa\otimes\kappa`$ provides all unmixed and mixed second factorial identities. Thus $`\mathbb ET(Z)\ge(m_*-2)^2+1/3`$.

## 5. `THM_W37A_BURST_BRIDGE` — Wall 3 to strict LRC checks

- **Split, mass, and miss bounds:** Along a putative subsequence $`p_N(V)\to0`$, apply the upper cut $`V_{\mathrm{cut}}=G\sqcup W=V\cap[1,J_NB_0]`$ of `THM_AFFINE_MEDIAN` Step 4. It still almost covers, preserves original least-speed owners (removing only speeds $`>J_NB_0`$), and removes any escaping upper raw-mass tail for both $`G`$ and $`W`$. Winning mass $`m=\lim M_V(W)`$ obeys $`3/2+c_1\le m_*\le m\le2`$ (from `THM_JOINT_QUARTER` Step 6, and independently $`m\ge3/2+c`$ from `THM_AFFINE_MEDIAN` Step 12 on the restricted $`W`$). Since $`|G|+|W|\le N`$, $`2|G|/N\le2-2|W|/N\le2-m+o(1)`$, so $`\Pr(F_i=1)\ge m-1`$ and $`\Pr(F_0=F_1=1)\ge2m-3>0`$. On $`\{F_i=1\}`$, $`Z_i=0`$ requires $`V_{\mathrm{cut}}`$ to miss $`t_i`$, which has probability $`p_N(V_{\mathrm{cut}})\to0`$.
- **Shifted-bit conditioning (Step 7):** Fixing $`b>0`$ first from the limiting weighted speed profile $`\nu`$ of $`W`$, discard $`G\cap(KB_0,\infty)`$ (mass $`o_K(1)`$ by upper tightness) and approximate $`G_K`$ to $`\epsilon N`$ by finitely many positive-density pieces $`P\subset h+g[1,\lfloor CN\rfloor]`$ with marked indices. Spacing inside $`[1,KB_0]`$ forces $`Ng\le KB_0/(\delta-1/N)=O_{K,\delta}(B_0)`$. Recentering at a selected $`v_0\in P`$ writes $`bv/B_0=b(v_0/B_0)+b(Ng/B_0)(j/N)`$, a bounded affine function with convergent coefficients on extraction; centered sparsity precludes any bounded nonzero relation $`sv_0=gj`$ on positive-density pieces. Comparable steps are grouped by `gcd` as in `THM_AFFINE_SCALE_CUT` Step 3 (`colored-factors/README.md` §1, `averaged-shifts/application.md` §3). Both $`F_0^{(\epsilon)},F_1^{(\epsilon)}`$ are bounded-window observations of the same rank-1 presentation at $`t_0`$ with null boundaries (omitting $`j=0`$, cost $`2/N\to0`$). Errors from $`G\setminus G_K^{(\epsilon)}`$ cost $`\le2|G\setminus G_K^{(\epsilon)}|/N`$ per bit and vanish in conditional moment tests via `INPUT_DISTINCT_UI`.
- **`W` intervals and tail restoration (Step 8):** On $`W_K=W\cap[1,KB_0]`$, hits at $`t_0`$ and $`t_1=t_0+b/(NB_0)`$ are $`e_v(t_0)\in I_{v,0}=[-1,1]`$ and $`I_{v,1}=[-1,1]-bv/B_0`$. For $`N>2+bK`$, no winner in $`W_K`$ hits both times with distinct numerators. The differences $`I_{v,0}\setminus I_{v,1}`$ and $`I_{v,1}\setminus I_{v,0}`$ are disjoint deterministic single intervals in $`[-1-bK,1]`$ of length $`\min(2,bv/B_0)=2\min(1,bv/(2B_0))`$, yielding exclusive mean $`m_v\min(1,bv/(2B_0))`$ per winner. Containing election preserves $`m_v`$. With $`T_i`$ the elected tail centers from $`W\setminus W_K`$, unique ownership makes $`S_{i,K}\cap T_j=\varnothing`$, so $`A=A_K+A_{\mathrm{tail}}`$, $`B=B_K+B_{\mathrm{tail}}`$, $`Z_i=Z_{i,K}+|T_i|`$. Raw first bound gives $`\Pr(|T_i|\ge1)\le2|W\setminus W_K|/N=o_K(1)`$, and `INPUT_DISTINCT_UI` gives $`\|T_i\|_{L^2}\to0`$ uniformly in $`N`$ as $`K\to\infty`$, transferring all multiplicative conditional identities to the joint limit of $`(Z_0,Z_1,A,B,F_0,F_1)`$. Weak convergence of $`\nu_N`$ on $`[0,\infty)`$ (no upper escape) and continuity/domination of $`x\mapsto\min(1,bx/2)`$ give $`u(b)`$ varying continuously from $`0`$ to $`\mu>1>1/3`$.
- **Fatou direction and sharp thresholds (Step 9):** By monotonicity $`T(Z_i)\le T(Z_{\mathrm{full}}(t_i))`$, stationarity, bounded truncation $`\min(T,M)`$, and MCT, $`\liminf Q_N\ge\tfrac12\mathbb E[T(Z_0)+T(Z_1)]`$. Summing Step 2 on $`(1,1)`$, the endpoint bound on $`(1,0),(0,1)`$, and nonnegativity on $`(0,0)`$ yields

```math
\liminf Q_N\ge\tfrac12\bigl(\Pr(F_0=1)+\Pr(F_1=1)\bigr)(m-2)^2+\tfrac13\Pr(F_0=F_1=1)\ge(m-1)(m-2)^2+\tfrac{2m-3}{3}.
```

  With $`y=2-m\in[0,1/2)`$, $`f(y)=(1-y)y^2+(1-2y)/3`$ satisfies $`f(1/2)=1/8`$ and $`f'(y)=-3(y-1/3)^2-1/3\le-1/3`$, verified globally by the exact factorization

```math
f(y_1)-f(y_2)=(y_2-y_1)\Bigl((a+\tfrac b2)^2+\tfrac34b^2+\tfrac13\Bigr),\qquad a=y_1-\tfrac13,\ b=y_2-\tfrac13.
```

  Hence $`y<1/2\implies\liminf Q_N>1/8`$, contradicting $`\limsup Q_N\le1/8`$. Under all-translate sparsity, take $`G=\varnothing`$ so $`p_{11}=1`$ and $`\liminf Q_N\ge(m-2)^2+1/3\ge1/3`$, contradicting $`\limsup Q_N<1/3`$.
- **Strict LRC corollary:** Since $`p_N(V)=\Pr(\min_{v\in V}\|vt\|>1/N)>0`$ implies the set of strict witnesses has positive measure (hence is nonempty), $`L(V)>1/N`$ strictly. For $`N=|V|+1`$, $`|V|=N-1<N`$ satisfies `|V|<=N`, giving eventual $`L(V)>1/(|V|+1)`$.

## 6. `THM_W37A_ENERGY_BURST` — Low-energy refinement

In `THM_SPARSE_MEDIAN` Steps 3–6 (`DOUBLE_AUDITED`), $`X\cup S`$ has energy $`o(N^3)`$, $`X`$ has positive-scale mass $`m_X>1+c_1`$, $`S`$ has vanishing-scale mass $`s\le1-c_1`$ (so $`bv/B_0=o(1)`$ uniformly on $`S`$), and $`P`$ is the retained complement with miss probability $`a=1-g\ge1-(2-r)=r-1>0`$ where $`r=m_X+s\in(1+c_1,2]`$. The intervening lower-cut band has $`o(N)`$ labels, so $`\Pr(Z_i=0,e_i=0)\to0`$. Choosing $`b>0`$ so $`u(b)=1/3`$ (possible since $`m_X>1>1/3`$) and applying the exact 4-pattern recombination with $`p_{11}\ge\max(2a-1,0)`$ yields

```math
\liminf\mathbb ET(Z_{X\cup S})\ge a(r-2)^2+\tfrac13(2a-1)_+.
```

For $`r<2`$, $`a(r-2)^2>0`$; for $`r=2`$, $`a\ge r-1=1`$ forces $`a=1`$ and $`(2a-1)_+/3=1/3>0`$.

## 7. Verification notes & scope

- **Verified minor note:** The three Wave 32A names ending in `DILATION_ABOVE_19_12`, `REGIME1_CLOSURE`, and `NO_CONDITIONAL_STATIONARY` are indeed absent at pin `2f5b80e1`. No claim relies on them.
- **No repairs required:** All four theorems and `OBJ_W37A_BURST` are mathematically sound as stated. Our Wave 38A verifier (`verify.py`) independently checks all identities, LP duals, SOS monotonicity factorization, discrete event sweeps (`Z_distinct <= Z_all`, least-speed owner equivalence, `0`-center bound), and negative controls (`j=0`, non-integer `A=B=1/2`, infeasible dual, `{1,4}` single-time law, `r=1,a=0`).
