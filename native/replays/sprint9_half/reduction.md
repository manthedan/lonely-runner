# Removing the unbounded remainder from the endpoint argument

Closing version, incorporating the correction from the review of this reduction (its §11). At §8 partition by group first, even if multiple groups leave the same exposed factor S.

Chair reconstruction, 27 December 2026. This is a shorter path to [Fresh (R)](claim.md) in the case of interest, independent of the more general structural theorems in §4 there. It joins the reviewed window calculation to two older strict-majority arguments. Those arguments are credited below. I have checked the estimates and rederived them here. The closing review checked the combination, retaining the named variance input. It does not verify the subsequent rational argument or force a prefix at an unrestricted first failure.

## 1. Precise conclusion

Let V be a list of ≤n+o(n) distinct positive integers with p_n(V)→0, where p_n measures times at distance >1/n in every coordinate. Let G be any positive integer with at least (1/2−κ)n labels in G[1,2n], for sufficiently small absolute κ>0. Write v/G=u/b reduced. Then

    lim_{H→∞} limsup_{n→∞} p_n({v∈V : b≤H, u≤Hn}) = 0.                 (R)

In particular the half-prefix measure hypothesis in Fresh suffices. The step G may vary freely with n.

## 2. Obtaining slack

Take κ smaller than half the constant of [Ordinary §9](majority.md), using the [Windows §8 correction](corrections.md) and the independent review. If necessary delete o(n) arbitrary labels to reach size at most n−1. Each removal costs ≤2/n in length. If shorter, pad by distinct integers with v/G>B₀n, where B₀ is the bound of that §9. Padding can only decrease the uncovered length and none of the fillers can occur in its conclusion. There are fixed C,σ>0 and g|G with G/g≤C so that at least (1/2+σ)n speeds are g-multiples ≤Cng. Work on the **unpadded** list, reducing σ slightly if necessary. We may now work with |V|≤n. Restoring any omitted labels at the end is harmless by inclusion.

Both the speed cutoff B=Cng and the divisor g have fewer than (1/2−σ/2)n exceptions. We use them successively, with total n fixed. The same strict majority survives the first cut.

## 3. One variance input

Use [Koukoulopoulos, Maynard and Yang, *An almost sharp quantitative version of the Duffin–Schaeffer conjecture*, arXiv 2404.14628v2, 20 September 2024, Theorem 2, p. 3](https://arxiv.org/pdf/2404.14628v2#page=3) at ε=1/2. I checked the statement, its range ψ(q)∈[0,1/2] and the uniform error. The theorem itself is an external input. For a finite collection one can set ψ(q)=1/2 beyond the cutoff to ensure divergence without changing the finite count. Endpoint conventions affect null sets.

Here is the weighted form in the pinned proof (repository file archive/legacy/fixed-height/scales.md). At each denominator q take a sum of concentric intervals at each reduced numerator, with the same radii and nonnegative weights there. Assume the sum of weights per center ≤w and the radii ≤1/(2q). With total integral M the variance is

    O(wM+√w M^(3/2)).                                                   (1)

Choose one radius independently per denominator with probabilities given by its weights divided by w, using radius zero to complete the law. For the realized count let Z be its integral. Then EZ=M/w and EZ²≤(M/w)²+M/w since each denominator contributes ≤1. Apply Jensen to the centered count, the cited theorem to each realization, and E Z^(3/2)≤√(EZ EZ²). Multiply by w². This also covers nonincreasing step profiles in the distance to the center by taking their successive drops as weights.

## 4. The speed cut

For any k=k(n)→∞ retain just v≤kB. This preserves p_n→0. The calculation is that of Fixed Height, Scales (repository file archive/legacy/fixed-height/scales.md). Choose integers J→∞ with J^J≤k. Omit a band (B′,JB′] of ≤n/J speeds from the J successive such bands starting at B. Below it the missed set F has at most 2nB′ boundary points. Above it keep only the widest hit interval at each center. Since a reduced center of denominator q occurs precisely for q|v, the winner and radius depend only on q. Lengths sum to M≤1−σ. Expand each such interval by K=min(√J,√n), weighting by 1/K. The new radii satisfy (1) eventually, so the weighted count has mean M and variance o(1).

An original interval meeting F expands inside the 2K/(nJB′) neighborhood of F, of length ≤|F|+O(K/J). The weighted integral there is at most M|F|+o(1), and at least the part of F covered by the fast list. That part has length |F|−o(1). Hence |F|=o(1). The proposed cut contains the whole slow list.

## 5. The divisor cut

For any finite list of ≤n speeds of vanishing miss, having at most (1/2−σ/2)n nonmultiples of g, restricting to multiples of g/gcd(g,k!) still gives vanishing miss for every k→∞. I reconstruct the single-divisor proof of Divisor Tightness §§1–7 (repository file archive/legacy/tight-divisor/proof.md). The condition on factorials will suffice. Suppose the restricted miss is at least δ>0 along a subsequence.

Choose P→∞ slowly with ∏_{p<P}p^⌊2P³/log p⌋ dividing k!, using primes p. For d₀=g/gcd(g,v) let m be the largest log of a prime power dividing d₀ at p<P, with zero allowed. Choose T∈[P³,2P³] for which only o(n) rows have T<m≤T+6log P, by averaging. Drop those rows. Divide g by its gcd with ∏_{p<P}p^⌊T/log p⌋ to obtain G₁. Its multiples have miss ≥δ since they are a subset of the restricted list. Each other row v has order d=G₁/gcd(G₁,v)>1. Either d is free of primes <P or it contains a power >P⁶ of such a prime. The total charge of all these outsiders, at 2/n per row, is ≤1−σ.

## 6. Conditional coordinates

Write t=(x+y)/G₁ with x uniform on 0,1) and y a uniform residue independent of it. For a divisor S of G₁ made up of full prime powers, expose y₀=y mod S in [0,S), put U=G₁/S, u=(x+y₀)/S. Then t=(u+w)/U with w uniform mod U given u, while u itself is uniform. If v/U=a/b reduced, each possible hit requires a particular integer l with

    |au−l|≤b/n,                aw≡−l mod b.                                (2)

For b≤n/2 there is at most one l apart from ties. The unconditional weight at fixed u of an active occurrence is 1/b. For a group of short orders with sum of weights Λ(u), the integral is M=2 times the number of labels divided by n. Group the active weights by center l/a mod 1 and truncate their sum at each center at τ≤1, giving Q_τ. At every reduced denominator q the available rows and radii depend only on q, as q|a. Their radii b/(na) are ≤1/(2q). By (1),

    ∫Q_τ≤M,                    ‖Q_τ−∫Q_τ‖₂ ≪ τ^(1/4).

At any one reduced center c/q a hit requires qw≡−c mod b, using the common real lift of the center next to u. In particular all congruences there with a common prime factor demand the same residue at that prime.

## 7. A positive event avoiding heavy centers

Write s_X(d)=∑_{p|d,p≥X}1/p. Fix C₁>2/δ, then λ>0 small, then θ>0 so small that K=C₁/λ satisfies 3Kθ<min(σ/2,1/2). At S=1 first take the rows d≤n/2 free of primes below P with s_P(d)≤θ. Require x to miss the G₁-multiples and Λ(x)≤C₁ for these rows. At every center with weight >λ require avoidance of all active congruences there. Denote this event by A. At each prime the forbidden congruences from these ≤K centers involve ≤K distinct residues.

For any test on factors of b with s_P(b)≤3θ the conditional cost after these avoidances is at most R=(1−3Kθ)⁻¹ times its original cost. Indeed first avoid the congruences coprime to b. The test is independent of them. All remaining restrictions can be satisfied by avoiding ≤K residues at each shared prime, losing probability at most 3Kθ conditional on the first group. This also holds after exposing S, since surviving demands undergo the same invertible affine change at each unexposed prime. Thus at fixed u the joint cost with A is at most R Pr(A|u)/b for a test from (2).

Imposing the restrictions in A one by one at S=1 costs at most 2/d in conditional probability apiece. Their original weights sum to ≤C₁, with d≥P. Markov on Λ therefore gives

    Pr(A)≥(δ−1/C₁) exp(−4C₁).

## 8. Exposing just enough factors

Use S=1 for all rows with s_P(d)≤θ. For the rest set P₀=P and choose P_{j+1} minimal with ∑_{P_j≤p<P_{j+1}}1/p≥θ. Assign a row to the last j with s_{P_j}(d)>θ. Expose all full factors at p<P_j for this group. Its new denominator b is the part of d supported at p≥P_j, with θ<s_P(b)≤2θ+1/P_j≤3θ eventually. The preceding conditioning bound applies to every group. The P_j grow at least geometrically at fixed θ, since each interval contains ≥θ P_j integers.

In a short group the centers of weight ≤τ cost at most RM Pr(A)+O(τ^(1/4)) by §6 integrated against Pr(A|u). In the first short group of §7 choose τ=λ, with heavier centers excluded by A. For short rows with s_P(d)≤θ and at least one prime divisor below P choose τ=1/P. Each heavy center costs ≤P⁻⁵ without conditioning, by the union bound over small p and the necessary power >P⁶ in each active row. For short rows assigned to band j choose τ=P_j^(−1/2), including when S happens to equal one. Each heavy center has unconditional hit probability ≤1/(θ(P_j−1)), since a hit requires ∑1/p>θ over p≥P_j dividing qw+c but prime to q, among factors of U. The expectation is at most ∑_{a≥P_j}a⁻². In every group the expected number of heavy centers is at most M/τ. Summing gives an error O(λ^(1/4))+o(1) with absolute constant on the first term.

## 9. Long rows and conclusion

For b>n/2 sum 1/b over all l satisfying the real inequality in (2). Summed by group these functions differ from their means in total L¹ norm o(1). Indeed discard b>Ln at total centered cost ≤1/L by integer rounding. For n/2<b≤Ln truncate each Fourier series in au at fixed order H, costing O(H^(−1/2)) in total by the coefficient bound 1/(π b|m|) at nonzero harmonic m. At each m and within one group the frequency ma occurs at most D times, where D counts eligible denominators through Ln. This uses distinct speeds. The norm at m is O(√(D/n)/|m|) by orthogonality. In the first group D=o_L(n) by the small-power condition and by sieving out any fixed initial primes from the remaining denominators. In group j, summing s_{P_j} gives D≤Ln/(θ(P_j−1)). These estimates sum to o(1) for fixed L,H before letting both grow.

Combining the conditional costs gives Pr(A)≤R(1−σ)Pr(A)+O(λ^(1/4))+o(1), because an outsider must hit almost everywhere on A. This contradicts §7 for small enough λ before choosing θ. Thus the divisor cut holds.

## 10. The quantifier in (R)

Apply §§5–9 to the result of §4, with the same k. Every retained speed satisfies v/G≤Ckn and b≤Ck!, so u≤C²k k! n. A failure of (R) yields a sequence of growing integer H with miss bounded below. Choose k→∞ slowly enough on this sequence that C²k k!≤H. The larger set in (R) contains the retained list, a contradiction. The result is about length throughout. It never discards equality points to conclude a strict cover.

The pinned Uniform Turnover A (repository file archive/legacy/uniform-turnover/README.md) and Grid Alternative B (repository file archive/legacy/grid-remainder/README.md) also imply this reduction if granted. This reconstruction uses the strict margin obtained in §2 and the specific estimates above, avoiding their stronger common comparison and multi-grid steps.
