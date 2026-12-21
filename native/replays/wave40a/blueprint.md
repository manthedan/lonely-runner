# Wave 40A · Adversarial Cross-Audit of Wave 37A Phase 2

Base pin: `2f5b80e11d036dc9e946b8d60220c715ace3fde2` (`manthedan/lonely-runner`). Target: Wave 37A Phase 2 (`wave37a_p2/`). Upstream SHA256 hashes match `manifest.json`; isolated replay `w37ap2_copy/reproduce.sh` passes under `python3 -OB`, `check_verifier_ast.py`, and `lint_math.py --check`.

## 1. Per-claim audit scorecard

| ID | W37A_P2 status | W40A verdict | Assurance tier | Key audit finding |
| --- | --- | --- | --- | --- |
| `OBJ_W37A_SHORT_RELATIONS` | `proved_unaudited` | **`audited`** | object | Zero coordinates explicitly permitted; scaling invariant; well-defined for all finite sets. |
| `THM_W37A_CUBIC` | `PROVED_UNAUDITED` | **`AUDITED`** | `conditional_audited` | Exact algebraic identity and $`P(j)`$ tight at $`j\in\{0,1,3,4,5\}`$; second sentence uses `THM_W37A_CLOCK_BURST`. |
| `THM_W37A_SHORT_TRIPLES` | `PROVED_UNAUDITED` | **`AUDITED`** | `unconditional` | 100% sound as stated; pruned spurious `depends_on: ["THM_W37A_CUBIC"]` to `[]` (self-contained below). |
| `THM_W37A_QUADRATIC_FAMILY` | `PROVED_UNAUDITED` | **`AUDITED`** | `unconditional` | 100% sound; $`S_3`$-symmetry step made explicit; Markov failure prob $`<156/625<1/2`$. |
| `BARRIER_W37A_THREE_WINDOWS` | `PROVED_UNAUDITED` | **`AUDITED`** | `unconditional` | Exact 27-state, 108-weight certificate passes every count/moment law; sharp $`Q=1/3`$. |
| `BARRIER_W37A_COPRIME_B5` | `PROVED_UNAUDITED` | **`AUDITED`** | `unconditional` | Pairwise coprime $`B_5`$ and $`R_3=0`$ verified; Poisson(2) analytic continuation noted; $`Q_N\to2-(34/3)e^{-2}>1/3`$. |

**DAG-pruning repair:** In `wave37a_p2/delta_claims.jsonl`, `THM_W37A_SHORT_TRIPLES` listed `depends_on: ["THM_W37A_CUBIC"]`, which transitively pulled in `THM_W37A_CLOCK_BURST -> THM_JOINT_REMOVAL -> INPUT_CLUSTER_RIGIDITY [DRAFT_MAIN_REPO]`. Because `THM_W37A_SHORT_TRIPLES` uses only the elementary 5-line inequality in Section 3 below, we prune its `depends_on` to `[]`. With this repair, `THM_W37A_SHORT_TRIPLES`, `THM_W37A_QUADRATIC_FAMILY`, `BARRIER_W37A_THREE_WINDOWS`, and `BARRIER_W37A_COPRIME_B5` are all **`unconditional`**. No claim fails, no constant has a factor-of-2 error, and no counterexample exists.

## 2. `OBJ_W37A_SHORT_RELATIONS` and small-$`k`$ / $`a=0`$ stress tests

- Definition counts all nonzero integer vectors $`(a,b,c)\in\mathbb Z^3\setminus\{0\}`$ with $`av+bw+cz=0`$ and $`\max(|a|,|b|,|c|)\le2000N`$ ($`N=k+1`$) over unordered triples $`v<w<z`$. Both signs and **zero coordinates are explicitly permitted** (in Step 1 of `wave37a_p2/blueprint.md` and `OBJ_W37A_SHORT_RELATIONS.invariants`).
- Since $`v,w,z>0`$, no vector with two zero coordinates solves $`av+bw+cz=0`$. Every single-zero vector corresponds to a pair relation $`av+bw=0`$ on a unique pair $`v<w`$. Writing $`g=\gcd(v,w)`$ and $`h=w/g`$, the solutions are $`m(w/g,-v/g)`$ for $`1\le|m|\le\lfloor R/h\rfloor`$, giving exactly $`2\lfloor R/h\rfloor`$ vectors in each of the $`k-2`$ containing triples.
- Because $`R_3(V)`$ is a nonnegative integer and $`\binom{k}{3}/30<2`$ for $`4\le k\le8`$, the hypothesis forces $`R_3(V)=0`$ for all $`4\le k\le8`$ (no pair relations with $`h\le2000N`$ and no 3-term relations).
- Exact `oracle.py` small-$`k`$ tests (`verify.py`):
  - $`\{1,3,4,7\}`$ ($`k=4,N=5`$): $`p_5=0,\ L=1/5`$; pair-only $`R_3=50468>4/30`$.
  - $`\{1,2,3,4\}`$ ($`k=4,N=5`$): $`p_5=0,\ L=1/5`$; pair-only $`R_3=86664>4/30`$.
  - $`\{1,2,3,4,5\}`$ ($`k=5,N=6`$): $`p_6=0,\ L=1/6`$; pair-only $`R_3=213600>10/30`$.
  - Pure $`a=0`$ probe $`\{1,2,10007,20014\}`$ ($`k=4,N=5`$): zero $`abc\ne0`$ relations with sup norm $`\le25`$, yet pair-only $`R_3=40000>4/30`$ (and $`p_5=0.160008>1/500,\ L=1/3>1/5`$).
- Scaling invariance $`R_3(\lambda V)=R_3(V)`$ ($`\lambda\in\mathbb Z_{>0}`$) verified exactly on $`\{2,3,5,11\}`$ vs $`\{14,21,35,77\}`$.

## 3. `THM_W37A_CUBIC` — Exact check and negative controls

Let $`X,Y\in\mathbb Z_{\ge0}`$ be identically distributed counts with $`Y-X=B-A`$ for $`A,B\in\mathbb Z_{\ge0}`$ of mean $`u`$ and finite second moments, $`H(j)=\mathbf1_{j\notin\{1,4\}}`$, and $`D=|Y-X|=|B-A|`$:

1. **Endpoint inequality:** $`2(H(X)+H(Y))\ge D(3-D)`$ holds for all $`X,Y\in\mathbb Z`$ because $`D(3-D)>0`$ only at $`D\in\{1,2\}`$ (where it equals $`2`$), and $`\{1,4\}`$ has mutual distances $`\{0,3\}`$.
2. **Integrality bound:** $`D\ge A+B-2AB`$ holds for all $`A,B\in\mathbb Z_{\ge0}`$ (equality if $`AB=0`$; otherwise $`2\min(A,B)(\max(A,B)-1)\ge0`$). Combined with $`D^2=(A)_2+A+(B)_2+B-2AB`$, this yields $`D(3-D)\ge2(A+B)-(A)_2-(B)_2-4AB`$.
3. **Cubic majorant:** $`P(j)=(j-1)(j-4)(3j-13)=3(j)_3-19(j)_2+52j-52\ge8H(j)-60\mathbf1_{j=0}`$ holds for all $`j\in\mathbb Z_{\ge0}`$: tight at $`j=0,1,3,4,5`$ ($`-52,0,8,0,8`$), $`P(2)=14\ge8`$, and for $`j\ge6`$ all three factors are positive and increasing ($`P(6)=50>8`$).
4. **Consequence:** Taking expectations (note $`P(j)\ge-52`$, so $`\mathbb EP(X)\in[-52,\infty]`$ is always well-defined) yields

```math
60\Pr(X=0)\ge 8u-2\mathbb E[(A)_2+(B)_2+4AB]-\mathbb EP(X).
```

5. **Process consequence (`THM_W37A_CLOCK_BURST`):** At $`u=1/3`$, exact product pairs give $`\mathbb E[(A)_2+(B)_2+4AB]=6u^2=2/3`$, and coverage gives $`\Pr(X=0)=0`$, so $`\mathbb EP(X)\ge8/3-4/3=4/3`$. At $`m=2`$, $`\mathbb E(X)_2=4`$, so $`3\mathbb E(X)_3-76+104-52\ge4/3\implies\mathbb E(X)_3\ge76/9=8+4/9`$ (trivially true if $`\mathbb E(X)_3=\infty`$).
6. **Negative controls verified:** fails for non-integer $`A=B=1/2`$ ($`0<3/2`$), fails at $`j=0`$ without $`-60\mathbf1_{j=0}`$ ($`T(0)=0\ne6`$), and rules out both the $`\{1:2/3,4:1/3\}`$ law and $`\mathrm{Poisson}(2)`$ ($`\mathbb E(X)_3=8<76/9`$).

## 4. `THM_W37A_SHORT_TRIPLES` — Self-contained unconditional audit

For $`k\ge4`$, $`N=k+1\ge5`$, $`R=2000N`$, and $`R_3(V)\le\binom{k}{3}/30`$:

1. **Shift choice:** Hit length $`2/N\le2/5<1/2`$, so for every shift $`s\in\mathbb T`$ the exclusive regions in each label phase are single arcs of lengths $`\alpha_v(s)=\beta_v(s)=\min(\|vs\|,2/N)\le2/N`$. Since $`u(s)=\sum_{v\in V}\alpha_v(s)`$ is continuous with $`u(0)=0`$ and circle average $`(2k/N)(1-2/N)\ge24/25>1/3`$, some $`s`$ achieves $`u(s)=1/3`$.
2. **Pair error:** For distinct $`v<w`$, write $`g=\gcd(v,w)`$, $`h=w/g`$. Conditional on $`wt\pmod1`$, $`vt\pmod1`$ is uniform on a shifted grid of size $`h`$, so any two arcs of lengths $`\alpha,\beta\le2/N`$ satisfy $`|\Pr(vt\in I_v,wt\in I_w)-\alpha\beta|\le\beta/h\le2/(Nh)`$. From Section 2, $`R_3(V)\ge2(k-2)\sum_{v<w}\lfloor R/h_{vw}\rfloor`$, so dividing by $`\binom{k}{3}=k(k-1)(k-2)/6`$ gives unordered-pair average $`\lfloor R/h_{vw}\rfloor\le1/180`$. Using $`1/h<(1+\lfloor R/h\rfloor)/R`$, summing over all $`k(k-1)<N^2`$ ordered pairs gives

```math
\sum_{v\ne w}\frac{2}{Nh_{vw}}<\frac{2k(k-1)}{NR}\left(1+\frac{1}{180}\right)<\frac{181}{180000}=\epsilon.
```

   Since one label cannot both depart and arrive, $`\mathbb E(X)_2\ge4k(k-1)/N^2-\epsilon`$ and each of $`\mathbb E(A)_2,\mathbb E(B)_2,\mathbb E(AB)`$ is at most $`u^2+\epsilon`$.
3. **Finite Fourier bound:** Take $`M=1000N`$, $`\delta=1/(250N)`$, and $`K(t)=|\sum_{j=0}^{M-1}e^{2\pi ijt}|^4/C_M`$. By Parseval, $`C_M=\sum_{|n|<M}(M-|n|)^2=(2M^3+M)/3>(2/3)M^3`$. The geometric-sum chord bound $`|D_M(t)|\le1/|\sin(\pi t)|\le1/(2\|t\|)`$ gives $`\int_{\|t\|>\delta}K(t)\,dt<2\int_\delta^{1/2}(16t^4)^{-1}dt/C_M<1/(16M^3\delta^3)=1/1024`$.
4. **Majorant & cubic moment:** Put $`f=(1024/1023)(\mathbf1_{\|x\|\le1/N+\delta}*K)`$. Since $`1/N+\delta=251/(250N)\le251/1250<1/2`$, $`f\ge\mathbf1_{\|t\|\le1/N}`$ everywhere, $`\widehat f(n)=0`$ for $`|n|\ge2M-1=R-1`$, and $`|\widehat f(n)|\le\widehat f(0)=2r/N`$ with $`r=(251/250)(1024/1023)`$. Integrating $`f(vt)f(wt)f(zt)`$ over $`t\in\mathbb T`$ retains only $`0`$ and vectors counted in $`R_3(v,w,z)`$, yielding

```math
\mathbb E(X)_3\le6(2r/N)^3\left(1+\frac{1}{30}\right)\binom{k}{3}=8r^3\frac{31}{30}\frac{k(k-1)(k-2)}{N^3}<\frac{8391}{1000}\frac{k(k-1)(k-2)}{N^3}.
```

5. **Exact LP closure:** Setting $`s=1/N\in(0,1/5]`$ and $`\mathbb EX=2(1-s)`$,

```math
1000(\mathbb EP(X)-19\epsilon)\le 1173-27038s+124903s^2-151038s^3\le1173
```

   because $`124903<5\cdot27038=135190`$. Section 3 then gives $`60p_N\ge4/3-1173/1000-31\epsilon`$, certified by `verify_lp_dual_exact` as $`p_N\ge23249/10800000>1/500`$ ($`L(V)>1/(k+1)`$ strictly).

## 5. `BARRIER_W37A_THREE_WINDOWS`, `BARRIER_W37A_COPRIME_B5`, and `THM_W37A_QUADRATIC_FAMILY`

- **`BARRIER_W37A_THREE_WINDOWS`:** All 16 input rows are distinct with positive weights; symmetrizing $`(a,b,c,d,e)\leftrightarrow(d,c,b,a,e)`$ yields 27 states summing to $`108`$. In order $`(a,b,c,d,e)`$ (lengths $`1/6,1/6,1/6,1/6,2/3`$), exact mean is $`(1,1,1,1,4)/3`$, factorial second moment matrix equals $`\mu\mu^T`$ on all 25 entries (diagonal included, giving spatial product density $`4=2^2`$ on $`[0,4/3)^2`$), adjacent 3-region histograms $`(c,a,d+e)`$ and $`(d,b,a+e)`$ coincide identically (implying identical one-window histograms $`W_0,W_1,W_2`$ supported on $`\{1,\dots,5\}`$ with counts $`(68,6,6,22,6)`$), and each window achieves $`\mathbb ET=36/108=1/3`$, matching the `THM_W37A_TWO_TIME` lower bound. The honest caveat is confirmed: the 4-region split $`(c,a,d,e)`$ differs from $`(d,b,a,e)`$.
- **`BARRIER_W37A_COPRIME_B5`:** For $`N\ge5`$, $`v_1=1,\ v_{i+1}=N^{10}\prod_{j\le i}v_j+1`$ is pairwise coprime and satisfies both $`v_m>2000N\sum_{j<m}v_j`$ ($`N^8>2000`$) and $`v_m>2N^3\sum_{j<m}v_j`$ ($`N^6>2`$), giving $`R_3(V)=0`$, $`B_5`$ (explicitly checked on all $`56`$ five-term sums at $`k=4`$), and zero surviving frequency relations in Step 12. The $`M=N^3,\delta=N^{-2}`$ kernel gives tail $`\eta=1/(16N^3)`$, valid radii $`0<1/N-\delta<1/N+\delta<1/2`$, telescoping error $`O_q(N^{-3}N^{1-q})`$ per $`q`$-tuple ($`O_q(N^{-2})`$ summed), and hence $`\mathbb E(X_N)_q\to2^q`$ for every fixed $`q`$. *Clarification:* $`\mathbb E[s^X]=e^{2(s-1)}`$ converges on all of $`[0,\infty)`$ (by Tonelli for $`s\ge1`$), so analytic continuation as an entire function identifies $`X\sim\mathrm{Poisson}(2)`$ uniquely. Pairwise coprimality restricts repeated centers to $`0`$ ($`|t|\le1/N`$, prob $`2/N`$), bounded in $`Q_N`$ by Cauchy–Schwarz with fourth moments. Exact identity $`T(j)=(j-1)(j-4)+2-2\mathbf1_{j=1}-2\mathbf1_{j=4}-6\mathbf1_{j=0}`$ yields $`Q_N\to2-(34/3)e^{-2}>1/3`$ since $`e^2>109/15>34/5`$.
- **`THM_W37A_QUADRATIC_FAMILY`:** For $`M\ge10^{11}N^2`$ ($`N\ge5`$), $`M/d\ge5\cdot10^7N\ge1`$ implies $`\lceil M/d\rceil\le2M/d`$, and $`M(M-1)(M-2)\ge M^3/2`$. *Clarification:* by $`S_3`$-symmetry of the coefficient box $`[-R,R]^3\setminus\{0\}`$, the expected value of $`R_3(v,w,z)`$ over a random unordered triple $`v<w<z`$ equals its expected value over a random **ordered** distinct triple $`(v,w,z)`$ (verified exactly in `verify.py`). For any primitive vector of sup norm $`d\le R`$ (including zero coordinates), solving for a max-norm coordinate leaves $`\gcd(a,b,d)=1`$, yielding exactly $`d`$ residue pairs mod $`d`$ (verified exhaustively for $`d=1,\dots,6`$), hence probability $`\le(d(2M/d)^2)/(M^3/2)=8/(Md)`$. The cube boundary has $`(2d+1)^3-(2d-1)^3=24d^2+2\le26d^2`$ integer points, each primitive vector having $`\le R/d`$ positive multiples, so $`\mathbb E[R_3(V)]/\binom{k}{3}\le208R^2/M\le104/12500<1/60`$. Markov gives failure probability $`\le156/625<1/2`$. Five-term Sidon fails at $`M=10^{11}N^2`$ for all large $`k`$ (explicitly whenever $`\binom{k+4}{5}>5\cdot10^{11}(k+1)^2`$).
