#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["markdown-it-py==3.0.0", "mdurl==0.1.2"]
# ///
"""Run the finite checks in the preprint directories."""

import os
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory
from time import monotonic

from check_links import check_links, preprint_directories
from lint_math import ROOT

# Check coverage independently of exit status. Several defaults are shorter
# than the published runs, and some empty ranges exit successfully.
CHECKS = {
    "digit-avoidance/check_digits.py": ([], [
        "future steps: 10960",
        "geometric comparisons: 126",
        "higher-dimensional points: 432",
        "independent steps: 6391",
        "integrated charges: 2082",
        "internal steps: 3653",
        "multiple-residue lists: 4261",
        "nested coincidences: 835",
        "positive future costs: 2022",
        "scalar cells: 1470",
        "trivial comparisons: 66",
    ]),
    "exact-tables/check_exact_fibers.py": ([], [
        "mod 2: 512 joint sheets, 8 sheets per primitive slot, 1 for the (2,0) control",
        "mod 3: 19683 joint sheets, 27 sheets per primitive slot, 27 for the (2,0) control",
    ]),
    "exact-tables/check_lifts.py": ([], [
        "Lattice points and feasible specifications 149736 40",
        "Integral section products 2916",
        "Decodings 118300",
    ]),
    "exact-tables/check_tables.py": ([], [
        "Two-unit cutoff, cells and residues 53371",
        "Six-fifths cutoff, cells and residues 1225",
    ]),
    "moving-cutoff/check_cutoff.py": ([], [
        "Doubled-list probes 55584",
        "Rational tests 157530",
        "Collapsed contacts 1733",
    ]),
    "slope-precision/check_precision.py": ([], [
        "maximizers by rank and strict inequalities 672 115 1400 52367",
        "determinants, exact orders, repeated indices, rational rows 216 90 216 993",
        "paths, common divisors, split middle, negative multipliers 322512 111569 59862 165876",
    ]),
    "slope-path/check_path.py": ([], [
        "determinants, nonsingular 605 605",
        "edges, three-step paths, nontrivial residuals, full gcd 560 106272 6704 36152",
        "systems, three nonzero entries, removed gcds 91125 74796 32142",
    ]),
    "slope-curve/check_extension.py": ([], [
        "examples, paired minors, exact regular prime orders 126 7812 126",
        "exponent comparisons 22632",
    ]),
    "slope-translate/check_sections.py": ([], [
        "dimension, slots, section, weight, mean, threshold 4 6 11/20 23/11 4716827/7776000 1124567224/380888709",
        "dimension, slots, section, weight, mean, threshold 5 8 151/315 893/302 1164419670589757243/1299085782220800000 14963274162584013785/5353833529834885514",
        "dimension, slots, section, weight, mean, threshold 6 9 259723/573440 1764067/519446 1267386487316344560054661/1543845112284829315500000 21452279584545204878726695/7951191748141042879390678",
    ]),
    "slope-translate/check_translate.py": ([], [
        "minimum incidence margin 221/250000",
        "basis families, bracket products 19 61319",
        "column determinants, nonsingular, order 80 80 11",
        "reduced residues, common factors removed 267946 38639",
        "support patterns, sliding unions, rank tests 806 716 223",
    ]),
    "slope-sieve/check_sieve.py": ([], [
        "minors, deficient ranks, exact prime orders, nonunit cases 648 540 99 646",
        "degree profiles, sharp comparisons 152880 150",
        "nonempty residue classes, defective, full 3066 291 2775",
    ]),
    "slope-patch/check_patch.py": ([], [
        "degree, minimum quadratic margin 2 607/10000",
        "degree, minimum quadratic margin 3 38/5625",
        "degree, minimum quadratic margin 4 30231/4000000",
        "mixed determinants, nonsingular, exact order 360 360 160",
        "regular-curve determinants, exact prime order 240 240",
    ]),
    "slope-digits/check_digits.py": ([], [
        "block widths, total monomial degree 10518300 13884156 532927200",
        "label, pair, final exponents 22419/25000 5393/3125 12397/12500",
        "cubics, occupied classes, three-class cases 75024 52820 1436",
        "forms, kernel entries, labels, step equations 54 28026 1675 1999",
        "primitive residue systems, classes 1688 8155",
    ]),
    "slope-digits/check_step.py": ([], [
        "repeated tuples, nontrivial same-sum comparisons 5832 4267",
        "path families, rank two, ratio factorizations 2182 952 22606",
        "five-column minors, exact order two 504 304",
        "extension divisibilities, forced equalities 9450 89",
        "quadratic classes, two-class cases, resultant checks 20421 5931 41472",
    ]),
    "polynomial-lifts/check_digits.py": ([], [
        "digit minors, nonsingular, exact modulus order 1917 1917 648",
        "translated minors, nonsingular 924 764",
        "polynomial candidates, inverses, nontrivial equality 202050 382 253",
    ]),
    "slope-standard/check_standard.py": ([], [
        "index pairs, simultaneous roots, mask pairs, strict boosts 8950 123 80550 14735",
        "profiles, coordinate cuts, missing exponents, scale changes 70200 842400 218700 259196",
        "samples, selected prime occurrences, shared-prime pairs 4448 8488 2627",
    ]),
    "slope-effective/check_effective.py": ([], [
        "label pairs, numerator lifts, horizontal memberships 12800 5379200 25920",
        "example labels, energy bounds, surviving divisibilities 1288 23 122100",
    ]),
    "slope-orders/check_common.py": ([], [
        "windows, slices 3528 38808",
        "cells, orbits, increases, scored cells, clips, triples 388800 79272 27468 736 614 602",
    ]),
    "slope-orders/check_orders.py": ([], [
        "weighted selections, rounding tests, nonempty losses 3600 10800 1260",
        "height triangles, rescalings 216000 247500",
        "new elections, shifted centers, additional winners 12974 113154 25705",
    ]),
    "slope-rank/check_rank.py": ([], [
        "columns, kernel columns, parallel pairs, matches, moving matches 729 9 25 3708 2626",
        "independent scalarizations, nontrivial gcd 93248 34756",
        "projected nonzero columns, direction counts 166440 5634",
    ]),
    "slope-exterior/check_exterior.py": ([], [
        "local classes and valuation increments 2792 60",
        "center pairs and signed phase identities 27132 325584",
        "balanced and unbalanced walks 660 15180",
    ]),
    "polynomial-directions/check_grid.py": ([], [
        "pivots, witnesses, retained incidences 482 63896 53942",
        "graphs, walks, missing edges, recovered products 1604 57078 5112 14436",
    ]),
    "polynomial-directions/check_meso.py": ([], [
        "curve points, ordered pairs, nonzero translates 825 13750 11154",
        "edges, rare instances, removed instances, checks 201552 149984 100368 384",
        "exponent tests, surviving cases, injective dilations 72000 1505 1008",
    ]),
    "polynomial-directions/check_steps.py": ([], [
        "sample triples, divisibilities, forced zeros, nonzero tests 1036 24552 2206 16640",
        "nonparallel tests and collinear triples 544644 2552",
        "interval links, ties, paired triangle tests, initial zeros 15455 210 235200 151200",
        "integer incidences, distinct-slope incidences 60709 60709",
    ]),
    "slope-kakeya/check_adjacent.py": ([], [
        "primitive directions, transverse strip tests 24 22356",
        "ordered step tests, nonempty residue intersections 10240 1951",
        "walk families, alternating identities 54 14416",
        "triangle determinants, nonzero, translation classes 52484 47688 6000",
    ]),
    "slope-kakeya/check_global.py": ([], [
        "endpoint cases, single-direction tests, critical cases 374803 7381 121",
        "six-step growth tests 121",
        "direction partitions, cells, cell visits 378 13407 6121",
    ]),
    "slope-kakeya/check_meso.py": ([], [
        "reduced numerators, cross ratios 11594 184514",
        "sumset tests, powered dilations, injective 1875 5625 4550",
        "reciprocal tuples, edge projection bounds 41160 27513",
        "scalar recovery systems, polynomial identities 76 1872",
    ]),
    "slope-trim/check_slices.py": ([], [
        "residue tests, lifted normals, injective cases 7488 326976 3675",
        "projected pairs, repeated hyperplanes, single coincidences 114660 4740 35904",
        "general denominator cases, exponent tests, limiting ties 24968 186156 22",
        "plane denominator cases, exponent tests, limiting ties 14056 102726 19",
        "one direction, small volume, short normals 34450 1404 474308",
        "sharpened incidence tests, limiting ties 1831 222",
    ]),
    "slope-shift/check_shift.py": ([], [
        "loss patterns, two-slot norms, overlap ties, axis tests 48099 55986 81 1034220",
        "primal, dual, divisor tests, surviving 88399 875450 1512256 20326",
        "distinct lines across tests, largest incidence weight 7740 45740",
    ]),
    "flat-projection/check_examples.py": ([], [
        "Band sets 2352",
        "Specified-index probabilities 5072",
        "Equal-sum pairs 14094",
        "Witnesses 36120",
        "Replacements 609000",
    ]),
    "flat-projection/check_incidence.py": ([], [
        "Residue elections 525",
        "Reversible transitions 196",
        "Prime addition bounds 91",
        "First changes of variables 11956",
        "Conditional two-prime probabilities 17696",
        "Second moment identities 210",
        "Triple charges 6",
    ]),
    "flat-projection/check_order.py": ([], [
        "Likelihood products 6526",
        "Unchanged later costs 7967",
        "Ordered second moments 3997",
        "Perturbation comparisons 3973",
    ]),
    "conditional-pairs/check_pairs.py": ([], [
        "gcd tables 571",
        "interval projections 47152 positive 36554",
    ]),
    "angle-relations/check_boxes.py": ([], [
        "kernels 2200 points 150040 marginals 6600",
        "fibers 2116 transverse triples 59566 bases 1034 minor records 4906",
    ]),
    "angle-relations/check_joint.py": ([], [
        "joint tables 167 residue triples 18001984 levels 152152",
        "completion tests 11874 admissible 4092 nontrivial gcd 1318",
    ]),
    "angle-products/check_angular.py": ([], [
        "scalar_t verified 3 outside 0 depth 2",
        "scalar_e verified 1 outside 0 depth 0",
        "direction verified 3 outside 0 depth 2",
    ]),
    "angle-products/check_levels.py": ([], [
        "local allocations 640016 two scalar gaps and direction gap 3112",
        "primitive congruence tables 240 gcd classes and levels 351234",
        "lifted pair tests 93636 maximum deficit 244944 / 6350400",
    ]),
    "slope-common/check_high.py": ([], [
        "totient products, surviving edges, oriented prices 400 3125 2095",
        "cofactor restrictions, square normalizations 48708 49746",
        "two-frequency shifts, three-frequency shifts, private residues 3880 3880 10648",
    ]),
    "slope-common/check_orbit.py": ([], [
        "shift pairs, surviving, quarter density 11308 11298 32",
        "lift systems, character sums, zero sums, full-depth groups 39270 296216 59334 67459",
    ]),
    "slope-cubic/check_cubic.py": ([], [
        "lift characters / triples / nonzero / mixed axis 3392 883136 865600 208064",
        "ratio identities / direction tests 35612 810",
        "rank estimates / axis estimates 339971 679942",
    ]),
    "slope-simultaneous/check_all.py": ([], [
        "Lattice intersections by case 141 143 1 120",
        "small 187340 minimum margin 0/8",
        "between 5938 minimum margin 1/8",
        "alone 147 minimum margin 1/8",
        "short 2176 minimum margin 1/8",
        "intersection 2176 minimum margin 0/8",
        "one 782404 minimum margin 0/8",
        "two 167 minimum margin 0/8",
        "three-large 398 minimum margin 0/8",
        "three-small 235 minimum margin 0/8",
    ]),
    "slope-simultaneous/check_moduli.py": ([], [
        "Denominators 20736, sequential positions 1492992, nonzero determinants 1306368",
    ]),
    "slope-alias/check_aliases.py": ([], [
        "character tuples 49518 nonzero 49500 repeated 45712 nonunit 24010",
        "cyclic boxes 9720 multiple lifts 8388",
    ]),
    "slope-alias/check_balance.py": ([], [
        "averaged exponent tests 325515 tight 5 branches 316662 8002 851 0",
    ]),
    "slope-radial/check_radial.py": ([], [
        "character tuples 76660",
        "lift systems and phases 14840 248865",
        "transverse tests and occupied systems 254016 8790",
    ]),
    "slope-large/check_large.py": ([], [
        "prime-power lifts 7837, subtraction 4909, k>1 1517",
        "residual checks 26284, shared content 3881",
        "positive ray collisions 667279",
        "four fractions 22160, nondegenerate 10064",
    ]),
    "slope-palm/check_anchor.py": ([], [
        "Ordered ratio pairs 442940 zero sums 4038 sum groups 296194",
        "Lift terms 144600 survivors 119814 strict reductions 29010",
        "Distinct centers 350074 both gcds above one 38332",
    ]),
    "prime-grid-many/check_many.py": ([], [
        "Tables, rows and breakpoints 44 3157 111449",
        "Prime triples tested 52394",
        "Lower bound in millionths rounded down 751100",
    ]),
    "spectral-rows/check.py": ([], [
        "Box growth checks 584",
        "Rational projection checks 64000",
        "Branch counts 69825 with nonzero determinant 39984",
        "Formal prime-logarithm identities 2365",
        "Divisibility and exact gcd masks 51554",
        "Separated translated sum intervals 39",
        "Planar sumset comparisons 756",
    ]),
    "half-seven/check_half.py": ([], [
        "Prime 7, center 2. Verified 53760 monotonicity tests and 86016 inequalities.",
        "Prime 7, center 3. Verified 53760 monotonicity tests and 86016 inequalities.",
        "Prime 7, center 3. Verified 53760 monotonicity tests and 86016 inequalities.",
        "Prime 7, center 3. Verified 53760 monotonicity tests and 86016 inequalities.",
        "Obstruction rows 3 loss coefficients 3 -3",
    ]),
    "half-seven/check_prices.py": ([], [
        "Allocation rows 480 nodes 46 capacity checks 3864",
        "Maximum share 499/500",
        "Prime groups 18 minimum delivered / required 16681973170281250000/16610960848379505097",
        "One-step tag thresholds 581",
    ]),
    "tail-seven/check_tail.py": ([], [
        "Allocation rows 529 nodes 46 capacity checks 3864",
        "Maximum share 99/100",
        "Prime groups 18 minimum delivered / required 41876261793726690605000000/40790933261232478805379521",
        "One-step tag thresholds 586",
    ]),
    "prime-pair-grid/check_pair.py": ([], [
        "Prime pairs and distinct breakpoints 21 34008",
        "Minimum demand 5409374800157/7153632228600",
        "Largest tail bound in millionths, rounded up 918282",
    ]),
    "paired-peaks/check.py": ([], [
        "Squared-product identities 34596",
        "Energy comparisons 900",
        "Exact two-multiplier measures 9408",
        "Filled intervals 4017",
        "Short arcs under multiples 3810",
        "Coprime gcd identities 16129",
        "Three-multiplier identities 27000",
        "Exponent margins verified",
    ]),
    "filtered-triples/check_filter.py": ([], [
        "eighth centered polynomial, low to high: [0, 1, 119, 490, 105, 0, 0, 0, 0]",
        "tested 32768 prime-set triples, 4096 pass",
        "arithmetic triple, one to nine slots at first position: [1221, 11110, 90090, 641520, 3936240, 20291040, 84823200, 272764800, 618710400]",
    ]),
    "enlarged-radius/check_radius.py": ([], [
        "checked 7626 endpoint costs and 627874 two-time configurations",
        "radius factor 1 gives 309119/10000000 > 309/10000",
        "radius factor 1359/1250 gives 2678561/93750000000 > 7/250000",
    ]),
    "prime-window/check_operator.py": ([], [
        "Projections 25585, prime first powers 5157, higher powers 658",
        "Signed products 1728",
        "Central label triples per mode 6745, extra gcds 2801",
        "Exact third-coordinate progressions 303525",
    ]),
    "prime-window/check_prime.py": ([], [
        "Overlaps 32400, distinct assignments 21600",
        "Translations 1728, exponent tests 1200",
    ]),
    "prime-window/check_single.py": ([], [
        "Divisor assignments 134400, projected lifts 93297",
        "Exponent tests at lengths 2, 3 and above 3 199276 112584 55500",
    ]),
    "prime-window/check_winners.py": ([], [
        "Exact and excess marks 182 26",
        "Cells, triples, marked triples, cap tests, clipped cells 327 5192 228 262 0",
        "Label triples, positive-first determinants, marked overlaps 364 3133 83",
        "Exact and excess marks 231 31",
        "Cells, triples, marked triples, cap tests, clipped cells 513 1642 134 310 0",
        "Label triples, positive-first determinants, marked overlaps 364 934 52",
        "Exact and excess marks 223 20",
        "Cells, triples, marked triples, cap tests, clipped cells 341 51968 5374 312 14",
        "Label triples, positive-first determinants, marked overlaps 816 17170 1371",
    ]),
    "mixed-sparse/check_sparse.py": ([], [
        "Six-row margin 86947/81250000",
        "Forcing margin 61341/325000000",
        "Ranks 6 1 valuation 5",
        "Ranks 5 2 valuation 8",
        "Ranks 4 3 valuation 9",
    ]),
    "mixed-orders/check_mixed.py": ([], [
        "Commutator vectors 933",
        "Section slack floors 346 222 288",
        "Cutoff 13510477/5000000",
        "Short schedule margin 12421941467/2966330000000",
    ]),
    "central-unbounded/check_centers.py": ([], [
        "CRT families 119164 with disjoint witnesses 72368",
        "projected interval pairs 3750 wrapping 1870",
        "rare digit ranges 40200",
        "endpoint exponents 1020100 longest path 398",
        "determinant monomials 51125645317 minimum total order 2727506269692",
    ]),
    "central-unbounded/check_matrix.py": ([], [
        "rows 6 limiting ratio 66/23",
        "rows 7 limiting ratio 82418/29689",
        "path parameter tuples 44851 661",
        "normalized congruences 186316",
    ]),
    "prime-selection/check_selection.py": ([], [
        "Selection instances 77520",
        "One-sided polynomials 54",
        "Product cells 1980",
    ]),
    "prime-selection/check_threshold.py": ([], [
        "Prime block instances 30",
        "Threshold cells 123",
        "Earlier center witnesses 22566",
    ]),
    "wide-grids/check_grids.py": ([], [
        "CRT residue counts 20995",
        "Integral comparisons 15876",
        "Nonzero displacement bounds 98588",
        "Weighted quantile comparisons 2268",
    ]),
    "wide-grids/check_profiles.py": ([], [
        "Projected lists 216",
        "Dyadic weight layers 24153",
        "Low-frequency profile checks 431",
    ]),
    "defect-cutoff/check_clipping.py": ([], [
        "Avoidance and certificate pairs 35663",
        "Lists and moduli 116",
        "Projected centers 3846",
        "Rows longer than a period 109",
        "Endpoint and open-cell clipping identities 57414",
    ]),
    "defect-cutoff/check_moment.py": ([], [
        "binary functions 276 restrictions 44712 squared truncations 1380",
        "recurrences 48 prefixes 1762 terminal paths 1810",
    ]),
    "defect-cutoff/check_width.py": ([], [
        "alphabet 2 3 5 pairing entries 7200 projection entries 2700",
        "alphabet 2 2 2 3 pairing entries 9216 projection entries 1728",
        "term restrictions 22032 prefix decodings 26212",
        "width checks 100 exponent 589/500 margin 17/1500",
    ]),
    "center-frequency/check_frequency.py": ([], [
        "ordered pairs 2304",
        "local differences 8679",
        "prefixes 1005484",
    ]),
    "center-frequency/check_projection.py": ([], [
        "pairs and moduli 77760",
        "lists and moduli 240",
        "projected marks 4862",
        "support caps 3066",
        "rows longer than a period 112",
        "open-cell and endpoint comparisons 92160",
    ]),
    "four-thirds/check_exponents.py": ([], [
        "Affine certificates 7, coefficient tests 49",
    ]),
    "four-thirds/check_families.py": ([], [
        "Length tests 71961 rank one 44008 rank two allowed 4868",
        "Weighted graphs 24 cells 33438 edges 779450 selected bands 881",
    ]),
    "four-thirds/check_raw.py": ([], [
        "Moduli 35, pieces 717, phase sums 7459, permutations 47137",
    ]),
    "below-four/check_finite.py": ([], [
        "Overlap tests 322 ordered near pairs 12432",
        "Exponent tests 58905 endpoint equalities 33",
    ]),
    "below-four/check_overlap.py": ([], [
        "Band pairs 33856 cell incidences 7007236 unequal offsets 4378780",
        "Length tests for j=2, j=3 and j>=4 171978 111929 49218",
        "Weighted exponents with b<=c and b>c 13628 377",
    ]),
    "xi/check_xi.py": ([], [
        "primitive forms 34440 prefixes 378840",
        "anchor pairs with completion sets 16369 numerator tests 2047945",
        "vector equations 37660 reduced pairs 112980",
        "marked groups 354 numerator pairs 22750",
    ]),
    "sparse-paths/check_paths.py": ([], [
        "Length tests at w=0, j=2, j=3 and j>=4 10725 171978 111929 38493",
        "Longest choice 51",
        "Perturbed endpoint pairs 6223 denominator tests 37338",
    ]),
    "sparse-paths/check_sparse.py": ([], [
        "Reduced-fraction overlap tests 15680 close ordered pairs 289694",
        "Conductor projection tests 252 strict norm bounds 243",
        "Multiplier restriction tests 11430 conductor lifts 3063",
    ]),
    "energy-height/check_six.py": ([], [
        "Exact triple moments 240 positive 77",
        "Slope and approximation tests 596",
        "Length choices for two, three and longer paths 171978 111929 38493",
        "Mixed interpolation tests 51840",
    ]),
    "squarefree-repair/check_factors.py": ([], [
        "Local density tests including higher prime powers 219",
        "Complete first-coordinate progressions and nonzero-height prefixes 1244",
        "Finite event atoms after paired exclusions 49741",
        "Alternating inclusion-exclusion bounds 900",
    ]),
    "seven-quarter/check_four.py": ([], [
        "Four-class sets verified 15",
        "Prime 7, center 2. Verified 53760 monotonicity tests and 86016 inequalities.",
        "Prime 7, center 3. Verified 53760 monotonicity tests and 86016 inequalities.",
        "Prime 7, center 3. Verified 53760 monotonicity tests and 86016 inequalities.",
    ]),
    "seven-quarter/check_seven.py": ([], [
        "Seven-direction base cases checked 5740",
        "Mass 1/4",
        "Prime 7, center 3. Verified 53760 monotonicity tests and 86016 inequalities.",
        "Mass 87746993/351622082",
        "Prime 7, center 3. Verified 53760 monotonicity tests and 86016 inequalities.",
        "Mass 73585282123/323585282123",
        "Prime 7, center 4. Verified 53760 monotonicity tests and 86016 inequalities.",
    ]),
    "cusp-extra/check_dual.py": ([], [
        "Transverse residues 463695",
        "Finite Mobius sieves 1652",
        "Primal and dual pairings 98000",
        "Speed band selections 24570",
    ]),
    "moving-prices/check_moving.py": ([], [
        "18 groups, 106 nodes, 14 earlier primes",
        "All natural-edge bounds passed at slope 349/1000",
    ]),
    "divisor-repair/check_divisor.py": ([], [
        "Relative primitive lift bounds 8624",
        "Determinant counts and nonempty common rays 3780 116",
        "Unit patterns after exclusions 8",
        "Geometric charges and maximal-average tests 1024 32",
        "Bounded multiples and repeated blocks 24576 2276",
    ]),
    "parity-grid/check_angles.cpp": ([], [
        "203 tests, 21963 cells, 1517 positive leaves, integral <= 4399905 / 10000000000, margin >= 1806 / 1000000",
        "191 tests, 13845 cells, 495 positive leaves, integral <= 1142539 / 10000000000, margin >= 6188 / 1000000",
        "131 tests, 18079 cells, 546 positive leaves, integral <= 911099 / 10000000000, margin >= 1699 / 1000000",
    ]),
    "integral-covers/check_local.py": ([], [
        "6208 split and 8736 inert tests, 452 failures of a unit test",
        "16 instances requiring cross coefficients",
        "5101 admissible parameters in a nonprincipal ideal",
    ]),
    "integral-covers/check_pencils.py": ([], [
        "4221 coefficient evaluations, scale 25, 201 integral fibers",
    ]),
    "integral-covers/check_progressions.py": ([], [
        "25814 systems, 14970 progressions, 23273 admissible residues",
        "69 distinct split-prime ratios",
    ]),
    "surface-lifts/check_parameters.py": ([], [
        "degree 1 orders 24 surface rank 4 full rank 4",
        "degree 2 orders 24 surface rank 9 full rank 10",
        "degree 3 orders 24 surface rank 16 full rank 20",
        "degree 4 orders 24 surface rank 25 full rank 35",
        "degree 1 orders 24 graph rank 8 free rank 8",
        "degree 2 orders 24 graph rank 19 free rank 20",
        "degree 3 orders 24 graph rank 36 free rank 40",
    ]),
    "surface-lifts/check_surface_blocks.py": ([], [
        "four-slot generator minors 9240",
        "dual integrality tests 814",
        "pole-intersection matrices 40",
        "ordinary-pair ranks [12, 24, 40, 60, 84, 112, 144]",
    ]),
    "surface-lifts/check_surface_gain.py": ([], [
        "positive squares (x,y,z) [(1, 1, 1), (1, 1, 2), (1, 2, 2)]",
        "ruling (a,y,q) [(1, 1, 1), (1, 1, 2), (2, 1, 1), (1, 1, 3), (3, 1, 1), (1, 2, 1), (1, 2, 2), (2, 2, 1), (1, 3, 1), (1, 3, 2), (2, 3, 1), (1, 4, 1), (1, 5, 1)]",
        "D=8 average cost 1929/1024",
        "D=8 squared margin 65063/9437184",
        "D=8 rational gain at half 23/12",
        "local-order comparisons 552",
    ]),
    "surface-lifts/check_tensor_line.py": ([], [
        "quadratic interpolation 17296",
        "content and Cramer divisions 2304 242272",
        "parallel residue tests 34048",
    ]),
    "height-five/check_groups.py": ([], [
        "28 smooth multipliers, 681 open cells",
        "cost 86310817/240786000 > 179/500",
    ]),
    "height-five/check_prices.py": ([], [
        "prices {'a': 625, 'c': 7, 'd': 5658, 'f': 73, 'h': 209, 'l': 179, 'p': 19, 'r': 3, 't': 25, 'u': 55, 'xl': 165, 'xt': 35, 'xu': 63}",
        "height 5, bins per unit 144, classes 24",
        "demand >= 108526406/1000000",
        "excess < 40401/1000000",
        "conditional lower bound >= 75337504/100000000",
        "target 94/125",
    ]),
    "boundary-drift/check_aperture.py": ([], [
        "106 angular profiles and 3544577 linear events passed",
        "Low-half coefficient at most 600723 per billion",
    ]),
    "boundary-drift/check_drift.py": ([], [
        "Euler products, large moduli and drift constants passed",
        "All moduli below 131072 passed, 3277 by direct residue summation",
        "Both final vertices passed",
    ]),
    "above-four-half/check_45.py": ([], [
        "prices {'d': 1937, 'f': 91, 'h': 190, 'l': 235, 'p': 14, 'r': 3, 't': 25, 'u': 82}",
        "height 9/2, bins per unit 188, classes 12",
        "demand >= 141496371/1000000",
        "excess < 86185/1000000",
        "conditional lower bound >= 75218184/100000000",
        "target 94/125",
    ]),
    "above-four-half/check_45groups.py": ([], [
        "29 smooth multipliers, 756 open cells",
        "cost 735334211/1991578050 > 369/1000",
        "20 smooth multipliers, 19 open cells",
        "cost 3935/7776 > 1/2",
    ]),
    "cusp-pairs/check_cusp.py": ([], [
        "Inverse lifts and lifts with a common prime 36540 1332",
        "Shear integrals 54",
        "Extended residue vectors 97552",
        "Signed cancellation tests 765",
    ]),
    "cluster-pairs/check_cluster.py": ([], [
        "Eligible translations and sharp bounds 14138 70",
        "Primitive line translations 80064",
        "Stopping residues and lifted images 44100 35784",
        "Grid endpoints 22248",
    ]),
    "shell-repair/check_cells.py": ([], [
        "Cell choices and interval cost sums 327680 4094",
        "Active column contraction ranges 18366",
    ]),
    "shell-repair/check_differences.py": ([], [
        "Blocks and weighted correlations 3600 12171",
    ]),
    "remote-repair/check_remote.py": ([], [
        "Content sums 2048",
        "Primitive kernels, residue lifts and divisor thresholds 4632 5525 14894",
        "Short-vector packing tests 1265",
        "First forced prefixes 32767",
    ]),
    "count-five/check_counts.py": ([], [
        "Width comparisons and cubic identity passed",
        "Four count bounds and both strict stability margins passed",
    ]),
    "many-resonances/check_groups.py": ([], [
        "0 1/2 minimum 4329749/196608000 leaves 116 depth 19 [('C3', 45), ('C4', 2), ('C6', 2), ('G2', 14), ('G3', 53)]",
        "1/2 4/5 minimum 35245271/1600000000 leaves 191 depth 18 [('C3', 62), ('C4', 21), ('C5', 8), ('C6', 2), ('G2', 22), ('G3', 76)]",
    ]),
    "two-layers/check_layers.py": ([], [
        "67,218 weighted matrices, 7,753 with zero degree deficit, 38,478 full",
        "4,608 shift comparisons",
        "125,000 order products, 625,000 step comparisons, 3,607 gcd changes",
    ]),
    "two-resonances/check_resonance.py": ([], [
        "Matches and zero summands 137194 26784",
        "Rank two, lines and narrow rank two 2480 2135 1221",
        "Scale changes 75504",
        "Partitions and exterior credits 26730 9484",
    ]),
    "three-credit/check_credit.py": ([], [
        "mask, modulus and cutoff cases 209970",
        "positive error coefficients 8258",
        "split elections 46656 with increased cost 26528",
    ]),
    "three-half/check_pressure.py": ([], [
        "ratio coefficients 36 minimum 101916/125",
        "nodes 1716 coefficients per form 792",
        "rays 18 cones 26",
        "subset (1, 2, 3) cones 1",
        "subset (1, 2) cones 23",
        "subset (1, 3) cones 2",
    ]),
    "three-directions/check_bounds.py": ([], [
        "Endpoint comparisons passed",
        "Scalar identities 3240",
        "Surplus laws 1820",
        "Subgrid comparisons 10092",
        "Retained factorial moments 1023",
    ]),
    "small-charge/check_competition.py": ([], [
        "event systems 8069 partitions 115390",
        "center systems 20865 center cases with multiple competitors 31407",
    ]),
    "height-overlap/check_projection.py": ([], [
        "217 systems, 1,012 divisor projections",
        "213 positive overlaps, 69 with additional exterior speeds",
    ]),
    "height-credit/check_credit.py": ([], [
        "2,088 strips, 146,033 vectors, 130,262 off the shortest line",
        "507 divisibility products, 261,274 lattice pairs",
        "864 elections, 1,974,384 centers, 3,942 added speeds",
        "newly charged centers by case 4720 922 42",
    ]),
    "retained-returns/check_credit.py": ([], [
        "credit tests 3072",
        "prime powers 132",
        "projected deletions 8208",
    ]),
    "retained-returns/check_masks.py": ([], [
        "covariances 23308",
        "lift comparisons 232752",
        "positive excesses 626",
        "projected centers 138339",
        "shared lift tests 23500",
    ]),
    "retained-returns/check_replacements.py": ([], [
        "conditional variances 44520",
        "coordinate replacements 980",
        "digit witnesses 88044",
        "joint witnesses 5552",
    ]),
    "fixed-tests/check_strips.py": ([], [
        "projected center classes 68955",
        "common denominator scalings 64896",
        "changing-step Cauchy bounds 144",
    ]),
    "grid-uniformity/check_uniform.py": ([], [
        "cube subgroup comparisons 324",
        "cyclic progressions 314720",
        "finite differences 9200",
        "translated subgroup bounds 23040",
        "specialized numerator masks 239908",
        "column identities 2700",
    ]),
    "half-interval/check_boundary.py": ([], [
        "6492 lifts with both coordinates units passed",
        "1600 dilated row estimates passed",
        "36848 complete periods and 56400 reciprocal weights passed",
        "61200 angular crossing comparisons passed",
    ]),
    "half-interval/check_direct.py": ([], [
        "68 dyadic comparisons passed",
        "512 prime subsets, both probability bounds and final inequality passed",
        "338350 residue counts passed",
    ]),
    "moment-repair/check_moment.py": ([], [
        "Frame changes 15200 boundary exclusions 664",
        "Residue projections 1104",
        "Coefficient support bounds 2560",
        "Reciprocal divisor bounds 25281",
    ]),
    "moment-repair/check_weighted.py": ([], [
        "990 Farey frames, 11652 primitive hits, 33484 determinant gaps",
        "7491 small and 2093757 large multiplier bounds",
    ]),
    "irrational-diagonal/check_strip.py": ([], [
        "Prime-power cells 1750",
        "Strip and shifted-selector tests 140800",
        "Inverse-lift sets 4548",
        "Real-time identities 55713",
    ]),
    "wider-grid/check_divisor_pressure.py": ([], [
        "29 smooth multipliers, 437 open cells",
        "cost 3833/9450 > 2/5",
    ]),
    "wider-grid/check_fourheight.py": ([], [
        "2299 diagonal rows, 103 horizontal rows",
        "height 4, bins per unit 188, classes 12",
        "demand >= 143607355/1000000",
        "excess < 57596/1000000",
        "conditional lower bound >= 76356254/100000000",
        "target 19/25",
    ]),
    "primitive-removal/check_faces.py": ([], [
        "Conditional prefix laws and partitions 1020",
        "Lifts of primitive boundary points 77113",
        "Prime residue translations 208",
    ]),
    "primitive-removal/check_repair.py": ([], [
        "Farey samples, equality points with multiplicity, opposite contacts 14132 7392 296",
    ]),
    "rational-boxes/check_boxes.py": ([], [
        "Symmetric windows 20000",
        "Mixed congruence probabilities 52444",
        "Target exclusions 3360",
    ]),
    "short-grid/check_short.py": ([], [
        "Local residue densities 293",
        "Tilted congruence classes 374",
        "Determinant intervals 39000",
    ]),
    "grid-bessel/check_bessel.py": ([], [
        "Packing comparison gap 642701115992546188843/117187500000000000000000000",
        "Packing comparison gap 1119205227465043/3000000000000000000",
        "Packing comparison gap 126500299974877928269439/993750000000000000000000000",
        "Height comparison gap 45059/5618000000",
        "Two-length endpoint states 243",
    ]),
    "shifted-diagonal/check_shifted.py": ([], [
        "High-prime cells 9384",
        "Low-prime cells 343312",
        "Local sums 50",
        "Time identities 138000",
        "Common divisors 46000",
        "Residue weights 42000",
    ]),
    "independent-strips/check_flats.py": ([], [
        "20,384 products, 16,777 chains, 34,592 enlargements, maximum 3",
    ]),
    "independent-strips/check_powers.py": ([], [
        "18,370 powers, 4,566 vanishing products, 21,523 independent images, 323 tests beyond ordinary derivatives",
        "1,687,681 tables with combined loads below q, 189,996 attained positive ranks, 19,392 covers",
    ]),
    "independent-strips/check_strips.py": ([], [
        "34,889 powers, 20,625 vanishing products, 25,038 independent images checked",
        "1,123,648 strip systems, 17,837 proper covers, 5,475 sharp thresholds",
    ]),
    "scalar-frames/check_staircase.py": ([], [
        "394 row laws, 3620 local density bounds, 22806 conditional laws",
    ]),
    "scalar-frames/check_three_lines.py": ([], [
        "s=1/4, maximum on 200 cells 11/6, tail bound 25203/15920",
        "s=1/2, maximum on 200 cells 1, tail bound 263/264",
        "s=3/4, maximum on 200 cells 5/6, tail bound 11553/22064",
    ]),
    "rough-grid/check_prices.py": ([], [
        "1736 intervals, lower 99999, upper 86126",
        "78 price lists verified in 35333223 search nodes",
        "Both low-range bounds and the strict final inequality passed",
    ]),
    "scalar-three/check_prices.py": ([], [
        "805 intervals, lower 99998, upper 86155",
        "66 price lists verified in 29125746 search nodes",
        "Both low-range bounds and the strict final inequality passed",
    ]),
    "one-point-grid/check_weights.py": ([], [
        "8 tests, tail bound 797161/860160",
        "score 5191/6720, excess integral 1616677/172972800, difference 131999663/172972800",
        "lower bound 245513063/324324000 > 0.7569",
    ]),
    "diagonal-frames/check_profiles.py": ([], [
        "p=2 bins=71 scale=1 cuts=1263 demand=0.801056921 max=1.000000000 tail=0.915021442 excess=0.000000000 lower=0.801056921",
        "p=3 bins=36 scale=1 cuts=5534 demand=0.808843799 max=0.997500000 tail=0.913990192 excess=0.000000000 lower=0.808843799",
        "p=5 bins=34 scale=1 cuts=6161 demand=0.827930455 max=1.000000000 tail=0.920136980 excess=0.000000000 lower=0.827930455",
        "p=7 bins=13 scale=1 cuts=2572 demand=0.811240551 max=0.997500000 tail=0.888228781 excess=0.000000000 lower=0.811240551",
        "p=0 bins=26 scale=10/11 cuts=9100 demand=0.892287410 max=1.000000000 tail=0.963735513 excess=0.000000000 lower=0.811170373",
        "p=0 bins=26 scale=1 cuts=12100 demand=0.926486396 max=1.204000000 tail=0.994148535 excess=0.014274817 lower=0.912211579",
        "pair test demand=0.841257098 tail=0.955832626",
        "Q=6 lower=0.775379936",
        "Q=10 lower=0.776217161",
        "Q=14 lower=0.779132442",
        "Q=22 lower=0.778866159",
        "Q=26 lower=0.778304095",
        "Q=34 lower=0.781424182",
        "Q=38 lower=0.786009670",
        "Q=46 lower=0.791597980",
        "Q=58 lower=0.795701415",
        "Q=15 lower=0.774668117",
        "Q=21 lower=0.775661984",
        "Q=33 lower=0.777148882",
        "Q=39 lower=0.778057385",
        "Q=51 lower=0.781769956",
        "Q=57 lower=0.787339064",
        "Q=69 lower=0.794326493",
        "Q=87 lower=0.799661059",
        "Q=35 lower=0.775001484",
        "Q=55 lower=0.776639732",
        "Q=65 lower=0.777146948",
        "Q=85 lower=0.782882040",
        "Q=95 lower=0.789112126",
        "Q=115 lower=0.796907150",
        "Q=145 lower=0.803205339",
        "Q=77 lower=0.777425895",
        "Q=91 lower=0.778787624",
        "Q=119 lower=0.785252647",
        "Q=133 lower=0.791561148",
        "Q=161 lower=0.799665101",
        "Q=203 lower=0.806282148",
        "Q=143 lower=0.780509148",
        "Q=187 lower=0.787089673",
        "Q=209 lower=0.793806835",
        "Q=253 lower=0.802119513",
        "Q=319 lower=0.808338030",
        "Q=221 lower=0.787959233",
        "Q=247 lower=0.794274453",
        "Q=299 lower=0.802276087",
        "Q=377 lower=0.808697965",
        "Q=323 lower=0.799287298",
        "Q=391 lower=0.807254898",
        "Q=493 lower=0.813084198",
        "Q=437 lower=0.812075038",
        "Q=551 lower=0.818850697",
        "Q=667 lower=0.825722463",
    ]),
    "diagonal-frames/check_transversal.py": ([], [
        "Uniform gcd classes: 39,360 laws on 10,972,800 outcomes",
        "Windows: 43,500 positive-only, 120,000 signed bounds",
    ]),
    "affine-reduction/check_reduction.py": ([], [
        "10725 transverse pairs after substitution",
        "360 exact section integrals, 47 equalities in the width bound",
        "1143 elections at three radii",
        "f(0.482001) > 0.24175, coverage cut 1/2 - 2.5e-13",
        "0.482000 < 1 - y_* < 0.482001",
    ]),
    "grid-simplification/check_farey.py": ([], [
        "66 parameter pairs, 2,244 Farey intervals, 8,200 cells",
        "30,386 hits, 19,404 candidate lines, 163,848 selections",
    ]),
    "ray-antichain/check_linear.py": ([], [
        "20,095 lists, 56,320 proposals, 242,877 independent selections",
        "670,710 prefixes with all old hits removed",
        "256 families, 6,561 cut choices, 20 antichains",
    ]),
    "ray-antichain/check_patterns.py": ([], [
        "65,535 families, 4,177,920 edits, 4,836,608 guaranteed hits",
        "124 root indices, 2,356 positions, 72,562 vertical comparisons",
    ]),
    "dilation-events/check_records.py": ([], [
        "32,916 label tests, 768 switches, 36 repeated primes",
        "1,023 exact Bessel bounds",
        "31,232 thinned elections",
        "1,785 line-pattern comparisons",
    ]),
    "plane-products/check_formal.py": ([], [
        "Prime, special height, terms in addition and prime series 2 2 11 5",
        "Prime, special height, terms in addition and prime series 2 3 37 9",
        "Prime, special height, terms in addition and prime series 2 4 137 17",
        "Prime, special height, terms in addition and prime series 3 2 28 6",
        "Prime, special height, terms in addition and prime series 3 3 202 15",
        "Prime, special height, terms in addition and prime series 5 2 108 8",
    ]),
    "plane-products/check_local.py": ([], [
        "Local products checked 1615",
        "Grid comparisons, including repeated reduced forms 1152 885",
    ]),
    "plane-products/check_products.py": ([], [
        "Homogeneous products, equalities 6565 3116",
        "Weighted products, cells, noncyclic rank comparisons 320 200480 120",
        "Sharp examples, cells 74 60813",
    ]),
    "template-stability/check_spacing.py": ([], [
        "Minimum products verified 79990, prime pairs 859386",
        "Smaller minimum by a factor of five at [(26, 2), (27, 2)]",
    ]),
    "template-stability/check_template.py": ([], [
        "Examples with the square bound 180, exact covers 12",
        "Disjoint windows 16870, exclusions of later insertions 22479",
        "Nonzero costs for rational insertions 24684",
        "Prime product interpolations 27",
    ]),
    "line-blocking/check_blocking.py": ([], [
        "plane 3 directions 2 families 49 covers 0 min None",
        "plane 5 directions 2 families 961 covers 0 min None",
        "plane 5 directions 3 families 29791 covers 1725 min 9",
        "plane 5 directions 4 families 923521 covers 212450 min 8",
        "fiber 3 shifts 2187 plane samples 324 pairs 54",
        "fiber 5 shifts 78125 plane samples 2500 pairs 500",
        "fiber 7 shifts 823543 plane samples 9604 pairs 2058",
    ]),
    "averaged-shifts/check_averages.py": ([], [
        "coefficient ranks 200 one omitted variable 4542 higher multiplicity 6822",
        "window substitutions 12745 reverse 504 intersection bounds 7776",
        "ordered sample tests 26112 collisions 2560 moving end tests 131200",
    ]),
    "colored-factors/check_factors.py": ([], [
        "scaled shears 15750",
        "conditional row cuts 150",
        "retained targets 19800",
        "prime exchanges 62544",
    ]),
    "mixed-shifts/check_shifts.py": ([], [
        "Level transports, offset changes 13125 14100",
        "Vertical readings 40176",
        "Line and frequency pairs, character values, CRT tables 4913 140884 256",
        "Phase class pairs 6400",
    ]),
    "grid-companions/check_relative.py": ([], [
        "Primitive classes, offset tilings, reconstructions 2808 5616 345384",
        "Prime lift multiplicities 130530",
    ]),
    "relative-lattices/check_relative.py": ([], [
        "Projected center orbits 2499",
        "Shrinking vector shift tests 10368",
        "Lost winners under vertical congruences 20169",
        "Election tests 85680",
        "Simultaneous losses 6975",
    ]),
    "grid-span/check_anchor.py": ([], [
        "Span and endpoint cases [('anchor in gap', 9744), ('distant end', 21784), ('slow pair', 4128), ('slow-fast pair', 49616), ('within displacement', 20048)]",
        "Terminal cancellations 1320",
        "Reference displacement laws 108",
    ]),
    "grid-span/check_excess.py": ([], [
        "Cell pairs 25488",
        "Clipping integrals 8064",
        "Mass comparisons 8256",
    ]),
    "grid-remainder/check_remainder.py": ([], [
        "Shared centers 48525",
        "Prime multiplicities and retention 262500",
        "Phase pairs 2304 exceptional ratios 16",
        "Time cells 3276 weighted comparisons 2610",
    ]),
    "grid-independence/check_core.py": ([], [
        "Phase separation counts 6600",
        "Translated phase counts 1620",
        "Conditional projections 36 ordered pairs 1232928",
    ]),
    "grid-independence/check_shifts.py": ([], [
        "Frame lift comparisons 10908",
        "Raw repetitions, unit directions and parallel pairs 6660 14454 91109",
        "Prime orientation comparisons 42",
        "Information comparisons 45",
    ]),
    "popular-shifts/check_ballot.py": ([], [
        "Direct jet and filtration counts 62",
        "j 5 n 377601942113 W 182064495171185 w0 57470226706112 w1 35422680149043 clip 43328403042169 pilot 23038690721046 tests 14",
        "j 6 n 22816620040760 W 10650681796632527 w0 2701746150643142 w1 1737600075939831 clip 1885980939762957 pilot 1043215183311300 tests 14",
        "j 7 n 1935610585712 W 350853443423644 w0 77686340906723 w1 49516777854365 clip 46482925895431 pilot 25841145461230 tests 14",
        "j 8 n 21866077926 W 1498402555934 w0 291574552038 w1 185230122484 clip 148351071231 pilot 81423020700 tests 14",
        "Ten fixed 0 4999/5000",
        "Ten fixed 273/8000 38627/40000",
        "Eight fixed 273/8000 35897/40000",
        "Eight fixed 13/250 8867/10000",
        "Progression 0 4999/5000",
        "Progression 7/40 9473/10000",
    ]),
    "popular-shifts/check_clip.cpp": ([], [
        "Direct word comparisons 124",
        "j 5 D 220 E 462 M 692 h 372 count 377601942113 max 43328403042169 word 12",
        "j 6 D 180 E 348 M 640 h 378 count 22816620040760 max 1885980939762957 word 28",
        "j 7 D 60 E 114 M 242 h 150 count 1935610585712 max 46482925895431 word 60",
        "j 8 D 20 E 38 M 89 h 57 count 21866077926 max 148351071231 word 124",
    ]),
    "grid-lines/check_extended.py": ([], [
        "One line, first patch, second patch 520 120 80",
        "Disjoint primary images 30344",
        "Local coupling entries 4723",
        "Indicator patterns and probability vectors 6561 1127",
    ]),
    "grid-lines/check_independence.py": ([], [
        "Frames modulo 30 17280 joint cells 1152",
        "Unit anchor pairs 131728 admitted lifts 11552 two-prime bounds 96",
        "Distinct-shift determinants 38568",
    ]),
    "grid-lines/check_packing.py": ([], [
        "One-line patches 840 total hits 2040",
        "Image test at 210 distinct indices 373",
        "Image test at 840 distinct indices 1493",
        "Image test at 5250 distinct indices 9333",
        "Bonferroni tests 1222",
    ]),
    "grid-lines/check_wider.py": ([], [
        "Patches by line count 832 242 330",
        "Three local marginals tested on entries 4714",
        "Compact overlap cells 6",
        "Sorted probability triples 2282 miss bound 103/19773",
    ]),
    "uniform-covers/check_degrees.py": ([], [
        "d=2: 10 mixed-order classes before filtering, 63 good classes, 75 determinants divisible by p^15 (75 nonzero)",
        "d=3: 56 mixed-order classes before filtering, 649 good classes, 1045 determinants divisible by p^20 (1022 nonzero)",
    ]),
    "uniform-covers/check_fields.py": ([], [
        "degree 2: 16 rational entries with norm test, 8 nonzero, 4 reconstructed",
        "degree 3: 216 rational entries with norm test, 72 nonzero, 8 reconstructed",
        "degree 4: 4096 rational entries with norm test, 1024 nonzero, 16 reconstructed",
    ]),
    "field-lifts/check_powers.py": ([], [
        "mod 8: 37 subgroups, 427 orbits, 1708 projections",
        "mod 16: 83 subgroups, 2219 orbits, 11095 projections",
    ]),
    "marker-lifts/check_curve.py": ([], [
        "4382 shortest vectors including 850 with nontrivial content",
        "186 curve determinants including 171 with double roots",
    ]),
    "marker-lifts/check_descent.py": ([], [
        "33501 determinant tests including 33442 nonzero determinants",
        "10920 contractions and 2106 mixed coefficients",
    ]),
    "marker-lifts/check_sample.py": ([], [
        "5071 rank-two lattice cases",
        "3004 lines with different primes and 128 using only shared primes",
        "Full rank for six monomials, modulus and multiplier",
        "[(4096, 83), (4429, 163), (5005, 103), (5476, 89), (6027, 107), (6163, 193), (7776, 89)]",
    ]),
    "common-residues/check_hits.py": ([], [
        "speeds 300",
        "shortest relations 250",
        "distinct opposite completions 750",
        "interval by speed tests 75000",
    ]),
    "common-residues/check_paths.py": ([], [
        "paths 986 projections 1291 congruence tests 3465",
        "four-point configurations 50140 noncoprime first multipliers 18343",
    ]),
    "common-residues/check_twist.py": ([], [
        "moduli 41 products 9264152 fiber bounds 3049787",
    ]),
    "weighted-returns/check_credit.py": ([], [
        "1024 charges and 224 prime-power bounds",
        "65536 restrictions including 12832 strict charge increases",
    ]),
    "weighted-returns/check_cut.py": ([], [
        "lists 852",
        "centers 67546",
        "strip 2995",
        "small ratio 2405",
        "large gcd 136",
        "box 9348",
        "lift 15891",
    ]),
    "weighted-returns/check_towers.py": ([], [
        "30743 centers and 38083 congruence unions",
        "30693 centers and 37881 congruence unions",
        "30681 centers and 37483 congruence unions",
        "30378 centers and 36896 congruence unions",
        "400 finite tower systems",
    ]),
    "projection-cuts/check_cuts.py": ([], [
        "projected center and speed band tests 11372",
        "conditional products and divisor identities 10557 3564",
        "prime products, patterns and lift tests 10 17 142766",
        "pairs of hyperplanes 1323",
    ]),
    "projection-cuts/check_projection_sharp.py": ([], [
        "smoothing tests 12636",
        "displacement residues 135016",
        "periodized joint moments 19600",
        "single row variance bounds 140",
    ]),
    "projection-cuts/check_window.py": ([], [
        "324 prime deletions across 232380 residues",
        "154080 residues in gcd moments",
        "946104 projected centers, 752453 in restricted windows",
    ]),
    "entropy-slopes/check_entropy.py": ([], [
        "conditional laws 1287 tilted inequalities 10296",
        "chain decompositions 27 conditional tables 1076",
    ]),
    "entropy-slopes/check_model.py": ([], [
        "generator cases 456 distinct-color walks 9180",
        "modular Fourier identities 207",
        "ball labels 313 exact edge lifts 5531",
    ]),
    "pair-graded/check_steps.py": ([], [
        "Local prime exponents 63",
        "Exchange comparisons 17667, fresh counts 108",
        "Global step pairs 237, denominator residues 7095390",
    ]),
    "random-pairs/check_counts.py": ([], [
        "Energy identities 4 joint moments 156 overlaps 24892",
        "Weighted rotation tests 25920 cutoffs 129600",
        "Cluster and gap tests 16289",
    ]),
    "pair-counterexample/check_blocks.py": ([], [
        "Gram tests 400 step pairs over 30030 residues",
        "energies 23 lengths",
        "arc family 55 denominators 2838 distinct of 5928 marks",
    ]),
    "pair-counterexample/check_counts.py": ([], [
        "recurrence grids 25",
        "rotation tests 130272 complete blocks 390240 prefixes",
    ]),
    "cube-charts/check_descent.py": ([], [
        "Taylor identities 2, commutator tests 2401",
        "Cross-ratio derivatives 8750",
        "Nonzero sampled triples 3972, alternating cubes 30230",
        "Denominator divisibilities 13844, parameter pair gcds 38712",
    ]),
    "pair-concentration/check_arcs.py": ([], [
        "arcs 76176 center pairs 5290 grid and overlap tests",
    ]),
    "pair-concentration/check_local.py": ([], [
        "slope tests 502 sets 10950 slopes 46461 pairs",
        "moment tests 28683 tuples 500 products",
    ]),
    "pair-concentration/check_progressions.py": ([], [
        "paired boxes 50 alignments 4706 residues 22347",
    ]),
    "speed-scales/check_average.py": ([], [
        "Checked 5988 averaged overlaps and 324 periodic grid bounds.",
    ]),
    "speed-scales/check_shears.py": ([], [
        "Checked 15 kernel dimensions from 1332 polynomial products.",
        "Checked 400 diagonal limits at finite parameters and 1818 return bounds.",
    ]),
    "positive-grid/check_common.py": ([], [
        "10 boxes, 256 selectors, 1459 profile rectangles",
        "372 integer tests per selector, 600 global controls",
        "minimum global control 1887852583193/6400000000000000",
    ]),
    "positive-grid/check_entropy.py": ([], [
        "Entropy splits 3002 rare violations 37",
        "Divisibility tables 53129 pairwise independent 678 with shared probability in (0,1) 8",
        "Prefix and record transitions 25920",
        "Prime-power box tests 3360 crossing heights 347648",
        "Distinct-center subgrid and projection tests 4356",
    ]),
    "positive-grid/check_volume.py": ([], [
        "Primitive speed triples 235 determinant vectors 2593",
        "Divisor enlargements 69120",
        "Coefficient lattices by rank 6184 6452 2064 residue progressions 4188",
    ]),
    "projected-hits/check_projection.py": ([], [
        "Projected numerator classes 142527",
        "Projected centers after election 143777",
    ]),
    "return-pairs/check_integer.cpp": ([], [
        "boxes 319",
        "selectors 16741",
        "endpoint differences 11242517",
        "local differences 34268827",
    ]),
    "return-pairs/check_profiles.cpp": ([], ["319 boxes, 16741 local selectors,"]),
    "return-pairs/check_global.py": ([], [
        "Global price boxes 319 positive subboxes 319",
        "Minimum certified margin rounded down in units of 10^-10 899851",
        "Covered parameter cells 443",
    ]),
    "ordered-slots/check_bounds.py": ([], [
        "Sparse rectangle and divisor margins verified",
        "Short schedule margin 12421941467/2966330000000",
        "Maximum 1-alpha 477/1510477",
        "Ten-slot nonlinear threshold 252009008600557/93068558000000",
        "Six rows margin 56505387907/37761925000000",
        "Forced incidences margin 9904724553/4720240625000",
        "Weighted cutoff 1351/500",
    ]),
    "ordered-slots/check_volume.py": ([], [
        "7 slots, prefix 0 bound 7599907/2581143",
        "7 slots, prefix 1 bound 6526854887/2201026803",
        "7 slots, prefix 2 bound 14353863133271199727885969/4828056173972360703053301",
        "8 slots, prefix 0 bound 666029/237585",
        "8 slots, prefix 1 bound 943728569/335542461",
        "8 slots, prefix 2 bound 294193472153/104375435037",
        "8 slots, prefix 3 bound 110866429489909427238253069/39313308474966661752029601",
        "10 slots, prefix 0 bound 2543057271/939397436",
        "10 slots, prefix 1 bound 274044054673496313/101013766496665028",
        "10 slots, prefix 2 bound 965327013374451964641/355376425413488695396",
        "10 slots, prefix 3 bound 53580417393328932187148849650268611386452127/19717626336238885953400133997576818849587612",
    ]),
    "valuation-profiles/check_affine_cells.py": ([], [
        "eligibility comparisons 37080",
        "retained winner comparisons 10218",
        "untested smaller winners 144",
        "moving-shift lifts 10368",
        "column lift fractions 84000",
        "joint discrepancy variances 100",
    ]),
    "valuation-profiles/check_profiles.py": ([], [
        "pulled-center tests 6288",
        "nonempty low-valuation orbits 5294",
        "ordered threshold partitions 1600",
        "projection cuts and component variances 256",
    ]),
    "sparse-height/check_bounds.py": ([], [
        "Ten-position nonlinear threshold 2520077756038971/930685580000000",
        "Growing degree margin 43558553498233137400648693/1135677012988071996649481250000",
        "Final margin 585123960850449522749722301/567838506494035998324740625000",
        "Weighted cutoff 135137/50000",
    ]),
    "sparse-height/check_modules.py": ([], [
        "Module covers 2592",
        "Leave-one-out tests 60",
        "Congruence checks 25284",
    ]),
    "simultaneous-roots/check_lift.py": ([], [
        "7 positions 1843278661/619634649",
        "8 positions 2481544970831731/879752233213599",
        "10 positions 4945771969/1819449764",
        "Short schedule margin 160974784260881267134234087/89834474504984202821900152435",
        "Slope 9085416103904575973195850000/2750727325011546637641325811",
        "Weighted cutoff 27027/10000",
        "Extensions with a deficient union 817",
    ]),
    "bounded-tilt/check_transport.py": ([], [
        "1050 weighted valuation atoms",
        "6480 weighted shift and Taylor comparisons",
        "25920 distinct-prime commutations",
    ]),
    "tilt-frame/check_centers.py": ([], [
        "10359 numerator densities",
        "556248 clock comparisons",
        "41064 anchor changes and 231856 companion gains or replacements",
        "1530 valuation increments",
    ]),
    "fiber-mean/check_local.py": ([], [
        "accepted boxes 585 273 180 166 191 160 117 85 126 47",
        "total 1930",
    ]),
    "fiber-mean/check_prices.py": ([], [
        "116 integer inequalities",
        "59 price vectors",
        "largest exterior excess -49661/8000000",
        "smallest mean margin 1927/1280000",
    ]),
    "projective-tail/check_projective.py": ([], [
        "247 polar polygons, 988 direction prices",
        "8100 subsets of the projective plane with at least three points",
        "8127 size pairs for the triple inequality",
    ]),
    "clock-cells/check_cells.py": ([], [
        "anchor reductions 315392",
        "divisor losses 1792",
        "valuation orbits 990",
        "simultaneous shifts 4953",
        "missing companion lifts 4",
    ]),
    "escaping-fiber/check_groups.py": ([], [
        "3264 overlap identities and 688176 matched pulled centers",
        "7564 valuation shifts and 2480 geometric overlap identities",
    ]),
    "line-probabilities/check_lines.py": ([], [
        "2635 line probabilities with correlated selections",
        "10452 time intervals under denominator dilations",
        "100 conditional products, 9 weighted pair tests and 3 weighted sparse tests",
    ]),
    "affine-coefficients/check_coefficients.py": ([], [
        "60840 pairs of homogeneous restrictions",
        "27930 changes of line parameter",
        "24864 numerator tests, 152 ordered-pair contributions",
    ]),
    "affine-coefficients/check_counting.py": ([], [
        "19402 row-span tests, 14055 usable directions",
        "100 supplied indices, 37 power dilates, 2130 sums",
    ]),
    "core-gaps/check_gaps.py": ([], [
        "19 gap estimates, two error sums 18107/5000 35663/5000",
        "16383 periodic lists, 16019 with surviving overlap",
    ]),
    "affine-rays/check_lifts.py": ([], [
        "523776 displacement tests and 2633040 valid prime lifts",
        "13800 shift congruences and 163494 tied markers",
        "347028 proportional denominator tests",
    ]),
    "affine-gram/check_affine.py": ([], [
        "112128 single images, 130624 tuples, 34816 lost images",
    ]),
    "rational-rays/check_rays.py": ([], [
        "Last-row transvections 179424",
        "Harmonic weights 1024",
        "Dependent class triples 864000",
        "Line collisions, both tests or only one (73060, 136836, 122432)",
    ]),
    "layer-span/check_projection.py": ([], [
        "Certificate 1, negative costs [2852894, 1890454], scale 1000001",
        "Certificate 2, negative costs [3278484, 1069310], scale 1000001",
        "Certificate 3, negative costs [2577248, 1476312], scale 1000001",
        "Certificate 4, negative costs [1116397, 6389158], scale 1000001",
        "Certificate 5, negative costs [4413430, 5880892], scale 1000001",
        "Certificate 6, negative costs [2285405, 4906109], scale 1000001",
        "Certificate 7, negative costs [1863719, 5431348], scale 1000001",
        "Interval 1, minimum coefficient 6269/25000",
        "Interval 2, minimum coefficient 223/2000",
        "Interval 3, minimum coefficient 1/67500",
        "Gram inequality on 17296 projected triples",
        "Unique core direction on 608 independent outside pairs",
    ]),
    "rank-layers/check_cap.py": ([], [
        "9 endpoint comparisons including the start of the linear tail",
        "4,065 endpoint pairs under both price comparisons",
        "9 quadratic evaluations, 3 total bounds and the size and rank thresholds",
    ]),
    "rank-layers/check_design.py": ([], [
        "120 weighted designs, 20040 nonempty subsets",
        "8888 intervals with constant sets of winners",
        "Size above 1/25 and rank at most 49",
    ]),
    "rank-cutoff/check_rank.py": ([], [
        "Certificate 1, cap 9, minimum surplus 49159453937/125000125000",
        "Certificate 2, cap 9, minimum surplus 1570093/15000015000",
        "Certificate 3, cap 9, minimum surplus 50904351/5000005000",
        "Certificate 4, cap 8, minimum surplus 80604813/800000800000",
        "Certificate 5, cap 9, minimum surplus 2231210277/16000016000",
        "Certificate 6, cap 9, minimum surplus 323283169/16000016000",
        "Certificate 7, cap 8, minimum surplus 1819942903/77760077760000",
        "After 1 steps, lower endpoint 2721111/50000000",
        "After 2 steps, lower endpoint 10343269/100000000",
        "After 3 steps, lower endpoint 730563/5000000",
        "After 4 steps, lower endpoint 18204239/100000000",
        "After 5 steps, lower endpoint 11707589/50000000",
        "After 6 steps, lower endpoint 14392577/50000000",
        "After 7 steps, lower endpoint 8540553/25000000",
        "After 8 steps, lower endpoint 9826259/25000000",
        "After 9 steps, lower endpoint 1755803/4000000",
        "After 10 steps, lower endpoint 4761007/10000000",
        "After 11 steps, lower endpoint 10109197/20000000",
        "After 12 steps, lower endpoint 26309929/50000000",
        "After 13 steps, lower endpoint 26973407/50000000",
        "After 14 steps, lower endpoint 54726341/100000000",
        "After 15 steps, lower endpoint 344727/625000",
        "After 16 steps, lower endpoint 27692037/50000000",
        "After 17 steps, lower endpoint 55501901/100000000",
        "After 18 steps, lower endpoint 347263/625000",
        "18 shapes of rank at most 127",
    ]),
    "critical-shells/check_critical.py": ([], [
        "one-sided overlaps 7168",
        "operator checks 1215",
        "terms in valuation sums 390625",
        "independent-pair triples in a plane 8640",
    ]),
    "critical-shells/check_smaller.py": ([], [
        "scalar power comparisons 4225",
        "section variances 4000",
        "pairs of subset exponents 570",
    ]),
    "endpoint-shells/check_endpoint.py": ([], [
        "Adjacent shell tests 10230",
        "Arithmetic exponent checks 1000",
        "Rational tuples 76608 row sum comparisons 12",
        "Vertical residue tests 2064",
    ]),
    "adelic-triples/check_sharper.py": ([], [
        "threshold vectors 262144",
        "two-shell examples 36 geometric sums 108",
    ]),
    "adelic-triples/check_shells.py": ([], [
        "400 local integrals including 296 solved directly",
        "8520 shell intersections and 18 mixed norm bounds",
    ]),
    "adelic-triples/check_sum.py": ([], [
        "24697 primitive folding tests",
        "300 rational layer tests",
        "1680 interpolation constant checks",
    ]),
    "four-omissions/check_placements.py": ([], [
        "Ordinary ranks 34 tests, maximum 140018856533/151200000000",
        "Signed ranks 3 19371636241460322817/21159871488000000000",
        "Signed ranks 7 16324258268652870643/17633226240000000000",
        "Pruning round 1 tested 2016 deleted 1714 largest bound deleted 218180460391/362880000000",
        "Pruning round 2 tested 116 deleted 102 largest bound deleted 109096245379/181440000000",
        "Pruning round 3 tested 14 deleted 12 largest bound deleted 10807373123/18144000000",
        "Pruning round 4 tested 2 deleted 2 largest bound deleted 902884529/1512000000",
        "One flexible gap 384 tests, maximum 757627649/1260000000",
    ]),
    "four-omissions/check_score.py": ([], [
        "Threshold for 9 positions 59193209207/21775861803",
        "Threshold for 10 positions 4945771969/1819449764",
        "Endpoint 24555725974382528973311365811/9085416103904575973195850000",
        "Slope 9085416103904575973195850000/933644104230631443002155811",
        "Minimum remaining margin 6881241669717576599487304978759497878930393696099690431/11143626497411598162337703887396242678106898283306936320000",
    ]),
    "gcd-triples/check_constant.py": ([], [
        "22 small prime factors have product less than 260",
        "Large prime estimate 1 + 6 p^(-4/3), quadratic constant below 1,000",
        "Convolution factor below 400, triple constant below 200,000",
    ]),
    "gcd-triples/check_gcd.py": ([], [
        "1,536 incidence intersections with prime factorizations",
        "119,164 ordered triples of sets and dyadic scales",
        "48 weighted forms with rank blocks and sorted lower bounds",
        "2,100 subset interpolation checks",
        "62 primitive counts and 2,401 divisors tested at 8 dilations",
    ]),
    "marked-fiber/check_fibers.py": ([], [
        "22383 affine source and target fibers, 754033 content tests",
        "1036 row congruences, 72716 dual module containment tests",
    ]),
    "marked-fiber/check_transverse.py": ([], [
        "2,580 affine rows, 8,094 transverse congruence bounds",
        "2,394 scalar-quotient congruence bounds",
        "799 monomial contractions covering 431 transverse monomials",
    ]),
    "marked-planar/check_arithmetic.py": ([], [
        "246412 source winners, 66712 losses classified",
        "372519 one-sided discrepancies",
        "5000 Cramer reconstructions, 4164 nonunit determinants",
    ]),
    "marked-planar/check_lifts.py": ([], [
        "2 levels and degenerate families (216, 24) rank-one/two selectors [78, 117] projected shift pairs 3",
        "3 levels and degenerate families (729, 24) rank-one/two selectors [78, 131] projected shift pairs 24",
        "5 levels and degenerate families (3375, 24) rank-one/two selectors [78, 131] projected shift pairs 240",
        "7 levels and degenerate families (9261, 24) rank-one/two selectors [78, 131] projected shift pairs 1008",
        "11 levels and degenerate families (35937, 24) rank-one/two selectors [78, 131] projected shift pairs 6600",
    ]),
    "marked-planar/check_orientations.py": ([], [
        "2 homogeneous, affine, exceptional: 192 24 18",
        "3 homogeneous, affine, exceptional: 5832 216 384",
        "5 homogeneous, affine, exceptional: 375000 3000 11520",
    ]),
    "pair-sparse/check_batches.py": ([], [
        "511 batches, 32574 shared denominators, 1400 speed ties",
    ]),
    "pair-sparse/check_shifts.py": ([], [
        "118400 nonzero digits, 2746 changed masks",
        "25400 high-valuation shifts, 2833 changed masks",
        "148776 two-center lifts, 5712 compatible residue pairs",
    ]),
    "determinant-slices/check_slices.py": ([], [
        "finite sections 5538 matrices 343048",
        "real section bounds 52000",
        "primitive lines 1019 forced numerator checks 486828",
    ]),
    "three-marks/check_pullbacks.py": ([], [
        "Anchor pairs 97768 simultaneous lifts 18712",
        "Rational shifts 31290",
        "Primitive and divisible pullbacks 23304 5046",
        "Proportional pairs across primes 932",
    ]),
    "three-marks/check_residues.py": ([], [
        "Residue matrices 62202 row subgroup orbits 74",
    ]),
    "triple-incidence/check_transform.py": ([], [
        "Invertible matrices 11808 mixed triples 47232 displacements 141696",
        "Complete and incomplete residue counts 7035",
    ]),
    "triple-incidence/check_windows.py": ([], [
        "Shifted interval tests 1080 pair overlaps 35370",
        "Tiny windows 98 central triple tests 462",
        "Election tests 28160",
    ]),
    "four-branches/check_score.py": ([], [
        "7 three omissions 1843278661/619634649",
        "8 three omissions 2481544970831731/879752233213599",
        "9 three omissions 47316817313997889/17381517847713381",
        "Nine-slot thresholds 40760822/15258107 50824132901545/19058389960618",
        "Endpoint 4743783434018596817373564750437466296396/1754648024043555076541006785707437540765",
        "Slope 1754648024043555076541006785707437540765/181698571505353618366947107598128690407",
        "Minimum margin 192533914428172226231250056291193228915768897882865841854883110067452802987235461/4115816822859512904480461104089845653581835121682232225194833259946101393683344168960",
        "Support patterns 1438",
    ]),
    "four-branches/check_words.py": ([], [
        "7 last gap 88 (1, 7) 44210338659551/56515200000000",
        "7 both ends 1 (1, 7) 130042051990171/169545600000000",
        "8 last gap 416 (3, 15) 2706502448714623/3896524800000000",
    ]),
    "conditional-lifts/check_classes.py": ([], [
        "Unit reductions 149088 with modulus loss 94848",
        "Class triples 3456 anchor choices 15",
    ]),
    "conditional-lifts/check_eight.py": ([], [
        "Rank means [98552, 205331, 320747, 443940, 570780, 693973, 809389, 916168] / 1014720",
        "single 20 maximum 477671267/757657600",
        "one differing gap 54 maximum 422684659/681891840",
        "at least two differing gaps 558 maximum 20821/33824",
    ]),
    "conditional-lifts/check_margins.py": ([], [
        "Initial and shifted 50824132901545/19058389960618 3380212265491/1249869000000",
        "Direct 23643900989523226897/8690758923856690500 1239773567764315363/439876116606799500 920619407893/309817324500",
        "Later 2957033/1053657 1843278661/619634649 231058874284/77454331125",
        "Full margins before increases 10307870735208292269601459981721210921/7018592096174220306164027142829750163060 93133339416627181/21762746178713100000 18261/20000",
        "Class margins before increases 79/2000 14770395271/619634649000",
        "One reduction reserve 49789/20000000",
        "All exact comparisons passed.",
    ]),
    "conditional-lifts/check_powers.py": ([], [
        "monomials 147757",
        "5 3 3 2 36 54 0 4/3",
        "5 4 2 2 30 48 0 5/4",
        "5 5 1 2 15 24 0 5/4",
        "6 4 3 7 4320 28560 4326 720/577",
        "6 5 2 7 2640 16632 2772 4/3",
        "6 6 1 7 792 4620 314 2772/2153",
        "nonzero ordinary determinants 25",
        "nonzero derivative determinants 50",
    ]),
    "plane-colors/check_cutoffs.py": ([], [
        "Period triples and failing additive subtraction (630, 628)",
        "Nonprimitive coded cutoffs 120",
    ]),
    "plane-colors/check_plane.py": ([], [
        "7560 interpolation entries and their level divisibilities agree",
        "1638 ordered pairs of directions separated",
        "89440 cells checked; phase triple probability 1/18, product 1/27",
    ]),
    "plane-colors/check_quotients.py": ([], [
        "Heisenberg quotients 2025 incompatible extra slopes 4536 central differences failing the naive test 1944",
        "Same-level counterexample passed",
    ]),
    "pair-incidence/check_coefficients.py": ([], [
        "22056 prime lines outside a plane",
        "112 support checks",
        "5000 Heisenberg plane extensions",
    ]),
    "pair-incidence/check_fibers.py": ([], [
        "21212 affine lifts",
        "53024 offset transports",
    ]),
    "pair-incidence/check_lifts.py": ([], [
        "lifts 82944",
        "line tests 24440",
        "saturation 23328",
        "quotient frequencies 306",
    ]),
    "dense-shift/check_constants.py": ([], [
        "Nine slots 50824132901545/19058389960618",
        "Eight slots 2481544970831731/879752233213599",
        "Seven slots 1843278661/619634649",
        "Ten slots 3380212265491/1249869000000",
        "Storage before margins 567835507659342747603696088/567838506494035998324740625",
        "Available margin 2998834693250721044537/567838506494035998324740625",
        "Combined slope 45946763018529070479682/181708322078091519463917",
        "All comparisons passed.",
    ]),
    "dense-shift/check_simplex.py": ([], [
        "simplices 100",
        "Word 3 exact mean 92720237/118681920",
    ]),
    "dense-shift/check_slices.py": ([], [
        "9 2 plain words 72 15 4062817/12000000",
        "8 3 signed words 20 7 90810695595467/129884160000000",
        "7 3 signed words 10 3 138178022449/176610000000",
        "Seven slots except word 3 584065129637/756900000000",
        "2096 pair tests, 160 grouped tests",
        "plain pair maximum 604014967968 / 725760000000",
        "plain single maximum 605547951120 / 725760000000",
        "plain variable-gap maximum 602547801819 / 725760000000",
        "split single 30 4828631242114755024 / 5803850465280000000",
        "split pair 3,7 4844773409287200768 / 5803850465280000000",
        "oriented single maximum 4853348729262041491 / 5803850465280000000",
        "oriented pair maximum 4853939565280978216 / 5803850465280000000",
    ]),
    "speed-copies/check_copies.py": ([], [
        "Growth tests 309056 minimal subsets 4829",
        "Invariant directions 9740",
        "Simultaneous grids 405 successful anchors 19920",
        "Horizontal sets 512 energy 10752 copies 1152",
        "Normalized anchors 12150 neighbor pairs 72900",
    ]),
    "nil-incidence/check_incidence.py": ([], [
        "51000 independent restriction identities",
        "20195 graded kernel tests",
        "1665 transverse period histograms",
    ]),
    "central-tails/check_tails.py": ([], [
        "Harmonic intervals 13040",
        "Spacing tests 4020 largest value 42/11",
        "Phase windows 1800",
        "Slab averages 58804",
    ]),
    "antichain/check_antichain.py": ([], [
        "(2,) 3/4 <= 3/4",
        "(2, 3) 5/8 <= 2/3",
        "(2, 3, 5) 17/30 <= 151/240",
        "(3, 5, 7) 39/56 <= 611/840",
        "(2, 3, 5, 7) 8/15 <= 509/840",
        "66,068 families, 1,052,744 erasure tests, 21,504 conditional residues",
    ]),
    "antichain/check_sharp.py": ([], [
        "(2,) 3 paths, 4 families, unrestricted maximum 3/4",
        "(2, 3) 10 paths, 16 families, unrestricted maximum 5/8",
        "(2, 3, 5) 38 paths, 256 families, unrestricted maximum 9/16",
        "(3, 5, 7) 38 paths, 256 families, unrestricted maximum 39/56",
        "(2, 3, 5, 7) 168 paths, 65536 families, unrestricted maximum 117/224",
    ]),
    "central-rays/check_rays.py": ([], [
        "55,039 primitive markers, 2,798 conditional residues, 49,749 exact denominators",
        "88,338 quotient actions, 12,996 shears",
        "44,730 simultaneous Jacobians, 1,512 index dilations",
    ]),
    "schur/check_schur.py": ([], [
        "autocorrelation products and tails 65536 458752",
        "rational shifts and solutions 52632 1492",
        "primitive marker incidences 7394",
        "polynomial substitutions 3888",
    ]),
    "rado-speeds/check_rado.py": ([], [
        "465 columns-condition bases",
        "32768 two-colorings with full-rank Schur triples",
        "6144 signed power-dilation identities",
        "580 scaled center elections",
    ]),
    "planar-moments/check_compact.py": ([], [
        "636 character and lattice tests, 14665 basis replacements",
        "636 Fourier constants, 100 with a short relation",
    ]),
    "planar-moments/check_residues.py": ([], [
        "624 triples, 332 axis, 94 nontrivial speed gcd",
        "27426 character sums, 1498 feasible",
        "5991 plane averages, 1675 constant phases",
        "1716 shifted progressions at critical height",
    ]),
    "planar-moments/check_transfer.py": ([], [
        "350 signed triples, 183 axis cases",
        "11760 sections with residues, 9332 on nonzero levels",
        "6616 nonzero-level sections with positive scalar measure",
    ]),
    "face-colors/check_faces.py": ([], [
        "392204 pole checks, 367040 with cancellation of opposite shifts",
        "5112 cyclic quotients, 200352 column lifts, 6816 at levels above one",
        "32 box inequalities, 32080 summands",
    ]),
    "clipped-spans/check_spans.py": ([], [
        "Clipped areas 8000",
        "Segment covers 13761",
        "Speed identities 3001",
    ]),
    "shifted-spans/check_shift.py": ([], [
        "Shift and spacing choices 15120",
        "Overlap areas 262144",
        "Mass and speed bounds 4100",
    ]),
    "coupled-mass/check_coupled.py": ([], [
        "Region 1, exact lower bound 1123419/100",
        "Region 2, exact lower bound 2998419/100",
        "Region 3, exact lower bound 32498237/100",
        "Region 4, exact lower bound 3619006987/32000",
        "Region 5, exact lower bound 8223855667/77760",
        "Region 6, exact lower bound 1163290327/1166400",
        "Region 7, exact lower bound 19026407243/15552000",
        "38 symmetrized monomials, 3669022 finite tests",
        "4960116 first, 294 second and 784 third differences",
        "1344 Bernstein coefficients, all rectangles covered",
    ]),
    "central-layers/check_layers.py": ([], [
        "11740 fixed-coordinate solution tests",
        "11390 one-sided endpoint inequalities",
        "9139 unbalanced integer minors",
    ]),
    "dilation-groups/check_groups.py": ([], [
        "4,725 radial identities and common dilations, 170,268 common centers",
        "6,144 pairs from different groups, 35,968 pullbacks, 16,320 assignments",
    ]),
    "dilation-groups/check_spectral.py": ([], [
        "54 prime moment calculations, 486 geometric shifts",
        "15 rational translations, 12,475 indices retained",
    ]),
    "three-omissions/check_clipping.py": ([], [
        "6 2 signed single 10 (3, 3) 29695004953/63360000000",
        "7 2 signed single 20 (7, 7) 1924897644547/4709600000000",
        "8 2 split single 36 (7, 7) 40104870516717/108236800000000",
        "8 3 plain pairs 928 (3, 15) 7063228433/10080000000",
        "8 3 plain single 20 (7, 7) 1004583987/1400000000",
        "8 3 split single 3 (3, 3) 15146471042127/21647360000000",
        "8 3 signed, word 7 90810695595467/129884160000000",
        "9 3 plain pairs 1992 (14, 62) 5078021051/8064000000",
        "9 3 plain single 36 (7, 7) 16168358237/25200000000",
        "9 3 split single 1 (30, 30) 24701915103218519/39270117600000000",
        "9 3 signed, word 7 24592820793067781/39270117600000000",
    ]),
    "three-omissions/check_constants.py": ([], [
        "6 two omissions 2915/989 611844975235/205569990094 611844975235/205569990094",
        "7 two omissions 77842/27577 56309911777265/19901404710906 56309911777265/19901404710906",
        "8 two omissions 296633/108417 1531264447416415/559892658966566 296633/108417",
        "three omissions 29064087546319/10302517519851 47316817313997889/17381517847713381",
        "five-prime endpoint 177790824090650885916957197224807333795115005/65746438193513344662562481885441926345305204",
        "coefficient slope 65746438193513344662562481885441926345305204/35340208004705305814738486473016493380287063",
        "weighted and modular schedules passed",
        "epsilon 2^-52, pair .000199, weight .00000122, margin 2526835137/396800000000",
        "epsilon 2^-60, pair .001640, weight .00001012, margin 104177411781/1984000000000",
        "epsilon 2^-77, pair .002827, weight .00001745, margin 179531318981/1984000000000",
        "epsilon 2^-81, pair .002942, weight .00001816, margin 186837883077/1984000000000",
    ]),
    "three-omissions/check_recovery.py": ([], [
        "short supports 8 2682",
        "short supports 9 5950",
        "three omissions 5 8866",
        "three omissions 6 37410",
    ]),
    "obstruction/check_chain.py": ([], [
        "bitset checks 163980",
        "blocks 3680",
        "conditional grid tests 576",
        "conditional increases 185",
        "grid bound stronger 8733",
        "interval bound stronger 4224",
        "large moduli 128",
        "ordered lists 675",
        "positive excess 6449",
        "record blocks 1071",
        "represented targets 22275",
        "residue digits 1728",
        "shift integrals 12960",
    ]),
    "obstruction/check_charges.py": ([], [
        "discarded weights 4840",
        "excluded arcs 8568",
        "grid arcs 1008",
        "growth paths 90",
        "memberships 10153",
        "power growth comparisons 2",
        "prime steps 234",
        "record comparisons 820",
        "records 236",
        "skipped fast steps 151",
        "surviving tail weights 5",
    ]),
    "structured-mass/check_mass.py": ([], [
        "4 inequalities, 252 finite points, 144 tail coefficients",
        "Row 0 endpoint minima 1/80 140047/4281250",
        "Row 1 endpoint minima 8753/375000 37/750",
        "Row 2 endpoint minima 1519/51000 1897/375000",
        "Row 4 endpoint minima 26427/256250 9723471/131200000",
        "Row 2 endpoint minima 367913/6375000 803453/163200000",
        "Row 3 endpoint minima 74131/1500000 57979/9600000",
        "All rectangles covered, lower bound > 1/250",
    ]),
    "dilation-mean/check_dilations.py": ([], [
        "257 lists, 2,570 prime pairs, 41,216 common centers, 514 union losses",
        "20,120 vertical residues, 2,268 gap checks",
        "83,581 departure inequalities",
    ]),
    "dense-endpoint/check_conjugates.py": ([], [
        "Rank means [253, 253, 525, 720, 922, 1126, 1328, 1523, 1795, 1795] / 2048",
        "Cases 36 2108",
        "One (3181470288, 7) denom 3715891200",
        "Large pairs [(3, 7), (7, 15), (14, 30), (30, 62)]",
        "Refinement 3 7 3139649388",
        "Refinement 7 15 3177358740",
        "Refinement 14 30 3104019188",
        "Refinement 30 62 3098467949",
        "Permutations 907200",
        "Threshold 677/250 delta 2499/10000 upper 859/1000",
    ]),
    "dense-endpoint/check_constants.py": ([], [
        "Two omissions 6 margin 629953906157/9657492509842500",
        "Two omissions 7 margin 768674357700831/15052555204373530000",
        "Ten-slot margin 111081099/156190000000",
        "Threshold 677/250 fourth-stage exponent 5869828836735057446769141752142645703464478427/2166009118272699865418792790783533478279938502",
    ]),
    "dense-endpoint/check_minors.py": ([], [
        "Minor tests 745 of which sharp at every modulus prime 165",
        "Congruences 76427",
    ]),
    "planar-boxes/check_critical.py": ([], [
        "determinants 24446, residues 18257, members 14000, hits 202",
        "phase identities 39844, mixed CRT 8848, at least one negative 29883",
        "power margins pass",
    ]),
    "planar-boxes/check_orbits.py": ([], [
        "subgroup phase expansions 8900",
        "unit operators 832, Gram entries 16380",
        "offset identities 15600, target divisibilities 74",
    ]),
    "planar-boxes/check_sampling.py": ([], [
        "progression samples 1532476, common cell comparisons 1144286",
        "off-diagonal indices 65600, multiplicity groups 61136",
        "nonparallel local identities 382976, parallel 29248",
    ]),
    "planar-boxes/check_scales.py": ([], [
        "parameter margins pass",
        "clipping triples 216, by number of small parts [64, 75, 51, 26]",
        "largest tested exponent -2499999999/2500000000",
    ]),
    "row-colors/check_rows.py": ([], [
        "prime_factors 1431000",
        "normalization 64260",
        "compatibility 10640",
        "four_points 32400",
        "mesh 1944",
    ]),
    "efficient-samples/check_records.py": ([], [
        "blocks 647",
        "lists 328",
        "nonintegral lengths 31",
        "shortest vectors 390",
    ]),
    "efficient-samples/check_volume.py": ([], [
        "cosets 888",
        "distinct sums 3510",
        "lifted targets 9512",
        "lists 328",
        "nonintegral lengths 31",
        "rank 0 123",
        "rank 1 92",
        "rank 2 41",
        "rank 3 72",
        "shortest vectors 390",
    ]),
    "level-pairs/check_collapse.py": ([], [
        "rational sums 45856, residue classes 216, distinct lift pairs 681444",
        "modular reductions 116523, common factors 25330, further cancellations 12781",
        "lattice indices 9072, common sublattices 9072",
    ]),
    "level-pairs/check_cutoff.py": ([], [
        "Character level tests 131",
        "Nonempty divisor and character line tests 6692",
        "Conditional prime fibers 7554",
        "Prime changes 25932 with unequal kernels 23194",
    ]),
    "level-pairs/check_prime.py": ([], [
        "Divisor-level tests 4506",
        "Prime exchanges 1219968 positive charged losses 358176",
    ]),
    "level-pairs/check_two.py": ([], [
        "layer_cases 118256",
        "exceptional_rows 45948",
        "pair_cases 11532",
        "elections 110944",
        "thinning 66564",
    ]),
    "narrow-boxes/check_incidence.py": ([], [
        "14768 parallel, 11313 rank two, 7102 rank three groups",
        "124914 exact coordinate reconstructions",
    ]),
    "narrow-boxes/check_powers.py": ([], [
        "1000 higher-dimensional and 1000 larger planar exponent choices",
        "4000 planar side ranges with 8000 intermediate cutoff tests",
    ]),
    "narrow-boxes/check_progressions.py": ([], [
        "52436 frequency groups, 2968 with determinant zero, 600 with both differences zero",
        "136 signed interval decompositions over 488 prime choices",
        "8580 short-angle frequency counts",
        "657996 rational torus samples in 416329 occupied rectangles",
        "16968 rational offsets and repeated-cell counts",
    ]),
    "translated-colors/check_outside.py": ([], [
        "Translated congruence and relation checks 37968",
        "Surviving layer checks 34976",
        "Joint shift and winning error checks 99840",
    ]),
    "translated-colors/check_rows.py": ([], [
        "Row moves 78000",
        "Reversed short-coordinate moves 7616",
        "Full-rank four-step matrices 6240",
        "Box norm contraction checks 14336",
    ]),
    "translated-colors/check_translated.py": ([], [
        "Translated parameter pairs 4752",
        "Fixed-class increments 160230",
        "Reversed increments 12000",
    ]),
    "rigidity/check_generation.py": ([], [
        "block decompositions 411",
        "interval targets 20778",
        "nonzero residual relations 100",
        "prefix substitutions 2692",
        "proper initial sublattices 2",
        "residual relations 13770",
        "spanning systems 248",
    ]),
    "rigidity/check_rotation.py": ([], [
        "accepted phase triples 41262",
        "cross pairs 28348",
        "explicit center enumerations 320",
        "line removals 12",
        "nonempty boundary overlaps 28348",
        "strict cosine loss 2244",
        "translated residuals 52764",
    ]),
    "order-filter/check_orders.py": ([], [
        "coincident restrictions 9612",
        "conditional unitary energies 15942",
        "different directions 65",
        "distinct-center restrictions 678",
        "duplicates removed 5465",
        "earlier restrictions 11789",
        "equal directions 216",
        "nonempty tests 7666",
        "order identities 16506",
        "planted classes 864",
    ]),
    "single-kernel/check_kernel.py": ([], [
        "Constrained frames and complementary minors 480",
        "Pairs of residue matrices satisfying JW = Z 23338",
        "Multiset step sums, Parseval and translated squares 2300",
    ]),
    "no-kernel/check_kernel.py": ([], [
        "1935 noncentral slice comparisons",
        "3612 central section bounds, 920 positive",
        "286 planes, 981 index cuts, 28784 triangle relations, 8172 with both factors nontrivial",
        "470 signed encodings",
    ]),
    "common-sample/check_deletions.py": ([], [
        "Lists and signed targets 511 22703",
        "Sample supports [[2, 3, 23], [4, 5, 22], [6, 7, 21], [8, 9, 20], [10, 11, 19]]",
        "Common targets [12, 13, 14, 15, 16, 17, 18] Signed ball 109",
        "Deletion sets, including a target 9109 7168",
    ]),
    "common-sample/check_sample.py": ([], [
        "Residual minors 73788",
        "Cyclic convolutions 2880",
        "added 1037",
        "lists 818",
        "nonzero returns 259",
        "pairs 8426",
        "repeated 124",
        "targets 34374",
        "Deletion sets 9109",
    ]),
    "fourth-stage/check_displacement.py": ([], [
        "Endpoint 5869828836735057446769141752142645703464478427/2166009118272699865418792790783533478279938502 coefficient slope 2166009118272699865418792790783533478279938502/1537810600189657715931556170575578746904601423",
        "epsilon 2^-50, K 46, 32T <= 2051493767236529313/20000000000000000000 < 1025747/10000000",
        "ordered pair constant 69/1000000, weighted triple constant 43/100000000",
        "epsilon 2^-51, K 47, 32T <= 1183174329766303337/12500000000000000000 < 47327/500000",
        "ordered pair constant 317/1000000, weighted triple constant 39/20000000",
        "epsilon 2^-59, K 55, 32T <= 5028780780391831789/100000000000000000000 < 502879/10000000",
        "ordered pair constant 1703/1000000, weighted triple constant 21/2000000",
        "epsilon 2^-76, K 72, 32T <= 1376782830848418163/100000000000000000000 < 137679/10000000",
        "ordered pair constant 569/200000, weighted triple constant 439/25000000",
        "epsilon 2^-80, K 76, 32T <= 1022674571475266863/100000000000000000000 < 25567/2500000",
        "ordered pair constant 591/200000, weighted triple constant 57/3125000",
        "Uniform tail constant 38",
    ]),
    "fourth-stage/check_stages.py": ([], [
        "Direct clipping examples 272",
        "Six-row threshold 23023254528755/7725994007874",
        "Height bound 5869828836735057446769141752142645703464478427/2166009118272699865418792790783533478279938502 2.7099742042711235",
        "Support and pivot checks [628, 306, 4675, 1864, 687]",
        "Upper bounds on shorter schedule costs, thousandths [998, 974, 982, 951, 871]",
    ]),
    "shorter-colors/check_smoothing.py": ([], [
        "Finite torus laws checked 48",
        "Positive mass cells checked 31538",
        "Maximal moment inequalities checked 144",
        "Even-moment multiplicity profiles checked 24219",
        "Phase dimensions checked 50",
    ]),
    "ray-colors/check_columns.py": ([], [
        "Sieve Counter({'active': 58080, 'small': 19200, 'first': 3120, 'large': 1040, 'zero': 944, 'unselected': 640})",
        "Full encoded tuples 595508",
        "Old exclusions, primitive candidates, bridge checks, samples, forests 104 284 62 24192 [74, 70, 392]",
        "Shifted integrality checks 739500",
    ]),
    "ray-colors/check_frames.py": ([], [
        "frames 1128, row completions 11402, shifted-phase tests 17880",
        "encoding tests 18375, accepted 2310, absorbed column families 6",
        "exact Cauchy--Schwarz tests 504",
        "lift congruences 22098, shear rows 499, line tests 1160",
        "sixth-moment collision partitions 1023",
    ]),
    "dense-boxes/check_arithmetic.py": ([], [
        "10800 planar character comparisons, 9258 feasible levels",
        "52970 repeated-multiplier factorizations",
        "250047 gcd bounds in the higher-dimensional arithmetic factor",
        "10110 exact recovery paths, 5819 with unequal initial pair gcds",
    ]),
    "dense-boxes/check_examples.py": ([], [
        "120 translated sets and 60 nonproper boxes",
        "53 exact interval covers on the unshifted axis",
    ]),
    "dense-boxes/check_powers.py": ([], [
        "Strict margins for 1000 dimensions, 1000 planar exponents and the short side",
    ]),
    "dense-boxes/check_sections.py": ([], [
        "858 triple sweeps, 2022 positive distinct-center levels",
        "1941 central sections, 663 with a positive hit contribution",
        "3495 planar slice meshes, 2593 with a positive noncentral sum",
    ]),
    "planar-remainder/check_transfer.py": ([], [
        "Relations, transfers, nonintegral ratios, collinear pairs 1552 4448 776 2224",
        "Lines, witnesses, reversed witnesses, thin images 13942 3686 1842 136",
    ]),
    "joint-moments/check_joint.py": ([], [
        "3911 simultaneous lifts, 2703 common prime powers, 67308 translations",
        "205488 shear substitutions, including 63264 mixed moduli",
        "13456 frame pairs, 1680 nonzero singular sums",
        "1599 integer cap and dyadic tail checks",
        "32641 two-time inequalities",
    ]),
    "marked-pairs/check_orientations.py": ([], [
        "orientations 19680",
        "character sums 400",
        "polynomial substitutions 972",
        "Heisenberg products 1500",
    ]),
    "marked-pairs/check_shears.py": ([], [
        "dual shears 89424",
        "central quotient tests 18750",
    ]),
    "conditional-gap/check_gap.py": ([], [
        "Single counts checked 101",
        "Common, departing and arriving triples checked 9220",
        "One-time endpoint pairs checked 700",
        "Two-time endpoint pairs checked 1001",
    ]),
    "essential/check_digits.py": ([], [
        "Checked 102804 lifted preimage intervals and 106824 sweep cells",
        "Checked 6 digit tests, 5 with extra acceptances",
    ]),
    "essential/check_progressions.py": ([], [
        "Checked 8997 frequency rows, 291 signed cancellations, 1985 nonzero forced pairs",
        "Checked 169653 cyclic growth inequalities and 16237 interval lifts",
        "Checked 241832 translated centers, 3208 exact alignments, 2352 pair overlaps",
        "Checked 17081 combinations removing all extra prime powers",
    ]),
    "local-coordinates/check_windows.py": ([], [
        "4608 inclusion-exclusion and rounding checks",
        "3120 full and 9360 partial determinant counts",
    ]),
    "rescaled-triples/check_projections.py": ([], [
        "prime congruences, positive residuals, positive valuation gaps 72475 44176 31799",
        "indicated positions 2 nonempty events [115650, 46888]",
        "indicated positions 3 nonempty events [189759, 52080]",
    ]),
    "rescaled-triples/check_vectors.py": ([], [
        "strict exponent and constant margins passed",
        "primitive form counts 4408",
        "vector divisibility combinations 353934",
    ]),
    "mixed-triples/check_centers.py": ([], [
        "Shared-center families 77820, certificates 2168832, tree nodes 598016",
        "Variance comparisons 1195, numerators 144595",
    ]),
    "mixed-triples/check_entropy.py": ([], [
        "d=2, laws=6560, median cuts=13120, projected events=[5495, 2466]",
        "d=3, laws=6560, median cuts=13120, projected events=[9326, 2249]",
    ]),
    "freeze/check_cuts.py": ([], [
        "9497 exact time cells, 21144 mixed hits, 11298 displacement charges, RR mixed peak 6",
        "14229 six-step states, 7467 distinct arrival lists, 6762 collisions, 14229 nonunit products",
        "4094 nontrivial cuts, 27 threshold tests, 888 equal and 224 distinct slopes, 2160 support tests",
    ]),
    "freeze/check_endpoints.py": ([], [
        "1254144 endpoint pairs, 91408 partial cancellations, 12544 unique ratios",
        "160000 valuation updates",
        "12288 median and factor checks",
    ]),
    "freeze/check_freeze.py": ([], [
        "Checked 1152 offset counts",
        "Checked 98 partition laws, 79 with actual cost deletions",
        "Checked 1880 length-four paths, 1692 repeated endpoints",
        "Checked 1232 arrival lists with 648 extra histories",
    ]),
    "dense-equations/check_equations.py": ([], [
        "64821 height cuts, 58653 pair transfers and 6168 surviving majorities",
        "222372 restricted counts, 103429 nonempty",
    ]),
    "incidence-mixing/check_incidence.py": ([], [
        "Verified 4005 prime lifts including 2209 common powers and 31128 translations",
        "Checked 14364 lattice window exclusions",
        "Checked 500 totient expansions",
        "Verified 999 block exponents",
    ]),
    "nil-marks/check_marks.py": ([], [
        "Compared 13340 compiled products and 38680 column operations",
        "Checked 225 Heisenberg changes and 27 central lift averages with 13 vanishing",
    ]),
    "divisor-paths/check_divisors.py": ([], [
        "Cutoff lies strictly between 0.77275827485 and 0.77275827486",
        "Checked 9000 admissible data sets with 300 anchor changes",
        "Compared 8000 restricted divisor counts",
    ]),
    "signed-boxes/check_boxes.py": ([], [
        "Parameter choices checked 396",
        "Projected determinant checks 120",
        "Reduced-ratio solutions 11457",
        "Fejer coefficient checks 4960",
        "Return tests and second moments 866",
        "Sieve block counts checked 2197",
    ]),
    "signed-boxes/check_outsider.py": ([], [
        "Fraction pairs, multiplicity bounds and sum bounds 468469 57013 252",
        "Endpoint and open-cell projection checks 180576",
        "Shifted exclusion checks 1900",
    ]),
    "signed-boxes/check_rank_two.py": ([], [
        "Triangular and variance comparisons 3633",
        "Resonances without a prime, primitive and divisible 23040 68928 5952",
        "Primitive intervals, surviving intervals and removed intersections 11956 7877 8",
    ]),
    "grid-moments/check_centers.py": ([], [
        "centers 1916",
        "intervals 3724",
        "mixed 101574",
        "relations 161190",
        "tuples 29748",
        "frequency sets 1784",
    ]),
    "grid-moments/check_normal.py": ([], [
        "minor choices 37790",
        "normal vectors 1383",
        "projected columns 213527",
        "shifted sums 6915",
    ]),
    "nil/check_grids.py": ([], [
        "check_cubes: 448 checks",
        "check_masks: 4802 checks",
        "check_steps: 23400 checks",
        "check_coefficients: 4641 checks",
        "check_groups: 6528 checks",
    ]),
    "long-paths/check_paths.py": ([], [
        "17204 normalized relations, 20000 paths (140226 steps), 14113 nontrivial moduli, 1023 difference graphs",
    ]),
    "return-orders/check_orders.py": ([], [
        "Nonzero row combinations 8178 erasures 42825 ambiguous cells 39040",
        "Partial assignments 19602 recoveries 32496",
        "Congruence systems 108 order energies 2256 digit charges 468",
    ]),
    "height-grid/check_height.py": ([], [
        "Primitive strips 280 consecutive determinants 11301",
        "Projected lifts 222977 actual centers 27353",
        "Projector energies 15705",
        "Lattice families 58755 intersections 367440 prime coincidences 903906051",
    ]),
    "period-many/check_endpoint.py": ([], [
        "individual denominator bounds 12672",
        "narrowed radius comparisons 52668",
        "half endpoint inequalities 2250",
    ]),
    "period-many/check_finite.py": ([], [
        "4260 exact checks passed",
    ]),
    "period-many/check_spacing.py": ([], [
        "congruence tests 12288",
        "common-grid products 4096",
        "reciprocal determinant tests 49938",
        "denominator recoveries 8323",
        "interval comparisons 17450",
    ]),
    "period-two/check_core_count.py": ([], [
        "29/50 71/100 325804357/8820000000",
        "71/100 151/200 195450617/49392000000",
        "151/200 41/50 390541303/61740000000",
        "41/50 22/25 155251499/30870000000",
        "22/25 13/14 53239409/11289600000",
    ]),
    "period-two/check_macro.py": ([], [
        "cost coefficients, zeros 60 2",
        "0 7/10 112 84884533193/56700000000",
        "7/10 77/100 112 160025283479/6625000000000",
        "77/100 4/5 112 711296030951/530000000000000",
        "4/5 167/200 112 17573537/5468750000",
        "167/200 87/100 112 101410143/34179687500",
        "87/100 183/200 112 230681487/68359375000",
        "183/200 24/25 112 110130817/27343750000",
        "24/25 1 112 1438491/390625000",
    ]),
    "period-two/check_marks.py": ([], [
        "global pairs 90000",
        "reduced laws 28374",
        "tree differences 11787",
        "residual differences 48260",
        "common laws 1677",
        "off collision 624",
    ]),
    "period-two/check_period.py": ([], [
        "profiles, bins, residues 4079 15000 266762",
        "grid triples, displacement classes 3042 642843",
        "mass tuples, one-sided survivors 85506 1577",
    ]),
    "period-two/check_scalar.py": ([], [
        "3/5 19/25 392851/72900000",
        "19/25 41/50 5444167/1458000000",
        "41/50 22/25 251591/38880000",
        "22/25 17/18 12913687/2700000000",
    ]),
    "period-two/check_threshold.py": ([], [
        "cost coefficients 6",
        "2/3 4/5 16 28133171/3417968750",
        "4/5 167/200 16 17573537/5468750000",
        "167/200 87/100 16 101410143/34179687500",
        "87/100 183/200 16 230681487/68359375000",
        "183/200 24/25 16 110130817/27343750000",
        "24/25 1 16 1438491/390625000",
        "final row 8 2052941/14400000",
    ]),
    "period-two/check_variance.py": ([], [
        "22/25 80 1068012961/2211230468750",
        "91/100 80 37139700211/11400625000000",
    ]),
    "return-primes/check_primes.py": ([], [
        "Factorial denominator tests 8160",
        "Lifted center identities 308320",
        "Divisor-window tests 595515",
        "Conditional divisor probabilities 5160",
        "Radial contractions and roundings 6080",
        "Seventeen-time multiplier 105989290209852450/40935318152729",
        "Certified slack after rounding 27/1250",
    ]),
    "return-rank/check_rank.py": ([], [
        "Three-column full rank, deficient rank, residual minors 1924 1101 105370",
        "Cyclic packing comparisons, collisions, strict tests 7992 357899 18771",
        "Primitive congruences, identical vectors of minors 71875 24",
    ]),
    "period-basis/check_basis.py": ([], [
        "Hypergeometric comparisons 6200",
        "Return-pattern boundaries 2862",
        "Fourier entries, positive targets, generating rows 5120 501 534",
        "Divisibility comparisons 38148",
    ]),
    "residue-family/check_residues.py": ([], [
        "Restricted product moments 72",
        "Solution sets with ranks zero, one and higher 278 334 54",
        "Fourier pairs excluded and retained 237600 1600",
        "Reduced center lifts checked 287117",
        "Conditional binomial moments 29",
        "Small-order fiber comparisons 88620",
        "Nonhorizontal lines with bounded representatives 278",
        "Successive lcm comparisons 10912",
    ]),
    "few-orders/check_few.py": ([], [
        "prime kernel identities: 1405",
        "LCM tuples, frequent-divisor groups: 21366 286",
        "edges, nonprimitive directions, changed denominators, harmonics: 18769 8052 32165 109572",
        "weighted grid samples, nonzero slopes: 256 240",
        "reduced slope ratio bounds: 1481",
        "determinant Cauchy groups, signed ratios: 8100 1184",
        "rational balances: 1901",
    ]),
    "grid-orders/check_grid.py": ([], [
        "grid lines, rich-line tests, frequency bins: 22947 27470 1996",
        "g=45, Y=7, independent, collinear, determinants, harmonics: 480 544 40192 47068",
        "g=60, Y=9, independent, collinear, determinants, harmonics: 640 384 75072 67376",
        "g=84, Y=8, independent, collinear, determinants, harmonics: 744 2760 108192 134540",
        "g=105, Y=9, independent, collinear, determinants, harmonics: 1128 5736 198048 238932",
        "gcd kernels, ordinary and square pairs: 22500 196",
        "order groupings: 179",
        "walks modulus 377, length 2, trace, unit products: 29968 50",
        "walks modulus 730, length 3, trace, unit products: 22272 20",
        "walks modulus 2501, length 4, trace, unit products: 12621312 110",
        "walks modulus 9009, length 5, trace, unit products: 28943360 22",
        "factorization inequalities: 14000",
    ]),
    "uniform-turnover/check_departures.py": ([], [
        "pairs of labels and displacements 29160",
        "nonempty displacement classes 43912",
        "contributing interval pairs 56342",
        "graph exponents and 1001 recurrence counts verified",
    ]),
    "uniform-turnover/check_gap.py": ([], [
        "product bound residue tests 383955",
        "two-scale averaging tests 202752",
        "random sublist moments and dyadic tail bounds 100",
    ]),
    "uniform-turnover/check_weighted.py": ([], [
        "displacement residue classes 2373",
        "Möbius divisor coefficients 1365",
        "same-side boundary tests 15516",
        "counts and changes 420",
    ]),
    "bounded-height/height-mill/check_mill.py": ([], [
        "First-row minimum 98/461 and all rate caps pass",
        "Simultaneous absence exception below 0.0000000001",
        "Basic Haar risk bounds 0.0026921283 0.0848034223",
        "Auxiliary proportion before the factor .90 0.1013258217",
        "Additional risk bounds 0.0024876431 0.0198698440 0.0243053822 0.0011880378 0.0464774641",
        "Starting measure per unit width above 0.0281111390",
        "All overlap budgets pass. P2 and P1 missing mass below 0.0727725000 0.0538000000",
        "Width and induction endpoints pass",
        "Tail loss bounds 0.0808685156 0.5602313857 0.3680524768 0.3121366614",
        "Final lower bound 1.2565815384 exceeds 1.2483333334",
    ]),
    "cyclic-selection/check_bounds.py": ([], [
        "Strict or weak inequalities 27",
    ]),
    "cyclic-selection/check_facets.py": ([], [
        "Facet boxes, no cheap site, multiple sites 18340 35 18305",
        "Positive projected-height pairs with weights 4095",
    ]),
    "cyclic-selection/check_finite.py": ([], [
        "p r q 3 1 2 states 15 extensions 75 maximum lengths [2, 5]",
        "p r q 5 1 3 states 980 extensions 13720 maximum lengths [4, 9, 14]",
        "p r q 3 1 4 states 315 extensions 3465 maximum lengths [2, 5, 8, 11]",
        "p r q 3 2 2 states 310 extensions 5270 maximum lengths [4, 7]",
        "p r q 2 2 3 states 85 extensions 935 maximum lengths [2, 4, 6]",
        "p r q 2 3 3 states 413 extensions 9499 maximum lengths [3, 5, 7]",
        "p r q 3 3 2 states 41624 extensions 2206072 maximum lengths [6, 9]",
        "p r q 2 3 5 states 28850 extensions 1125150 maximum lengths [3, 5, 7, 9, 11]",
    ]),
    "cyclic-selection/check_reflections.py": ([], [
        "Surjective colorings without a monochromatic plane 4032",
        "Distinct systems and selections 15 480",
        "Odd parts of gcds of determinants {1: 474, 3: 6}",
    ]),
    "cyclic-selection/check_survival.py": ([], [
        "Group tests {'quotient inequalities': 26109, 'two planar shifts': 35989}",
        "Survival {'marked boundaries': 67086, 'saturated complements': 41698, 'terminal runs': 91757}",
        "After shortening {'growth in subgroup': 79768, 'disjoint subgroup': 6429}",
    ]),
    "cyclic-selection/check_transfer.py": ([], [
        "Exchange spans 1500",
        "Marked systems, proper nontrivial J, primitive normal tests, projected gaps 20090 17214 68880 482160",
        "Disjoint packet families and strict threshold tests 41472 135305",
    ]),
    "abelian-kernels/check_abelian.py": ([], [
        "dual pairs, triples, covers 2174 14651 217",
        "optional sets and shifts 4250 65191",
        "n, r, kernel, carry lists, states, extensions, maxima 2 3 (2, 2) 20 3315 102765 [3, 5, 5, 7]",
        "n, r, kernel, carry lists, states, extensions, maxima 2 2 (2, 2, 2) 36 47826 1482606 [2, 4, 4, 6, 6, 6, 6, 7]",
        "n, r, kernel, carry lists, states, extensions, maxima 2 2 (2, 4) 36 86261 2674091 [2, 4, 6, 8, 8, 8, 8, 10]",
        "n, r, kernel, carry lists, states, extensions, maxima 3 2 (2, 2) 10 69618 2436630 [4, 7, 7, 10]",
        "totals 102 207020 6696092",
    ]),
    "abelian-kernels/check_extenders.py": ([], [
        "orders 2 2 extensions, final states, nonempty, full fiber 3 3 3 3",
        "orders 2 4 extensions, final states, nonempty, full fiber 113 15 14 2",
        "orders 2 6 extensions, final states, nonempty, full fiber 1196 34 33 3",
        "orders 2 8 extensions, final states, nonempty, full fiber 8165 59 58 2",
        "orders 2 10 extensions, final states, nonempty, full fiber 40467 88 87 3",
        "orders 2 12 extensions, final states, nonempty, full fiber 137156 91 90 2",
        "orders 3 3 extensions, final states, nonempty, full fiber 208 32 32 8",
        "orders 3 6 extensions, final states, nonempty, full fiber 17822 129 128 8",
        "orders 3 9 extensions, final states, nonempty, full fiber 476022 427 426 6",
        "orders 4 4 extensions, final states, nonempty, full fiber 6213 73 72 12",
        "orders 4 8 extensions, final states, nonempty, full fiber 1456333 433 432 8",
        "orders 5 5 extensions, final states, nonempty, full fiber 282576 289 288 24",
        "orders 6 6 extensions, final states, nonempty, full fiber 3423818 193 192 24",
        "totals 5850092 1866 1855 105",
    ]),
    "abelian-kernels/check_klein.py": ([], [
        "weights, corners, strict samples 6188 24752 30940",
        "bases, even centers, single overlaps 1768 584 288",
        "subgroup inequalities 8",
    ]),
    "uniform-count/check_extensions.py": ([], [
        "n r q 2 3 2 carry lists 4 states 22 extensions 330 maximum lengths [3, 5]",
        "n r q 2 3 3 carry lists 10 states 460 extensions 10580 maximum lengths [3, 5, 7]",
        "n r q 2 3 4 carry lists 20 states 4566 extensions 141546 maximum lengths [3, 5, 7, 9]",
        "n r q 2 3 5 carry lists 35 states 42425 extensions 1654575 maximum lengths [3, 5, 7, 9, 11]",
        "n r q 3 2 3 carry lists 6 states 8982 extensions 233532 maximum lengths [4, 7, 10]",
        "n r q 3 3 2 carry lists 4 states 51071 extensions 2706763 maximum lengths [6, 9]",
        "n r q 4 2 2 carry lists 3 states 9855 extensions 305505 maximum lengths [6, 10]",
        "totals 82 117381 5052831",
    ]),
    "uniform-count/check_sections.py": ([], [
        "strict growth tests 128086",
        "sections, opposite pairs, additive lifts 85521 1321 141",
        "charts, larger lattices, missed characters, tested sites 23184 9476 1263 267456",
    ]),
    "supported/check_bounds.py": ([], [
        "Strict and weak inequalities verified 101",
    ]),
    "supported/check_boxes.py": ([], [
        "Sharp examples 3",
        "Lattice enumeration {'lists': 175, 'global sites': 11216, 'unsupported sites': 2335, 'two-mark tests': 136242, 'three-color tests': 3132, 'boundary-only successes': 339}",
    ]),
    "supported/check_supported.py": ([], [
        "rectangles {'splits': 43680, 'diagonal splits': 14632, 'rectangles': 339886}",
        "faces {'diagonal thirds': 8332, 'ray thirds': 4401, 'reserved widths': 252, 'heavy ray exclusions': 10}",
        "removals {'heavy removals': 253664, 'small heights': 49675, 'first third': 1840}",
    ]),
    "light-grid/check_spans.py": ([], [
        "Table rows and minimum certified margin in billionths 10 1479",
        "Integrated pair identities 3456",
        "Exact union comparisons 2880",
    ]),
    "composite-energy/check_composite.py": ([], [
        "Exponent reductions and completion comparisons 19460 3696",
        "Gcd decompositions, mergers and signed bands 2080 140 2112",
        "Lattice squares and shortest vectors with common factors 1246654 146",
    ]),
    "composite-energy/check_mixed.py": ([], [
        "Bands, distinct outputs and terms 80 141747 368670",
        "Prime-power outputs and modified levels 1517 98",
        "Pairs of end ranges 9717",
    ]),
    "composite-energy/check_orders.py": ([], [
        "Prime power levels and coset forms 380 220",
        "Product orders and dilation averages 12879 25758",
        "Primorial rows and largest size 7 510510",
    ]),
    "bounded-height/height-gap/check_gap.py": ([], [
        "Normalizing product >= 2180467243443/500000000000000",
        "All exact checks passed.",
    ]),
    "bounded-height/height-gap/check_isolation.py": ([], [
        "Excluded positive masses through 75 / 1000",
        "Excluded positive masses through 100 / 1000",
    ]),
    "high-order/check_harmonics.py": ([], [
        "Modulus, cutoff, class pairs and nonprimitive shortest vectors 3600 4 780 208",
        "Proper solutions, nonunit reductions and differences 23676 21012 6880",
        "Determinants, common neighbors and nonzero harmonics 23316 736 42",
        "Modulus, cutoff, class pairs and nonprimitive shortest vectors 7560 5 1556 648",
        "Proper solutions, nonunit reductions and differences 40032 36776 11424",
        "Determinants, common neighbors and nonzero harmonics 36256 1251 58",
        "Modulus, cutoff, class pairs and nonprimitive shortest vectors 20160 6 1952 932",
        "Proper solutions, nonunit reductions and differences 58288 54984 15520",
        "Determinants, common neighbors and nonzero harmonics 53188 1398 68",
        "Normalization cases and strict increases 280917 212787",
        "Outside fraction threshold 55/98",
    ]),
    "modular-lifts/check_lifting.py": ([], [
        "Threshold, stage schedules and order comparisons 3804367766993658379340179206368224/1401767278142590296989514612025615 220 6561",
        "Perturbation determinants, nonzero and nonzero with reused columns 840 786 228",
        "Column factorizations, merged edges and lifted edges 540 360 540",
        "Rectangular residue groups and nonminimal lifts 5224 37726",
    ]),
    "modular-boxes/check_lifts.py": ([], [
        "Residue groups and unchosen lifts 1933 19627",
        "Two-anchor decompositions, negative, nonminimal 24876 12438 14784",
        "Products and repeated lifts under enlargement 12656 9712",
    ]),
    "modular-boxes/check_orders.py": ([], [
        "Witnessed pairs, nonunit cancellations, merged classes 313600 131712 369",
        "Normalizations and noncoprime scales 23805 8970",
        "Extremal partitions and label pairs 117 14391",
    ]),
    "translated/check_boolean.py": ([], [
        "r 1 m 1 shells 4 labels 9 max second moment / mass 75626/395395",
        "r 1 m 2 shells 3 labels 9 max second moment / mass 878/49049",
        "r 2 m 1 shells 3 labels 9 max second moment / mass 10742/65351",
        "r 2 m 2 shells 4 labels 9 max second moment / mass 1468/69069",
        "r 1 m 1 shells 4 labels 32 max second moment / mass 37073839094699/907064795515762",
        "r 1 m 2 shells 6 labels 112 max second moment / mass 2976356234994157803793762712005/2919732535040535562467242544209763",
        "r 2 m 1 shells 5 labels 48 max second moment / mass 57825582860513/1379921382812438",
        "r 2 m 2 shells 6 labels 168 max second moment / mass 501491781731680438173098195013/525393938080717788385442390713394",
    ]),
    "translated/check_grid.py": ([], [
        "Determinant fibers 27512",
        "Local valuation kernels 1784",
    ]),
    "period-grid/check_pairs.py": ([], [
        "Triangular integrals and lifted pair identities 800 500",
        "Affine determinant progressions 17575",
        "Averaged nonzero grids and signed projections 9000 90",
    ]),
    "period-grid/check_projection.py": ([], [
        "Exposure configurations 27932 low-order tests 56 variance identities 1960",
        "Lifted centers 119314 congruences 162000",
        "Frequency restrictions 99608",
    ]),
    "period-grid/check_sieve.py": ([], [
        "Sieve states 972 without overflow 482 support bounds 482",
    ]),
    "bounded-height/below-two/check.py": ([], [
        "check_constants.py",
        "Shift 420/773 and lower coefficients 25460/30147 40736/70343",
        "Partner and tail constants passed",
        "Missing width bounds 3/40 and 1/8",
        "Two-interval lower bound on H/D 38651/38500",
        "check_affine.py",
        "Strict affine inequalities 143",
        "Affine subdivision 13 breakpoints; maxima 13/300 1/18",
        "check_geometry.py",
        "Split pairs in I, J, K and the two even ranges (2083, 50172, 6769, 9150, 5566) at N = 3000",
        "Odd third positions, retained partner labels and exceptions (10497, 56143, 13309) at N = 3000",
        "Partner rows low, high and remaining triples (5874, 1485, 13071) at N = 3000",
        "Uniform partner rows 24551 at N = 3000",
        "check_endpoint.py",
        "Prime 5 states 10240 passes 3",
        "Prime 7 states 163840 passes 6",
        "Excess factors bounded by 1/30 and 18/125",
        "Lower bound on H/D 1635457844/1620166625",
        "check_reverse.cpp",
        "Prime 5 rounds 4 states 10240 edges 1459996",
        "Prime 7 rounds 7 states 163840 edges 91760764",
        "check_gap.cpp",
        "p 5, n 5, triples 270, maximum gap 3 of 3",
        "p 7, n 7, triples 2590, maximum gap 3 of 3",
        "p 11, n 11, triples 37620, maximum gap 3 of 3",
        "p 13, n 13, triples 95810, maximum gap 3 of 3",
        "p 17, n 17, triples 414120, maximum gap 3 of 3",
        "p 19, n 19, triples 751944, maximum gap 3 of 3",
        "p 23, n 23, triples 2072070, maximum gap 3 of 3",
        "p 29, n 29, triples 6982794, maximum gap 3 of 3",
        "p 5, n 25, triples 22734, maximum gap 15 of 15",
        "p 7, n 49, triples 686750, maximum gap 21 of 21",
        "p 5, n 125, triples 2561694, maximum gap 75 of 75",
        "p 7, n 343, triples 22508883, maximum gap 147 of 147",
        "check_tables.cpp",
        "Seven rates 6",
        "Ordinary rates 434",
        "Tagged rates 586",
        "Total states 336244642",
        "../reflection/check.py",
        "Price and cutoff inequalities passed",
        "Nodes 106 Groups 18",
        "Budget upper bound 11950011207600440626329497001/18386079570724851990365000000",
        "Certified below 13/20",
        "Exact tables checked 434 ordinary and 586 tagged",
    ]),
    "branches/check_cases.py": ([], [
        "check_packing {'dependencies': 720, 'recovered': 720, 'rank_drop_primes': 300, 'nontrivial_d_kernels': 172, 'nontrivial_e_kernels': 143, 'zeros': 144}",
        "check_boolean {'three_slot_systems': 165, 'four_slot_systems': 4169}",
        "check_initial {'patterns': 247, 'pivot_tests': 903, 'sliding': 264}",
        "check_middle {'common_fillers': 21, 'external_cases': 84, 'final_supports': 48360, 'extra_record': 372}",
        "check_parameters {'rows_9': 1061, 'rows_6': 7073, 'rows_7': 2284, 'rows_8': 710}",
    ]),
    "branches/check_clipping.py": ([], [
        "Direct clipping examples 272",
        "7 rows, width 160 word 000111 maximum 576095161483666 threshold 8528094367435635/3010511040874706",
        "8 rows, width 160 word 0000111 maximum 76470199109661295 threshold 1019577625654783815/372499488388604182",
        "Height bound 3804367766993658379340179206368224/1401767278142590296989514612025615",
    ]),
    "branches/check_score.py": ([], [
        "Endpoint 3804367766993658379340179206368224/1401767278142590296989514612025615 coefficient slope 1401767278142590296989514612025615/720479755079959725963247059911871",
        "epsilon 2^-51, K 47, 32T <= 4793853821072143911/50000000000000000000 < 2397/25000",
        "ordered pair constant 27/100000, weighted triple constant 17/10000000",
        "epsilon 2^-59, K 55, 32T <= 1271900033613614323/25000000000000000000 < 159/3125",
        "ordered pair constant 21/12500, weighted triple constant 1/100000",
        "epsilon 2^-76, K 72, 32T <= 695200101432318093/50000000000000000000 < 1391/100000",
        "ordered pair constant 71/25000, weighted triple constant 7/400000",
        "epsilon 2^-80, K 76, 32T <= 1032460409644586379/100000000000000000000 < 1033/100000",
        "ordered pair constant 59/20000, weighted triple constant 91/5000000",
        "Uniform tail constant 40",
    ]),
    "near-half/check_congruence.py": ([], [
        "times 11, lower bound on hole measure 47/500 > 1/11",
        "times 8, lower bound on hole measure 955127/7320500 > 1/8",
        "times 7, lower bound on hole measure 147181/1024000 > 1/7",
        "nonresonant label pairs 1294, vanished characters 93168",
    ]),
    "near-half/check_transfer.py": ([], [
        "departure count states 343, weighted sum 105989290209852450/40935318152729 < 2590",
        "projection comparisons 390, lifts 9165",
        "lifts with coincident centers 3465",
    ]),
    "tight-divisor/check_fibers.py": ([], [
        "Projected hits 2317392 active reduced centers 3333576",
        "Individual residue bounds 16408",
    ]),
    "tight-divisor/check_order.py": ([], [
        "Orders and lifetime vectors 75000 changes 61536 prefix checks 1350000",
    ]),
    "tangent-rank/check_circuits.py": ([], [
        "Beta 9317864/3414235 cost bounds 36034072/37556585 6473887/6828470",
        "Smith kernels 400 candidate lifts 355484",
        "Local rank checks 155",
        "Support patterns 842 missing/reference pairs 44050",
    ]),
    "tangent-rank/check_score.py": ([], [
        "Endpoint 9317864/3414235 coefficient slope 3414235/440853",
        "epsilon 2^-52, K 46, 32T <= 9707110119546319477/100000000000000000000 < 2427/25000",
        "ordered pair constant 3/12500, weighted triple constant 1/1000000",
        "epsilon 2^-60, K 54, 32T <= 5138167360754988363/100000000000000000000 < 5139/100000",
        "ordered pair constant 33/20000, weighted triple constant 1/100000",
        "epsilon 2^-77, K 71, 32T <= 1398964867236817313/100000000000000000000 < 7/500",
        "ordered pair constant 283/100000, weighted triple constant 17/1000000",
        "Uniform tail constant 51",
    ]),
    "tangent-rank/check_walk.py": ([], [
        "Consecutive minimum identities 7812",
    ]),
    "turnover/check_clipping.py": ([], [
        "label masks 7280, surviving center images 174090",
        "source and image displacement comparisons 600",
        "separated scale comparison 270029459/30000000000 > 97/12000",
    ]),
    "turnover/check_score.py": ([], [
        "epsilon 2^-52, K 48, 32T <= 606298346867388489/6250000000000000000 < 9701/100000",
        "ordered pair constant 3/12500, weighted triple constant 1/1000000",
        "epsilon 2^-60, K 56, 32T <= 1030885369530787129/20000000000000000000 < 1031/20000",
        "ordered pair constant 33/20000, weighted triple constant 1/100000",
        "epsilon 2^-77, K 73, 32T <= 705762104741188519/50000000000000000000 < 353/25000",
        "ordered pair constant 283/100000, weighted triple constant 17/1000000",
    ]),
    "turnover/check_turnover.py": ([], [
        "states 7560, all positive 7206, tight 30, worst exceptional slack -96",
        "endpoint surplus 13/124 other excess 171/215264",
    ]),
    "ratio-boxes/check_boxes.py": ([], [
        "Anchor tests 2187 integer common neighbors 8003",
        "Sharp proportion tests 4082",
        "Valuation tuples 19551 with nontrivial common subtraction 72",
        "Tuple heights 70224 exact moments 175 tail comparisons 140",
    ]),
    "grid-inverse/check.py": ([], [
        "Uniform margins for d = 1, 2 and relation exponents for k = 3 through 1002",
        "Product moments {'distributions': 140, 'moments': 560, 'products': 420}",
        "Small difference sets {'endpoint pairs': 11301, 'instances': 150}",
        "Geometric checks {'planar': 800, 'grid': 6096}",
        "Lattice lifts {'first quotient': 45684, 'second quotient': 16032, 'rank drops': 72}",
        "Short relations {'convolution powers': 32, 'support checks': 40, 'grid tuples': 582, 'reciprocal grids': 7289}",
    ]),
    "nine-rows/forest_signs.py": (["7", "2"], ["threshold 7 2 393 1854 167 30841/10122"]),
    "nine-rows/check_nine.py": ([], [
        "2 rows, 4 compatible matrices, 2 orbits",
        "3 rows, 32 compatible matrices, 5 orbits",
        "4 rows, 400 compatible matrices, 15 orbits",
        "5 rows, D=2, 3 direct clipping comparisons",
        "6 rows, D=1, 35 direct clipping comparisons",
        "7 rows, D=2, 263 direct clipping comparisons",
        "8 rows, D=1, 1584 direct clipping comparisons",
        "6 rows, J2=13903/101376, J1=137/990, T2=412621/141475, T1=28193/9665",
        "7 rows, J2=5000/41209, J1=22487/188384, T2=1665778/593469, T1=7619797/2715222",
        "Nine-row recovery choices 52416",
        "beta=78718438967/28679389425 (2.744773879265)",
        "7 rows, D=20, 263 forests, M=333465193, T=32519229251/11154704016",
        "8 rows, D=20, 1584 forests, M=5723961673, T=882143104665/314578533311",
    ]),
    "nine-rows/check_nine_constants.py": ([], [
        "endpoint 78718438967/28679389425 slope 28679389425/15623782232",
        "epsilon 2^-77, K 73, 32T <= 705762104741188519/50000000000000000000 < 353/25000",
        "epsilon 2^-83, K 79, 32T <= 452259076942242889/50000000000000000000 < 181/20000",
        "uniform bounds C <= 192/(K+2)^(3/2), E <= 32/(K+2)^(3/2), tail constant 38",
    ]),
    "nine-rows/check_tangent.py": ([], [
        "Directional determinants {'lifts': 39, 'radial': 333, 'determinants': 12}",
        "Omitted factors 2972",
    ]),
    "jet-height/check_constants.py": ([], [
        "endpoint 48969588/17784445 slope 17784445/13400698",
        "epsilon 2^-76, K 72, 32T <= 142072651779440953/10000000000000000000 < 1421/100000",
        "epsilon 2^-82, K 78, 32T <= 909983907995106521/100000000000000000000 < 91/10000",
        "uniform bounds C <= 192/(K+2)^(3/2), E <= 32/(K+2)^(3/2), tail constant 33",
    ]),
    "jet-height/check_nested.py": ([], [
        "Strict parameter cases 40400 beta 48969588/17784445",
        "Support patterns, ordered pivots, root lists 5810 48888 297546",
        "Singular specializations 3280",
    ]),
    "jet-height/check_second.py": ([], [
        "Finite thresholds 11264",
        "Derivative determinants {'pairs': 2631, 'gcd_loss': 370, 'negative': 750, 'orders': 1915, 'determinants': 137, 'hypersurfaces': 9}",
    ]),
    "height-frontier/check_frontier.py": ([], [
        "row thresholds 5, affine pieces 10, integral comparisons 5050",
        "height endpoint 11366405/4097082, maximum second exponent 66/37",
        "turnover surplus 9461/640000, weight constants 1/25000000, 1/1000000",
    ]),
    "height-frontier/check_poisson.py": ([], [
        "cyclic shifts and inserted counts on 97655 paths",
        "epsilon 2^-74, K 71, 32T <= 1449577427736098737/100000000000000000000 < 29/2000",
        "epsilon 2^-80, K 77, 32T <= 926717538053894267/100000000000000000000 < 927/100000",
        "uniform bounds C <= 192/(K+2)^(3/2), E <= 32/(K+2)^(3/2), tail constant 28",
    ]),
    "cyclic-colors/check_growth.py": ([], [
        "short planar proof {'generating triples': 248982, 'two removals': 10656, 'three removals': 111925, 'subgroup reversals': 67}",
        "four-color base {'even': 59733, 'odd progressions': 3000, 'odd reflected': 71604, 'order-three collisions': 1392}",
        "residual quotient-growth checks 226680",
        "supported mark growth checks 196519",
    ]),
    "cyclic-colors/check_slices.py": ([], [
        "witness triples 216 accepted 7",
        "cyclic distance checks 2000",
        "central slice partition checks 30272",
        "primitive segment absorptions 45961",
        "heavy plane reservations 5530",
        "plane label checks 40401",
        "proper parity flats with at least three points 14",
    ]),
    "cyclic-colors/check_uniform.py": ([], [
        "contact check: 58 denominator averages, 27 direction triples, 7 allowed",
        "height check: 1512 central slices, 788544 plane-overlap bounds",
        "sharpness: 123410 triples in 40 examples",
        "translated check: 36 exact boxes, 48759 sites, 2520 cyclic tests",
    ]),
    "one-anchor/check_anchor.py": ([], [
        "One-anchor crossings {'long': 60105, 'negative': 94240, 'two': 349300, 'zero': 3786}",
        "Divisor and assignment windows {'different': 25482, 'same': 2718, 'split': 865, 'triple': 14144, 'window': 774}",
        "Projected pairs {'double_given': 2500, 'modulus_one': 762, 'negative': 3759, 'opposite_pair': 2500, 'single_given': 2500}",
        "Conditional entropy {'chain': 192, 'conditional': 576}",
        "Assignment resampling {'inverse': 5868, 'opposite_projection': 5169}",
    ]),
    "one-anchor/check_anchor_models.py": ([], [
        "Path inequalities {'length_2': 127640, 'length_later': 36040, 'negative': 35960, 'prime_interval': 64}",
        "Monotone self-dual families and survivors {3: (1, 1), 4: (8, 0), 5: (76, 0), 6: (2640, 0)}",
        "D/S exponent patterns and survivors (72960, 36)",
        "Equal exponents and strict thresholds 1764",
        "Finite transitions {'D': 98304, 'S': 98304}",
    ]),
    "one-anchor/check_anchor_sums.py": ([], [
        "Unweighted record pairs {'lost_factor': 1866, 'modulus_one': 2569, 'multiple_lifts': 4566, 'projection': 6000}",
        "Prime collisions {'distinct_q': 4800, 'equal_q': 4800, 'nonunit_s': 4635, 'repeated_factor': 1569}",
        "Prime bounds {'below_half': 206, 'equality': 19, 'product_excluded': 19160, 'uniform_bound': 5916}",
    ]),
    "common-lifts/check_affine.py": ([], [
        "affine cells 21800",
        "changed individual sums 156",
        "negative test cells 11500",
        "nonintegral shift 3564",
        "nonzero entries of signed test 6544",
        "nonzero integral entries 20816",
        "positive test cells 2620",
        "reduced cofactor 1744",
        "target cells 7391",
        "translate permutations 912",
        "triple identities 28492",
    ]),
    "common-lifts/check_compression.py": ([], [
        "CRT lifts 209736",
        "adjacent lifts 320368",
        "both factors nontrivial 5934",
        "cells 12951",
        "common prime left 15154",
        "compressed to one 19052",
        "discarded first label 1840",
        "nontrivial cofactor 32676",
        "nonzero lift index 20035",
        "overlapping sources 33616",
        "pair integrals 436",
        "pair lifts 41624",
        "preserved adjacent winners 208108",
        "reduced denominators 5400",
        "source cells 52816",
        "triples 80092",
    ]),
    "common-lifts/check_lifts.py": ([], [
        "affine primitive relations 104988",
        "affine signed identities 42240",
        "cofactor above one 4738",
        "excluded divisors of r 8",
        "local prime winner lists 478",
        "mixed composite lifts 1742",
        "mixed discarded raw lifts 286",
        "mixed lifts 21194",
        "negative signed integrals 9403",
        "nonidentity translates 5640",
        "nonintegral translate at z 14984",
        "old prime lifts 14150",
        "original triple centers 34996",
        "permuted translates 33760",
        "positive signed integrals 4127",
        "raw target cells 6991",
        "reduced denominator not dividing d 14984",
        "strictly smaller replacement 152",
        "switch and pair lift 1060",
        "third speed divisible by p after switch 172",
        "third speed divisible by p before switch 2460",
    ]),
    "common-lifts/check_products.py": ([], [
        "cell identities 16752",
        "cells 6310",
        "full product activations 52",
        "integral identities 16",
        "intermediate lifts 786",
        "isolated product lifts 156",
        "lifts 38604",
        "positive bad integrals 7",
        "prime activations 3237",
        "primitive extra labels 44",
    ]),
    "prime-pairs/check_mixed.py": ([], [
        "Mixed eliminations {'cell': 7200, 'distinct': 9753, 'equal': 1047, 'prefix': 2534}",
        "Cell paths {'path': 116471, 'spacing': 104672}",
        "Thresholds 773161",
        "Greedy examples 150",
    ]),
    "prime-pairs/check_single.py": ([], [
        "Quotient cells {'pairs': 600724, 'zero': 189544, 'nontrivial_F': 226734, 'common_labels': 20412, 'exact_gcds': 172646}",
        "Recovery {'settings': 121800, 'multiple_residues': 14844, 'equations': 355010, 'nonunit_b': 117822}",
        "Normalized pair restrictions 13974",
        "Divisor exponent windows 5838540",
    ]),
    "prime-pairs/check_slopes.py": ([], [
        "extraction {'accepted': 4452, 'blocked_divisors': 646, 'common_prime_kept': 1128, 'shortened': 4446}",
        "walks {'different_losses': 27116, 'endpoint_loss': 4868, 'interior_loss': 7896, 'nontrivial_modulus': 8080, 'separated': 50320, 'walks': 8400}",
        "weighted_recovery {'cofactor': 24336, 'marginals': 40500, 'prime': 8812}",
        "endpoints {'pair_grid': 16232, 'prime_grid': 20723, 'walk_grid': 160656}",
    ]),
    "prime-pairs/check_sums.py": ([], [
        "Exponents {'crossing': 52436, 'pair': 319837}",
        "Walks {'even': 2209, 'odd': 1791}",
        "Eliminations {'cofactor': 6000, 'cross': 2161, 'nontrivial_gcd': 4439, 'prime': 3975}",
        "Normalized pairings 34512",
    ]),
    "mixed-energy/check_energy_completion.py": ([], [
        "Fourier exponent tests 102960",
        "Parseval, zero and signed frequency checks {'interval': 3000, 'zero': 1849, 'band': 17118}",
    ]),
    "mixed-energy/check_energy_intervals.py": ([], [
        "Shifted lattice cases at or above lambda, below lambda, worst ratio: 113004 10542 63/37",
        "Complementary interval cases: 3680",
    ]),
    "mixed-energy/check_energy_powers.py": ([], [
        "Exponent cells, moment costs, sharp ranges: 600 7200 634",
        "Gram cases: 4095",
        "Smooth interval cases: 94206",
    ]),
    "three-colors/check_colors.py": ([], [
        "five-output certificates: 7 matrices, 42 row pairs, 80 sign patterns",
        "scalar and vector identities: 46109 choices",
        "saturation matrices: 1031 normalized residue patterns, primes through 43",
        "geometry: 3600 site sets, 29437 missing-color tests, 263 with ten or more sites, 211 rank nine, 4 with one color spanning",
        "translated five-output example: rank ten, only output five in the body",
    ]),
    "three-colors/check_saturation.py": ([], [
        "Five outputs: 28 affine rows, 7168 cube vertices over the seven certificates, 54 forbidden and 26 remaining sign patterns, 130 shorter sign patterns.",
        "Dependencies: 4 surviving strict orders, 1 after choosing pair minima.",
        "Scalar inequality: 22 eligible rays out of 26 in the exact fan, and four affine basis evaluations.",
        "Saturation: 138834 normalized residue vectors at 31 primes through 127, 4975 cases requiring the four-row argument.",
        "Planar reflection: 6777 rational affine centers.",
        "Parity partitions: 1324 among 3^8 tested, by number of B parities {1: 456, 2: 532, 3: 280, 4: 56}.",
        "Prime-power bound: 144 Smith normal forms and exact nilpotence thresholds.",
    ]),
    "prime-windows/check_transport.py": ([], [
        "bad-prime pair tests 53655",
        "branches 1016",
        "divisibility tests 147114",
        "gcd identities 49038",
        "largest observed pair load 857/288",
        "multiple options 342",
        "non-unit triple gcd 108",
        "nontrivial gcd 216",
        "nonzero lift 897",
        "one-speed inverses 3048",
        "triple integrals 115",
        "unequal pair gcds 100",
        "wrapped time 585",
    ]),
    "prime-windows/check_windows.py": ([], [
        "cells 66855",
        "displacements 2367",
        "integrals 30",
        "nonzero cap 10",
        "nonzero pairs 10",
        "nonzero triples 9",
        "overlaps 15684",
        "pair bounds 1257",
        "pair cells 356",
        "pair plus new 418",
    ]),
    "height-cap/check_determinant.py": ([], [
        "Layer ranks 39, exact determinants 51, nonunit examples 25",
    ]),
    "height-cap/check_recovery.py": ([], [
        "Parameter cases 58080 beta 11366405/4097082",
        "Determinants, nonzero, nontrivial cancellation 450 450 314",
        "Singular normalized pivot specializations 12600",
        "Footprint monomials, extremal classes 401280 1568",
        "Reduced-ratio determinants, nontrivial modulus losses 15900 7254",
    ]),
    "prime-cells/check_cells.py": ([], [
        "Cell exponents 36803",
        "Product cell checks {'cell': 1164, 'path': 340981, 'separation': 148600}",
    ]),
    "prime-cells/check_pairing.py": ([], [
        "Exponent checks {'determinant': 5143, 'difference': 16022, 'iteration': 100953, 'prime': 3571, 'residual': 4477}",
        "Projected caps 32884",
        "Pairs by zero determinant {False: 20232, True: 14468}",
    ]),
    "parity-exact/check_balanced.py": ([], [
        "Scaled lattice grid Counter({'closed': 779010, 'mixed': 303816, 'targets': 152328, 'zero_y_residues': 16632, 'residual_missing': 840, 'uniform': 840, 'multiple': 840, 'excluded_endpoint': 420, 'lists': 210})",
        "Integer subset sums Counter({'sums': 1311418, 'mixed': 650102, 'uniform': 18218, 'lists': 288, 'ordinary_odd': 168})",
        "Planar comparisons Counter({'four_directions': 6468, 'signed_pairs': 840, 'hollow': 210})",
    ]),
    "parity-exact/check_compress.py": ([], [
        "Seed, systems, midpoint closure, unsigned norm, pointed, balanced",
        "((1, 0, 0), (0, 1, 0), (0, 0, 1)) 0 0 0 0 0",
        "((1, 0, 0), (1, 2, 0), (0, 0, 1)) 39 39 39 800 32",
        "((1, 0, 0), (0, 1, 0), (1, 1, 2)) 34 34 34 696 48",
        "((1, 0, 0), (0, 1, 0), (-1, -1, 3)) 95 84 3 63 0",
        "((1, 0, 0), (-1, 4, -2), (0, 0, 1)) 766 24 0 0 0",
        "((1, 0, 0), (1, 2, 0), (1, 0, 2)) 2783 7 7 144 0",
        "Only one oriented class. Its required contact rows are [(-1, 0, -1), (-1, 0, 1), (0, -2, -1), (2, 2, 1)]",
    ]),
    "parity-exact/check_large_normal.py": ([], [
        "Integer interpolation inequalities 132858",
        "Counter({'nonzero levels': 5660, 'pairing': 1484})",
    ]),
    "parity-exact/check_nearest.py": ([], [
        "sites spanning bodies chamber0 chamber1",
        "4 58 58 0 0",
        "5 56 96 17 19",
        "6 28 556 4 4",
        "7 8 32 0 0",
        "8 1 206 0 0",
        "Distinct oriented configurations 32",
        "Short equality rows by multiplier {1: 52, 2: 36}",
        "SHA-256 of sorted Python tuple keys 9fdf69ba5ca77da4abf57a0c5ebe0f8fffc871289da073b6bd04134b37ef499c",
    ]),
    "parity-exact/check_norm.py": ([], [
        "Hermite forms, valid, inequivalent 56 16 6",
        "Global counts with both signs (3717, 188, 83, 3406, 160)",
        "Contact triples, jointly feasible 264 2",
    ]),
    "parity-exact/check_one.py": ([], [
        "Counter({('targets', 1): 64191, ('mixed parity', 1): 54703, ('same parity closed', 1): 14943, ('consistent', 1): 9488, ('targets', 2): 7310, ('mixed parity', 2): 6752, ('endpoint', 1): 5455, ('endpoint comparisons', 0): 5259, ('endpoint comparisons', 1): 4239, ('same parity closed', 2): 1648, ('carry two', 1): 1086, ('endpoint', 2): 816, ('consistent', 2): 558, ('configurations', 1): 254, ('carry two', 2): 242, ('configurations', 2): 31})",
    ]),
    "parity-exact/check_pairs.py": ([], [
        "Pair comparisons 290137",
        "Counter({'rows': 3385, 'higher labels': 1981, 'sharp': 170, 'integral endpoint': 50})",
    ]),
    "parity-exact/check_shell.py": ([], [
        "Nearest sites 4 spanning sets 58 direction sets 58 forced midpoints 0",
        "Nearest sites 5 spanning sets 56 direction sets 96 forced midpoints 36",
        "Nearest sites 6 spanning sets 28 direction sets 556 forced midpoints 8",
        "Nearest sites 7 spanning sets 8 direction sets 32 forced midpoints 0",
        "Nearest sites 8 spanning sets 1 direction sets 206 forced midpoints 0",
    ]),
    "parity-exact/check_three_planes.py": ([], [
        "Checked 375732 slice sums, 75650 with two levels, 60 sharp",
        "Checked 642 matching arc families, 642 sharp maxima",
        "Checked 1133 three-direction plane coefficients",
        "Checked 23 prime-square products, 18 nonzero matrices, 61455 shifts",
    ]),
    "lattice-trace/check_trace.py": ([], [
        "trace ranks 0 to 3 by required dimension 0 to 3 [[0, 0, 0, 20], [0, 4, 206, 396], [0, 0, 938, 1788], [0, 0, 0, 2480]]",
        "Fermat quotient checks 2612",
        "Laurent coefficient checks 20 nonzero traces 20",
    ]),
    "lattice-trace/check_moments.py": ([], [
        "Totals {'eligible': 414, 'full': 166, 'partial span': 101, 'proper': 46, 'target vectors': 1011, 'translates': 636, 'zero K': 202}",
    ]),
    "parity-fibers/check_compact.py": ([], [
        "First width bound  724185 cases  725 equalities",
        "Second width bound  82782 cases  85 equalities at W=2",
        "Correction intervals  84930 targets  2050328 strict choices",
        "Unequal pairs  32767 multiplicity compositions",
    ]),
    "parity-fibers/check_parallel.py": ([], [
        "Geometry 567 bodies 613 planes 10376 other fibers",
        "Coplanarity 43412 interior points 30896 matching boundary points",
        "Alternation 99 lists 480 groups 331 nonzero group moments",
    ]),
    "two-stocks/check_first.py": ([], [
        "grid pairs with offsets 2133668 one-carry cases 12",
        "compatible unit comparisons 4787808 negative odd weights 11696",
        "exact height corrections 16376 nonintegral centers 13202",
    ]),
    "two-stocks/check_second.py": ([], [
        "open lattice slices 37656 proper subgroups 4344 hits only outside subgroup 36",
        "uniform row swaps 381568", "overlapping second sums 5532",
        "zero-cost endpoints 62252 closed half-interval joins 73560",
        "one-sided integer medians 663 additive offset triples 559",
        "coupled median configurations 16215", "exact height corrections by divisible counts 120084",
    ]),
    "parity-limit/check_zonotopes.py": ([], [
        "translated full dimensional zonotopes 1500 closed/interior/boundary quadruples 5190 3978 3942",
        "one-parity sets by affine dimension [1412, 592, 255] odd boundary sites at affine dimension two 128",
        "half-open boxes 1200 nonempty one-parity sets 964 strict surplus checks 4354",
    ]),
    "parity-limit/check_support.py": ([], [
        "Binary  column sets 29  lists 18327  marked lists 1646528  requiring proper support 15834",
        "Mixed scales  column sets 1190  lists 109116  marked lists 9559872  requiring proper support 24918",
    ]),
    "parity-limit/check_transfer.py": ([], [
        "Marked exchange spans: 1500", "Digit-box gain inequalities: 836", "Boundary-packet allocations: 6192",
    ]),
    "high-primes/check_main.py": ([], [
        "Path exponent tuples 150340",
        "Paths grouped by absence of modulus loss Counter({False: 1860, True: 1140})",
        "Divisor bounds Counter({'second order': 22398590, 'later crossing': 6809430, 'residual': 6664, 'base': 3660})",
        "Factor patterns Counter({'partition': 508, 'missing': 277, 'three': 231})",
        "Prime rectangles 1500", "Two-prime inclusion-exclusion 920",
    ]),
    "high-primes/check_additional.py": ([], [
        "First crossings 22356",
        "Cofactor inequalities Counter({'conditioned upper': 55294, 'positive prediction': 864})",
        "Determinant divisibility Counter({'independent': 11434, 'dependent': 3540})",
        "Projected packing Counter({'deficient': 412, 'full': 38})", "Cyclic reductions 878",
    ]),
    "high-primes/check_tail.py": ([], ["Exponent configurations 9736"]),
    "parity-planes/check.py": ([], ["four-coefficient exact relation checks 12391","odd cubic expansions 3996"]),
    "parity-planes/check_carries.py": ([], ["reciprocal series: 2400 nonzero: 442","center pairs: 19600 ties: 1104 triples: 90000 generator pairs: 38916"]),
    "parity-planes/check_finite.py": ([], ["rank-two geometric examples 2400 proper sublattices 357 long primitive segments 1793","actual determinant checks 3 11 136 span 34"]),
    "parity-planes/check_transfer.py": ([], ["lattice cuts 800 changed zero-reference residues 493 with horizontal vectors 211","collinear cuts with prescribed total residues 4624"]),
    "parity-planes/check_layers.py": ([], ["layer residues 80199 positive slopes 160398","restricted sums 72927"]),
    "common-periods/check.py": ([], [
        "All exact return checks passed.", "aligned center laws 31892",
        "conditional residue bounds 213", "external prescriptions 891",
        "lift comparisons 10262", "nonzero shift bounds 10716", "pattern bounds 2756",
        "projected congruences 7003", "simultaneous multiples 12344", "strict merges 4845",
    ]),
    "common-periods/check_gcd.py": ([], [
        "All translated gcd checks passed.", "determinants 254694",
        "graph_edges 30000", "prime powers 1000", "truncations 3328",
    ]),
    "triple-heights/check.py": ([], [
        "All height and path checks passed.", "  crossing exponents  47840",
        "  distinct-center witnesses  11416", "  pairs of minima  8096", "  sliding averages  240",
    ]),
    "triple-heights/check_gcd.py": ([], [
        "All exact gcd checks passed.", "  cells  3326", "  lifts  16547",
        "  moment pairs  3025", "  priority triples  43308", "  rare triples  10152",
    ]),
    "triple-heights/check_central.py": ([], [
        "All exact central slice checks passed.", "  direct time integrals  50",
        "  layers  6322", "  pair divisors  3804", "  speed triples  288",
    ]),
    "index-colors/check.py": ([], [
        "projections 5582", "projected_overlaps (1000, 780, 768)", "local_covariance 1926",
        "translated_cells 49", "alignment 92742", "blocker_influence 2104",
        "poisson_support 3293", "divisor_conditioning (280, 14)",
    ]),
    "grid-pairs/check.py": ([], [
        "pair_parameters 29040", "direction_tests 36750", "average_tests 66528",
        "lift_tests 18828", "conductor_tests 10215", "sign_tests 1968", "reassembly_tests 46",
    ]),
    "grid-pairs/check_middle.py": ([], [
        "orbit_test 3314", "winner_cap_test 984", "center_test 1152",
        "harmonic_mark_test 23667", "sieve_weight_test 10", "log_divisor_test 1024", "flag_test 2511",
    ]),
    "fixed-height/check.py": ([], [
        "Merging base points, active congruences, duplicates (2096, 20987, 5412)",
        "Sequential tests, residue cells, large-grid cases (720, 698328, 4138)",
        "Ordering and prefix changes 75000",
    ]),
    "fixed-height/extract.py": ([], [
        "Divisibility order statistics 57344", "Canonical list checks 666",
    ]),
    "energy-exponent/check.py": ([], [
        "6000 translations, 5034 with cancellation, 966 exact recoveries",
        "2757 inverse-branch iterations",
        "10100 path-length comparisons",
        "29331 projected comparisons including 70 equalities",
        "238140 mixed-square coefficient comparisons",
    ]),
    "energy-exponent/check_ratios.py": ([], [
        "384 signed ratio tests, 67328 equations",
        "6419 block equations and primitive-height tests",
        "128 exact block energies",
        "200 weighted energy identities",
    ]),
    "polynomial-marks/check.py": ([], [
        "Shear and inverse sums 18474", "Determinant pairs 47760", "Polynomial periods 6726",
        "Replacements and correlations 8904", "Polynomial test checks passed.",
    ]),
    "fixed-cofactor/check_flags.py": ([], [
        "Mixed-order flag counts [284, 212, 11520, 8672, 6496, 58974, 36915]",
        "The uncapped example has 31 projected zeros and no marked zero.",
    ]),
    "fixed-cofactor/check_full.py": ([], [
        "p=3 full-stock counts by depth [6, 38, 43, 0]",
        "p=5 full-stock counts by depth [24, 861, 4435, 4266, 935, 0]",
        "p=7 full-stock counts by depth [61, 6388, 92975, 248748, 135518, 34643, 7104, 0]",
    ]),
    "fixed-cofactor/check_moments.py": ([], [
        "Absolute augmented minors and quadratic determinant [1, 2, 512]",
        "Length rule and binomial defect passed for 166 primes.",
    ]),
    "fixed-cofactor/check_scalar.py": ([], [
        "p=3 scalar counts by depth [1, 4, 3]",
        "p=5 scalar counts by depth [1, 36, 225, 142, 13]",
        "p=7 scalar counts by depth [1, 140, 4063, 13988, 3954, 890, 13]",
        "Half-residue patterns and diagonal obstruction passed for 166 primes.",
    ]),
    "sparse-pairs/check.py": ([], [
        "determinant cases 7830", "signed congruence cases 23520", "inverse branches 30968",
        "winner mask cases 130", "valuation sorting cases 7168", "two-window cases 16710",
    ]),
    "speed-energy/check.py": ([], ["determinant matches 1092 triples, 350 with positive measure", "unit lift matches 42925 tests"]),
    "speed-energy/check_paths.py": ([], [
        "121271 edge decompositions including 86496 overlaps",
        "5677 path steps including 2378 modulus reductions",
        "7159 lattice points in slope checks",
        "22620 nearest-integer comparisons",
        "70265 path exponent and 83559 short branch comparisons",
    ]),
    "speed-energy/check_range.py": ([], [
        "2533986 mixed square comparisons", "169169 two-central comparisons", "336141 continuous tail comparisons",
    ]),
    "rank-three/check.py": ([], [
        "All slope multiplicity lists for p = 2, 3, 5: 8424 with all degree-(3p-2) coefficients missing: 213",
        "Tuples for linear-label rank and p^2 lifts: 4380 admitting a nontrivial lift: 716",
        "Fiber-polynomial leading coefficients: 660",
        "Weighted binomial/Boolean monomial checks: 28137 on 17 tuples",
        "Signed edges verified after cycle correction: 67050",
        "Critical extensions of basis tuples: 12575",
        "All finite checks passed.",
    ]),
    "rank-three/criterion.py": ([], ["Signed intervals checked: 81551"]),
    "progressions/check.py": ([], [
        "p=2, 3072 singular level-p² frames verified", "p=3, 1889568 singular level-p² frames verified",
        "p=5, 72000 blocks split equally among 6 kernels", "274210 primitive preimage counts passed.",
        "5184 distinct-center overlaps passed.",
    ]),
    "davenport/check.py": ([], ["Cyclic exchange bounds passed. 176", "Padding systems passed. 9626", "Positive defect examples and gcd laws passed.", "Regular subset patterns passed. 2750"]),
    "zero-sums/check.py": ([], ["Small cube counts and all 560 triples of omissions at order 16 passed.", "Order 64 and the three-omission formula passed.", "Entropy comparisons and rotation bounds passed.", "Projection multiplicities and long cyclic tuple checks passed."]),
    "two-groups/check.py": ([], ["quaternion passed", "All signed extrema and pair profiles passed."]),
    "group-cubes/check.py": ([], ["Link thresholds and quotient supports passed.", "All 603 quotient triples passed."]),
    "even-cubes/check.py": ([], ["Projection and profile inequalities passed.", "The weighted integral is less than 0.24."]),
    "interval-cubes/check.py": (
        [], ["12285 links, 765948 pairs and 287592 ordered proper triples passed.", "2939 quotient projections passed."]
    ),
    "speed-cutoff/check.py": (
        [], ["Unit-shift speed / level pairs and active pairs 12334 733", "All six speed and measure checks passed."]
    ),
    "odd-cubes/tail.py": ([], ["64 masks verified. The tail probability is less than 1/10."]),
    "polynomial-height/check.py": (
        [], ["Projection with extra digits agrees", "Displacement inequalities and finite constants agree."]
    ),
    "coprime-odd/phase.py": ([], ["Bound in millionths rounded up: 129465"]),
    "coprime-odd/axis/margin.py": ([], ["324 ordered pairs of shape counts passed."]),
    "coprime-odd/axis/orientation.py": ([], ["96 orientation checks passed."]),
    "coprime-odd/axis/profile.py": ([], ["310 profile certificates and the continuous Fourier bound passed."]),
    "coprime-odd/axis/rank.py": ([], ["96 nested symmetric rank checks passed."]),
    "coprime-odd/axis/tail.py": ([], ["All six tail checks and progression tests passed."]),
    "coprime-odd/axis/small/arithmetic.py": ([], ["Supplementary reciprocal estimates passed."]),
    "coprime-odd/axis/small/lift19.py": ([], ["Endpoint inequalities at nineteen passed."]),
    "coprime-odd/axis/small/rank2.py": ([], ["448 symmetric difference checks passed."]),
    "coprime-odd/second/check.py": (
        [], ["All three rank sums, the block margin, the moment and Fourier bounds passed."]
    ),
    "coprime-odd/seven/check.py": (
        [], ["Seven ranks, both tail tables, shapes, 512 matching tests and angular margins passed."]
    ),
    "coprime-odd/all-primes/verify.py": (
        [], ["Prime tails, marker iterations, price comparisons and vacancy margins passed."]
    ),
    "coprime-odd/axis/triangle.cpp": ([], ["All triangle checks at 31 passed."]),
    "coprime-odd/axis/small/check13.cpp": (
        [], ["933 large ordered faces. Tetrahedra passed.", "368 certificates passed. Coverage passed."]
    ),
    "coprime-odd/axis/small/geometry.cpp": (
        [],
        [
            "Cycle bounds at 13 passed for 40, 14, 2 markers.",
            "Cycle bounds at 19 passed for 21, 30, 3 markers.",
        ],
    ),
    "coprime-odd/axis/hidden/synthetic.cpp": (
        [], ["933 large ordered faces. Tetrahedra passed.", "281 certificates passed. Coverage passed."]
    ),

    "poisson-gaps/lower.py": (
        [],
        [
            "Verified all 37 kernel values, the marking bounds and the gap constants",
            "Checked the finite pair inequality on 65536 lists",
        ],
    ),
    "poisson-gaps/upper.py": (
        [],
        [
            "Verified 1083 equations with 514 positive weights and rank 514",
            "Cluster squared norm 570 and number of sites per block 216",
            "All checks passed for gap 19/12",
        ],
    ),
    "poisson-gaps/triple.py": (
        [],
        [
            "Verified the cubic identities and expectation -192/60835",
            "Verified 118 positive word probabilities and rank 118",
            "Verified 741 factorial moment patterns for gap 14/5",
        ],
    ),
    "short-relations/check.py": (
        [],
        [
            "Checked three integer inequalities on 999801 positive count configurations",
            "Verified polynomial identities and majorant constant",
            "Checked oriented scores on 13209 exact time cells",
            "Checked 27908 lifted triples for short directions",
        ],
    ),
    "return-history/check.py": (
        [],
        [
            "Reconstructed 574785 marks at anchors, 53018 simultaneous centers",
            "Checked 34128 mark refinements",
            "Checked 96 prime-pair incidence identities",
            "Checked prime-block reversal through 4095",
        ],
    ),
    "coprime-sparse-seven/orbits.cpp": ([], ["All 27808 grid and marker cases passed."]),
    "coprime-sparse-seven/rows.py": ([], ["All row checks passed."]),
    "coprime-sparse-seven/spectrum.py": ([], ["All arithmetic checks passed."]),
    "coprime-sparse-seven/cycles.py": ([], ["All cycle and moment checks passed."]),
    "coprime-sparse-seven/single.py": (
        [], ["All tail, cycle and octahedron checks passed."],
    ),
    "coprime-sparse-seven/lifts.py": ([], ["All 54 lift checks passed."]),
    "scale-mass/check.py": (
        [],
        [
            "Checked 672400 determinant and gcd records",
            "Checked 524800 common clipping integrals",
            "Checked 2000 circular chains, derivatives and boundary errors",
            "Majority contradiction margin exceeds 1/6250",
        ],
    ),
    "bounded-height/reflection/check.py": (
        ["--workers", "4"],
        [
            "Price and cutoff inequalities passed",
            "Certified below 13/20",
            "Exact tables checked 434 ordinary and 586 tagged",
        ],
    ),
    "bounded-height/three-intervals/check.py": (
        [],
        [
            "Verified residue counts, savings and rounding",
            "78 infeasible branches. Minimum certificate margin 9/549200",
        ],
    ),
    "bounded-height/five-four/order125.cpp": (
        [], ["32073 witnesses", "251 ideals", "minimum 50", "PASS"],
    ),
    "bounded-height/five-four/check.py": (
        [],
        [
            "Verified 245760 inequalities. Denominator 3000000000000",
            "Checked 130200 pattern exclusions and averaging margin 1/206250",
        ],
    ),
    "bounded-height/five-four/moments/moments.py": (
        [], ["Verified 113 profiles and 369 integer inequalities"],
    ),
    "bounded-height/five-four/moments/spectral.py": (
        [], ["Verified 32 column masks and 18592 matrix bounds"],
    ),
    "bounded-height/five-progressions/check_transversal.py": (
        [], ["Verified 1007 exponent vectors and 8 exceptional orbits"],
    ),
    "bounded-height/five-progressions/check_history.py": (
        [], ["Contexts 88 arcs 192", "Verified 491520 inequalities."],
    ),
    "bounded-height/five-progressions/check_unit_history.py": (
        [],
        [
            "Verified 2780 digit tests and 46 fine tests",
            "Contexts 22 arcs 48",
            "Verified 61440 inequalities.",
        ],
    ),
    "bounded-height/five-progressions/check_pair_history.py": (
        [], ["Contexts 44 arcs 96", "Verified 983040 inequalities. Denominator 110000000000000"],
    ),
    "bounded-height/five-progressions/check_01331.py": (
        [], ["Verified 10 maximal pairs and one additional pair."],
    ),
    "bounded-height/five-progressions/six/check_six.py": (
        [], ["Contexts 22 arcs 48", "Verified 245760 inequalities. Denominator 100000000000"],
    ),
    "bounded-height/five-progressions/six/cells.cpp": (
        [], ["9 exclusions, 2018750 cases passed", "8 exclusions, 955000 cases passed"],
    ),
    "bounded-height/five-progressions/descent/coefficients.cpp": (
        [],
        [
            "20384 binary reductions",
            "5000 omitted-cell patterns",
            "462 degree profiles, prefix counts 94526 1063066 1484377 1232025 860623",
            "1564606 row arrays, F 202064, U 130634",
            "PASS",
        ],
    ),
    "bounded-height/five-progressions/descent/grids.cpp": (
        [],
        [
            "50 ordinary covers, 1200 extended",
            "328 normalized transversals, 20043968 primary assignments",
            "495735 terminal branches, 330796 inconsistent branches",
            "20505533 direct packings, 1365 reordered packings, 4 congestion tests",
            "PASS",
        ],
    ),
    "bounded-height/five-matches/check.py": (
        [],
        [
            "Verified both sharpness paths and the averaging calculation",
            "Verified 5 price tables, 73 flags and 7776 terminal bounds",
            "Verified 895 offers and generated earlier charges",
            "Verified 604661760 source and step pairs",
            "Detailed checks 6263 with 14688 mask assignments",
        ],
    ),
    "bounded-height/five-quarter/check.py": (
        ["--only", "coverage"], ["70 floor words, 8 reserved for the progression argument"],
    ),
    "bounded-height/five-quarter/averaging.py": (
        [], ["Verified the two-row obstruction and both averaging bounds."],
    ),
    "bounded-height/five-quarter/windows/check.py": (
        [], ["Verified 983040 inequalities.", "Verified 245760 inequalities."],
    ),
    "bounded-height/five-quarter/windows/carry.cpp": (
        [], ["48567 states, 14890 final tests."],
    ),
    "bounded-height/five-tiers/check.py": (
        [], ["Verified all ten certificates and 8601600 word inequalities."],
    ),
    "bounded-height/five-tiers/average.py": (
        [], ["Integral 1114364051/27857878125 margin 48926/27857878125"],
    ),
    "bounded-height/five-tenths/check.py": (
        ["--only", "coverage"], ["Covered 10 profiles."],
    ),
    "bounded-height/five-balanced/check.py": (
        ["--only", "cover"], ["55 floor words, 19 separate, 2116 offset cases"],
    ),
    "bounded-height/five-ring/check.py": (
        ["--only", "cover"], ["Covered 5540 omission patterns including 96 special cases"],
    ),
    "bounded-height/five-paired/check.py": (
        ["--only", "cover"], ["Covered 7380 omission patterns"],
    ),
    "bounded-height/five-counts/check.py": (
        [],
        [
            "Verified 216 local minima and 25 digit tests.",
            "Counts of sparse, ordinary, split upper and split missing profiles 4 56 3762 1600",
        ],
    ),
    "bounded-height/seven-powers/check.py": (
        [], ["Prime 7, center 3. Verified 53760 monotonicity tests and 86016 inequalities."],
    ),
    "coprime-eleven/check.py": (
        [],
        [
            "Intervals reaching each test",
            "Cover A 147 weights 466 checks,",
            "Cover B 1000 weights 213 checks,",
            "Cover C 327 weights 43 checks,",
            "Cover D 655 weights 20 checks,",
            "Cover E 288 weights 53 checks,",
        ],
    ),
    "coprime-eleven/examples.py": (
        [], ["All checks passed on 16 covers and 2767 triple partitions."],
    ),
    "coprime-finite-primes/units/check.py": (
        [],
        [
            "mask14.dat upper bound 0.2548058645",
            "mask15.dat upper bound 0.2828499777",
            *(f"through {p} lower gap" for p in (113, 251, 547, 1201, 2647, 5351, 10000)),
        ],
    ),
    "coprime-five-plus/check.py": (
        [],
        [
            *(f"Mask bounds {p}" for p in (11, 17, 23, 29)),
            "Cover Z 138 weights 448 checks,",
            "Cover A 456 weights 1904 checks,",
            "Cover B 1069 weights 7416 checks,",
            "Cover C 258 weights 2300 checks,",
            "Cover D 516 weights 1344 checks,",
            "Cover E 104 weights 444 checks,",
            "Cover F 276 weights 512 checks,",
        ],
    ),
    "coprime-four/check.py": (
        [],
        [
            *(f"Mask thresholds {p}" for p in (11, 17, 23, 29)),
            "Cover A 331 largest ratio",
            "Cover B 352 largest ratio",
            "Cover C 269 largest ratio",
        ],
    ),
    "coprime-seventeen/check.py": (
        [],
        [
            "Intervals reaching each test",
            "Cover A 441 weights 1256 checks,",
            "Cover B 4693 weights 930 checks,",
        ],
    ),
    "coprime-seventeen/examples.py": (
        [], ["Checked 1686 cycle partitions requiring transitive members."],
    ),
    "coprime-seventeen/penalties.py": (
        [],
        [
            "Minimum 226/231 from 110550 graphs",
            "Minimum 4707/4760 from 474606 graphs",
            "Checked 585156 graphs with 748 distinct matrices",
        ],
    ),
    "coprime-twentythree/check.py": (
        [],
        [
            "Intervals reaching each test",
            "Cover A 815 weights 489 checks,",
            "Cover B 15128 weights 756 checks,",
            "Cover C 3019 weights 108 checks,",
            "Cover D 3727 weights 4 checks,",
        ],
    ),
    "coprime-twentythree/penalties.py": (
        [],
        [
            "Minimum 135903/136850 from 81512966 graphs in 18165 classes",
            "Checked 81512966 graphs with 1145 distinct matrices",
        ],
    ),
    "seven-degrees/check.py": (
        [],
        [
            "Sixth moment excluding seven checked at cutoff 20000",
            "Five totient bands and both joint exceptional counts checked",
            "Both repeated-block tests checked through 499999 interval excess 6794",
            "Boundary margins checked",
            "Small sign and discard checks 38948",
        ],
    ),
    "coprime-degrees/check.py": (
        [],
        [
            "Sixth moments checked at cutoff 20000",
            "Repeated intervals checked through 19999 total excess 156",
            "Boundary margins checked",
        ],
    ),
    "coprime-pairs/verify.py": (
        [],
        [
            "Marker [0, 1, 2] pair transitions 667",
            "Marker [1, 2, 3] pair transitions 659",
            "Marker [2, 3, 4] pair transitions 661",
            "Verified extended moments and orbit bounds from 13 on.",
            "All checks passed.",
        ],
    ),
    "coprime-pairs/distances.py": (
        [], ["Verified 27 distance triples and the two-step estimate."],
    ),
    "coprime-42/check.py": (
        [],
        [
            "Two layers passed, 3493 boxes",
            "Score tables passed, 9 rows",
            "Local product passed",
            *(f"Cutoff {p} {d} passed after {k} rounds," for p, d, k in (
                (29, 23, 76), (29, 29, 94), (41, 41, 59), (47, 59, 62),
                (59, 101, 60), (101, 0, 334), (100001, 0, 388),
            )),
        ],
    ),
    "coprime-rough/check.py": (
        [],
        [
            "Checked triple costs 312084547863/36176000000",
            "Checked triple costs 819/160",
            "Checked seven iterations, prime sum below 169/20000 target 1/10000000",
            "Checked seven iterations, prime sum below 21/5000 target 3/100000000",
            "Checked local and near-equality bounds",
        ],
    ),
    "sum-free-stability/check.py": (
        [],
        [
            "Sector bounds and four small grids verified",
            "Five harmonic vertices and the endpoint comparison verified",
            "Collision and prime-index constants verified",
        ],
    ),
    "sum-free-stability/small.cpp": (
        [],
        [
            "155 group-size cases, 74895814 unordered translation pairs, 21 sharp cases",
            "35937 extra triples, 7986 minimizers",
        ],
    ),
    "minimum-carries/check.cpp": (
        [],
        [
            f"Base {m} order {q} pairs {k} minimum {v} optimal pairs {p} triples {t}"
            for m, q, k, v, p, t in (
                (2, 4, 2, 1, 2, 4), (3, 9, 9, 2, 3, 3),
                (4, 16, 192, 4, 4, 8), (5, 25, 5000, 6, 5, 5),
                (6, 36, 940896, 9, 6, 12), (7, 49, 48353739, 12, 7, 7),
                (3, 18, 108, 2, 6, 6), (4, 8, 8, 4, 4, 8),
                (4, 24, 2160, 4, 8, 16), (5, 50, 1060000, 6, 10, 10),
                (6, 12, 128, 9, 22, 42), (6, 18, 2430, 8, 3, 3),
                (6, 24, 31744, 9, 22, 42), (8, 16, 384, 16, 8, 16),
                (9, 27, 295245, 20, 9, 9), (10, 20, 6656, 25, 76, 148),
                (12, 24, 63488, 36, 44, 84),
            )
        ],
    ),
    "universal-sampling/check.py": (
        [], ["Two-set comparisons 341435", "Three-set comparisons 33090"],
    ),
    "prime-power-tables/check.cpp": (
        [],
        [
            f"Order {n} pairs {k} sizes {m} odd equality triples {t}"
            for n, k, m, t in (
                (2, 2, 2, 1), (3, 12, 12, 5), (4, 28, 36, 5),
                (5, 4275, 5650, 131), (7, 30116086, 43684137, 16820),
                (8, 14336, 29168, 32), (9, 3294594, 7389144, 752),
            )
        ],
    ),
    "partial-tables/check.cpp": (
        [],
        [
            ("Ordered profiles 147763 linear systems 3011946 consistent 115116 "
            "odd implications 40460"),
        ],
    ),
    "lifts/check.py": (
        [],
        [
            f"Addition tables {n} checked {cnt} liftable {lift}"
            for n, cnt, lift in (
                (2, 1, 0), (3, 2, 1), (4, 9, 2), (5, 25, 6),
                (7, 493, 18), (8, 2506, 14), (9, 11030, 27),
            )
        ],
    ),
    "lifts/families.cpp": (
        [],
        [
            "Order 8 atoms 9 reached 19 equality 1",
            "Order 9 atoms 6 reached 19 equality 3 1",
            "Order 16 atoms 409 reached 2119 equality 1",
            "Order 25 atoms 310 reached 63670 equality 75 10 10 1",
        ],
    ),
    "pollard/check.py": (
        [],
        [
            *(f"{n} cyclic, all" for n in (2, 4, 8, 3, 9, 5, 7, 11)),
            "38729 construction checks with determinant tests in range",
        ],
    ),
    "pollard/exception.cpp": ([], ["366 representatives, 735471 second sets, minimum 9"]),
    "pollard/noncyclic.cpp": ([], ["492 representatives, 2496144 second sets, minimum 109"]),
    "prime-normal-coverings/check.py": (
        [],
        [
            "Small cases passed, including explicit degree-17 permutations.",
            "Checked 5867 projective parameter pairs and 970 normalized patterns.",
        ],
    ),
    "weighted-sum-free/check.py": ([], ["Verified 51 groups, 524787 search nodes"]),
    "bounded-height/check_bounded_height.py": (
        [],
        [
            "Terminal tables (modulus, tested, passing) [(2, 144, 45), (4, 20736, 2557), (8, 390625, 916)]",
            "Nonempty invariant opposite-even patterns 7",
            "Profiles (modulus, tested, surviving dilations)",
            "Signed surplus instances 24575",
            "Residue root counts 4485",
        ],
    ),
    "bounded-height/check_dense.py": (
        [],
        [
            "Nonzero-residue costs, avoidance proportions and active-hole counts passed.",
            "Retained intervals tested: 295649",
            "Small-multiplier exclusion intervals tested: 12626",
        ],
    ),
    "bounded-height/check_rows.py": (
        ["180"],
        ["Counter({'single': 315688, 'ordinary': 169757, 'short': 16119, 'denominators': 1899})"],
    ),
    "coprime-three/check.py": (
        [],
        [
            *(f"Checked coverage at {p} x {q}" for p in (7, 13) for q in (13, 19, 25)),
            "Checked all nine distances modulo 19.",
            "Checked high-label maximum 1271/1296",
            "All 39 eight-pair matchings verified.",
            "All 890 eighteen-pair matchings verified.",
            "All 461 additional twenty-pair matchings verified.",
        ],
    ),
    "coprime-middle/check.py": (
        [],
        [
            f"{value}/1000000 (rounded down), limit {limit}"
            for value, limit in (
                (23392, "1/40"), (11177, "1/50"), (140114, "3/20"),
                (261127, "7/25"), (749430, "39/50"), (153262, "2/5"),
                (4582, "1/100"), (20510, "1/40"), (81233, "3/25"),
                (154573, "17/100"), (381302, "1/2"), (126596, "2/5"),
            )
        ],
    ),
    "coprime-thirds/check.py": (["79"], ["All 941,280 cases through size 79 passed."]),
    "primitive-differences/check.py": (
        ["47"],
        [f"q={q}" for q in (13, 17, 19, 23, 29, 31, 37, 41, 43, 47)],
    ),
    "coprime-thirds/extrema.cpp": (
        ["2", "127"],
        [f"n={n}" for n in range(2, 128) if n % 2 == 0 or n % 3 == 0],
    ),
    "coprime-six/check.py": (
        [],
        [
            "Verified 6,204 integer rank certificates.",
            "Verified 15,059 integer packings covering all 353,699 nonempty masks.",
        ],
    ),
    "coprime-six/replay.py": (
        [],
        [
            "Rank combinations and sampling checked. 6204",
            "Packing combinations and completeness checked. 15059 353699",
        ],
    ),
    "odd-normal-coverings/check.py": ([], ["Verified 1,265 integer certificates."]),
    "even-normal-coverings/primes.py": ([], ["Prime estimates and discrepancy checked exactly."]),
    "primitive-differences/small.py": (
        [],
        [
            "q=5 checked 85 choices",
            "q=7 checked 1035 choices",
            "q=11 checked 80938 choices",
        ],
    ),
    "primitive-matching/check_matching.py": (
        [],
        [
            *(f"checked p {p}" for p in (3, 5, 7, 11, 13, 17, 19)),
            "checked small-prime concentration",
        ],
    ),
    "primitive-matching/check_matching_many.py": (
        [],
        [f"p {p} forms {k} exponent" for k in range(3, 8) for p in (11, 7, 5) if p != 5 or k <= 5],
    ),
    "primitive-matching/stress_exchange.cpp": (
        [],
        [f"modulus {n} nontrivial translations {2**n - 2}" for n in (3, 5, 6, 7, 10, 15, 21, 22)],
    ),
}


def check_output(name, output):
    lines = output.splitlines()
    for expected in CHECKS[name][1]:
        if not any(line == expected or line.startswith(expected + " ") for line in lines):
            raise SystemExit(f"{name}: missing result: {expected}")
    if name == "coprime-thirds/extrema.cpp":
        counts = re.findall(r" examples=(\d+) ", output)
        if len(counts) != 84 or sum(map(int, counts)) != 104:
            raise SystemExit(f"{name}: expected 104 maximizers across 84 orders")


def run(name):
    start = monotonic()
    source = ROOT / name
    args, _ = CHECKS[name]
    with TemporaryDirectory() as tmp:
        if source.suffix == ".cpp":
            binary = Path(tmp) / source.stem
            # The order-25 searches use hardware population counts (pollard/README.md).
            flags = ["-march=native", "-funroll-loops"] if name.startswith("pollard/") else []
            if name == "coprime-thirds/extrema.cpp":
                flags = ["-march=native"]
            subprocess.run(
                ["g++", "-std=c++20", "-O3", "-Wall", "-Wextra", *flags, source, "-o", binary], check=True
            )
            command = [binary]
        else:
            command = [sys.executable, "-IB", source]
            if name == "primitive-differences/check.py":
                args = [*args, "--native"]
        result = subprocess.run(
            command + args, cwd=source.parent, text=True, stdout=subprocess.PIPE, check=False,
            input=source.with_name("angles.txt").read_text() if name == "parity-grid/check_angles.cpp" else None,
        )
        if result.returncode:
            print(result.stdout, file=sys.stderr)
            raise SystemExit(f"{name} failed (exit {result.returncode})")
    check_output(name, result.stdout)
    print(f"Verified {' '.join([name, *CHECKS[name][0]])} ({monotonic() - start:.2f}s)", flush=True)


# Keep exclusions explicit so new nested checkers also need registration.
EXCLUDED = {
    "rough-grid/cover.cpp",  # Built and run by rough-grid/check_prices.py.
    "scalar-three/cover.cpp",  # Built and run by scalar-three/check_prices.py.
    "four-omissions/placements.cpp",  # Built and run by four-omissions/check_placements.py.
    "dense-shift/priority.cpp",  # Built and run by dense-shift/check_slices.py.
    # Both checks run via gain71/verify.sh in the asymptotic-gains matrix.
    "gain71/check_bounds.py",
    "gain71/check_profiles.cpp",
    # All compiled or invoked by gain70/verify.sh in the dedicated verify.yml job.
    "gain70/check_even.cpp",
    "gain70/check_even.py",
    "gain70/check_hh.cpp",
    "gain70/check_low.py",
    "gain70/check_mixed.cpp",
    "gain70/check_tail.py",
    "gain70/core.py",
    "gain70/data.py",
    "gain70/lifts.py",
    "gain70/median.py",
    "gain70/mixed_low.cpp",
    "gain70/profiles.cpp",
    "gain70/profiles.py",
    "gain70/ratios.py",
    "gain70/shifts/data.py",
    "gain70/shifts/lifts.py",
    "gain70/shifts/profiles.cpp",
    "gain70/shifts/profiles.py",
    "gain70/spectrum.py",
    "gain70/verify.py",
    # All compiled or invoked by gain68/verify.sh in the dedicated verify.yml job.
    "gain68/check_even.cpp",
    "gain68/check_even.py",
    "gain68/check_hh.cpp",
    "gain68/check_low.py",
    "gain68/check_mixed.cpp",
    "gain68/check_tail.py",
    "gain68/core.py",
    "gain68/data.py",
    "gain68/extra.py",
    "gain68/hybrid/data.py",
    "gain68/hybrid/lifts.py",
    "gain68/hybrid/profiles.cpp",
    "gain68/hybrid/profiles.py",
    "gain68/lifts.py",
    "gain68/median.py",
    "gain68/mixed_low.cpp",
    "gain68/profiles.cpp",
    "gain68/profiles.py",
    "gain68/ratios.py",
    "gain68/spectrum.py",
    "gain68/triple/data.py",
    "gain68/triple/lifts.py",
    "gain68/triple/profiles.cpp",
    "gain68/triple/profiles.py",
    "gain68/verify.py",
    # Compiled or launched by bounded-height/below-two/check.py.
    *(f"bounded-height/below-two/{name}"
      for name in ("check_affine.py", "check_constants.py", "check_endpoint.py", "check_gap.cpp",
                   "check_geometry.py", "check_reverse.cpp", "check_tables.cpp")),
    "primitive-differences/lower.cpp",  # Compiled for primitive-differences/check.py.
    "coprime-middle/small.py",  # Optional search requiring python-sat.
    "coprime-six/generate.py",
    "odd-normal-coverings/generate.py",
    "tail-seven/tag.cpp",  # Compiled and checked by tail-seven/check_tail.py.
    "half-seven/tag.cpp",  # Compiled and checked by half-seven/check_prices.py.
    # Compiled and checked by reflection/check.py.
    "bounded-height/reflection/ordinary.cpp",
    "bounded-height/reflection/tag.cpp",
    # Separate residue-table jobs and manual modulus replays in verify.yml.
    *(f"bounded-height/{directory}/{name}"
      for directory in ("large-primes", "with-seven")
      for name in ("check.py", "reverse.py", "verify.cpp")),
    # Replayed separately by the five-grids matrix in verify.yml.
    *(f"bounded-height/five-progressions/cells/{name}.cpp" for name in ("coefficients", "grids")),
    # These files are loaded or compiled by the five-adic averaging drivers.
    "bounded-height/five-tenths/coverage.py",
    "bounded-height/five-tenths/half.py",
    "bounded-height/five-balanced/balanced.cpp",
    "bounded-height/five-balanced/projections.py",
    # Built by the five-ring manual replay matrix.
    "bounded-height/five-ring/ring.cpp",
    "bounded-height/five-ring/projections.py",
    # Built by the five-paired manual replay matrix.
    "bounded-height/five-paired/digits.py",
    "bounded-height/five-paired/paired.cpp",
    "bounded-height/five-counts/count5.cpp",  # Built by the count drivers in verify.yml.
    "bounded-height/five-matches/verify.cpp",  # Built by the match driver.
    "bounded-height/order25/check.cpp",
    "bounded-height/order25/check.py",
    *(f"bounded-height/order35/{name}"
      for name in ("audit.py", "compile_inputs.py", "dense.cpp", "lines.cpp", "separate.cpp")),
}


def main():
    start = monotonic()
    check_links()
    sources = {
        str(path.relative_to(ROOT))
        for directory in preprint_directories()
        for path in directory.rglob("*")
        if path.suffix in (".cpp", ".py") and path.is_file()
    } - EXCLUDED
    if sources != CHECKS.keys():
        raise SystemExit(
            f"Checker registry mismatch: {sorted(sources ^ CHECKS.keys())}. "
            "Update CHECKS in scripts/verify_preprints.py with arguments and expected output "
            "or document a deliberate exclusion in EXCLUDED."
        )
    # Start long searches first. Reflection also has four workers of its own.
    long = {
        "bounded-height/five-tiers/check.py", "branches/check_clipping.py",
        "dense-shift/check_slices.py", "dense-endpoint/check_conjugates.py",
        "bounded-height/five-progressions/descent/coefficients.cpp",
        "ordered-slots/check_volume.py", "three-omissions/check_clipping.py",
        "poisson-gaps/upper.py", "return-pairs/check_profiles.cpp",
        "bounded-height/below-two/check.py",
        "bounded-height/reflection/check.py", "primitive-differences/check.py",
        "coprime-thirds/check.py", "coprime-thirds/extrema.cpp",
        "coprime-six/replay.py", "coprime-seventeen/check.py",
        "coprime-six/check.py", "coprime-five-plus/check.py",
        "bounded-height/check_rows.py", "coprime-twentythree/check.py",
    }
    workers = min(10, os.cpu_count() or 2)
    with ThreadPoolExecutor(max_workers=workers) as pool:
        list(pool.map(run, sorted(CHECKS, key=lambda name: name not in long)))
    print(f"Verified {len(CHECKS)} preprint checks in {monotonic() - start:.2f}s.")


if __name__ == "__main__":
    main()
