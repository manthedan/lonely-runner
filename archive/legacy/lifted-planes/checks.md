# Finite checks for lattice sections

[Statement](README.md) · [Script](check.py)

Run with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check.py
```

In the cube $`[-3,3]^3`$ the script uses one point per primitive direction. For primes 3, 5, 7 and 11 it tests congruences with first coefficient one. There are 181 sections with a good triple, 143,392 good triples counted unordered within sections and 33,147 translate counts. The completion test covers 72,376 ordered pairs, including 9,740 with dependent residues. For a fixed first entry the number of unordered pairs of partners in good triples is at most the number of possible completions times the number of remaining choices of a partner.

For [the quotient step](lift.md#1-removing-short-relations), use a map from five coordinates with a repeated step and a longer relation. In the cube of radius 48 there are 97 kernel points, all on one line. After quotienting out this line the projection to three dimensions is injective on 12,393 lifts from the cube of radius four, despite having nonzero kernel on the whole lattice.

In the quotient coordinates $`(u,v,w,j)`$ the map is

```math
(u,v,w,j)\mapsto (u+210j,v+j,w).
```

The five planes $`j=u+cw`$ with $`|c|\le2`$, written as linear spans before projectivization, each satisfy a congruence automatically. Their images have first coordinate plus $`c`$ times the third coordinate divisible by 211. There are 1,296 pairs tested in the off-line count. Eight more examples on $`j=0`$ test the opposite case in the index argument by explicitly packing three disjoint translates.

These examples check finite identities and illustrate the two cases of the index argument. The asymptotic conclusion uses the proof.
