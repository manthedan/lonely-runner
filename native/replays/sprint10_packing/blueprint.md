# Rare double hits cap the covered length at 6/π² (Sprint 10, 29 December 2026)

Proof file in this folder: `packing.md` (§ numbers below refer to it). Where it and this blueprint disagree, the blueprint wins. Step 12 was rewritten on import.

**Notation.** N≥2 is the scale (runners counting the stationary one). R=R_N is a set of at most N distinct positive integers of any height, t uniform on ℝ/ℤ. Centres, owners, arcs, X=X_1, M=E X, B={X>0} and D_1=Pr(X≥2) are as in OBJ_S10_DOUBLES at radius 1/N: the arc at a centre has radius 1/(Nv), v the least speed with that centre. |B| is the covered length, 1−p_N(R). Z=ζ(2)=π²/6. All limits are N→∞ along the given sequence; "approaching equality" means |B(R_N)|→1/Z along the whole sequence considered.

**Step 1 [statements].** (a) THM_S10_PACKING: if |R_N|≤N and D_1(R_N)→0 then limsup|B(R_N)|≤1/Z=6/π²; the value is attained by R_N={1,…,⌊N/2⌋}. (b) THM_S10_PACKING_EQUALITY: if moreover |B(R_N)|→1/Z then there are integers b_N≥1 with |b_N{1,…,⌊N/2⌋}∖R_N|=o(N). Neither says anything at finite N: at N=8 the half-grid covers 2/3>6/π². (b) bounds missing members only; the other labels of R_N can number up to N/2+o(N) with negligible union. A limsup equal to 1/Z gives (b) only along subsequences on which |B|→1/Z.

**Step 2 [uses THM_S10_RATIONAL_FAMILY; §1].** E X²≤6 for |R|≤N: omit the same-centre term; two speeds contribute ≤4/N² at distinct centres (decreasing overlap trapezoid summed over each half-mesh ≤ its integral), plus M≤2. So under D_1→0, M−|B|=E(X−1)_+≤√(6D_1)→0. To prove (a) pass to a subsequence realising the limsup; if M→0 there is nothing to prove; otherwise THM_S10_RATIONAL_FAMILY at c=1 gives, on a further subsequence, integers d=d_N and R_j={v∈R: j!v/d∈ℤ, v/d≤jN} with

    lim_{j→∞} limsup_N |B(R)∖B(R_j)| = 0.                                              (1)

Steps 3–12 assume D_1→0 and (1) on a fixed subsequence and use no repo theorem.

**Step 3 [§2: valuation measure].** 𝒜=∪_{L≥1}L⁻¹Ẑ with the additive Haar measure giving Ẑ mass 1 (so L⁻¹Ẑ has mass L); multiplication by a positive rational r scales mass by 1/r and rational translation preserves it. λ is its image under y=ν(x)=(ν_p(x))_p; on y≥0 the coordinates are independent with Pr(y_p≥a)=p^{−a}. Write yk=y+ν(k), y/k=y−ν(k).

**Step 4 [§3: limit density and heights].** For fixed j, L=j!, record v∈R_j as (s,y)=(v/(dN),ν(v/d)) with weight 1/N. Since q=Lv/d runs over distinct integers ≤LjN, all subsequential limits have density f≤1 against ds dλ(y) on the box y≥−ν(L), s≤j (count in residue cylinders and real intervals; high powers of a fixed prime are controlled by counting multiples). Take one subsequence for all j; the limits are consistent because smaller boxes are continuity sets. Let h_0(y) be the essential supremum of {s: f(s,y)>0} (0 if empty) and h(y)=sup_{k≥1}h_0(y/k); then h(yk)≥h(y). All statements are up to λ-null sets, which rational changes preserve.

**Step 5 [§§4–5: pair inequality].** For λ⊗λ-almost every (y,z) with h(y),h(z)>0,

    h(y)+h(z) ≤ D(y,z) := Π_p p^{min(y_p,z_p)}.                                         (2)

Proof. In a fixed box, with integer coordinates q,r≤CN (C=Lj), a positive proportion of pairs with q,r≥δN and q+r>N·gcd(q,r)+δN would give D_1≫1: for e=gcd(q,r)≤2C, centres with ar−bq=e overlap in length ≥c_{δ,C}/N² in the time (d/L)t (sample t modulo L and project; distinct centres stay distinct at the tested time even when d/L is not an integer), both reduced denominators are ≥δN/(2C), so each time is counted O_{δ,C}(1) times. Common primes above P have pair mass ≤C²Σ_{p>P}p⁻², so the exclusion passes to the product limit; take essential suprema, then apply it to y/k, z/l, whose D is no larger.

**Step 6 [§§6–8: real packing and merged union].** (i) For Haar-almost every x∈Ẑ the open intervals of radius h(ν(x+a)) about the rationals a (zeros omitted) are pairwise disjoint: for fixed a≠b the pair (x+a,x+b) is not product-distributed, so condition on cylinders fixing more and more valuation coordinates (martingale convergence), resample the two points independently on their cylinders, and note that their common divisor then divides L(a−b) up to a vanishing probability; this contradicts (2). (ii) Integrating over a unit cell and all integer translates, 2∫h dλ≤1. (iii) With H(u)=L·h(u/L) on integral valuations u and β(u)=Π_{u_p>0}(1−1/p),

    limsup_N |B(R_j)| ≤ 2∫_{u≥0} β(u) I_H(u) dλ(u),       I_H(u)=∫_0^∞ max_{k≥1: ka<H(uk)} (1/k) da:           (3)

at a reduced denominator b the widest arc comes from the least k with kb present, there are φ(b) such centres, a=b/N, u=ν(b); truncating at k≤K costs ≤1/K per denominator and the primes >P in β cost ≤2CΣ_{p>P}p⁻².

**Step 7 [§§9–10: the constant].** P_*=Zβ dλ on integral valuations is a probability; if u∼P_* and independently Pr(k)=1/(Zk²), then uk has law λ on y≥0 (prime by prime). Fix u, h_k=H(uk) (nondecreasing under divisibility), r(s)=least k with h_k>s. Then

    I_H(u) ≤ T_H(u):=∫_0^∞ ds/r(s)² ≤ J_H(u):=∫_0^∞ Σ_{k: h_k>s} ds/(Zk²),        ∫J_H dP_* = ∫H dλ = ∫_{y≥−ν(L)} h dλ.

(First inequality: assign a to its least eligible k and substitute s=ka. Second: all multiples of r(s) are counted and Σ_m 1/(Z m²)=1.) Hence limsup|B(R_j)|≤(2/Z)∫h dλ≤1/Z, and (1) gives Step 1(a) on the subsequence.

**Step 8 [sharpness and a discriminator].** For R={1,…,⌊N/2⌋} distinct reduced centres have disjoint arcs and |B|=(2/N)Σ_{q≤N/2}φ(q)/q→1/Z. Equality is not characterised by the number of labels: the odd integers up to N/4 together with the even integers up to 3N/4 are N/2+O(1) labels with D_1=0 and |B|→11/(12Z).

**Step 9 [§11: uniform loss].** For every prime p and every u,

    Σ_k min(h_k, h_{pk}−h_k)/(Zk²) ≤ (3+5p²)(J_H(u)−I_H(u)),

by charging the weights 1/(Zk²) at levels h_k≤s<min(2h_k,h_{pk}) to the two losses of Step 7 at s and s/2 in four cases (r(s)∤pk; r(s/2)∤k; r(s/2)≤r(s)/2; r(s)/2<r(s/2)<r(s)). The constant does not depend on L.

**Step 10 [7,9; §12: constant height].** Assume |B(R_N)|→1/Z. Then as j→∞, ∫h dλ=1/2 and ∫(J_H−I_H)dP_*→0, so averaging Step 9 gives ∫_{y≥−ν(L)}min(h(y),h(yp)−h(y))dλ→0 with an integrand independent of L; hence h(yp)=h(y) almost everywhere on {h>0}, for all p. For each c>0 the event {some multiple yk has h(yk)>c} is invariant under multiplying and dividing by integers, hence null or full on integral valuations (tail event of independent coordinates) and on each enlargement; on {h>0} it equals {h>c}. So h=D/2 on {h>0} for a constant D>0.

**Step 11 [6,10; §13: one coset].** Equality in Step 6 (ii) makes the intervals tile every unit cell up to null length for almost every x; equal lengths D force the occupied rationals to be a full progression a_x+Dℤ, so D is rational. The set A={h>0}⊂𝒜 is invariant under z→z+D, hence a union of cosets of DẐ (the translation is ergodic on each); each coset has mass 1/D and λ(A)=1/D by ∫h=1/2, so A is one coset, and it is DẐ itself because multiplication by 2 preserves A.

**Step 12 [4,10,11: integrality and conclusion. Repaired on import.]** The frozen sprint text argued that a non-integral step would violate membership in DẐ; the sprint's review showed this implication is reversed (with d_N=1 and D=1/2 every integer lies in DẐ) and proposed the argument below, which the sprint adopted in `packing.md` §14 without a further review. I checked it as follows.
Write D=e/f_0 in lowest terms. Claim: f_0 divides d_N for all large N of the subsequence, so b_N=d_ND is an integer. If not, f_0 has finitely many prime powers, so on a further subsequence (which has the same f and h) there are a prime p|f_0 and an integer a with ν_p(d_N)=a<b:=ν_p(f_0). Every recorded v is an integer, so ν_p(v/d_N)≥−a: the cylinder {y_p<−a} is a clopen set carrying no list mass in any box, so f=0 and h_0=0 almost everywhere on it. For each integer k≥1, (y/k)_p=y_p−ν_p(k)≤y_p, so y/k stays in the cylinder; y→y/k is non-singular and there are countably many k, so h=sup_kh_0(·/k)=0 almost everywhere on the cylinder. But the part of DẐ with y_p=ν_p(D)=−b exactly is contained in the cylinder (−b<−a) and has mass (1−1/p)/D>0, and h=D/2 there by Step 11. Contradiction.
Conclusion. f vanishes off {h_0>0}⊂DẐ and above s=h=D/2. In a fixed box, y∈ν(DẐ) is finitely many valuation conditions and means that v/(d_ND)=v/b_N is an integer; the cut s≤D/2 has null boundary. So all but o(N) members of R_j lie in b_N{1,…,⌊N/2⌋}, and by (1) the part R∩b_N{1,…,⌊N/2⌋} has union →1/Z. In time b_Nt a missing index q≤N/2 loses length ≥φ(q)/(Nq) (at its reduced centres any other supplier is ≥2q, and distinct centres of the full half-grid do not overlap); a linear number of omissions would lose a fixed amount, by Cauchy–Schwarz and Σ_{q≤N}q/φ(q)=O(N). Hence Step 1(b) on the subsequence; since every subsequence has such a further subsequence, (b) holds along the sequence.

**What is not proved.** No rate, and nothing at fixed N. The count-free variant of the sprint (arbitrarily many speeds, file `chair/pairs/unlimited.md`) is not packaged: it needs THM_EFFECTIVE_SQUARES in place of Step 2 and was outside this task.
