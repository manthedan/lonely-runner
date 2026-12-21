# Wave 45B — Independent Cross-Audit of Wave 44D (Zero Astra)

Independent cross-audit of `wave44d/` against `origin/main` commit `827062d6bb99073b388c0fcd572a280de9407eff`.
**Verdict: ALL 5 claims pass mathematical audit (`AUDITED`).** Zero claims are falsified.
Three non-fatal repairs/clarifications are recorded below and fixed in `verify.py`.

## 1. Source Integrity & Gate Replay (`wave44d/`)

- **SHA256 digests:** All 5 files in `wave44d/manifest.json` matched byte-for-byte.
- **AST check:** `native/check_verifier_ast.py verify.py` passed (zero floats, `assert`, `float()`, `eval()`, `exec()`).
- **Math lint:** `scripts/lint_math.py --check blueprint.md` passed (`108` math expressions, exit `0`).
- **Replay:** `wave44d/reproduce.sh` (`python3 -OB verify.py`) passed in ~40 s.

## 2. Per-Claim Mathematical Audit

### `THM_W44D_RESIDUE` — `AUDITED`

Step 1 [Unit surjectivity & cost]. For $`q=k+1`$, let $`m=q/\gcd(u,q)`$. By CRT and prime-power lifting, $`(\mathbb{Z}/q\mathbb{Z})^\times\to(\mathbb{Z}/m\mathbb{Z})^\times`$ is a surjective group homomorphism with equal fibers of size $`\varphi(q)/\varphi(m)`$. Since $`\gcd(u/g,m)=1`$, $`ur/q`$ visits primitive $`m`$-th fractions uniformly. An open arc of length $`2/q`$ captures at most $`2`$ grid residues for $`m=q`$ and at most $`1`$ for $`m<q`$ (since $`1/m\ge2/q`$).

Step 2 [Odd $`q\ge7`$, even $`k\ge6`$]. We have $`\varphi(q)\ge6`$ (if a prime factor $`p\ge7`$, $`p-1\ge6`$; else $`q=3^a5^b\ge7`$ gives $`\varphi\ge6`$) and for odd proper orders $`m>3`$, $`\varphi(m)\ge4`$. Thus each cost is $`\le1/3`$, except $`m=3`$ with cost $`1/2`$. Two costs sum to $`<1`$ unless both have $`m=3`$, i.e. $`\{u,v\}\equiv\{q/3,2q/3\}\pmod q`$. *Audit clarification:* then $`3\mid q`$ and odd $`q\ge7`$ force $`q\ge9`$, so $`2/q\le2/9<1/3`$. If all units fail, each shift kills one of $`\{1/3,2/3\}`$ and therefore cannot kill $`0`$, so $`\|\alpha_u\|,\|\alpha_v\|\ge1/q`$. At $`t=3/q`$, every stationary speed remains nonzero modulo $`q`$ while $`u,v`$ land at $`\alpha_u,\alpha_v`$.

Step 3 [Even $`q\ge6`$, 1 displacement]. If $`u\not\equiv q/2\pmod q`$, use $`r=\pm1`$: $`2u\not\equiv\pm1\pmod q`$ by parity, so the two images are $`\ge2/q`$ apart. If $`u\equiv q/2\pmod q`$, use $`r=1,2`$: only $`q/2`$ vanishes at $`r=2`$, and $`1/2,0`$ are $`1/2>2/q`$ apart.

Step 4 [Sharpness & parity]. On $`[k]`$, $`\alpha=0`$ yields $`L\le1/q`$ by pigeonhole on $`0,t,\ldots,kt`$. `verify.py` verifies unit costs through $`q=151`$, odd two-strip survival through $`q=100`$, unit-only failures exclusively at $`(q/3,2q/3)`$ through $`q=35`$, and even unit-cover failures at $`q=6,8,10,12`$, confirming why even $`k`$ is required for the unit argument. Half-to-half gauge toggling $`t=1/(2g)`$ checks out by Bézout. **PASS.**

### `THM_W44D_CONTACT` — `AUDITED` (proof note & helper repaired)

Step 5 [Reduction & sliding]. Sufficiency is immediate. For necessity, if $`L<1/q`$ pick $`z\in[d,1/q)`$ where $`d=(1-1/M)/q, M=16R^2, R=\operatorname{lcm}(V)`$. The closed moving union $`M(0)=C_u\cup C_v`$ has measure $`\le4z<2/3<1`$, so each open gap $`(p_m,q_m)`$ of $`\mathbb{T}\setminus S`$ has its closure inside a proper closed component $`[l_K,r_K]`$ of $`M(0)`$. Translating right by $`\tau^*=\min(p_m-l_K)\ge0`$ keeps every gap covered and brings a moving left endpoint onto a stationary right endpoint: after swapping $`u,v`$ if needed, $`s(z)=i/a+z(1/a+1/u)`$. (For $`0`$ or $`1`$ displaced runner, the same argument applies directly.)

Step 6 [Gap test & sign constancy]. The circular containment test $`((l-b)\bmod1)+r-l\le2z`$ over image left endpoints $`b`$ is exact including seam crossings (and $`0\in S`$ prevents gaps crossing $`0`$). *Repair 1 (proof note):* `wave44d/blueprint.md` claimed all floors have slope $`\le6v+2`$, whereas `floor(u*s)` has slope $`u/a+1\le R+1`$. Fix $`j_0=\lfloor us(d)\rfloor`$ across $`[d,1/q)`$ and use $`s_0(z)=s(z)-j_0/u`$; since $`3/(qM)<1/(2qR)`$, the finite range $`j\in\{-1,\ldots,u\}`$ covers $`[0,1]`$ on all of $`[d,1/q)`$ without wrapping. Every endpoint difference and final inequality $`r-b-m-2z\le0`$ then has intercept in $`R^{-1}\mathbb{Z}`$, slope $`\beta_f\in R^{-1}\mathbb{Z}`$ with $`|\beta_f|\le6v+2\le8R`$, and nonzero value at $`1/q`$ of magnitude $`\ge1/(qR)>(6v+2)/(qM)`$. Thus all signs and floors are constant on $`[d,1/q)`$.

Step 7 [Adversarial checks & Repair 2]. *Repair 2 (`survives`):* `wave44d/verify.py` `survives([])` returned `True` without invoking `contact()`. Probes confirmed `empty_A=0` across all 6 boxes and `empty=0` across all 3900 structured pairs, so no `THM_W44D_BOX` result was affected; `wave45b/verify.py` fixes `if not points: return False`. Adversarial checks confirm order-swap necessity on $`[5]`$ at $`z=1/6`$ (`(2,3,4),1,5` misses while `(2,3,4),5,1` finds a cover) and extract exact rational cover witnesses verified by independent `exact_L_shifted` for $`q=5`$ (`(2,3,4),1,5`) and $`q=6`$ (`(1,2,3,4),5,6`). **PASS.**

### `THM_W44D_BOX` — `AUDITED` (zero-shift LRC gap repaired)

Step 8 [Exact replays]. Replayed all 6 full boxes with repaired `survives_fixed`:
`43680` (`k=5,N=16`, 5 contact fallbacks), `120120` (`6,16`, 0), `240240` (`7,16`, 0), `360360` (`8,16`, 0), `72072` (`9,14`, 0), `45045` (`10,14`, 0).
Replayed all `3900` structured prefix-plus-multiples pairs (845 contact fallbacks, 0 empty).
Replayed all 6 `halves(k,20)` boxes (`155040,581400,1627920,3527160,6046560,8314020`).

Step 9 [Repair 3 — half-integral $`=0`$ case]. The sign-choice lemma covers $`(\beta_u,\alpha_v)`$ with $`\beta_u=1/2`$ using support-$`1`$ and support-$`2`$ half-start witnesses (since $`x+a\in[1/q,3/4]\implies\|x+a\|\ge\min(1/q,1/4)=1/q`$ for $`q\ge6`$). When the half-integral shift is $`0`$, it needs zero-shift LRC on $`[1,20]`$, which `wave44d/verify.py` did not check. `wave45b/verify.py` explicitly verifies $`L(V;0)\ge1/q`$ for all $`k`$-subsets of $`[1,20]`$ ($`k=5,\ldots,10`$: `15504,38760,77520,125970,167960,184756`). **PASS.**

### `THM_W44D_LEDGER` — `AUDITED`

Step 10 [Exact pure-`Fraction` replay]. All 11 witnesses match `objects.yaml` (`EX_W31A_SLRC_RANGE5`, `EX_W31A_SLRC_K6`, `EX_W31A_TORSION_WITNESSES`, `EX_W31A_HALF_K6`). Independent pure-`Fraction` evaluation matches every $`c(V;\alpha)`$ (`1,1,1,1,2,1,2,3,2,2,3`, defects $`k-c\in\{3,4,5\}`$) and every $`L`$ (`15/94,11/68,9/67,23/165,2/15,26/187`, five copies of `3/22`). Bonus cross-check on the 3 `EX_W31A_HALF_K8` witnesses yields $`c=3,3,3`$ (defects `5,5,5`) and $`L=3/28,5/46,1/10`$. **PASS.**

### `THM_W44D_SIGNED` & `OBJ_W44D_PHASE` — `AUDITED`

Step 11 [Identity & threshold]. Expanding $`W=\prod_i(1-\cos(2\pi x_i))`$ gives $`\int_0^1W=P>0`$ and $`\sum_j\int_0^1W_j=kP-J`$. Using $`\cot^2(\pi x)=2/(1-\cos(2\pi x))-1`$ gives $`\int_0^1W\sum_j\cot^2(\pi x_j)=kP-2J`$, with poles canceled continuously. Hence $`L\le1/q`$ forces $`-2J\ge(\cot^2(\pi/q)-k)P`$ (including equality). For $`c=22/7,a=c^2/2`$, the log-derivative numerator of $`q^2(q-1)/(q^2-a)^2`$ is $`-q^2(q-2)-a(3q-2)<0`$ for all $`q\ge3`$, and at $`q=10`$, $`3(c/10)/(1-a/100)=2310/2329<1`$. Thus $`\cot^2(\pi/q)-k>0`$ for all $`k\ge9`$ (sharp: at $`k=8`$, $`\cot^2(\pi/9)-8<0`$). For half support $`B`$, $`(-1)^s\cos(2\pi e\cdot\beta)=(-1)^{\sum_{i\notin B}|e_i|}`$ and $`e=0`$ contributes $`0`$ to $`J`$, so $`J<0`$ forces a nonzero ternary zero relation with odd support outside $`B`$.

Step 12 [Independent Fourier check]. Exact Fourier polynomial convolution confirms `OBJ_W44D_PHASE` and `THM_W44D_SIGNED` on `EX_W31A_HALF_K6` (zero mean `28/3`, failing mean `36`, all 8 triples exact) and on shifted/zero sets at $`k=9,10`$ (`[9]` at `()`,`(1,)`,`(2,3,4,6)`, `(1,2,3,4,6,9,11,13,17)` at `(2,3,4,6)`, and `[10]` at `()`). **PASS.**

## 3. Summary of Repairs

1. `THM_W44D_RESIDUE`: explicitly note $`q\ge9`$ and $`\|\alpha_u\|,\|\alpha_v\|\ge1/q`$ in the $`r=3`$ exception.
2. `THM_W44D_CONTACT`: fix $`j_0=\lfloor us(d)\rfloor`$ across $`[d,1/q)`$ (avoiding `floor(u*s)` slope $`>6v+2`$); fix `survives([]) -> False`.
3. `THM_W44D_BOX`: explicitly verify zero-shift LRC on all $`k`$-subsets of $`[1,20]`$ ($`k=5,\ldots,10`$) for the half-integral $`=0`$ case.
