<!-- Sprint 9 (27 December 2026) source file chair/audit/correction.md, copied on import. Links to files outside this package were reduced to their text. Where it disagrees with blueprint.md, the blueprint wins. -->

# A necessary correction in the rate estimate

27 December 2026, phase 11. Apply this revision when reading Rate §10, display (8) and every later use of it. The independent price audit, §16 found that the second alternative in the display drops the conditioning cost allowed immediately afterwards in the prose. Use

    (1+o(1)) [ 2/n + min(h_u^(−7/8), 1/(n x_u)) ].

1. At positive x_u the short interval and the residue estimate both hold before conditioning on the touching large coordinates. Restoring their excluded events costs the same uniform 1+o(1) factor for either bound by the induction in that paragraph. Take the larger of the two uniform errors and then the smaller main estimate. On purely small coordinates the extra factor can be dispensed with. The subsequent rejection slack is fixed, so the asymptotic rate is unchanged. The separate qualitative proof and the 2/5 argument do not rely on display (8).

2. The omission cannot be justified exactly. Take n=20 and a grid of prime order 65521, condition on missing the central arc of radius 1/20, and test the fifteenth multiple. At x_w=4 the uncorrected upper bound is 121/1200. The independent sweep gave minimum 6115/58969, strictly larger. An independent crude uniform check is enough. For every translate the fourteen surviving intervals have total length 14/150, each count losing at most one grid point. At most (9/10)65521+1 points survive. Thus the cost is at least (14/150−14/65521)/(9/10+1/65521)>121/1200. The price audit also gives unbounded examples. This is a local bound failure, with no counterexample to the existence of a passing law.

3. The versioned patch was applied to a scratch copy and tested in dry-run mode against the original. Original SHA-256 is 27158a8abdf07310ae54ec2e67300ebfe77016a08941c0d3c36f99e5069f74d9. Corrected SHA-256 is 994111de84bef906d248a5d89387ff17c736c62b3e94728cc799f572aea70395. The earlier displacement repair is separate and remains in force.

    patch --dry-run -p0 < chair/audit/rate.patch

Use the sprint root for this check. Keep the frozen originals unchanged.
## Scope correction for Windows §8

4. In Windows the bounded-divisor comparison explicitly requires M(v)→∞ where v/D=a/h is reduced and M(v)=max(h,a/n). The statement is used in that range. For w=v/l integral with l bounded put d=gcd(a,l). The new numerator is a/d and the denominator is hl/d. If gcd(a,q)≤M(v)/l then both indicators are one, and if gcd(a,q)>l² M(v) both are zero. The exceptional annulus has vanishing density by §5 only in the stated divergent regime. This is distinct from a height restriction on the whole list.

5. In the independent example, n=202 and v=606 give hit probability 1/101 whereas w=303 has zero hit probability on the same selected windows. This is why the audit of §8 asks to repeat the hypothesis there. The scope patch also spells out the two divisibilities in full. It passed dry-run and scratch-copy application, changing SHA-256 cb32beb529b21839f468d63f737cc699fb32bf2abcf09e3ea8eb4ec8c4047f1b to dc8d870fbee92896b00bc5ba030d4850d8f498087c71e5ed809efaaf8bbf6221. No use in Coverage changes.
## Missing trial condition for Resistance

6. In [Resistance §§3–5](resistance.md) impose d/(2n)<Y<1 on the sampled interval. As [the shift audit §16](shift_review.md) observed, the separate hypotheses FY<d and 0<Y<1 do not imply this. At n=8, q=7, d=1, F=3, U=2 and D=2 one has UF≡−1 modulo q. For 1/32≤Y≤1/24 the insertion v=231 has numerator 33q and denominator 2. Its central displacement 231Y≤231/24<14 gives a hit, yet 33d≥2·2·8. The unqualified bound misses it. This is a test of the inference, independent of the asymptotic claim.

7. The new condition gives lY≤h ⇒ ld<2hn, as required. All later trials already satisfy it. The lower endpoints in §7 are 1/2 or d/R with R=max(2d,n/2)<2n. In §10 we have a d_j<n/2 and Y>1/a. In §§12–13 use Y>2/3. Consequently the proof and conclusion need no further changes. The versioned patch passed a dry run and applies to a scratch copy with SHA-256 aff694ad5162dc65483a5b02d023631389e6117e8402b221dbc6c0d4bdd08706 before and 6a90164ccdbec361a0d20de318b1f3a2c95e3c41267d1244df0abcb5842f5552 after.

The [review of the deduction](tower_review.md) and the [review of the translated estimate](shift_review.md) agree on all applications. Including the lower bound in the definition resolves their difference in emphasis.
