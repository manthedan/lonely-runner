<!-- Sprint 10 (29 December 2026) source file, copied on import. Links to files outside this package were reduced to their text. Where it disagrees with blueprint.md, the blueprint wins. -->

# Exact closed set after matching

Independent additional deduction, 27 December 2026. No use of the outside classification mentioned in the pinned replacement note. The finite implication below requires only the form of the matching in [Wild §§15–17] (earlier dossier, round12/input/round10/wild/REPORT.md). For why the matching follows at **zero length**, see [Front §§11–13] (earlier dossier, round12/input/round11/front/REPORT.md).

1. Let n≥4. From [1,n−1] replace each of any number of distinct holes q=n−d by kq, with k an integer ≥2 depending on q and kd<n/2. Let W be the resulting list. No asymptotic restriction on the number of holes is needed in this implication. Every inserted residue is n−kd>n/2 mod n. Hence every reduced a/n clears W.

2. Suppose the safe length at 1/n is zero. At every closed-safe time both signs +1/n and −1/n must occur among the phases modulo one. Indeed if only one sign occurs, a small move in the improving direction makes every test strict, by finiteness and n>2. This gives an open interval, as does no contact at all. In particular every unit residue mod n occurs in W, by taking the positive contact at a/n as a runs through all units.

3. Consequently **no hole is prime to n**. Otherwise take the least d with q=n−d a hole prime to n. Its missing unit residue must be supplied by some insertion k′(n−d′), so k′d′=d exactly by the size bounds. Then d′<d and (d′,n)=1, a contradiction.

4. In fact whenever all holes are nonunits, all isolated closed-safe times are exactly the reduced a/n, even if there are also intervals. They are isolated because both signs are provided by retained unit residues. Conversely any isolated time has both signs by the same local argument. Write it in lowest terms as a/h, rational because of contact. Then n|h. For the two opposite speeds v,w we have h|(v+w). If both are retained, v+w<2n forces h=n. Both cannot be insertions since their residues sum to strictly between n and 2n. If one is k(n−d), the other must be kd, so h=mn with m|k. The contact at kd implies

       gcd(kd,h)=m,            gcd((k/m)d,n)=1,

   because a is a unit mod h and the distance of a·kd/h from an integer is exactly 1/n. This contradicts (d,n)>1. The assertion follows, since the closed set is a finite union of closed intervals and points.

5. **Ordinary application.** Under any recovery theorem yielding o(n) holes at step D for a sequence with zero length and n−1 distinct speeds, the matching applies for large n. Its proof uses coverage almost everywhere in positive-length trials, since each trial on a fixed order and lift is affine in its displacement with nonzero slope. The small-hole branch forces every replacement to match, while the large-hole branch contradicts zero length. Thus V=DW and the entire original safe set is

       {t mod 1 : Dt=a/n mod 1 for some (a,n)=1}.

   In particular D=gcd V, since 1 is retained in W. The conclusion holds uniformly with sufficiently small *fixed* prefix error by contradiction along errors tending to zero, using either [Wild §1] (earlier dossier, round12/input/round10/wild/REPORT.md) at a fixed strict majority or the proposed [Fresh (H)] (earlier dossier, round12/input/round11/fresh/REPORT.md) at exactly half. At half the recovered D belongs to {G,G/2}∩ℕ. Thus in a primitive zero-length list passing that prefix criterion G must be 1 or 2. With fewer than n−1 speeds pad to n−1 using a new multiple of Gn if absent, or retaining the one present. Such a speed is impossible in a matched list at either step, so there is actually positive length. None of these conclusions about the exact safe set follows from length merely tending to zero.

6. **Boundary.** At even n≥6 replace n−1 by 2(n−1). Then (n−1)/(2n) is an additional isolated legal time of order 2n. Even retained speeds have distance at least 1/n, odd retained speeds at least 3/(2n), and the phases of 2 and 2(n−1) have opposite signs at the threshold. The interval immediately to the right of 1/n is strictly safe since the old negative contact was removed. Thus the nonunit requirement in §4 matters. At n=74, replacing 70 by 140 instead gives exactly the reduced points by the argument in [Perturbation §2] (earlier dossier, round12/input/chair/perturb/REPORT.md), since each integer from 4 to 8 shares a prime with 70. The controls check these two types independently by the closed sweep and the length oracle.
