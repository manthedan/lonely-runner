# Finite checks

[Main results and proof index](README.md)

Use Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_residues.py
python3 -IB check_shifts.py
```

[The residue test](check_residues.py) compares the finite adèle volume with the actual merged length on a period, using repeated labels from a union of dilations, and checks unchanged residues above a valuation cut. [The shift test](check_shifts.py) compares direct integrality after rational dilation and two simultaneous prime shifts with the cleared numerator residues. It also checks the forced divisibility at a common center across a valuation gap. The limiting and measure-theoretic assertions have written proofs.
