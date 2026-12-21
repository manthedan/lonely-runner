# Finite checks

[Main results and proof index](README.md)

With Python 3.10 or later and assertions enabled, use

```sh
python3 -IB check.py
```

The [checker](check.py) uses exact integer and rational arithmetic.

1. Cross products produce signed primitive normals with both equations. The tests verify the two fixed-pair congruences and the divided coefficient identities in (7).
2. In a cyclic group of order $`12\cdot1009`$ two vertices are connected to a common root. A further edge is tested in the group before the corresponding integer equation is checked. The failed converses count cases where the integer identity holds but the group equation fails. Only the forward implication is used.
3. For weighted restrictions the product of original conditional probabilities is compared with the product under the restricted law, using the restricted multiplicities as exponents. This checks the logarithmic inequality in (6) after clearing the common positive normalization.
4. Tests on small finite groups verify the order bounds along paths and inside one row. Four-edge cycles test the exact integer identity for a short certificate, including vanishing multipliers. Tripartite cuts are compared before and after removing vertices and then records of bounded incident weight.

These tests exercise the finite identities and include cases with noninvertible path factors. The limiting entropy estimate and the choice of scales require proof review.
