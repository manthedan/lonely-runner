# Wave 38B Audit: `INPUT_AFFINE_COLORS`, `INPUT_AFFINE_WITNESS`, and `THM_POLYNOMIAL_HEIGHT_MAJORITY`

Pinned base: `manthedan/lonely-runner` @ `2f5b80e11d036dc9e946b8d60220c715ace3fde2` · Helium Protocol v3.0 independent adversarial audit (read-only on repo; all artifacts in `wave38b/`).

## Executive Verdicts

| Card | Primary Sources (`archive/legacy/`) | Verdict | Key Finding |
| --- | --- | --- | --- |
| `INPUT_AFFINE_COLORS` | `colored-factors/{README,one,moments,merge}.md`, `check_factors.py`; `relative-colors/README.md` | **`AUDITED`** | Quantifiers, rank-one equivalence, shear transfer, dilation uniqueness, prime-swap entropy bound, and downstream interfaces verified. |
| `INPUT_AFFINE_WITNESS` | `grid-witness/{README,lifts,regular,sieve,pairs,conditional,affine}.md`, `check_{lifts,sieve,affine}.py` | **`AUDITED`** | Lift factorization, simultaneous regularity range, missing-prime monotonicity, Bonferroni sieve, distinguished line, and affine Radon/homogeneity kill verified. |
| `THM_POLYNOMIAL_HEIGHT_MAJORITY` | `polynomial-height/{README,remainder,denominators,concentration,moments,transfer,conditioning,displacement}.md`, `Conditioning.lean`, `check.py` | **`AUDITED`** | Denominator partition, discrete Fourier variance, convolution binning, heavy-center avoidance, head-truncation bound, CRT sandwich, cubic algebra, and Fejér transfer verified. |

Net DAG assurance delta on pinned base `2f5b80e1` (via temp-merged `query_graph.py --validate --assurance`):
`unconditional`: `506 -> 529` (**`+23`**), `conditional_audited`: `133 -> 113` (**`-20`**), `invalid`: `0`.
Note on Wave 35A: in `2f5b80e1`, upgrading `INPUT_AFFINE_COLORS` clears the only `DRAFT_MAIN_REPO` blocker on `THM_W35A_ADELIC_LATTICE` / `THM_W32A_ONE_LAYER` alongside `INPUT_AFFINE_WITNESS`; the remaining blockers on `THM_W35A_ADELIC_LATTICE` in `2f5b80e1` are the seven `PROVED_UNAUDITED` Wall 3 inputs (`INPUT_DISTINCT_UI`, `INPUT_GRID_BESSEL`, `INPUT_GRID_MEAN`, `INPUT_MARKED_PAIRS`, `INPUT_NIL_COEFFICIENTS`, `INPUT_RAY_MARKS`, `INPUT_SEPARATED_GRIDS`), which sit outside Wave 38B scope.

## Part I: Audit of `INPUT_AFFINE_COLORS`

**Step 1 [Card & Quantifiers].** Card hypotheses match `colored-factors/README.md` §§1–3 and `relative-colors/README.md` §1: finitely many pairwise noncomparable rank-one presentations ($`d=1`$, any fixed offset count $`r\ge0`$), no nonzero bounded scaled relations, arbitrary horizontal colors, and outside lists $`W`$ meeting every fixed rational window in $`o_C(N)`$ labels. Conclusions match `colored-factors` Theorems 1–2 and `relative-colors` Theorem 1.

**Step 2 [Rank-One Restriction Equivalence].** For $`d=1`$ with horizontal basis $`B=1/N`$ ($`L_1=N`$) and any fixed primitive offset direction $`k_0\in\mathbb Z^r`$, let $`g=aB\ne0`$, $`h'=h^\top k_0`$, $`m=\gcd(g,h')`$, and:

```math
Q=\max\!\left(\frac{|g|}{m},\,\frac{|h'|}{Nm}\right).
```

The primitive relation $`(j_0,k_0)=(-h'/m,\,g/m)`$ has scaled length $`\max(|j_0|/N,|k_0|)=Q`$, so absence of bounded scaled relations is necessary and sufficient for $`Q\to\infty`$. For $`h'=0`$, $`(0,1)`$ is a bounded relation and $`Q=1`$. Along subsequences with $`Q\ge\delta N`$, the critical box $`|j|\le\delta N^2`$, $`|k|\le\delta N`$ excludes all nonzero relations (verified in `verify.py`, 126 exact cases).

**Step 3 [One-Factor Shear Transfer (`one.md` §§1–5)].** The diagonal scaling $`D_0=\operatorname{diag}(NL_i)`$ places $`U=(D_0^{-1}\mathcal H)^\perp`$, so projected frequencies $`\Pi D_0^{-1}z`$ remain separated by $`\ge\delta/2`$. Picking purely horizontal $`u_*\in U`$ of length $`2R`$ and $`t_Nc\equiv D_0^{-1}u'\pmod m`$ with $`|u'-u_*|\le R`$ shifts vertical coordinates by $`\lambda_Nx+\xi_Nk\pmod{mN}`$ with $`|\lambda_N|\gg1`$, preserving $`(j,k)`$ and residues mod $`m`$. In the limit, $`\lambda x+\xi k=0`$ is null since $`\lambda\ne0`$. Check: `15,750` exact shear identities and coset spacings pass in `verify.py`.

**Step 4 [Dilation Uniqueness & Prime Swaps (`merge.md` §§2–5)].** On each dyadic interval $`[2^j,2^{j+1})`$ above $`R`$ with $`n_j\ge2^{j/2}`$ primes, $`q\in\mathcal Q`$ picks $`\lfloor n_j/2\rfloor`$ primes. Under $`E_q`$, $`(n_*,q)=1`$ ensures $`qCc_*=\Gamma^{-1}(qj_*,n_*,qk_*)`$ is primitive; for $`q\ne q'`$, choosing $`p\mid q'`$ with $`p\nmid q`$ forces $`p\mid q'j'_{*,1}`$ while $`p\nmid qj_{*,1}`$ by $`(j_{*,1},P/q)=1`$, so all dilated target lines are pairwise distinct. At each nontarget position, swapping an active $`p\mid q`$ for any of the $`\lceil n_{j_0}/2\rceil\gg\sqrt R`$ unused primes $`p'`$ in the same dyadic interval gives $`q'=qp'/p\in\mathcal Q`$ with $`q'/q\in(1/2,2)`$ and identical horizontal argument $`(j_e,p'n_e/p,k_e)`$.

**Step 5 [Row Uniformity, Entropy & Interfaces].** In $`\mathrm{SL}_D(\mathbb F_p)\ltimes\mathbb F_p^{D\times r}`$, any of the first $`D`$ rows is uniform on $`(\mathbb F_p^D\setminus\{0\})\times\mathbb F_p^r`$, giving single-cut TV error $`\le p^{-D}`$ and conditional two-column TV error $`\le 3p^{-D}`$ (`150` checks in `verify.py`). Pinsker's inequality in nats gives $`(q-p)^2\le\tfrac12 D_{\mathrm{KL}}(q\Vert p)`$; summing at most two signs per vector $`X_{q,j}`$ gives $`\le I(X_{q,j};D'\mid\mathcal Z)`$ by data processing, and conditional independence gives total squared bias $`\le H(D'\mid\mathcal Z)`$. Downstream checks: `THM_W32A_SPLIT` (Step 6), `THM_AFFINE_PAIRS` (Step 2), and `THM_ALL_COLORS` (Step 5) invoke Theorems 1–2 of `colored-factors` and Theorem 1 of `relative-colors` strictly within their stated hypotheses. Note: `colored-factors` and `relative-colors` cite earlier un-carded legacy chapters (`ray-colors`, `single-kernel`, `translated-colors`, `progressions/bases.md`, `nil-marks`, `grid-independence`, `dilation-events`, `ordered-slots`, `joint-moments`); no contradiction or missing hypothesis was found. `check_factors.py` passes cleanly.

## Part II: Audit of `INPUT_AFFINE_WITNESS`

**Step 6 [Card & Common-Lift Lemma (`lifts.md` §§1–3)].** Card hypotheses match `grid-witness/README.md` Theorem 2: $`|W|\le N`$, uniform $`o_C(N)`$ sparsity in every $`O(N)`$-term translated progression, internal or containing election, separated rank-one presentations with fixed offsets and levels. In `lifts.md`, setting $`f=(j,U)`$, $`R=U/f`$, $`l=j/f`$, $`z=Rn-Glm`$ enforces $`(l,R)=(l,z)=1`$; since $`(Gl,R)=1`$, exact hit fraction in $`m\bmod U`$ is $`1/R=f/U`$. Splitting $`U=U_0U_1`$ along primes dividing $`A`$, coprimality $`(l,R_0)=1`$ is equivalent to $`(b,R_0)=1`$, which for $`h=fb\ne0`$ uniquely pins $`f_0=\gcd(h,U_0)`$. The main-term sum collapses via $`\sum_{d\mid U_1}\varphi(d)=U_1`$, and the error sums to $`O(F_2\tau(U)^2/U)\ll_{C,K}q^{-1/2}`$. The line $`b=0`$ gives $`2\sum_{f<U^{1-\kappa}/D}f/U\le2\tau(U)U^{-\kappa}/D\ll_\kappa D^{-1}`$. Verified on `2,112` exact cases in `verify.py`.

**Step 7 [Scale Selection & Regularity (`regular.md` §§1–2, `pairs.md` §§3–4)].** For $`v=ra,w=rb`$, $`U=r/(r,g)`$, $`G=g/(r,g)`$, reduced fractions $`v/g=s_v/t_v`$, $`w/g=s_w/t_w`$ satisfy $`U=(s_v,s_w)`$, $`G=\operatorname{lcm}(t_v,t_w)`$, $`v(Y_0)_2-w(Y_0)_1=gM_0`$, and:

```math
\frac{s_v}{N}\,t_w=\frac{Ua}{N}\frac{G}{(a,G)(b,G)}\ge Uqh.
```

Thus $`\sqrt h\le T_*\le h^4`$ for large $`h`$ (from (9)), and $`S=\min(h,N)`$, $`X_0=\min(N,T_*)`$ satisfy $`X_0^{1/4}\le S\le X_0^2`$ and $`S\le N`$, matching `regular.md` Lemma 1 simultaneously. For missing primes (`regular.md` §2), adding an omitted prime $`p`$ multiplies each admissible contribution by at least $`(1-1/p)+(2/p)\cdot\tfrac12=1`$. In `grid-pairs/entropy.md`, truncating to the first $`\lceil1.7k\rceil`$ samples in increasing bin order preserves the lower profile for all $`t\le k'`$, cannot increase $`\lVert F_k\rVert_\infty`$ by Young's inequality, and yields a summable $`O((1+k)^{1/b}e^{-2k/b})`$ mesh bound.

**Step 8 [Bonferroni Sieve & Distinguished Line (`sieve.md` §§1–3, `pairs.md` §3)].** For $`k>0`$, the removed product in $`(Z_k,Z_{k-1}]`$ exceeds $`H_{k-1}/H_k=X^{2^{-k}/8}`$ with primes $`\le X^{\eta4^{1-k}}`$, forcing $`J\ge c_\eta2^k`$. The $`r=\lfloor J/4\rfloor`$ smallest omitted primes dividing $`n`$ satisfy $`D_0^{J/r}\le|n|\le M_2`$, hence $`D_0\le M_2^{1/4}`$ and $`D_n\le M_2^{1/4}H_k^2\ll M_2^{1/2}`$. Also $`D_m\le S^{0.04}`$, leaving $`M_1/D_m\ge S^{4/25}`$, and the band-product Bonferroni modulus exponent is $`\sum_{i\ge0}(2i+2)2^{-i}=8`$. Admissibility slope is $`0.9+0.9=1.8>1.7`$, and the $`(k,J)`$ sum converges super-exponentially. On $`n'=0`$, $`d\mid\nu y`$ and $`U\mid t'(d'x-Gmy')`$ yield Markov cost $`O_{c,\varepsilon}(T^{-1/2}\sigma(M_0)^2)`$, summed via the convergent Euler product $`\prod_p(1+\sum_{i\ge1}(i+1)^{40}p^{-3i/2})<\infty`$.

**Step 9 [Affine Extension & Interfaces (`affine.md` §§1–5)].** Competing primitive witnesses on nonzero layers subtract to a nonzero linear witness unless equal, eliminating dimension-two homogeneous incidence. Primitive density is $`c_k=\prod_{p\mid k}(1-p^{-2})\ge6/\pi^2`$. On the unimodular lattice basis $`u/T,\,Tu^\perp+\beta u/T`$ with $`U=zu^\perp+\gamma u/T`$, the $`n=0`$ sum converges in $`L^1`$ to $`(\varphi(k)/k)\int_{\mathbb R}h_k(tu+kzu^\perp)\,dt`$, matching the Radon transform of $`G[f_1,f_2](y)=\sum_{k\ge1}\varphi(k)h_k[f_1,f_2](ky)`$ via $`t=ks`$. Degree-2 homogeneity under $`(s,s',x,y_2)\mapsto(rs,rs',x,ry_2)`$ forces the nonnegative finite measure $`G_*\,dy`$ to be invariant under $`(x,y_2)\mapsto(x,y_2/2)`$, hence supported on $`\{y_2=0\}`$ and zero by absolute continuity. All downstream interfaces (`THM_AFFINE_PAIRS` Step 3, `THM_COMPLETE_FIBERS` Step 3, `LEM_VOID_PROJECTION` Step 5) match Theorem 2; legacy scripts `check_{lifts,sieve,affine}.py` pass.

## Part III: Audit of `THM_POLYNOMIAL_HEIGHT_MAJORITY`

**Step 10 [Card, Constants & Pivot Recursion (`README.md`, `remainder.md`, `denominators.md`)].** Card matches `polynomial-height/README.md` Theorem 1 ($`\eta\to b`$, $`0.51N=51N/100`$). Pivot elimination replaces $`g_i`$ using $`h_ia_k-h_ka_i`$ and denominator $`|h_i|M_v`$, fitting exponent $`A+b+2`$ ($`2\le N^2`$). Distinct-pair overlap gives $`\int I_vI_w\le4/N^2+2/(NH)\le6/N^2`$. In `denominators.md` §2 ($`K_0=10^9`$, $`\alpha=1/(1000K_0)`$, $`\beta=4\alpha`$, $`e=1/j<\alpha/100`$, $`c_0=\min(e,\alpha)/1000`$):
- Small range ($`2Z<\exp(L^{e/4})`$): $`s(d)=1`$ and no dense/added band (since $`(1-e)\alpha>e/4`$), leaving only $`\mathcal F`$ at $`T>L^{K_0}`$ with $`6\alpha-\tfrac14<-\tfrac15`$ and $`\#\mathcal M_Z\ll Z^{1/4}\le Z^{1-8\sigma}`$ ($`\sigma=1/32`$).
- Large range: $`10c_0/(e/4)=1/25<1`$ and $`20c_0/\alpha\le1/50<1`$, so $`\sum_{p\in\mathcal P_Z}p^{-(1-10c_0)}=o(\log Z)`$ and $`\#\mathcal M_Z\le Z^{1-8c_0}`$.
- Discrete Fourier variance (`denominators.md` §3): both regimes $`q\le H`$ and $`q>H`$ yield $`O(\varphi(q)H^{-1/2})`$ using $`q/\varphi(q)\le\tau(q)\ll q^{1/4}`$, giving $`L^2`$ norm $`O(H^{-1/4})`$.
- KMY (2024) Theorem 2 (arXiv:2404.14628v2, $`\varepsilon=1/2`$): gives $`\operatorname{Var}\ll WM_0+W^{1/2}M_0^{3/2}`$ via $`\mathbb EZ_0^{3/2}\le\sqrt{x}\sqrt{x^2+x}\le x^{3/2}+x`$.

**Step 11 [Concentration, Head Truncation & CRT Sandwich (`concentration.md`, `moments.md`, `transfer.md`)].** In `concentration.md` §4 ($`1/2<H\le Z^{\sigma/4}`$), convolution swapping $`1_w*(1_{w'}/(2w'))=(1_{w'}w/w')*(1_w/(2w))`$ gives $`H'\le\delta/4<1/2`$, $`w/w'=4Z^{5\sigma/16}`$, $`W'\le4Z^{-91\sigma/16}\le Z^{-5\sigma}`$, and combined squared-norm exponent $`5/2-1/16=39/16>2/500`$. For $`m=1`$ heavy centers, $`\Pr(T_i\mid B_{\mathrm{prev}})\le\Pr(T_i)/\Pr(A)\le2/d`$, giving $`b(x)\ge\prod(1-2/d)\ge\exp(-4C)`$.

*Adversarial check on `moments.md` (19):* the tail sum $`\sum_{\ell=k_0+1}^Y\binom Y\ell2^\ell`$ fails the bound $`(1+3^{k_0+1})\binom Y{k_0+1}`$ (e.g. $`k_0=1,Y=5`$: $`232>100`$). However, because $`0\le U_v\le1`$, the proof actually bounds the **head** $`1+\sum_{\ell=0}^{k_0}\binom Y\ell2^\ell`$, which obeys:

```math
1+\sum_{\ell=0}^{k_0}\binom{Y}{\ell}2^\ell
  \le\binom{Y}{k_0+1}\!\left(1+\sum_{\ell=0}^{k_0}\binom{k_0+1}{\ell}2^\ell\right)
  \le(1+3^{k_0+1})\binom{Y}{k_0+1}
```

for all $`Y\ge k_0+1`$ (since $`\binom Y\ell/\binom{Y}{k_0+1}\binom{k_0+1}\ell=\binom{Y-\ell}{k_0+1-\ell}^{-1}\le1`$; at $`k_0=1,Y=5`$, $`12\le100`$). Verified across `87` exact pairs in `verify.py`. In `transfer.md` §8, band moduli satisfy $`\sum_{\ell\ge0}(2k_\ell+1)2^{-\ell}\le\sum_{\ell\ge0}(2K_1+2\ell+5)2^{-\ell}=4K_1+14`$.

**Step 12 [Cubic Algebra, Fejér Transfer & Dependencies (`conditioning.md`, `README.md`)].** Expanding $`(S-1)(S-c)^2=(S)_3+(2-2c)(S)_2+c^2(S)_1-c^2`$ at $`c=u^2/(u-1)`$ gives $`(u-1)(t-pu^3)\ge p(2-u)u^2`$; combining with $`X(X-2)(X-3)=(X)_3-2(X)_2+2(X)_1\ge0`$ and $`u^2-f(u)=u(2-u)(u-1)>0`$ on $`(1,2)`$ forces $`u=2,p=1,t=8`$, hence $`S\in\{1,4\}`$ a.s. (also Lean-verified in `Conditioning.lean`). Same-direction elimination checks $`2N^{2A+2}<N^{2A+3}`$ ($`N\ge3`$), and Fejér smoothing of order $`N^2`$ over $`\le N`$ coordinates uses total degree $`N(N^2-1)<N^3`$. Note: consistent with the card schema in `2f5b80e1` (matching `THM_VOLUME_ANCHOR` and `THM_DISPLACEMENT`), `depends_on` remains `[]`, while we record explicitly that Theorem 1 invokes `THM_DISPLACEMENT` (`AUDITED` in Wave 36A), `Conditioning.lean` (Lean-verified algebra for `THM_CUBIC_CONDITIONING`), `THM_SHORT_SPAN_INPUT` (`short-span/README.md` §1), `THM_TORUS_THIN` / `THM_TORUS_COMMON` (`torus-lines/README.md`), and KMY (2024) Theorem 2. All downstream interfaces (`THM_PRIME_FIBERS`, `THM_FIRST_HEIGHT`, `THM_RECORD_HEIGHT`, `THM_RECORD_MASS`, `THM_COPRIME_SHELLS`, `THM_W15A_CLEARANCE`, `THM_ADELIC_RAYS`, `THM_ADELIC_TILT`, `BARRIER_EFFECTIVE_COPRIME_SHELL`) match Theorem 1 verbatim. `check.py` passes cleanly.

## Verification Checklist

- Exact rational/integer verifier: `python3 -OB verify.py` (`reproduce.sh`) exits `0`.
- AST gate: `python3 -OB ../repo_ref/native/check_verifier_ast.py verify.py` exits `0` (`0` asserts, `0` binary floats).
- Math lint: `python3 ../repo_ref/scripts/lint_math.py --check blueprint.md` exits `0`.
- Temp-merged DAG check: `query_graph.py --validate --assurance` confirms `unconditional: 506 -> 529 (+23)`, `conditional_audited: 133 -> 113 (-20)`, `invalid: 0`.
