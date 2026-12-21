# Exact finite checks

[Main results and proof index](README.md)

Use Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_transform.py
python3 -IB check_counts.py
```

* [Transformations](check_transform.py) checks 11,250 rational affine identities and 204 finite translation and dilation comparisons in the averaging argument. It also checks condition (3) against a unit-tag congruence test in 306,243 cases, including nonintegral coordinates.
* [Count formulas](check_counts.py) computes the common point contribution in (13) independently by enumerating the allowed joint residues and the real interval cells. Of 74,529 examples, 49,633 give positive overlap. It also tests the divisor bound in (14) on 140 dyadic ranges.

The checks concern the finite arithmetic behind the formulas. The independence, compactness and rigidity arguments are given in the proof.
