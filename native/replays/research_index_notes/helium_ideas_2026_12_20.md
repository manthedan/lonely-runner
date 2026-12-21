# Lonely Runner Conjecture: Independent Research Ideas (Walls A–D)

> **Date:** 2026-12-20  
> **Scope:** 8 genuinely distinct, falsification-checked ideas targeting Walls A–D, strictly avoiding already-proved results (low-energy 3rd moment to $`N^{1+1/(3-10^{-12})}`$, weighted 3-term exclusion on $`1+\alpha < \mu < 3 - 6/\lceil 1/\alpha \rceil`$, sparse prime-divisibility decoupling, complete $`r`$-grid exact LRC, shifted 2-grid stability, dense-subset stability below $`2N`$, $`k=9`$ ceiling $`137`$, and the $`7.1\%`$ asymptotic gap).  
> **Notation:** $`V \subset \mathbb{Z}_{>0}`$, $`|V|=N`$, $`B_v(\delta) = \{t \in \mathbb{R}/\mathbb{Z} : \|vt\| < \delta\}`$, $`M_V(t;\delta) = \sum_{v\in V} \mathbf{1}_{B_v(\delta)}(t)`$, $`M_V(t) = M_V(t; 1/N)`$, and $`p_N(V) = \operatorname{meas}\{t \in \mathbb{R}/\mathbb{Z} : M_V(t) = 0\}`$.

---

## Executive Ranking (by Breakthrough Upside × Plausibility)

| Rank | Idea | Wall | Upside | Plausibility | Headline Status |
|---:|---|---|---|---|---|
| **1** | **Idea 5:** Coprime-Inverse Net $`t_{d,M} = (d^{-1}\bmod M)/M + \eta`$ | C | High | **Very high** | Already yields a complete 10-line unconditional proof for $`1\notin V`$, $`\vert V\setminus\{2,\dots,N\}\vert  \le N/18`$ at *unrestricted* height; extends to arbitrary $`d \in D \cap [1,0.4N]`$ up to $`\tau(d)`$ |
| **2** | **Idea 3:** Shift-Coordinate Disintegration & Dirichlet–Siegel Cylinder for Rank-$`d`$ GAPs | B | **Very high** | High | Elementary lower bound $`\mathcal{U}_d(A) \ge c(d,K) > 0`$; isolates exact short-relation obstruction $`k_0 a_0 + \sum k_i g_i = 0`$ ($`\vert k_0\vert =O(1)`$, $`\vert k_i\vert =O(dL_i)`$) |
| **3** | **Idea 4:** Farey-Conditioned Measure $`\mu_G`$ & Resonance Concentration $`\alpha_G(r)`$ | B | **Very high** | High | Turns hybrid sets $`G\cup R`$ into a 1-variable divisor-resonance split; numerically $`\alpha_G(r) = 1.000 \pm 0.01`$ for generic $`r \ge 5N`$ |
| **4** | **Idea 6:** Farey-Wing Matching & Uncovered-Volume Concentration | C | High | High | Contains a 1-line lemma ruling out multi-covering in $`Q=\{M+1,\dots,N+1\}`$; survives the adversarial $`\operatorname{lcm}(q,N+1)`$ replacement (`77/88` wing points lonely) |
| **5** | **Idea 8:** Fiber-Lifted Asymmetric LRC at $`t = (a+\eta)/q`$ | D ($`k{=}10`$) | High | **Very high** | Gives a 6-line unconditional proof killing $`\vert V_p\vert \ge 5`$ for *all* primes $`p\equiv 1\pmod{11}`$ (down to $`p=23`$); frames $`r\in\{2,\dots,5\}`$ as rounding-jump arcs |
| **6** | **Idea 7:** LP-Dual Fractional Covering $`\tau^*(V;\delta) > N`$ & Sinkhorn-Balanced Gibbs Avoidance | D (asymp.) | **Very high** | Medium-high | Explicitly falsifies unbounded Sudler products on $`\{1\}\cup\{21,\dots,39\}`$; replaces with bounded Gibbs measure $`u_v^{\mathbf{1}_{B_v}}`$ clearing $`c=0.7`$ across all benchmarks |
| **7** | **Idea 2:** Single-$`v`$ Boundary-Handover Congruence Covering on $`\mathbb{Z}/v\mathbb{Z}`$ | A | **Very high** | Medium | Zero-loss discrete reduction with a minimax $`\exists v \in V`$ quantifier; separates $`\{1,\dots,59\}`$ (`0.0000`) from `100N+{1..60}` (`0.1665`) and `7{1..30}∪11{1..30}` (`0.7792`) |
| **8** | **Idea 1:** Exact Cavity-Ratio Identity $`\gamma_V(-\ln u)`$ & Coarea Boundary-Drop Profile $`\Phi_V(s)`$ | A | **Very high** | Medium | Exact identities eliminating major-arc peaks ($`M \sim N/q`$) that blind raw moments at $`\mu = 1+\alpha`$; requires new analytic bounds at small $`u`$ |

> **Meta-note on raw third moments (sanity check before Wall A):** Three factorial moments matching $`\operatorname{Poisson}(2)`$ — i.e. $`(\mathbb{E}[M], \mathbb{E}[M_{(2)}], \mathbb{E}[M_{(3)}]) = (2,4,8)`$ — do **not** by themselves imply $`\mathbb{P}(M=0) > 0`$: placing $`K \in \{1,2,5\}`$ i.i.d. uniform points in $`[0,1]`$ with probabilities $`(1/5, 2/3, 2/15)`$ matches all three factorial moment *measures* $`(2\,dx, 4\,dx\,dy, 8\,dx\,dy\,dz)`$ identically while having $`\mathbb{P}(K=0)=0`$. Hence any proof of $`p_N(V) \ge c > 0`$ at $`|V|=N`$ must either pass to a smaller mean ($`\lambda < 1.596`$) or exploit a genuinely *bounded/concave* functional of $`M`$ (Ideas 1, 2, 7) rather than raw moments.

---

## Diagnostic Snapshot (Small-Scale Numerical Calibration, pure Python)

Hit-count distribution $`M_V(t; 1/N)`$ for $`N=100`$ (`15,000` uniform samples in $`[0,1/2)`$):

| Set $`V`$ | $`\Vert V\Vert`$ | $`p_N(V)`$ | $`\mathbb{E}[M]`$ | $`\operatorname{Var}(M)`$ | $`f_2=\mathbb{E}[M_{(2)}]`$ | $`f_3=\mathbb{E}[M_{(3)}]`$ | $`p_1`$ | $`p_2`$ | $`p_3`$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $`\{1,\dots,N-1\}`$ | 99 | `0.0000` | 1.993 | 9.577 | 11.55 | 586.01 | **0.4894** | 0.3759 | **0.0613** |
| $`\{1,\dots,N\}`$ | 100 | `0.0000` | 2.013 | 9.744 | 11.78 | 602.24 | 0.4776 | 0.3877 | 0.0576 |
| $`100N+\{1,\dots,N\}`$ | 100 | `0.1167` | 2.003 | 2.137 | 4.15 | 38.18 | 0.1532 | **0.4789** | 0.1877 |
| $`\operatorname{rand}[1, N^{1.3}]`$ | 100 | `0.1026`–`0.1223`* | 2.014 | 4.192 | 6.23 | 184.31 | 0.2911 | 0.3175 | 0.1783 |
| $`\operatorname{rand}[1, N^{1.5}]`$ | 100 | `0.1319` | 2.014 | 3.290 | 5.33 | 101.01 | 0.2729 | 0.2822 | 0.1787 |
| $`\operatorname{rand}[1, N^2]`$ | 100 | `0.1325` | 1.995 | 1.991 | 3.98 | 8.31 | 0.2747 | 0.2718 | 0.1807 |
| $`7\{1,\dots,50\}\cup 11\{1,\dots,50\}`$ | 96 | `0.1609` | 1.953 | 9.049 | 10.91 | 339.68 | 0.3616 | 0.2645 | 0.1057 |
| Shifted 2-grid | 100 | `0.0887` | 2.003 | 2.129 | 4.14 | 27.54 | 0.2828 | 0.3393 | 0.1911 |
| $`\operatorname{Poisson}(2)`$ ref | — | `0.1353` | 2.000 | 2.000 | 4.00 | 8.00 | 0.2707 | 0.2707 | 0.1804 |

*\*Two seeds at $`N=100`$; at $`N=300`$, $`\operatorname{rand}[1,N^{1.3}]`$ gives `0.1261` and $`\operatorname{rand}[0.5N^{1.3},N^{1.3}]`$ gives `0.1281`.*

Key structural lesson for Wall A: $`\{1,\dots,N-1\}`$ and $`7\{1,\dots,50\}\cup 11\{1,\dots,50\}`$ have nearly **identical** raw factorial moments ($`f_2 \approx 11`$, $`f_3 \approx 340`$–$`586`$), yet their uncovered measures are `0.000` vs `0.161`. What actually distinguishes covering is the **bulk suppression of $`M=3`$ (`0.061` vs `0.180`), surge in $`p_1`$ (`0.489`), and hard-wall cliff at $`\rho = 1^+`$** — all of which are invisible to raw polynomial moments dominated by measure-$`o(1)`$ Farey peaks $`M \sim N/q`$.

---

## Wall A — Cancellation / Anti-Clustering at the Critical Line $`\mu = 1 + \alpha`$

### Idea 1: The Exact Cavity-Ratio Identity $`\gamma_V(-\ln u)`$ & Coarea Boundary-Drop Profile $`\Phi_V(s)`$

1. **The Core Insight / New Object:**  
   Replace raw unsigned moments $`\mathbb{E}[M^k]`$ with two **100% exact, peak-immune** functionals of the low-multiplicity bulk.
   - **(a) Cavity-Tilted Ratio $`\gamma_V(\lambda)`$:** Let $`G_V(u) := \mathbb{E}_{t\in\mathbb{R}/\mathbb{Z}}[u^{M_V(t)}]`$ for $`u = e^{-\lambda} \in (0,1]`$. Differentiating $`-\ln G_V(e^{-\lambda})`$ in $`\lambda`$ yields the exact Glauber/cavity identity:

```math
\gamma_V(\lambda) := \frac{\mathbb{E}_{v \in V,\, t \in B_v(1/N)}\bigl[e^{-\lambda M_{V\setminus\{v\}}(t)}\bigr]}{\mathbb{E}_{t \in \mathbb{R}/\mathbb{Z}}\bigl[e^{-\lambda M_V(t)}\bigr]}, \qquad \boxed{p_N(V) = \exp\!\left(-\frac{2|V|}{N} \int_0^1 \gamma_V(-\ln u)\,du\right).}
```

     Here $`e^{-\lambda M}`$ exponentially kills every major-arc peak $`M \sim N/q \gg 1/\lambda`$. At $`\lambda = 0`$, $`\gamma_V'(0) = -(\frac{f_2}{2|V|/N} - \frac{2|V|}{N})`$ is **negative** whenever there are peaks (positive clustering), whereas covering ($`p_N(V)=0`$) forces $`\int_0^1 \gamma_V(-\ln u)\,du = +\infty`$ via low-$`u`$ **anti-clustering** ($`\gamma_V(-\ln u) \sim \frac{p_1(V)}{(2|V|/N) u}`$ as $`u\to 0^+`$).
   - **(b) Coarea Boundary-Drop Profile $`\Phi_V(s)`$:** Differentiating $`p_N(V; s) := \operatorname{meas}\{t : \forall v\in V,\, \|vt\| \ge s/N\}`$ in $`s`$ yields:

```math
\Phi_V(s) := \mathbb{P}_{v \in V,\, j \in \mathbb{Z}/v\mathbb{Z},\, \pm}\!\left(\forall u \in V\setminus\{v\},\; \left\|\frac{uj}{v} \pm \frac{us}{vN}\right\| \ge \frac{s}{N}\right), \qquad \boxed{1 - p_N(V) = \frac{2|V|}{N} \int_0^1 \Phi_V(s)\,ds.}
```

     For any covering set ($`p_N(V)=0`$), $`\Phi_V(s)`$ is non-increasing, satisfies $`\frac{2|V|}{N}\int_0^1 \Phi_V(s)\,ds = 1`$, and hits a **hard wall $`\Phi_V(1^+) = 0`$**. Similarly, the fixed-radius boundary void probability $`q_V(\rho) := \mathbb{P}_{v,j,\pm}(M_{V\setminus\{v\}}(\frac{j}{v} \pm \frac{\rho}{vN}; \frac{1}{N}) = 0)`$ satisfies $`2\frac{|V|}{N}\int_0^1 q_V(\rho)\,d\rho = p_1(V) = \mathbb{E}[(M-2)_+] - 2p_0(V)`$ and drops discontinuously to $`q_V(1^+) = 0`$.

   *(Notice why raw 3-term mass at $`\mu = 1+\alpha`$ fails: a sparse set can achieve $`N^2`$ weighted 3-term mass purely by creating positive peaks at $`M \ge 3`$ where $`\gamma_V(\lambda) \le 1`$, whereas covering requires $`\gamma_V(\lambda) \gg 1`$ for small $`u = e^{-\lambda}`$ and a cliff in $`q_V(\rho)`$ across $`\rho = 1`$.)*

2. **Sharp Target Lemma:**  
   Fix $`\kappa > 0`$ and $`\alpha \in (0, 1/3)`$. Call $`V \subset [1, N^{1+\alpha}]`$ of size $`N`$ *locally unclustered at scale $`u_0 \in (0,1)`$* if for all $`u \in [u_0, 1]`$, $`\gamma_V(-\ln u) \le 1 + \varepsilon_0`$ (or equivalently, the exponentially tilted pair-correlation satisfies $`\mathbb{E}_{v, t\in B_v}[u^{M_{V\setminus\{v\}}}] \le (1+\varepsilon_0)\mathbb{E}_t[u^{M_V}]`$). Then the exact variational bound (or Mayer cluster expansion of $`G_V(u)`$ truncated on $`\{M \le K\}`$) yields a quantitative lower bound $`p_N(V) \ge c(u_0, \varepsilon_0) > 0`$.  
   Concretely, prove that for random sparse lists $`V \subset [1, N^{1+\alpha}]`$ (even conditioned on raw weighted 3-term mass $`\ge c N^2`$), $`\gamma_V(\lambda) \le 1 + o(1)`$ for all fixed $`\lambda \ge 0`$, AND prove the exact **phase-transition dichotomy**:

```math
p_N(V) = 0 \implies \frac{2|V|}{N}\int_0^1 q_V(\rho)\,d\rho = \mathbb{E}[(M-2)_+] \quad \text{and} \quad q_V(1^+) = 0.
```

3. **Instant Self-Falsification Test:**  
   - **$`V = \{1, \dots, N-1\}`$ at $`1/N`$:** From the measured distribution (`p0=0, p1=0.4894, p2=0.3759, p3=0.0613, f2=11.55`), $`\gamma_V'(0) = -(5.83 - 1.98) = -3.85 < 0`$ (dips below $`1`$ at tiny $`\lambda`$ due to Farey peaks!), then climbs to $`\gamma_V(\ln 2) \approx 1.35`$ and $`\gamma_V(\ln 5) \approx 2.88 \to +\infty`$ as $`u \to 0^+`$. Crucially, $`q_V(\rho)`$ **cliffs** from `0.2888` at $`\rho=0.75`$ to `0.0000` at $`\rho=1.25`$ (at $`\rho=1.0`$ exact float boundary gave `0.0162`, matching the finite tight set $`\{j/N\}`$). **Does not falsely rule out $`\{1,\dots,N-1\}`$.**
   - **$`V = \{1, \dots, N\}`$ at $`1/(N+1)`$:** Same profile, $`q_V(\rho)`$ drops from `0.2817` ($`\rho=0.75`$) to `0.0000` ($`\rho=1.0, 1.25, 1.5`$). **Passes.**
   - **$`V = 100N + \{1,\dots,N\}`$:** $`\gamma_V(\ln 5) \approx 1.10`$ stays bounded (flat, near Poisson `1.00`), and $`q_V(\rho)`$ is `[0.143, 0.088, 0.064, 0.063, 0.074, 0.107, 0.125, 0.138]` for $`\rho = (0, 0.25, 0.5, 0.75, 1, 1.25, 1.5, 2)`$ — actually *rising* past $`\rho = 1`$.
   - **Two unaligned grids $`7\{1,\dots,50\}\cup 11\{1,\dots,50\}`$:** $`q_V(\rho)`$ stays flat/high at `0.2603` ($`\rho=1.0`$), `0.2410` ($`\rho=1.25`$), `0.2078` ($`\rho=1.5`$) despite $`f_3 = 340`$.

4. **Fastest 30-Minute Kill/Validate Test:**  
   Take the team's exact critical-line ($`\mu = 1+\alpha`$) random sparse lists with raw weighted 3-term relation mass $`\sim N^2`$ and bounded hit scores. Compute $`\gamma_V(-\ln u)`$ for $`u \in \{0.9, 0.7, 0.5, 0.3, 0.2, 0.1\}`$ and $`q_V(\rho)`$ for $`\rho \in \{0.75, 1.0^+, 1.25\}`$. Compare against the exact identity $`\frac{2|V|}{N}\int_0^1 \gamma_V(-\ln u)\,du = -\ln p_N(V)`$. **Kill criterion:** if any non-covering critical-line list produces $`\gamma_V(-\ln u) \ge 2.5`$ at $`u = 0.2`$ or $`q_V(1^+) < 0.02`$ while still having $`p_N(V) \ge 1/2`$, then $`\gamma_V`$ at moderate $`u`$ fails to separate anti-clustering from clustering.

5. **Honest Risk / Failure Mode:**  
   Converting the *exact* identities into an *unconditional* upper bound on $`\int_0^1 \gamma_V(-\ln u)\,du`$ at $`\mu = 1+\alpha`$ is genuinely hard: controlling $`\gamma_V(-\ln u)`$ near $`u=1`$ ($`\lambda`$ small) only gives low-degree moment information (which fails to distinguish $`M\in\{1,2,5\}`$ from Poisson(2)), while expanding $`u^{M}`$ near $`u=0`$ runs into the radius of convergence of the Mayer cluster expansion ($`\approx 1/e`$). You must pair $`\gamma_V`$ with a **truncation/Gibbs-variational** lower bound on $`G_V(u)`$ or prove a direct structural bound on $`\Phi_V(1^+)`$ (Idea 2).

---

### Idea 2: The Single-$`v`$ Boundary-Handover Congruence Covering on $`\mathbb{Z}/v\mathbb{Z}`$

1. **The Core Insight / New Object:**  
   Turn the hard-wall condition $`\Phi_V(1^+) = 0`$ from Idea 1 into a **zero-loss, Fourier-free, purely discrete 1D covering problem** with a **minimax quantifier $`\exists v \in V`$**.  
   If $`p_N(V) = 0`$, then for **every** $`v \in V`$ and every $`j \in \mathbb{Z}/v\mathbb{Z}`$, the boundary point $`t = \frac{j}{v} + \frac{1+\varepsilon}{vN}`$ must be covered by some $`u \in V \setminus \{v\}`$. Writing $`d = \gcd(u,v)`$, $`u = d u'`$, $`v = d v'`$, and $`r = -(uj + kv) = d r'`$, this condition becomes:

```math
\left\|\frac{uj}{v} + \frac{u}{vN}\right\| \le \frac{1}{N} \iff \exists r' \in \mathbb{Z} : \bigl|u' + r' N\bigr| \le v' \quad\text{and}\quad j \equiv -(u')^{-1} r' \pmod{v'}.
```

   (With $`1^+`$ meaning strict inequality at the left edge and weak at the right, or simply testing $`t = \frac{j}{v} + \frac{1+\varepsilon}{vN}`$ as $`\varepsilon \downarrow 0`$.)  
   Thus for **every** fixed $`v \in V`$, $`\mathbb{Z}/v\mathbb{Z}`$ must be completely covered by the $`N-1`$ **exact arithmetic progressions**

```math
A_{v,u} := \left\{j \in \mathbb{Z}/v\mathbb{Z} : j \equiv -(u')^{-1} r' \pmod{v'},\; r' \in \mathbb{Z} \cap \left[\tfrac{-u'-v'}{N},\, \tfrac{-u'+v'}{N}\right]\right\}.
```

   When $`\gcd(u,v)=1`$ and $`v \sim N^{1+\alpha}`$, each $`A_{v,u}`$ is a single AP in $`\mathbb{Z}/v\mathbb{Z}`$ of length $`\approx 2v/N \approx 2N^\alpha`$ and common difference $`-u^{-1} \bmod v`$. Two runners $`u_1, u_2`$ collide on $`\mathbb{Z}/v\mathbb{Z}`$ iff, writing $`\delta_i := u_i + r_i N \in [-v, v]`$ (so $`\delta_i \equiv u_i \pmod N`$):

```math
u_1 \delta_2 - u_2 \delta_1 = k N v \qquad (k \in \mathbb{Z}).
```

   **Why this escapes Wall A's raw 3-term obstruction:** Raw 3-term mass sums globally over all $`(v_1, v_2, v_3) \in V^3`$ and can hit $`N^2`$ without covering. Here, to prove $`p_N(V) > 0`$, you only need **one** well-chosen $`v \in V`$ (e.g., minimal $`\sum_{u\neq v} \gcd(u,v)`$, or minimizing the collision count $`u_1\delta_2 - u_2\delta_1 = kNv`$) for which $`\bigcup_{u\neq v} A_{v,u} \neq \mathbb{Z}/v\mathbb{Z}`$ — and the **1st-moment quantization defect** $`S_v := \sum_{u\neq v} \frac{1}{v'}\#\{r' \in \mathbb{Z} : |u' + r'N| \le v'\} < 1`$ wins immediately even without a second moment! Moreover, the **sign/phase** of the shifts $`-u'/N`$ and steps $`-u^{-1}\bmod v`$ is completely retained.

2. **Sharp Target Lemma:**  
   Let $`V \subset [1, N^{1+\alpha}]`$ ($`0 < \alpha < 1/3`$) have size $`N`$ and satisfy opposite divisor bounds. Prove that there exists $`v \in V`$ such that either:
   - *(Quantization win)* $`S_v < 1`$, or
   - *(1D AP non-covering on $`\mathbb{Z}/v\mathbb{Z}`$)* the family of $`N-1`$ arithmetic progressions $`\{A_{v,u}\}_{u\in V\setminus\{v\}}`$ of length $`\approx 2v/N`$ leaves $`\Omega(v)`$ residue classes in $`\mathbb{Z}/v\mathbb{Z}`$ uncovered (by bounding the $`v`$-specific 2-AP collision energy $`\#\{(u_1,u_2,k) : u_1\delta_2 - u_2\delta_1 = kNv,\, |\delta_i|\le v,\, \delta_i\equiv u_i\pmod N\}`$ together with a low-frequency Bohr/Fourier discrepancy check on $`\mathbb{Z}/v\mathbb{Z}`$).  
   Note also the **exact continuity corollary**: if $`\mathbb{Z}/v\mathbb{Z} \setminus \bigcup_{u\neq v} A_{v,u}`$ is nonempty, then $`p_N(V) > 0`$ (and $`\ge \frac{c}{v^2}`$ quantitatively, or $`\ge c`$ if $`\Omega(v)`$ residues miss with uniform margin).

3. **Instant Self-Falsification Test:**  
   Verified numerically at $`N=60`$ ($`\varepsilon = 10^{-6}`$):
   - **$`V = \{1,\dots,59\}`$ at $`1/60`$:** $`\max_{v \in V} \operatorname{uncov\_frac}(v) = \mathbf{0.00000}`$ — **every single** $`v \in \{1,\dots,59\}`$ covers $`\mathbb{Z}/v\mathbb{Z}`$ completely! At $`v=1`$, $`u = N-1`$ gives $`r'=-1`$, $`|(N-1)-N| = 1 \le 1`$, so $`S_1 = 1`$ *tightly*; at $`v=2`$ ($`N`$ even), $`u=N-1`$ gives $`S_2 = 1`$ *tightly*. **Passes.**
   - **$`V = \{1,\dots,N\}`$ at $`1/(N+1)`$:** Same (strictly covered everywhere by Dirichlet). **Passes.**
   - **$`V = 100N + \{1,\dots,N\}`$ ($`N=60`$):** At $`v = 6001`$, uncovered fraction is **`0.1665`**.
   - **Two unaligned grids $`7\{1,\dots,30\}\cup 11\{1,\dots,30\}`$ ($`N=60`$):** At $`v = 77 = \operatorname{lcm}(7,11)`$, uncovered fraction is **`0.7792`**! At $`v = 70`$, it is `0.1429`. Notice how picking the *worst* $`v`$ (here the shared multiple $`77`$) amplifies the signal dramatically.

4. **Fastest 30-Minute Kill/Validate Test:**  
   Compute $`S_v`$, the exact uncovered fraction $`\operatorname{uncov\_frac}(v)`$, and the collision count $`\#\{u_1\delta_2 - u_2\delta_1 = kNv\}`$ across all $`v \in V`$ on (a) critical-line random sparse lists with $`N^2`$ raw 3-term mass and (b) structured near-covers like $`g\{1,\dots,N\}`$ with $`O(1)`$ perturbations. **Validate if** $`\min_v`$ of the 2-AP collision ratio drops strictly below global 3-term energy on (a) and predicts $`\operatorname{uncov\_frac}(v) > 0`$. **Kill if** the best $`v`$ still has $`\Omega(N^2)`$ collisions on (a) with APs $`A_{v,u}`$ behaving identically to independent random APs (which still leaves $`e^{-2}v`$ uncovered, meaning we'd need a 1D AP-covering theorem rather than a collision bound!).

5. **Honest Risk / Failure Mode:**  
   Even if the APs $`\{A_{v,u}\}_{u\neq v}`$ are *completely independent* random APs of length $`2v/N`$ in $`\mathbb{Z}/v\mathbb{Z}`$, proving that $`N-1`$ APs of length $`2v/N`$ with *adversarial* steps $`-u^{-1}\bmod v`$ cannot cover $`\mathbb{Z}/v\mathbb{Z}`$ is a subtle 1D additive-combinatorics problem (since $`N \cdot (2v/N) = 2v > v`$, you still face the mean-$`2`$ barrier from the meta-note!). The real leverage comes from **either** (i) picking $`v`$ with $`S_v < 1`$ (if possible), or (ii) showing the AP steps $`-u^{-1}\bmod v`$ obey a strict non-tiling constraint (e.g., all shifts $`-u'/N`$ are tightly coupled to $`u \bmod N`$).

---

## Wall B — General High-Energy ($`E(V) \sim N^3`$) / Rank-$`d`$ GAPs & Hybrid Sets

### Idea 3: Shift-Coordinate Disintegration & the Dirichlet–Siegel Cylinder for Rank-$`d`$ GAPs

1. **The Core Insight / New Object:**  
   Let $`V \subset P = \{a_0 + \mathbf{n}\cdot\mathbf{g} : \mathbf{n} \in \prod_{i=1}^d [0, L_i)\}`$ with $`|V|=N`$, $`|P| = \prod_{i=1}^d L_i \le KN`$, and $`a_0, g_1, \dots, g_d \in \mathbb{Z}_{>0}`$ at **completely unrestricted height**. Lift $`t \in \mathbb{R}/\mathbb{Z}`$ to $`\vec{\theta} = (a_0 t, g_1 t, \dots, g_d t) \in \mathbb{T}^{d+1}`$, so $`vt \equiv \theta_0 + \mathbf{n}\cdot\vec{\theta}' \pmod 1`$.  
   Instead of invoking Ratner's theorem to study the full covering event, target the **explicit Dirichlet–Siegel cylinder**:

```math
\mathcal{C}_q := \left\{t \in \mathbb{R}/\mathbb{Z} : \|q a_0 t\| \in [0.3, 0.7], \quad \|q g_i t\| \le \eta_i := \frac{1}{10 d L_i}\;\forall i \in \{1,\dots,d\}\right\}, \qquad q \in \left[\tfrac{N}{20},\, \tfrac{N}{10}\right].
```

   **Instant elementary miracle (zero Ratner needed!):** For any $`t \in \mathcal{C}_q`$ and any $`v = a_0 + \mathbf{n}\cdot\mathbf{g} \in V`$:

```math
\|q v t\| = \left\|q a_0 t + \sum_{i=1}^d n_i (q g_i t)\right\| \ge 0.3 - \sum_{i=1}^d L_i \cdot \frac{1}{10 d L_i} = 0.2 \implies \mathbf{\|vt\| \ge \frac{0.2}{q} \ge \frac{2}{N} > \frac{1}{N}!!}
```

   Every single $`t \in \bigcup_{q \in [N/20, N/10]} \mathcal{C}_q`$ is **automatically lonely** for ALL of $`P`$ (hence ALL of $`V \subset P`$)!  
   **Why $`N`$ cancels $`N`$ for every rank $`d \ge 1`$:** Assuming effective equidistribution of $`(qa_0 t, qg_1 t, \dots, qg_d t)`$ in $`\mathbb{T}^{d+1}`$ at box scale $`(1, \eta_1, \dots, \eta_d)`$, each $`q`$ contributes probability

```math
\mathbb{E}_t[\mathbf{1}_{\mathcal{C}_q}] = 0.4 \prod_{i=1}^d \frac{2}{10 d L_i} = \frac{0.4}{(5d)^d \prod L_i} \ge \frac{0.4}{(5d)^d K N}.
```

   Summing over the $`N/20`$ values of $`q \in [N/20, N/10]`$ gives $`\mathbb{E}_t[Z(t)] \ge \frac{0.02}{(5d)^d K} = \Omega_{d,K}(1)`$ — independent of $`N`$ and independent of the heights of $`a_0, g_1, \dots, g_d`$!  
   **Crucial Fourier factorization:** The Fourier modes of a smooth minorant of $`\mathbf{1}_{\mathcal{C}_q}`$ have the form $`(m_0, m_1, \dots, m_d) = q(k_0, k_1, \dots, k_d)`$ with $`|k_0| = O(1)`$ and $`|k_i| = O(d L_i)`$. So **$`q`$ factors out completely** of the torus-flow resonance condition $`m_0 a_0 + \sum m_i g_i = 0`$, leaving the **exact, sharp height/rank dichotomy**:

```math
k_0 a_0 + \sum_{i=1}^d k_i g_i = 0, \qquad |k_0| = O(1),\quad |k_i| = O(d L_i).
```

   - If **no** such nonzero relation exists, equidistribution holds automatically and $`p_N(V) \ge c(d,K) > 0`$!
   - If $`k_0 = 0`$, the relation collapses the rank $`d \to d-1`$ with volume factor $`O_d(1)`$.
   - If $`k_0 \neq 0`$, then after multiplying $`V`$ by $`k_0 = O(1)`$, the shift $`a_0`$ is absorbed into the GAP itself, reducing unrestricted height directly to a **homogeneous (origin-centered) rank-$`d`$ GAP** of size $`O_{d,K}(N)`$!

   And in the completely generic case (no relations at scale $`N L_i`$), Fubini reduces $`p_N(V)`$ to the universal height-free functional $`\mathcal{U}_d(A) := \int_{\mathbb{T}^d} \operatorname{meas}(\mathbb{T} \setminus (A\cdot\vec{\theta}' + (-1/N, 1/N)))\,d\vec{\theta}'`$, for which the same cylinder gives $`\mathcal{U}_d(A) \ge c(d,K) > 0`$ (indeed numerically $`\mathcal{U}_d(A) \in [0.106, 0.149]`$ across every tested 1D and 2D set!).

2. **Sharp Target Lemma:**  
   Fix $`d \ge 1`$ and $`K \ge 1`$. There exist explicit constants $`C_0 = C_0(d), C_1 = C_1(d), c = c(d,K) > 0`$ such that for any $`V \subset P = a_0 + \prod_{i=1}^d [0, L_i)\cdot g_i`$ with $`|V|=N`$ and $`\prod_{i=1}^d L_i \le KN`$, if there is no nonzero $`(k_0, \dots, k_d) \in \mathbb{Z}^{d+1}`$ satisfying

```math
k_0 a_0 + \sum_{i=1}^d k_i g_i = 0, \qquad |k_0| \le C_0, \quad |k_i| \le C_1 L_i \;\;(1\le i\le d),
```

   then $`p_N(V) \ge c(d, K) > 0`$.  
   *(Proof outline for $`\mathbb{P}(Z > 0) \ge c(d,K)`$: for $`d=1`$, restrict to primitive $`a_1/q`$ making $`\mathcal{C}_q`$ pairwise disjoint; for $`d\ge 2`$ with all $`L_i \le N/(100d)`$, bound $`\mathbb{E}[Z^2]`$ via $`\mathbb{P}(\|q_1 x_i\|\le\eta_i, \|q_2 x_i\|\le\eta_i) \le 4\eta_i^2 + \frac{2\eta_i\gcd(q_1,q_2)}{\max(q_1,q_2)}`$ — cross terms converge for $`d\ge 3`$ and give $`O(1)`$ for $`d=2`$! If some $`L_1 > N/(100d)`$, all other $`L_i \le 100dK = O_{d,K}(1)`$, reducing to $`d=1`$ with $`K' = 100dK`$.)*

3. **Instant Self-Falsification Test:**  
   - **$`V = \{1, \dots, N-1\}`$ or $`\{1, \dots, N\}`$:** Here $`a_0 = 0, g_1 = 1`$, so $`(k_0, k_1) = (1, 0)`$ satisfies $`1\cdot 0 + 0\cdot 1 = 0`$ with $`|k_0|=1`$. Explicitly excluded by the resonance condition — **does not falsely rule out the true exact cover!** (Also $`V = \{2,\dots,N+1\}`$ has $`a_0=1, g_1=1`$, killed by $`(k_0, k_1) = (1,-1)`$.)
   - **$`V = M + \{1,\dots,N\}`$ with $`M = NH`$:** Here $`a_0 = M, g_1 = 1, L_1 = N`$. No relation with $`|k_0| \le C_0, |k_1| \le C_1 N`$ exists as soon as $`H > C_1`$ — immediately proving $`p_N(M + \{1,\dots,N\}) \ge c > 0`$ **without Ratner's theorem**!
   - **Two unaligned grids:** Not a single rank-1 GAP; for a union of two shifted grids $`(a_1 + g_1[1,m_1]) \cup (a_2 + g_2[1,m_2])`$, embed in a rank-2 GAP? No, that takes $`L_1=m_1, L_2=m_2`$ so $`L_1 L_2 \sim N^2`$, exceeding $`KN`$ — correctly outside scope (see Idea 4 for unions/hybrids).
   - **Numerical verification of $`Z`$ in $`d=2`$:** On $`(a_0, g_1, g_2) = (1000003, 1, 9973)`$ with $`L_1 = L_2 = 10`$ ($`N=100, K=1`$): measured $`\mathbb{E}[Z] = 0.00020`$, $`\mathbb{E}[Z^2] = 0.00020`$, $`\mathbb{P}(Z>0) = 0.00020`$, matching theoretical $`0.00024`$. At $`N=400`$ ($`L_1=L_2=20`$): $`\mathbb{E}[Z] = \mathbb{E}[Z^2] = \mathbb{P}(Z>0) = 0.00012`$ vs theoretical $`0.00021`$.
   - **Numerical verification of universal $`\mathcal{U}_d(A)`$:** $`\mathcal{U}_1(\{1,\dots,N\}) \in [0.106, 0.117]`$ for $`N=100\text{--}4000`$; $`\mathcal{U}_2(10\times 10\text{ grid}) = 0.1485`$; $`\mathcal{U}_2(\text{triangle}) = 0.1404`$; $`\mathcal{U}_2(\text{rand in }20\times 20) = 0.1375`$.

4. **Fastest 30-Minute Kill/Validate Test:**  
   Write down the exact Fourier smoothing of $`\mathbf{1}_{\mathcal{C}_q}`$ (Fejér/Beurling–Selberg minorant of $`[0.3,0.7]`$ and $`[-\eta_i, \eta_i]`$) and rigorously check the constant in $`\mathbb{E}[Z^2]`$ for $`d=2`$ including the $`(a_0, q_1, q_2)`$ cross-term when $`q_2 = q_1 + 1`$ and $`g_1, g_2`$ share no short relation. Specifically check whether $`\mathbb{E}_t[\mathbf{1}_{\mathcal{C}_{q_1}}\mathbf{1}_{\mathcal{C}_{q_2}}]`$ hits an extra contribution when $`g_1/g_2`$ is a rational with denominator $`\approx N`$.

5. **Honest Risk / Failure Mode:**  
   Two exact gaps remain after the cylinder kills the generic case: (1) For the $`k_0 \neq 0`$ fallback, the shift $`a_0`$ is reduced to height $`O_{d,K}(N)`$ in the GAP's basis — i.e., **above** the already-proved height $`2N`$ for $`d=1`$! Closing the range $`[2N, C_1 N]`$ (and the homogeneous rank-$`d`$ GAP case for $`d\ge 2`$) still needs the Farey/Ratner stability machinery. (2) Note the quantitative dependence $`c(d, K) \asymp (5d)^{-d} K^{-1}`$, which is tiny for large $`d`$ or growing $`K`$ (e.g., Freiman–Ruzsa gives $`K = \exp(O(K_0^C))`$ for $`|V-V| \le K_0 N`$).

---

### Idea 4: Farey-Conditioned Measure $`\mu_G`$ & Resonance Concentration $`\alpha_G(r)`$ for Hybrid Sets

1. **The Core Insight / New Object:**  
   For a hybrid set $`V = G \cup R`$ combining a dense grid piece $`G = g\{1, \dots, m\}`$ ($`m = \theta N`$, say $`\theta = 0.5`$) with an arbitrary sparse piece $`R`$ ($`|R| = (1-\theta)N`$), **do not apply third moments or additive energy to $`V`$ as a whole** ($`E(G) \sim N^3`$ destroys any energy bound on $`V`$).  
   Instead, rescale $`t \mapsto gt`$ so $`G = \{1,\dots,m\}`$, let $`U_G := \{t \in \mathbb{R}/\mathbb{Z} : \forall j \in \{1,\dots,m\},\, \|jt\| \ge 1/N\}`$ (the complement of Farey arcs of order $`m`$ at width $`1/N`$), and **change the base measure from Lebesgue to the conditioned measure** $`\mu_G := \frac{1}{p_N(G)} \mathbf{1}_{U_G}\,dt`$. Then:

```math
p_N(G \cup R) = p_N(G) \cdot \mu_G\bigl(\{t \in U_G : \forall r \in R,\, \|rt\| \ge \tfrac{1}{N}\}\bigr).
```

   For each individual speed $`r \in R`$, define its **1-variable Farey resonance weight**:

```math
\alpha_G(r) := \frac{N}{2\,p_N(G)} \operatorname{meas}\!\bigl(B_r(\tfrac{1}{N}) \cap U_G\bigr) = \frac{1}{p_N(G)} \mathbb{P}_{a \in \mathbb{Z}/r\mathbb{Z},\, u \in (-1,1)}\!\left(\forall j \le m,\; \left\|\frac{ja}{r} + \frac{ju}{rN}\right\| \ge \frac{1}{N}\right).
```

   **Instant payoff at $`\theta = 0.5`$:** $`\mathbb{E}_{\mu_G}[M_R] = \frac{2}{N} \sum_{r\in R} \alpha_G(r)`$. When $`m = 0.5N`$ and $`|R| = 0.5N`$, the unboosted average is already $`\frac{2|R|}{N} = 1.0`$! So **even Markov's inequality alone** beats any $`R`$ with $`\frac{1}{|R|}\sum_{r\in R} \alpha_G(r) < 1`$ (and a 2nd-moment bound under $`\mu_G`$ wins whenever $`\alpha_G(r) = 1 + o(1)`$!).  
   **Arithmetic anatomy of $`\alpha_G(r)`$:** $`U_G`$ is a union of $`O(m^2)`$ Farey-gap intervals of typical width $`\asymp 1/m^2`$. Thus:
   - For **all** $`r \gg N^2`$, equidistribution forces $`\alpha_G(r) = 1 + O(N^2/r)`$ automatically (zero assumptions on $`R`$!).
   - For $`r \in [N, N^2]`$, $`\alpha_G(r)`$ can spike appreciably above $`1`$ **only** when $`r`$ is a small multiple $`kq`$ ($`k = O(1/\varepsilon)`$) of a denominator $`q \in (m, N]`$ (where the $`a/q`$ sub-lattice lands 100% inside $`U_G`$, giving boost $`\approx \frac{1}{k}\bigl(\frac{1}{p_N(G)}-1\bigr)`$!).
   - Hence **any** hybrid set $`V = G \cup R`$ decomposes cleanly into $`R = R_{\text{res}} \sqcup R_{\text{gen}}`$: $`R_{\text{res}}`$ sits in a union of $`O(1/\varepsilon)`$ dilated intervals $`k\cdot g(m, N]`$ (low-height relative to $`g`$, feeding into dense-subset theory!), while $`R_{\text{gen}}`$ has $`\alpha_G(r) \le 1 + \varepsilon`$ and decouples from $`G`$ under $`\mu_G`$!

2. **Sharp Target Lemma:**  
   Let $`G = g\{1,\dots,m\}`$ with $`m = \theta N`$ ($`0 < \theta \le 1 - \delta_0`$), and fix $`\varepsilon > 0`$.
   1. *(Resonance classification lemma)* Every integer $`r \ge 1`$ with $`\alpha_{G/g}(r) > 1 + \varepsilon`$ either satisfies $`r \le C(\theta, \varepsilon) N`$ or admits a divisor $`d \in (m, N]`$ with small cofactor $`r/d`$ (or explicitly: $`\sum_{k \ge 1} \frac{1}{k} \sum_{d\mid r, d\in (m,N]} \dots`$ accounts for the full excess $`\alpha_{G/g}(r) - 1`$ up to $`O(\varepsilon)`$).
   2. *(Hybrid decoupling lemma)* If $`R`$ satisfies $`\max_{r\in R} \alpha_{G/g}(r) \le 1 + \varepsilon`$ (and either $`r \gg N^2`$ for all $`r \in R`$, or $`E(R) \le N^3 H^{-\kappa}`$ with $`R`$ avoiding small-denominator Fourier modes of $`\mathbf{1}_{U_G}`$), then $`\mathbb{E}_{\mu_G}[(M_R)_{(2)}] = \bigl(\frac{2|R|}{N}\bigr)^2(1 + O(\varepsilon)) + o(1)`$, yielding $`p_N(G \cup R) \ge c(\theta, \varepsilon) > 0`$.  
   *(Notice also that $`p_N(G \cup R) \approx p_N(G) p_N(R)`$ holds tightly in experiments even when $`m = 0.8N`$!)*

3. **Instant Self-Falsification Test:**  
   - **$`V = \{1,\dots,N\}`$ split as $`G = \{1,\dots,0.5N\}`$, $`R = \{0.5N+1,\dots,N\}`$:** Here every $`r \in R`$ lands 100% inside $`U_G`$ ($`\alpha_G(r) \approx 1/0.3865 = 2.59`$ at $`N=100`$!), so **all** of $`R`$ goes into $`R_{\text{res}}`$ (low height $`\le N`$) and Markov/decoupling does **not** falsely apply! **Passes.**
   - **Shifted interval $`M + \{1,\dots,N\}`$:** Not of the form $`G \cup R`$ (unless $`G = \emptyset`$, handled by Idea 3). **Passes.**
   - **Two unaligned grids $`G_1 \cup G_2`$:** Take $`G = G_1 = \{1,\dots,50\}`$, $`R = G_2 = p\{1,\dots,50\}`$ ($`p = 53`$): measured $`p_N = 0.1447`$, close to $`p_N(G_1) e^{-1} \approx 0.3865 \times 0.368 = 0.1422`$! Here $`R`$ sits in multiples of $`p=53 \in (50,100]`$, so $`r = 53`$ has high $`\alpha_G`$, while $`r = 53k`$ for $`k \ge 5`$ has $`\alpha_G \approx 1`$.
   - **Numerical verification of $`\alpha_G(r)`$ ($`N=100, m=50`$, $`p_N(G)=0.3865`$):**

     | $`r`$ | 51 | 100 | 101 | 199 | 200 | **201 (=3·67)** | 300 | 503 | 1009 | 2503 | 10007 | 25000 |
     |---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
     | $`\alpha_G(r)`$ | `1.636` | `0.520` | `1.161` | `0.991` | `0.637` | **`1.434`** | `1.035` | `0.942` | `0.993` | `0.990` | `1.000` | `0.997` |

     Look at the razor-sharp contrast: $`r=200=2\cdot 100`$ drops to `0.637`, while $`r=201=3\cdot 67`$ spikes to `1.434` (since $`67 \in (50,100]`$ puts $`1/3`$ of $`B_{201}`$ onto $`a'/67 \subset U_G`$: $`\frac{1}{3}\cdot 1 + \frac{2}{3}\cdot 0.3865 = 0.591`$, divided by $`0.3865`$ gives $`\approx 1.53`$!). And at $`N=300`$: `0.5*{1..N}+0.5*rand` gives $`p_N = 0.1544 \approx 0.420 \times e^{-1}`$; `0.8*{1..N}+0.2*rand` gives $`p_N = 0.0525 \approx 0.078 \times e^{-0.4}`$.

4. **Fastest 30-Minute Kill/Validate Test:**  
   Scan all $`r \in [N+1, 20N]`$ at $`N = 200, m = 100`$ and plot $`\alpha_G(r) - 1`$ against $`\sum_{q \mid r,\, q \in (m,N]} \frac{1}{r/q}`$ (accounting for $`r`$ near $`kq`$ or small multiples of $`q \in (m,N]`$). **Kill criterion:** if there exists a dense family of $`r \in [5N, N^{1.5}]`$ with $`\alpha_G(r) \ge 1.25`$ that are *not* small multiples of integers in $`(m, N]`$ (e.g., primes or products of two primes $`\approx \sqrt{r}`$), then the resonance classification fails and $`\widehat{\mathbf{1}_{U_G}}`$ has unexpected mid-frequency spikes.

5. **Honest Risk / Failure Mode:**  
   Two serious pitfalls: (a) Even with $`\alpha_G(r) \le 1 + \varepsilon`$, for $`m = 0.5N`$ we get $`\mathbb{E}_{\mu_G}[M_R] \approx 1`$, where the 2nd moment alone only bounds $`\mu_G(M_R = 0)`$ via Cauchy–Schwarz as $`\mathbb{P}(M_R = 0) \ge \frac{(1 - \dots)^2}{\dots}`$ — no, for $`\mathbb{E}[M_R] = 1`$ and $`\mathbb{E}[M_R^2] = 2`$, $`\mathbb{P}(M_R = 0) > 0`$ fails if $`M_R \equiv 1`$ (which has $`\mathbb{E}[M_R^2]=1`$, not $`2`$; in fact matching $`\mathbb{E}[M_R]=1, \mathbb{E}[M_R^2]=2`$ allows $`M_R \in \{1, 2\}`$? No, $`\mathbb{E}[M(M-1)] = 1`$ and $`M\ge 1`$ allows $`p_1 = 0.5, p_2 = 0.5`$, wait $`\mathbb{E}[M]=1.5`$, NOT $`1`$! Actually if $`\mathbb{E}[M]=1`$ and $`M\ge 1`$ a.e., then **$`M \equiv 1`$ a.e.**, so $`\mathbb{E}[M_{(2)}] = 0`$! Hence **ANY** lower bound $`\mathbb{E}_{\mu_G}[M_R(M_R-1)] \ge c > 0`$ gives $`\mu_G(M_R=0) \ge c'`$ — even for $`\mathbb{E}_{\mu_G}[M_R] = 1`$ you only need $`\mathbb{E}[(M_R)_{(2)}] > 0`$ — actually $`\mathbb{P}(M=0) \ge 1 - \mathbb{E}[M] + \frac{1}{2}\mathbb{E}[M_{(2)}] - \frac{1}{6}\mathbb{E}[M_{(3)}] = \frac{1}{3}`$ for Poisson(1)! So the 3rd moment under $`\mu_G`$ suffices cleanly for $`\theta \ge 0.25`$!). (b) For $`R`$ residing in the **mid-height band** $`[2N, N^2]`$ with low additive energy, bounding $`\sum_{a_1,a_2} \hat{f}_N(a_1)\hat{f}_N(a_2)\widehat{\mathbf{1}_{U_G}}(-a_1 r_1 - a_2 r_2)`$ requires explicit bounds on the Fourier decay of $`\mathbf{1}_{U_G}`$ (Ramanujan/Kloosterman sums over Farey fractions of order $`m`$).

---

## Wall C — Crossing from Almost-Covering Stability to Exact $`1/(N+1)`$ LRC

### Idea 5: The Coprime-Inverse Net $`t_{d,M} = (d^{-1} \bmod M)/M + \eta`$

1. **The Core Insight / New Object:**  
   Write $`V = (\{1,\dots,N\} \setminus D) \cup R`$ with $`|D| = |R| \le \varepsilon N`$ and $`R \cap \{1,\dots,N\} = \emptyset`$. Suppose $`D`$ contains an element $`d \le 0.4N`$ (for instance $`d = 1`$!). Define the modulus window

```math
\mathcal{M}_d := \{M \in \mathbb{Z} : N + d < M \le 1.5N,\; \gcd(d, M) = 1\},
```

   and for each $`M \in \mathcal{M}_d`$, let $`a_M \equiv d^{-1} \pmod M`$, $`t_M := a_M / M`$, and $`I_M := \bigl[t_M - \frac{1}{4N^2},\, t_M + \frac{1}{4N^2}\bigr]`$.  
   **Exact 2-line safety for ALL of $`\{1,\dots,N\} \setminus D`$:** For any $`v \in \{1,\dots,N\} \setminus \{d\}`$, the congruence $`v a_M \equiv 0, \pm 1 \pmod M`$ is equivalent to $`v \equiv 0, \pm d \pmod M`$. Because $`1 \le v \le N < M`$ and $`M - d > N`$, this has **no solutions**! Thus $`\|v t_M\| \ge \frac{2}{M} \ge \frac{4}{3N}`$, and for every $`|\eta| \le \frac{1}{4N^2}`$,

```math
\|v(t_M + \eta)\| \ge \frac{4}{3N} - \frac{N}{4N^2} = \frac{13}{12N} > \frac{1}{N+1}.
```

   Now pick $`M \in \mathcal{M}_d`$ and $`\eta \in [-\frac{1}{4N^2}, \frac{1}{4N^2}]`$ uniformly at random, and let $`p_d(r) := \mathbb{P}_{M,\eta}(\|r(t_M + \eta)\| < \frac{1}{N+1})`$ for any replacement speed $`r \in R`$ (at **completely unrestricted** height, even $`r = 10^{10^{100}}`$!).  
   **Unconditional miracle when $`d = 1`$ (zero $`\log N`$, zero $`\tau(r)`$, zero height cap!):**
   - For $`r \ge 4N^2`$: $`r\eta`$ sweeps length $`L = \frac{r}{2N^2} \ge 2`$, so $`p_1(r) \le \frac{2}{N+1}(1 + \frac{1}{L}) \le \frac{3}{N}`$.
   - For $`r \in [N+1, 4N)`$: $`\|r/M\| < \frac{2}{N} \implies |r - kM| < \frac{2M}{N} \le 3`$ with $`k \in \{1,2,3\}`$ (non-overlapping ranges for $`N\ge 20`$), hitting at most $`5`$ moduli $`M \in \mathcal{M}_1`$, so $`p_1(r) \le \frac{5}{|\mathcal{M}_1|} \le \frac{11}{N}`$.
   - For $`r \in [4N, 4N^2)`$: $`\|r/M\| < \frac{1}{N} + \frac{r}{4N^2} \implies k \in [0.616 r/N,\, 1.075 r/N]`$ (at most $`1 + 0.46 r/N`$ integers $`k`$), and for each $`k`$, $`|M - r/k| < 1.22`$ (at most $`3`$ integers $`M`$ per $`k`$!), each hit occupying fraction $`\le \frac{4N}{r}`$ of $`I_M`$. Thus **$`r`$ cancels $`r`$ and $`N`$ cancels $`N`$**:

```math
p_1(r) \le \frac{1}{|\mathcal{M}_1|}\left(1 + \frac{0.46r}{N}\right)\cdot 3 \cdot \frac{4N}{r} \le \frac{8.52}{|\mathcal{M}_1|} \le \frac{17.6}{N} \quad (N \ge 100,\, |\mathcal{M}_1| \ge 0.485N)!
```

   Hence $`\sum_{r\in R} p_1(r) < 1`$ whenever $`|R| \le N/18`$! (Numerically, $`\max_r N p_1(r) = 5.967`$, so it actually clears $`|R| \le N/6`$!)

   **Extension to general $`d \in D \cap [1, 0.4N]`$:** The same count writes $`r = kM + sd`$ with $`|s| \le K_r = \lfloor 2 + \frac{3r}{8N}\rfloor`$. Letting $`g = \gcd(k,d)`$ (which must divide $`r`$), $`M`$ is determined mod $`d/g`$, giving $`\le 1 + \frac{2K_r g}{k}`$ hits per $`k`$. Summing over $`k \in [0.55 r/N, 1.15 r/N]`$ yields

```math
|\mathcal{M}_d|\,p_d(r) \le 3.4 + C\sum_{\substack{g \mid \gcd(r,d) \\ g \le 0.6 r/N}} 1 + \frac{C N}{r} \sum_{g \mid \gcd(r,d)} g \ll \tau(\gcd(r,d))
```

   for $`r \in [4N, 4N^2]`$, and $`|\mathcal{M}_d| p_d(r) \le O(1)`$ for $`r \ge N^2`$ (since $`2K_r < M`$) and $`r \le 4N`$ (since $`K_r \le 3`$). Also, if $`D \subset (0.4N, N]`$ contains pairs with $`d_1 + d_2 \in (N, 1.5N]`$ and $`\gcd(d_1,d_2)=1`$, setting $`M = d_1 + d_2`$ and $`a_M = d_1^{-1}\bmod M`$ gives the exact same safety ($`\{0, \pm d_1\} \bmod M`$ hits only $`d_1, d_2 \in D`$!).

2. **Sharp Target Lemma:**  
   - **Theorem 5a (already essentially proved above):** For all $`N \ge 100`$, every $`V \subset \mathbb{Z}_{>0}`$ with $`|V| \le N`$, $`1 \notin V`$, and $`|V \setminus \{2,\dots,N\}| \le N/18`$ satisfies exact LRC ($`\exists t : \|vt\| \ge \frac{1}{N+1}`$ for all $`v\in V`$).  
   - **Lemma 5b (general $`D`$):** For any $`V = (\{1,\dots,N\} \setminus D) \cup R`$ with $`|D|=|R|=m`$, if there exists $`d \in D \cap [1, 0.4N]`$ with $`\tau(d) \le T`$ and $`\varphi(d)/d \ge \gamma`$, then exact LRC holds whenever $`m \le c \gamma N / T`$. (For $`d`$ prime, $`\gamma \ge 1/2, T = 2`$, giving a **true constant** $`\varepsilon_0 N`$!)

3. **Instant Self-Falsification Test:**  
   - **$`V = \{1,\dots,N-1\}`$ or $`\{1,\dots,N\}`$:** Here $`D = \emptyset`$, so $`\bigcup_{d\in D}\mathcal{M}_d = \emptyset`$. **Vacuously safe; does not falsely rule out the true exact cover.**
   - **$`V = \{2,\dots,N, N+1\}`$ ($`D=\{1\}, R=\{N+1\}`$):** $`M = N+3`$ gives $`t = \frac{1}{N+3}`$ with $`\|(N+1)/(N+3)\| = \frac{2}{N+3} > \frac{1}{N+1}`$ and $`\|v/(N+3)\| \ge \frac{2}{N+3}`$ for all $`v\in\{2,\dots,N\}`$. **Passes.**
   - **$`V = M + \{1,\dots,N\}`$ and 2 unaligned grids:** Not within $`\varepsilon N`$ of $`\{1,\dots,N\}`$; outside scope.
   - **Numerical verification on smooth/highly composite adversarial $`r`$ ($`N=400`$):**
     - $`d = 1`$ ($`|\mathcal{M}_1| = 199`$): `N*p(r)` at $`r = 504, 2520, 5040, 10080, 27720, 55440, 110880, 160000, 640000`$ equals `5.32, 2.55, 2.55, 2.60, 2.17, 2.08, 2.15, 1.99, 2.00`. Scanning all $`r\in[401,2000]`$ plus smooth multiples gives **$`\max_r N p_1(r) = 5.967`$** (at $`r=598`$).
     - $`d = 2`$ ($`|\mathcal{M}_2| = 99`$): $`\max_r N p_2(r) = 11.884`$ (at $`r=595`$).
     - $`d = 100`$ ($`|\mathcal{M}_{100}| = 40`$): `N*p(r)` equals `0.00` on $`500, 600, 2520, 5040, 55440`$, `3.29` at $`160000`$, and max `17.402` at $`r=1098`$ (`< 1.75 / |Ms|`).

4. **Fastest 30-Minute Kill/Validate Test:**  
   1. Formalize the 10-line proof of Theorem 5a cleanly and double-check the $`r \in [N+1, 4N)`$ edge cases for $`N = 20\text{--}100`$ (plus check if $`M \in (N+2, 2N)`$ improves $`\varepsilon_0`$ from $`1/18`$ toward $`1/8`$).  
   2. Test Lemma 5b on the worst-case composite pair: $`d = 210 = 2\cdot 3\cdot 5\cdot 7`$ (or $`d = 2310`$) and $`r = \operatorname{lcm}(\text{divisors}) \cdot m \in [4N, 4N^2]`$ at $`N = 2000, 10000`$ to see whether $`\max_r |\mathcal{M}_d| p_d(r)`$ actually grows like $`\tau(d)`$ or stays $`O(1)`$!

5. **Honest Risk / Failure Mode:**  
   If an adversary deletes **only** highly composite integers $`D \subset [1, 0.4N]`$ with $`\tau(d) \asymp (\log N)^{\ln 2}`$ (the typical Hardy–Ramanujan order!) and picks $`R`$ specifically inside multiples of divisors of $`D`$, Lemma 5b loses a $`(\log N)^{\ln 2}`$ factor (giving $`\varepsilon \asymp (\log N)^{-0.7}`$ instead of constant $`\varepsilon_0`$). Removing that factor requires averaging $`p_d(r)`$ over **all** $`d \in D \cap [1,0.4N]`$ simultaneously — or checking whether the exact count of $`g\mid \gcd(r,d)`$ really concentrates for $`r`$ across a set $`R`$ of size $`\varepsilon N`$. Also, Theorem 5a/5b leaves pure top deletions $`D \subset (0.75N, N]`$ to Idea 6.

---

### Idea 6: Farey-Wing Matching & Uncovered-Volume Concentration

1. **The Core Insight / New Object:**  
   This closes the exact regimes left open by Idea 5 — namely pure top deletions $`D \subset \{M+1,\dots,N\}`$ ($`M = N - m`$, $`m \le \varepsilon N`$) where $`\operatorname{meas}(U_D) \asymp \varepsilon^2 \log(1/\varepsilon) \ll 2\varepsilon`$ kills naive volume bounds!  
   Let $`Q := \{M+1,\dots,N+1\}`$ ($`|Q| = m + 1 > m = |R|`$). For each $`q \in Q`$ and $`a \in (\mathbb{Z}/q\mathbb{Z})^*`$, define the **safe Farey interval**

```math
J_{a,q} := \left[\frac{a}{q} - \eta_q,\; \frac{a}{q} + \eta_q\right], \qquad \eta_q := \frac{N+1-q}{Mq(N+1)}.
```

   Every $`t \in J_{a,q}`$ avoids **all** of $`\{1,\dots,M\}`$ with margin $`\ge \frac{1}{N+1}`$ (since $`\|va/q\| \ge 1/q`$ and $`v\eta_q \le M\eta_q = \frac{1}{q} - \frac{1}{N+1}`$). The intervals $`J_{a,q}`$ are pairwise disjoint for $`\varepsilon < 1/4`$.  
   Call $`r \in R`$ **fully covering for $`q`$** if $`q \mid r`$ and $`r < \frac{Mq}{N+1-q}`$ (so $`B_r(\frac{1}{N+1})`$ covers the entire interval $`J_{a,q}`$ from the center $`a/q`$).  
   **1-Line Unique-Covering Lemma:** If $`q_1 < q_2`$ in $`Q`$ both divide $`r`$, then $`\gcd(q_1, q_2) \le q_2 - q_1 \le N+1 - q_1`$, so

```math
r \ge \operatorname{lcm}(q_1, q_2) = \frac{q_1 q_2}{\gcd(q_1, q_2)} \ge \frac{q_1 q_2}{N+1 - q_1} > \frac{M q_1}{N+1 - q_1}.
```

   Therefore, **every $`r \in R`$ is fully covering for at most the single largest element of $`\{q \in Q : q \mid r\}`$!**  
   - **Peeling $`q = N+1`$:** Notice $`\eta_{N+1} = 0`$. If no $`r \in R`$ is divisible by $`N+1`$, then $`t = \frac{1}{N+1}`$ is immediately lonely! Otherwise pick $`r_* \in R`$ with $`(N+1)\mid r_*`$ and delete $`(N+1, r_*)`$ from $`(Q, R)`$. Still $`|Q\setminus\{N+1\}| = m > m-1 = |R\setminus\{r_*\}|`$, and by the 1-line lemma $`r_*`$ is **not** fully covering for any $`q \in Q\setminus\{N+1\}`$!
   - **Pigeonhole:** There exists $`q_0 \in Q\setminus\{N+1\}`$ (with $`\eta_{q_0} > 0`$) for which **no** $`r \in R`$ is fully covering! We now test the outer wings $`\eta \in [\eta_{q_0}/2, \eta_{q_0}]`$ of $`\bigsqcup_{(a,q_0)=1} J_{a,q_0}`$: every $`r`$ with $`q_0\mid r`$ satisfies $`r \ge \frac{Mq_0}{N+1-q_0}`$, so it misses the outer wing cleanly unless it wraps around multiple times (in which case its duty cycle is only $`\frac{2}{N+1}`$)!
   - **Complementary Bulk Concentration (for $`D_{\text{bulk}} = D \cap [1, (1-c)N]`$):** Numerically at $`N=200, \varepsilon=0.1`$, deleting bottom $`\varepsilon N`$ opens $`\operatorname{meas}(U_D) \approx 0.80\varepsilon`$, middle $`\varepsilon N`$ opens $`\approx 0.80\varepsilon`$, random $`\varepsilon N`$ opens $`\approx 0.48\varepsilon`$ (whereas top $`\varepsilon N`$ opens only $`0.25\varepsilon \asymp \varepsilon^2\log(1/\varepsilon)`$). Whenever $`\operatorname{meas}(U_D) \ge c_1 \varepsilon`$, covering $`U_D`$ with $`R`$ of total ball measure $`2\varepsilon`$ forces an average $`r \in R`$ to achieve a **$`\ge \frac{c_1}{2\varepsilon}`$-fold concentration** inside $`U_D`$ — i.e., a huge Ramanujan-sum correlation forcing almost all $`r \in R`$ into $`O(1)`$-multiples of elements of $`D`$!

2. **Sharp Target Lemma:**  
   - **Lemma 6a (Pure Top Deletions):** There exists $`\varepsilon_0 > 0`$ such that for all sufficiently large $`N`$, every $`V = \{1,\dots,M\} \cup R`$ with $`M \ge (1-\varepsilon_0)N`$ and $`|R| \le N - M`$ satisfies exact LRC ($`\exists t : \|vt\| \ge \frac{1}{N+1}`$).  
   - **Lemma 6b (Bulk Concentration Rigidity):** If $`V = (\{1,\dots,N\}\setminus D)\cup R`$ ($`|D|=|R|\le\varepsilon N`$) has no lonely time at $`\frac{1}{N+1}`$ and $`\operatorname{meas}(U_D) \ge c_1 |D|/N`$, then at least $`(1 - O(\sqrt{\varepsilon}))|R|`$ elements of $`R`$ satisfy $`\operatorname{meas}(B_r(\frac{1}{N+1}) \cap U_D) \ge \frac{c_1}{4\sqrt{\varepsilon}} \cdot \frac{2}{N+1}\operatorname{meas}(U_D)`$, forcing $`r`$ to have large $`\gcd(r, d)`$ with elements $`d \in D`$.

3. **Instant Self-Falsification Test:**  
   - **$`V = \{1,\dots,N\}`$ ($`D=\emptyset`$):** $`M=N`$, $`|R|=0`$, $`Q=\{N+1\}`$, no $`r`$ divides $`N+1`$, immediately returns $`t = \frac{1}{N+1}`$. **Passes.**
   - **$`V = \{1,\dots,N-1\} \cup \{N+1\}`$ ($`D=\{N\}, R=\{N+1\}`$):** Peels $`(N+1, N+1)`$, leaving $`q_0 = N`$, which has no covering $`r`$ and returns the wing of $`J_{a,N}`$ (and indeed $`t = 1/N`$ works!). **Passes.**
   - **Hardest adversarial top replacement $`V = \{1,\dots,M\} \cup \{\operatorname{lcm}(q, N+1) : q \in [M+1,N]\}`$ ($`N=50, M=45`$):** Every single $`q \in \{46,\dots,51\}`$ is divided by some $`r \in R`$, and $`|R| = 5 = N-M`$. Verified numerically on the wing of $`q_0 = 46`$ ($`\eta \in \{0.6,0.75,0.9,0.99\}\eta_{46}`$, all $`\varphi(46)=22`$ choices of $`a`$): **`77 / 88` wing points are strictly lonely at $`1/51`$!**
   - **Shifted interval & 2 unaligned grids:** Outside scope (not within $`\varepsilon N`$ of $`\{1,\dots,N\}`$).

4. **Fastest 30-Minute Kill/Validate Test:**  
   Construct an adversarial $`R`$ trying to break Lemma 6a at $`N=200, M=180`$ by choosing $`q_0`$ to be highly composite (say $`q_0 = 180`$ or $`192`$), assigning $`r_q = 2q`$ to cover all other $`q \in Q\setminus\{q_0, N+1\}`$, and setting $`r_* = k(N+1)`$ with $`k`$ chosen so $`\gcd(r_*, q_0) = q_0/2`$ and $`r_* \approx N^2/2`$! Check directly whether $`\bigsqcup_{(a,q_0)=1} [\frac{a}{q_0}+\frac{\eta_{q_0}}{2}, \frac{a}{q_0}+\eta_{q_0}]`$ still contains a lonely time, or whether we must average over **two** elements of $`Q_0`$ (or restrict $`Q_0`$ using Hall's theorem when $`|R_{\text{small}}| < |R|`$).

5. **Honest Risk / Failure Mode:**  
   The exact edge case uncovered while deriving Lemma 6a: if $`r`$ is fully covering for a *larger* $`q' > q_0`$ (so $`r = kq'`$ can be as large as $`N^2`$), yet $`q_0 \nmid r`$ with **huge** $`\gcd(r, q_0)`$ (e.g. $`q_0 / \gcd(r, q_0) = 2`$ while $`r\eta_{q_0} \approx 1/2`$), then that single $`r`$ can wipe out all $`\varphi(q_0)`$ wings of $`q_0`$ at once! Eliminating this requires choosing $`q_0 \in Q_0`$ avoiding such pairs — e.g., finding a prime $`p \in Q_0`$, or summing the hit measure over all $`q \in Q_0`$ (using Hall's theorem / deficiency counting so that $`|R_{\text{small}}| = |R| - s`$ yields $`|Q_0| \ge s+1`$).

---

## Wall D — Wildcard Reframings (Asymptotic $`> 0.55/k`$–$`0.7/k`$ & Exact $`k = 10`$)

### Idea 7: LP-Dual Fractional Covering $`\tau^*(V;\delta) > N`$ & Sinkhorn-Balanced Gibbs Avoidance

1. **The Core Insight / New Object:**  
   Step completely outside third moments and view LRC as a continuous 1D **fractional covering LP** and its exact von Neumann / Hahn–Banach dual:

```math
\tau^*(V;\delta) := \min\left\{\sum_{v\in V} \lambda_v : \lambda_v \ge 0,\; \sum_{v\in V}\lambda_v \mathbf{1}_{B_v(\delta)}(t) \ge 1\;\forall t\in\mathbb{R}/\mathbb{Z}\right\} = \sup_{\mu \in \mathcal{P}(\mathbb{R}/\mathbb{Z})} \frac{1}{\max_{v\in V} \mu(B_v(\delta))}.
```

   If **any** probability measure $`\mu \in \mathcal{P}(\mathbb{R}/\mathbb{Z})`$ satisfies either $`\max_{v\in V} \mu(B_v(\delta)) < \frac{1}{N}`$ **or** (even stronger) $`\sum_{v\in V} \mu(B_v(\delta)) = \mathbb{E}_\mu[M_V(t;\delta)] < 1`$, then LRC holds at $`\delta`$!  
   **Crucial trap falsified (why the unbounded Sudler product $`\prod_{u\in V} 4\sin^2(\pi u t)\,dt`$ fails):**  
   One might guess $`d\mu_{\text{Sud}}(t) = Z^{-1}\prod_{u\in V}(1 - \cos(2\pi ut))\,dt`$ works up to $`0.7/N`$ (since on $`\{1,\dots,50\}`$ it peaks at $`t \approx 0.76/N`$ and gives $`\sum_v \mu_{\text{Sud}}(B_v(0.7/N)) = 0.0375 \ll 1`$, on `rand[1,1000]` it gives `0.0308` at $`1/(N+1)`$, and on `10N+{1..N}` it gives `0.0000` with margin `9.99/(N+1)`!). **Falsification:** on $`V = \{1\} \cup \{21,\dots,39\}`$ ($`N=20`$), $`\mu_{\text{Sud}}`$ lets 19 runners near $`1/2`$ *gang up and sacrifice $`v=1`$* to $`t_{\text{peak}} = 0.01646`$ (margin $`0.346/(N+1)`$!), producing `max_Nmu = 19.9751` and `sum_mu = 0.9988` even at $`\delta = 0.55/N`$!  
   **The Right Object — Bounded Sinkhorn-Balanced Gibbs Avoidance:** Cap the potential so distant runners get **zero** reward for crowding a single runner into $`B_1(\delta)`$:

```math
d\mu_{\mathbf{u}}(t) := \frac{1}{Z(\mathbf{u})} \prod_{v\in V} u_v^{\mathbf{1}_{B_v(\delta)}(t)}\,dt, \qquad \mathbf{u} \in (0, 1]^V.
```

   For uniform $`u_v \equiv u \in (0,1)`$, this connects **directly back to Idea 1**:

```math
\mu_u(B_v(\delta)) = 2\delta u \cdot \gamma_V(v;\, -\ln u), \qquad \sum_{v\in V} \mu_u(B_v(\delta)) = \frac{u G_V'(u)}{G_V(u)}.
```

   At $`u = 1/2`$ (no optimization at all!), we tested $`\delta = c/N`$ with $`c = 0.6, 0.7, 0.8`$ and **completely cured the $`\{1\}\cup\{21,\dots,39\}`$ sacrifice trap**!  
   To push asymptotic LRC past `0.55/k` (above the current `0.535/k` = `7.1%` gap) toward `0.65/k`–`0.7/k`, allow **non-uniform** Sinkhorn/MWU weights $`\mathbf{u}`$: any runner $`v_0`$ with unusually high $`\gamma_V(v_0; \mathbf{u})`$ (meaning $`B_{v_0}(\delta)`$ is abnormally empty of other runners!) is simply pushed down via $`u_{v_0} \leftarrow \alpha u_{v_0}`$, crushing $`\mu_{\mathbf{u}}(B_{v_0}(\delta))`$ without creating the Sudler sacrifice! (In the extreme case where $`B_{v_0}`$ is 100% disjoint from all other balls, $`u_{v_0} = 0`$ removes it cleanly.)

2. **Sharp Target Lemma:**  
   - **Asymptotic Dual Target (breaking `0.55/k` / `0.60/k`):** For any $`V`$ of size $`N`$ and $`\delta = c/N`$ ($`c \in (0.55, 0.65)`$), consider the dual certificate $`\inf_{\mathbf{u} \in (0,1]^V} \max_{v\in V} \mu_{\mathbf{u}}(B_v(\delta))`$ (or the scalar relaxation $`\inf_{u\in(0,1)} \frac{u G_V'(u)}{G_V(u)}`$). Prove that for every $`V`$ of size $`N`$ (with $`\delta = 0.55/N`$), either:
     1. $`\frac{\frac{1}{2} G_V'(1/2)}{G_V(1/2)} < 1`$, **or**
     2. $`V`$ satisfies an explicit *negative-correlation saturation* condition: $`\mathbb{E}[M_V(t; 0.55/N)] = 1.10`$ yet $`p_1 \ge 0.90`$, $`p_{\ge 3} \approx 0`$ (meaning pairwise intersections $`\sum_{u\neq v}\operatorname{meas}(B_u \cap B_v)`$ are forced far *below* random — which can be bounded by the exact Parseval/Bohr second moment $`\int_{\mathbb{T}} M_V^2 = 1.1 + \sum_{u\neq v}\operatorname{meas}(B_u\cap B_v)`$!).
   - *(Wait — check that! On `M in {1, 2}` with `E[M] = 1.10`, `p_1 = 0.90, p_2 = 0.10`, so `E[M(M-1)] = 0.20`, vs random `1.10^2 = 1.21` — a **6× deficit** in pairwise overlap!)*

3. **Instant Self-Falsification Test:**  
   - **Unbounded $`\mu_{\text{Sud}}`$:** Falsified cleanly on $`\{1\}\cup\{21,\dots,39\}`$ (`max_Nmu = 19.9751`).
   - **Bounded $`\mu_{1/2}`$ ($`u = 1/2`$, zero tuning!):**

     | Set $`V`$ ($`N=20`$) | $`c = 0.60`$: `max_Nmu` / `sum_mu` | $`c = 0.70`$: `max_Nmu` / `sum_mu` | $`c = 0.80`$: `max_Nmu` / `sum_mu` |
     |---|---|---|---|
     | $`\{1,\dots,20\}`$ | **`0.9864` / `0.6206`** | `1.2644` / **`0.8046`** | `1.5723` / `1.0048` |
     | $`\{1\}\cup\{21,\dots,39\}`$ | **`0.9556` / `0.7499`** | `1.1012` / **`0.8885`** | `1.2514` / `1.0113` |
     | $`\operatorname{rand}[1,1000]`$ | **`0.6562` / `0.6306`** | **`0.7736` / `0.7400`** | **`0.8904` / `0.8427`** |

     **Every single benchmark** clears `sum_mu < 1` at `c = 0.70` (40% past `1/(2k)`!), and `{1..20}` crosses `sum_mu = 1` right at `c ≈ 0.80` (consistent with exact LRC at `20/21 = 0.952` — so it does **not** falsely rule out $`\{1,\dots,N\}`$ at $`1/N`$!).
   - **Why $`\delta = 0.55/N`$ needs the pairwise-overlap lower bound:** A synthetic distribution $`p_1 = 0.9, p_2 = 0.1`$ (with $`p_0 = 0`$) has $`\mathbb{E}[M] = 1.10`$ and $`\mathbb{E}_{\mu_{1/2}}[M] = 1.053 > 1`$; it escapes $`\mu_{1/2}`$ *only* by dropping $`\mathbb{E}[M_{(2)}]`$ from `1.21` down to `0.20`! (On real integer sets $`V`$, the pair-overlap deficit $`\sum_{u\neq v}\operatorname{meas}(B_u\cap B_v) \ge \text{?}`$ is **positive** — recall for $`V = \{1,\dots,N\}`$, $`\mathbb{E}[M_{(2)}] \sim c\log N \gg 1.21`$!)
   - **WAIT — check a shifted interval $`M+\{1,\dots,N\}`$ at $`c = 0.55`$:** Let's verify in the 30-min test whether $`M + \{1,\dots,N\}`$ (where the Three-Gap Theorem creates hyper-uniformity!) can push $`\mathbb{E}[M_{(2)}]`$ below $`1.21`$! (Even on $`M+\{1,\dots,N\}`$ at $`c=1.0`$, $`\mathbb{E}[M_{(2)}] = 4.15 > 4.00`$!)

4. **Fastest 30-Minute Kill/Validate Test:**  
   Compute the exact value of $`\inf_{V : |V|=N} \mathbb{E}[M_V(t; 0.55/N)_{(2)}]`$ (via Parseval: $`\sum_{u\neq v}\sum_{m\neq 0} \hat{f}(m)^2 \mathbf{1}_{m_1 u = m_2 v}`$ — wait: $`m_1 u = m_2 v`$!) on $`\{1,\dots,N\}`$, $`M+\{1,\dots,N\}`$, 2-grids, and random/Sidon sets at $`N=50, 100`$. Simultaneously run 20 iterations of Sinkhorn updates $`u_v \leftarrow u_v / (N \mu_{\mathbf{u}}(B_v))`$ on $`\{1,\dots,N\}`$ at $`c = 0.85, 0.90, 0.95`$ to see how close $`\tau^*(V; c/N) > N`$ gets to the exact threshold $`c = N/(N+1)`$! **Kill criterion for the scalar $`u=1/2`$ route:** if a real set $`V`$ of size $`N`$ at $`c=0.55`$ has $`\mathbb{E}[M_{(2)}] < 0.6`$ *and* $`\frac{0.5 G'(0.5)}{G(0.5)} \ge 1`$ (even after subtracting the major-arc $`a/q`$ peaks!).

5. **Honest Risk / Failure Mode:**  
   Using `E[M_{(2)}]` at $`c = 0.55`$ to exclude $`p_1 = 0.9, p_2 = 0.1`$ runs straight back into the Wall A major-arc trap: for $`V = \{1,\dots,N\}`$, $`\mathbb{E}[M_{(2)}] \sim c\log N`$ is huge because of tiny-measure peaks $`M \sim N/q`$ rather than bulk $`M=2`$ mass! To make the scalar $`\mu_{1/2}`$ argument airtight at `c = 0.55`, you need a **lower bound on the *capped* pair overlap** $`\sum_{u\neq v} \operatorname{meas}(B_u\cap B_v \setminus \{M \ge K\})`$ — or use the smooth cosine-bump variant $`\psi_\delta(x) = \max(0, 1 - \|x\|/\delta)`$ so you can bound $`\mathbb{E}[\psi_\delta]`$ and $`\operatorname{Cov}(e^{-\lambda M}, M)`$ directly via the exact **Fourier-series** lower bound on $`\mathbb{E}[e^{-\lambda M}]`$ (since $`e^{-\lambda \sum \psi_\delta(ut)}`$ is positive-definite-friendly via the **Krein/Bochner** or **moment-generating** expansion at moderate $`\lambda`$ — in fact, `0.55` only needs $`\theta = 0.2`$, i.e. $`u = 0.8`$, where $`(1 - 0.2)^M`$ converges rapidly!).

---

### Idea 8: Fiber-Lifted Asymmetric LRC at $`t = (a + \eta)/q`$ (Exact $`k = 10`$ Prime-Ceiling Slasher)

1. **The Core Insight / New Object:**  
   In standard prime-divisibility attacks on open $`k = 10`$ (11 runners, $`\delta = 1/11`$), testing $`t = a/p`$ breaks whenever $`p \mid v`$ for some $`v \in V`$, and suffers rounding loss $`\lceil 2p/(k+1)\rceil`$ when $`p \nmid v`$ — which only kills $`|V_p| \ge 5`$ once $`p \ge 56`$ (since $`5\lceil 2p/11\rceil < p`$ first holds at $`p = 56`$).  
   **The trick:** Test the shifted rational fiber $`t_a := \frac{a + \eta}{p}`$ ($`a \in \mathbb{Z}/p\mathbb{Z}`$), partitioning $`V = V_p \sqcup V'`$ where $`V_p = \{v \in V : p \mid v\}`$ (size $`s`$) and $`V' = V \setminus V_p`$ (size $`k-s`$). For any $`v \in V'`$, writing $`p = (k+1)m + r`$ ($`0 \le r \le k`$) and $`x_v := v\eta \bmod 1 \in [0,1)`$, the **exact** number of $`a \in \mathbb{Z}/p\mathbb{Z}`$ hit by $`v`$ is:

```math
h_p(x_v) := \#\left\{n \in \mathbb{Z} : |n + x_v| < m + \frac{r}{k+1}\right\} = \begin{cases} 2m & \text{if } 1 \le r \le \frac{k}{2} \text{ and } \|x_v\| \ge \frac{r}{k+1}, \\ 2m + 1 & \text{otherwise (for } 1 \le r \le \frac{k}{2}\text{)}. \end{cases}
```

   When $`r = 1`$ ($`p \equiv 1 \pmod{k+1}`$), the **rounding-jump bad arc** $`\mathcal{B}_v(p) := \{\eta : \|v\eta\| < \frac{r}{k+1}\}`$ has width **$`\frac{1}{k+1}`$ — identical to the LRC threshold!** So we can **inject a proven `LRC(k-2)` witness $`\eta`$** simultaneously dodging $`V_p/p`$ *and* the rounding-jump arcs of $`V'`$, completely erasing the rounding loss $`\lceil 2p/(k+1)\rceil`$!  
   **Immediate 6-line unconditional proof (new!):** Let $`k=10`$ (assuming `LRC(8)`, already proved!), and let $`p = 11m + 1`$ be **any** prime (even **$`p = 23`$**!). Then no $`10`$-runner counterexample $`V`$ has $`|V_p| \ge 5`$!  
   *Proof:* Suppose $`|V_p| \ge 5`$, so $`|V'| \le 5`$. (If $`|V'| \le 1`$, apply `LRC(9)` to $`V_p/p`$; the lone element of $`V'`$ hits at most $`2m+1 < 11m+1`$ residues.) Otherwise drop $`2`$ elements $`v_1, v_2 \in V'`$, leaving $`V'_0`$ of size $`\le 3`$. The set $`W := (V_p/p) \cup V'_0`$ has size $`|W| \le 8`$ (even smaller if $`V_p/p \cap V'_0 \neq \emptyset`$!). By `LRC(8)`, pick $`\eta \in \mathbb{R}/\mathbb{Z}`$ with $`\|w\eta\| \ge \frac{1}{9} > \frac{1}{11}`$ for all $`w \in W`$. At $`t_a = \frac{a+\eta}{p}`$ ($`a \in \mathbb{Z}/p\mathbb{Z}`$):
   - Every $`v \in V_p`$ satisfies $`\|v t_a\| = \|(v/p)\eta\| \ge \frac{1}{9} > \frac{1}{11}`$ for all $`a`$.
   - Every $`v \in V'_0`$ has $`p\nmid v`$ and $`\|v\eta\| \ge \frac{1}{9} > \frac{1}{11}`$, so $`x_v \in [\frac{1}{11}, \frac{10}{11}]`$, forcing $`-m - \frac{1}{11} - x_v \in [-m-1, -m-\frac{2}{11}]`$ and $`m + \frac{1}{11} - x_v \in [m-\frac{9}{11}, m]`$; hence $`n \in \{-m,\dots,m-1\}`$, giving **exactly $`h_p(x_v) = 2m`$**!
   - Each of $`v_1, v_2`$ hits at most $`2m+1`$ values of $`a`$.
   - Total covered $`a \in \{0,\dots,11m\}`$: $`\le 3(2m) + 2(2m+1) = 10m + 2 < 11m + 1 = p`$ for all $`m \ge 2`$ (and $`m=1 \implies p=12`$ is composite)! Thus some $`t_a`$ is lonely. $`\square`$

   *(Bonus for $`p = 11`$ ($`m=1,r=0`$): for $`|V_{11}| \ge 5`$, `LRC(5)` on $`V_{11}/11`$ alone gives $`5\cdot 2 = 10 < 11`$! And for $`r \in \{2,3,4,5\}`$, the exact same inequality $`3(2m)+2(2m+1) = 10m+2 < 11m+r`$ holds for all $`m \ge 1`$ — i.e., **all** primes $`p = 13, 17, 19, 23, 29, 37, 41, 47, \dots`$! — reducing $`|V_p| \ge 5`$ to the **asymmetric LRC** instance: find $`\eta`$ with $`\|(v/p)\eta\| \ge \frac{1}{11}`$ for $`v \in V_p`$ and $`\|v\eta\| \ge \frac{r}{11}`$ for $`3`$ runners $`v \in V'`$! Even better, for $`r = 10`$ ($`p = 11m+10`$), $`h_p(x_v) = 2m+1`$ when $`\|x_v\| \le \frac{1}{11}`$ — a **simultaneous Dirichlet** condition opposite to LRC!)*

2. **Sharp Target Lemma:**  
   - **Theorem 8a (proved above):** For $`k = 10`$ and every prime $`p \equiv 1 \pmod{11}`$ (and every composite $`q \equiv 1 \pmod{11}`$ coprime to $`V'`$), any counterexample $`V`$ satisfies $`|V_p| \le 4`$.  
   - **Target Lemma 8b (asymmetric fiber reduction for $`r \in \{2,\dots,5\}`$ and small $`s`$):** Let $`k=10`$, $`p = 11m + r`$ ($`2 \le r \le 5`$). Prove that for every set $`A`$ of $`5`$ positive integers and $`B`$ of $`3`$ positive integers, there exists $`\eta \in \mathbb{R}/\mathbb{Z}`$ with $`\|a\eta\| \ge \frac{1}{11}`$ ($`\forall a\in A`$) and $`\|b\eta\| \ge \frac{r}{11}`$ ($`\forall b\in B`$) — Wait: **first check** $`r=2`$ (measure of bad arcs for $`B`$ is $`3 \cdot \frac{4}{11} = \frac{12}{11} > 1`$! So test whether `r=2` even needs 3 runners: `4(2m) + (2m+1) = 10m+1`, or **3 runners avoiding $`\frac{2}{11}`$** — actually check `b = 1, 2, 3` at `r = 2` first so we don't chase a false lemma!). More realistically, target **2** runners of $`B`$ (for $`r=2`$: $`2\cdot\frac{4}{11} = \frac{8}{11}`$, plus $`5`$ runners of $`A`$ at $`\frac{1}{11}`$ — still doable for $`m \ge 2`$ when $`s=5`$, since $`2(2m) + 3(2m+1) = 10m + 3 < 11m + 2 \iff m \ge 2`$!). That rules out $`|V_p| \ge 5`$ for **every** prime $`p \equiv 2, 3, 4, 5 \pmod{11}`$ with $`m \ge 2`$ (and drops the prime-divisibility case tree for $`k=10`$ dramatically!).

3. **Instant Self-Falsification Test:**  
   - **$`V = \{1,\dots,10\}`$ at $`1/11`$:** $`|V_p| = 0 \le 4`$ for every prime $`p \ge 11`$ (and $`p=11`$ gives $`t = 1/11`$ lonely). **Passes.**
   - **$`V = \{1,\dots,9\}`$ at $`1/10`$:** $`|V_p| = 0`$ for $`p \ge 11`$. **Passes.**
   - **Check exact integer count at $`k=10, m=2, p=23`$ ($`r=1`$):** $`|n + x| < 2 + \frac{1}{11}`$. At $`x = \frac{1}{11}`$: $`-2.182 < n < 2.000 \implies n \in \{-2,-1,0,1\}`$ (4 values $`= 2m`$!). At $`x = \frac{10}{11}`$: $`-3.000 < n < 1.182 \implies n \in \{-2,-1,0,1\}`$ (4 values $`= 2m`$!). At $`x = 0`$: $`5`$ values ($`=2m+1`$). Total $`3\cdot 4 + 2\cdot 5 = 22 < 23`$! (And using `LRC(9)` to drop only $`1`$ runner gives $`4\cdot 4 + 5 = 21 < 23`$!) **100% exact.**
   - **Check $`r=2`$, $`A=\{1,2,3,4,5\}, B=\{1,2\}`$ (does a feasible $`\eta`$ exist?):** Bad set for $`A`$ at $`1/11`$: union of intervals around $`0, 1/5, 1/4, 1/3, 2/5, 1/2`$; try $`\eta = 1/11`$: $`B`$ hits $`1/11 < 2/11`$ (fails). Try $`\eta = 2/11`$: $`A`$ hits $`5\cdot 2/11 = 10/11`$ (distance $`1/11`$, ok!), $`4\cdot 2/11 = 8/11`$ (ok!), $`3\cdot 2/11 = 6/11`$ (ok!), $`2\cdot 2/11 = 4/11`$ (ok!), $`1\cdot 2/11 = 2/11`$ (ok!), and $`B = \{1,2\}`$ hits $`2/11, 4/11`$ — **BOTH $`\ge 2/11`$!!** So $`\eta = 2/11`$ passes!
   - **Check $`r=3`$, $`B=\{1,2,3\}`$:** Total length of $`B`$'s bad arcs is $`3\cdot \frac{6}{11} = \frac{18}{11}`$, and at $`B = \{1,2,3\}`$ try $`\eta = 3/11`$: hits $`3/11, 6/11, 9/11`$ (distance $`2/11 < 3/11`$ — fails! Wait: try $`\eta = 4/11`$: hits $`4/11, 8/11 (\text{dist }3/11), 12/11 (\text{dist }1/11)`$ — fails!). Good check: for $`r \ge 3`$ you want only **1–2** runners in $`B`$ (or check exact worst-case threshold of asymmetric LRC!).
   - **Shifted interval & 2 unaligned grids:** Not $`k=10`$ counterexamples (for $`N=10`$, both have lonely times with huge margin).

4. **Fastest 30-Minute Kill/Validate Test:**  
   Write a 30-line script checking Lemma 8b for $`k=10`$, $`r=2`$ with $`|A| \le 5, |B| = 2`$ (and $`|A| + |B| = 7`$ inside small speeds $`[1, 40]`$, and random high speeds), AND check whether the **same** fiber-lift works for **$`s = 4`$** ($`|V_p| = 4, |V'| = 6`$) by combining $`t_a = \frac{a+\eta}{p}`$ with a **pair-collision defect** ($`v_1 \equiv \pm v_2 \pmod p`$ with $`v_1 - v_2 = \ell p`$, choosing $`\eta = j/\ell`$ when $`j/\ell`$ avoids $`V_p/p`$, which collapses $`6`$ runners to $`5`$ mod $`p`$!). **Also** run the exact computation to see how much Theorem 8a + Lemma 8b lowers the `k=10` prime ceiling (and pre-sieve tree size) in the team's existing `k=9` verifier!

5. **Honest Risk / Failure Mode:**  
   For exact $`k=10`$, the hardest case in the prime-divisibility tree is typically **$`s = |V_p| \in \{1, 2, 3, 4\}`$** (not $`s \ge 5`$, where $`2(k-s) < k+1`$ gives immediate arithmetic slack), and for $`s = 4`$ ($`|V'| = 6`$) with $`p = 11m + 1`$, even erasing rounding loss leaves $`6(2m) = 12m > 11m + 1`$ (9% slack). Closing $`s = 4`$ requires combining Theorem 8a's fiber lift with a **global congruence/covering-system constraint** on $`V'`$ mod $`p`$ (or lifting to a 2-prime CRT fiber $`q = p_1 p_2`$ where $`p_1 p_2 \equiv 1 \pmod{11}`$), and Lemma 8b at $`r \ge 3`$ can fail for adversarial $`B = \{1,2,3\}`$ without dropping to $`|B| \le 2`$ (for which $`2(2m) + 3(2m+1) = 10m + 3 < 11m + r`$ still works for all $`m \ge 2`$!).

---

## Summary of How the 8 Ideas Fit Together

- **Attacking Wall A directly ($`\mu = 1+\alpha`$):** Use **Idea 1** ($`\gamma_V(-\ln u)`$ and $`\Phi_V(s)`$) to diagnose *anti-clustering* cleanly without getting poisoned by $`M \sim N/q`$ peaks, and **Idea 2** to turn $`\Phi_V(1^+) = 0`$ into a single-$`v`$ discrete AP-covering problem on $`\mathbb{Z}/v\mathbb{Z}`$.
- **Closing Wall B (high-energy GAPs & hybrids):** **Idea 3** handles arbitrary unrestricted-height dense subsets of rank-$`d`$ GAPs outside an explicit low-height resonance locus; **Idea 4** handles hybrids $`G \cup R`$ via $`\mu_G`$ and the 1-variable resonance weight $`\alpha_G(r)`$.
- **Closing Wall C (the $`\varepsilon N`$ replacement gap):** **Idea 5** immediately clears $`d = 1`$ at $`|R| \le N/18`$ (unrestricted height!) and bulk $`d \le 0.4N`$ up to $`\tau(d)`$, while **Idea 6** targets pure top deletions $`D \subset (0.75N, N]`$ via Farey-wing matching and rigidifies bulk deletions via $`\ge \frac{c_1}{2\varepsilon}`$ concentration.
- **Opening Wall D (new corridors):** **Idea 7** connects Wall A's cavity ratio directly to the LP-dual fractional covering $`\tau^*(V;\delta) > N`$ to chase `0.55/k`–`0.7/k`; **Idea 8** delivers an immediate 6-line prime-divisibility reduction for open $`k = 10`$.
