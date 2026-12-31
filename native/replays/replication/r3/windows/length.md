# Uniform lift mass on arbitrary thin pieces at fixed rank

**L1 [scope].** Use [Steps 1–7](blueprint.md), fixed rank bound r≥1 and m→∞. Take any measurable E⊂I with |E|=βs>0. Let p(x) be the uniform fraction of strict lifts for the outsiders, and bar p the average on E. Put

```math
L=\log\log m,\quad \rho=L^{r-1}/\log m,\quad Z=(\rho m^2/(\beta X))^{1/3},
  \qquad A(m)=\prod_{i=1}^m(1-1/p_i)
```

where p_i is the i-th prime. By [audit §2](audit.md) A(m) is comparable to 1/log m. If W clears strictly on E then the **actual strict length** upstairs is at least |E|·bar p, independently of Q.

**L2 [claims].** The following are sufficient lower bounds, extending the lower estimates of [F1](../../chair/interval/price.md) to vanishing β and larger budgets. The normalization uses log m instead of log M. These logarithms are comparable at the transition when β is fixed and s≤1/N.
* If βX≥m^{1+α} with fixed max(0,(r−2)/r)<α<1, then bar p ≥ A(m) exp(−O_r(1+Z)). For r≤2 it also suffices that βX≥2²⁰Bm with B from Step 2.
* If Z=o(L), then bar p ≥ (1−o(1))A(m), without a separate hypothesis.
* If Z=o(1), even conditional typical survival holds with the **pointwise** common restriction in L6. Retaining the original window's cutoff can fail (L9).

**L3 [a charge estimate].** Write D_R(x)=Σ_{b≥R} n_b/b on handled orders as in Step 6, with either the cutoff of Step 8 or T of Step 13. The part with n_b replaced by (n_b−1)_+ is

```math
O_r\left((\rho m G(x))^{1/3}\right) \quad\text{when } G(x)\le1.
```

Indeed for any U≥√m the number of orders up to U is O_r(ρU) by audit §5 and eventual decrease of (log log U)^{r−1}/log U. Their contribution is O_r(√(ρUG)) by (1) and Cauchy. Above U use m/U. Set U=(m²/(ρG))^{1/3}, taking zero charge if G=0.

**L4 [singletons].** The remaining charge is ≤1+Σ_{R≤b≤m, ω(b)≤r}1/b since there are at most m orders. For R≥√m use dyadic counting as in L3 to obtain O_r(1+ρ log_+(m/R)), where log_+(z)=max(0,log z). For smaller R even O(log m) suffices. Thus in either case the remaining charge is O_r(1+(ρm/R)^{1/3}). At R=m/(log m)^4 it is actually o(1), by counting up to m log m instead and paying at most 1/log m above.

**L5 [proof of the first bound].** Set R=2^{−(2r+14)} βX/m. By Step 5 at least three quarters of E have G≤1/R and Y_R≤4^{−r}/32. On these points use Steps 8–12 with their order cutoff if r≤2 and R≥B, replacing B by R except in the definition of y. The estimates only improve, and success probability under μ is ≥1/2. Otherwise use Steps 13–19 with rank bound max(r,2) and some α₀ strictly between max(0,(r−2)/r) and α. Indeed R≥m^{α₀} eventually, only improving the estimates. If R>T there are no loads in (3). For rank bound 2 take any z>(1−α₀)/2 in Step 16 as the factor h^{r−2} is one. The omitted rows now cost at most 4^r Y_R+O_r(m/T) by (2) and the grid bound. Thus success is again ≥1/2.

The uniform-to-μ density on a sampled path is exactly the initial uniform restriction probability times the product of 1−U_p at trimmed steps, by the chain rule as in [F3](../../chair/interval/price.md). It is ≥A(m) exp(−2Σ U_p). By (2) and the terminal ν_p factor each retained class contributes at most 4^r/b to the expectation of Σ U_p. By L3–4 the expectation is O_r(1+Z). Keeping successful paths with sum at most four times this expectation retains at least a quarter of μ. Integrate over those x to finish.

**L6 [typical survival].** When Z=o(L), take R=m/(log m)^4, T=m(log m)^4 and the Step 6 numerator cutoff. The premise gives m²/(βX)≤(log m)² eventually. Thus over E, the means of G and Y_R are at most 6m/(βX) and 34Rm/(βX), respectively. Discard relative length o(1) to arrange G≤1/R and Y_R≤1/log m. On what remains the integral of D_R divided by |E| is O_r(Z)+o(1) by L3–4 and concavity.

If Z=o(1), choose k uniformly conditional on avoiding **all handled contacts of order below R at x**. By the nested exclusions of [audit §3](audit.md), each prescribed class mod b still costs ≤2^r/b. Thus averaged over E, the probability of any other hit after this conditioning is o(1) by D_R, Y_R and the b>T mesh. Conditioning is feasible for every x. This statement uses no change of law on later primes.

**L7 [near-minimum mass].** Still assume Z=o(L). If a handled contact of order below R has reduced fraction c/d=j/a with d≤N/(8T), every handled contact lies on that direction. Indeed |dx−c|≤R/N and the cross determinant is ≤1/4. Avoid one prime for every active handled order. Uniform cost is at least A(m), and the conditional omitted cost is O_r(Y_R+m/T)=o(1). This gives p(x)≥(1−o(1))A(m) there.

On the remaining points admitted in L6 assume first s≤1/N. Each row of order below R in the numerator cutoff can contact at most one integer **anywhere** on I since 2R/N+1/(8R)<1 eventually. Group these rows by reduced fraction, with h rows in a group. If d>N/(8T), contacts in this group at b≤√h occupy a total relative length ≤16√h T/X, all centered at c/d. For groups h≥H=(log m)^{20} discard these contacts. This costs at most 16mT/(X√H)=o(β) since Σh≤m. For s>1/N partition into ⌈Ns⌉ equal intervals, each having X' between N/2 and N, and add the same bounds weighted by interval length.

**L8 [remaining points].** At each such x the below-R contacts have one direction if any. When its group has h<H use one prime restriction per order, with uniform probability at least A(⌈H⌉)≫1/log H. If h≥H every active order exceeds √h. Avoid one prime power ≥h^{1/(2r)} from each, retaining only the smallest selected power at a given prime since the excluded classes are nested. The reciprocal cost for primes up to h^{1/(2r)} is ≤1. For larger primes use the h smallest possible, costing O_r(1) by audit §2 up to h and at most one above h. The initial uniform probability is thus ≫_r 1 and (2) is unchanged.

Use Steps 13–19 with rank bound max(r,3), possible since R exceeds every fixed power m^{α₀} with α₀<1. Omitted cost is o(1) as in L5. By L5–6 the integral of the μ-mean of Σ U_p over these x divided by |E| is O_r(1+Z)=o(L). Apart from relative length o(1), at least half of μ succeeds with Σ U_p≤√((1+Z)L)=o(L). The density calculation gives p(x)≥exp(−o(L)), eventually larger than A(m). Together with L7 this proves the second bound. This is a lower estimate for the uniform mass, not a claim of typical survival after arbitrary conditioning when Z grows.

**L9 [why change cutoffs].** Take odd J→∞, N=J⁴, a=J³, Q=2, m=⌊J^{1/4}⌋ outsiders a+2j for 0≤j<m, I=[0,1/N], E=[1/(2Na),1/(Na)] and W=[N,2N−m−2]. This is a primitive N−1 mover race. On E the base clears strictly and exactly one of the two lifts hits. Each order is 2 but H in [W2](../../chair/interval/blueprint.md) is at least a, hence the original small tests are empty. Even βX=N/(2a)→∞ with Z=o(1) does not restore W4 on E with those tests. This example concerns arbitrary measurable pieces. It is not a claim that E is the full clear set.

### Matching scales when β vanishes

**L10 [rescaled construction].** This adapts [C2–8](../../chair/interval/copies.md), with a faster center denominator and an extra cut into small components. Let J tend to infinity through multiples of four, N=J³, I centered at 1/J² of length 1/N. Inside it take the concentric interval of length 1/(8J⁴), retaining only x with ‖N³x‖>1/N to form E. Counting periods gives β∼1/(8J) and βX∼J²/8. Every component has length ≤N^{−3}. Put ρ₀=(log log J)^{r−1}/log J and choose U between 1 and log log J, or any fixed smaller positive constant. Take R'=⌊U/√ρ₀⌋. Use all coprime 1≤A,B≤R' and a=AJ²+B with contact integer j=A. Their count is comparable to R'² by the union bound Σ_{d≥2}d^{-2}<1.

**L11 [orders].** Put P=4JR'. Use all b=dp where d is a product of r−1 different primes between (log J)^{10} and P^{1/(2r)}, and p a prime in [P/d,HP/d] for a sufficiently large fixed H. At r=1 use d=1. Exclude prime factors of any a. By audit §2 the reciprocal sum of the eligible small primes is comparable to log log J, so Σ_d 1/d is comparable to (log log J)^{r−1} by expansion (repeats cost a bounded sum of squares). For each d the number of p is comparable to P/(d log P) by the same prime bounds. At most O(R'² log J) primes were excluded, negligible for both estimates. The largest prime identifies d. Thus there are ≍_r Pρ₀ orders. Use every a with every b, Q their least common multiple, and W consisting of N³ and the first N−2−m integers in residues [J²/4,3J²/4] mod J². Here m≍_r JR'³ρ₀=o(N), ρ∼ρ₀, Z≍_r U². These base speeds clear E since the latter integers are ≤3N. Distinctness and primitivity follow from reduction, consecutive members of W and every prime of Q missing in a row. No order is below the L6 cutoff.

**L12 [survival].** On E we have |ax−A|≤2R'/J²<b/N, so k=0 clears every row. On a uniform k, one direction scores Y hits with mean Σ_b 1/b≍_r ρ₀. Given one hit at b the expected count is Σ_{b'}gcd(b,b')/b'≤Σ_{d|b} Σ_{P≤b'≤HP,d|b'} d/b'=O_r(1). Cauchy gives hit probability ≫_r ρ₀. Distinct directions need distinct residues at any common prime because 0<|AB'−A'B|≤R'² is smaller than that prime. As in C4, conditional on the independent prime target bits of one direction, avoidance of earlier directions has increasing conditional probability in those bits (a 1 excludes all their targets). Its covariance with the increasing hit indicator is nonnegative by conditioning inductively on each bit. Thus

```math
\bar p\le \exp(-c_r U^2).
```

At any fixed U>0 this rules out conditional typical survival in L6 at a fixed multiple of its scale. For U²/L→∞ this is o(A(m)) although existence holds everywhere on E. The A(m) scale itself is attained on arbitrarily thin subsets by restricting the aligned construction [F8](../../chair/interval/price.md): m orders equal to the first m primes, numerator one, Q their product, W the N−1−m consecutive integers beginning at 17, and x in [1/(16N),3/(16N)]. For m≤√N the test is exactly p|k at each such order and W clears, for large N. These claims concern the specified E and impose no upper bound on successful times elsewhere.
