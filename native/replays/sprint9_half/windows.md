# Displacing an arbitrary positive proportion of orders

Chair draft for independent review, 27 December 2026. This and [Coverage](coverage.md) can be read separately from Resistance. Here one needs an asymptotic with the exact leading coefficient, rather than a bounded sum. The price is restricting the speeds as in §2. There is no upper height.

## The sampling rule

1. Fix b,c,C>0. Let D be any positive integer depending on n. Select any set Q of at least cn integers in [cn,n] with β(q)=φ(q)/q≥b. For each q choose an interval I_q⊂[c,C] of length ≥c. Choose q uniformly in Q, U uniformly modulo Dq among gcd(U,q)=1, Y uniformly in I_q independently of U. Denote by ν the resulting law of

       t=(U+Y/n)/(Dq).

   Its density is bounded by a constant depending only on b,c,C. Indeed in the coordinate x=Dt mod 1 the initial reduced centers are distinct and separated by ≥1/n², with displacement O(1/n²). The conditional density on a contributing interval, including its sampling weight, is O(1). Uniform lifts preserve this bound. In addition, the density on the union of the sampled intervals is bounded below by a positive constant, apart from endpoints.

2. For a speed v write v/D=a/h in lowest terms. Put M=max(h,a/n). The following holds along every sequence with M→∞. Fix real A<B and test vt modulo one in [A/n,B/n] modulo one. For P_q the conditional probability at q we have

       Σ_{q∈Q} |P_q−1_{gcd(a,q)≤M}(B−A)/n| = o(1).                                          (1)

   In particular the ν-probability is at most (B−A+o(1))/n. Equality may fail. The error is uniform over all choices in §1 and all such speeds with any diverging lower bound on M. There is no relation required between D and n. A second claim, with no tests, is that averaging ν over an independent shift of length L/(Dn²) yields a density tending to 1 in L² as n,L→∞ with L=o(n). This will allow us to use actual speed to decide whether to shift a boundary, even when large M arises only from h.

## Proof of (1)

3. Write g=gcd(a,q) and y=q/g. For any integer e the residue aU=e mod hq is possible exactly when gcd(q,e)=g. It then has probability g/(hqβ(y)). Indeed a/g is invertible mod hy and (g,h)=1. Every unit class modulo y lifts uniformly to the required residue modulo hy since (q,hy)=y and h|D. This gives

       P_q = g/(hqβ(y)) Σ_{e : gcd(q,e)=g} f_q(e),
       f_q(z) = Pr_Y {Ahq/n ≤ z + aY/n ≤ Bhq/n}.

   Integral wraps are counted by distinct e and never overlap in Y for the same U for large n. The function f_q is an interval overlap, supported on |z|≤C₁M with supremum and total variation O(h/M). Its integral is (B−A)hq/n. Constants can also depend on A,B.

4. First take e≠0. There are no terms if g>C₁M. For g≤C₁M their weighted total is O(1/n) by counting nonzero multiples of g. For any fixed P≥2 impose only the primes ≤P of y in the condition gcd(y,e/g)=1. On any progression of spacing m the sum of f_q differs from its integral divided by m by at most its total variation, by integrating over consecutive cells. Inclusion-exclusion, also subtracting a possible zero, thus gives the following error bound for the nonzero contribution relative to (B−A)/n, in absolute difference multiplied by n,

       O_P(g/M) + O(Σ_{p|q, p>P} 1/p).                                       (2)

   Indeed the first term is the progression error. For each omitted prime p of y, there are O(M/(gp)) nonzero multiples of gp in the support, so the second term pays both the resulting loss and the change from the truncated Euler product. We used β(y)≥b. There is no additive unit error for each large prime.

5. Here are details of the mean estimate on g, following Adelic Annuli §1, Adelic Sieve §2 and Units §11. For uniform Z modulo a and J=gcd(a,Z) one has

       Pr(u≤J≤2u) ≪ 1/log u   (u≥2).

   Expand log J on this event over prime powers. Powers of exponent ≥2 have total expectation at most Σ_p log p/(p(p−1))<∞. At p|a, conditional on p|Z, J has law p gcd(a/p,Z′) with Z′ uniform mod a. Replacing the gcd by gcd(a,Z′) changes the result with probability ≤1/p. The first powers therefore cost O(1) plus the expectation of Σ_{u/J≤p≤2u/J} log p/p, bounded by the binomial coefficient estimate in Length §2. Divide by log u. For a≤n³, inclusion-exclusion at each divisor transfers the estimate to q∈[1,n] with error O(τ(a)²/n)=o(1). For a>n³ we have g≤n≪M/n. Thus for any fixed η>0 only o(n) orders have ηM≤g≤C₁M. The mean of the second sum in (2) on [1,n] is at most Σ_{p>P} p^(−2).

6. We may take C₁>1. For g>C₁M both the nonzero sum and the indicated main term in (1) vanish. For g between ηM and C₁M use the crude O(1/n) bound and §5. Below ηM use (2). Sending first n to infinity, then η to zero, then P to infinity, gives the required estimate for the nonzero terms. Moreover any fixed positive multiple of M can replace M in the indicator, by the same estimate in §5.

7. **Zero needs a different argument.** The residue e=0 requires q|a. Write m=a/q. By the lower endpoint of Y a contribution requires m≤C₂h. The contribution is ≤1/h. If any occur, M≤max(1,C₂)h, hence h→∞. There are o(h) possible m, uniformly in the size of a, once we impose β(q)≥b. Indeed for L=C₂h,

       Σ_{m|a, m≤L} log m ≤ Σ_{e|a, e≤L} Σ_{p^j≤L/e} log p ≪ L/β(a),

   by expanding log m, then using the elementary prime-power bound from the central binomial estimate (the powers j≥2 contribute O(√L log L) at argument L). When β(a)≥κ>0 split at √L to see that the count is o_κ(L). Otherwise β(a)≥β(m)β(q) forces β(m)<κ/b. The sum of β(m)^(−2) up to L is O(L) by expanding its positive Euler factors and counting multiples. Hence this second case costs O((κ/b)²L). Let κ tend to zero. Since each m determines q, this proves (1). This is where cutting away orders with small β(q) permits arbitrary denominators at the **original** dilation.

8. **Passage to bounded divisors.** Assume M(v)→∞ as in the first-moment estimate. Define

       R(v)=|{q∈Q : gcd(a,q)≤M}|/|Q|.

   For a fixed positive integer l and w=v/l integral, the two M values differ by at most a factor l and a(w) ∣ a(v) and a(v) ∣ l a(w). Thus R(v)=R(w)+o(1), uniformly for l bounded, by §5. In particular on speeds whose hit probability is near 2/n in the sense that R(v)→1, the same holds for their bounded integral divisors. This inference uses the indicator in (1).

9. **Reason for the indicator.** Choose a multiple a of lcm(1,…,j) and n=⌊a/T⌋, D=1, h=1, with T a large integer diverging sufficiently slowly compared with j. On most q in [n/2,n], gcd(a,q)>2T. For clarity, at fixed T take j so large that the product of (1−1/p) over 2T<p≤j is arbitrarily small by the harmonic series. Then take a arbitrarily large through the stipulated multiples and count by periods before increasing T. Even after discarding q with β(q)<b for small fixed b, one can select a positive fraction all having gcd(a,q)>2T. The conclusion with no indicator would give an incorrect lower bound on these orders. With I_q=[1/4,1/2] the closed test at 1/n has no contributions there at all for large T. An entire speed can be missing from the first moment even at v/(Dn)→∞.

## Smoothing the selected fractions

10. Let L→∞ with L=o(n), and let ν_L be ν shifted by a uniform independent variable in [0,L/(Dn²)]. We prove

       ‖dν_L/dt − 1‖₂ → 0.                                                     (3)

   It suffices to work in the x=Dt coordinate by uniform lifting. We may omit Y/n in the numerator. Indeed this changes the density in L¹ by O(1/L) by translating each smoothing interval. Both densities are bounded, since any length (L+O(1))/n² contains O(L+1) reduced centers of weight O(1/n²). Thus the change in L² tends to zero.

11. In the x coordinate write l=L/n². For unperturbed centers the squared norm of the density is the weighted sum over all ordered pairs of the periodized tent

       J(z)=(1−|z|/l)₊ / l

   at differences of centers, with integral one. Equal centers contribute O(1/L), by the individual weight bound. For denominators q,r put g=gcd(q,r). All possible differences without the unit condition are equally spaced by g/(qr) with g representations each. Ignoring the unit condition, the nonzero ones contribute at most 1/(β(q)β(r))≤1/b² after division by φ(q)φ(r), by the decreasing Riemann sums on each side of zero. This controls exceptional pairs. The fraction with g>Z is O_c(1/Z) by counting pairs of multiples of each integer >Z.

12. On pairs with g≤Z, impose only coprimality to the primes ≤P for both numerators. This bounds the true nonzero sum above. Expand the two finite exclusions over divisors d|q, e|r. A term counts differences on the full grids of orders q/d,r/e. We again omit zero in every term. The full normalized tent average away from zero differs from one by O(deZ/L) with a constant depending on c, by the left and right Riemann bounds, since the spacing is at most deZ/(qr). Consequently for fixed P,Z the upper bound on a pair, with the original normalization, is

       β_P(q)β_P(r)/(β(q)β(r)) + O_{P,Z,b,c}(1/L),

   where β_P uses primes ≤P. Averaged on Q the ratio β_P(q)/β(q) is 1+O_{b,c}(1/P) by the estimate in §5. The total upper limit is at most 1+O_{b,c}(1/P+1/Z). Send P,Z to infinity. As the integral is one, this proves (3). Omitting exact coincidences **before** the truncated sieve is important because the unreduced grids can have many representations of zero.

13. Steps 10–12 are uniform in the choice of Q and the intervals. The denseness requirement is on the number of selected orders. At small numbers of orders there is no such assertion. This argument does not require an estimate for prime sums with real frequencies.
