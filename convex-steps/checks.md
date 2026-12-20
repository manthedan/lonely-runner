# Finite checks of the enlargement

[Argument](README.md#2-a-finite-estimate) · [Script](check.py)

Use Python 3.10 or later with assertions enabled in this directory.

```sh
python3 -IB check.py
```

The script takes weighted cross-polytopes with up to three coordinates and attaches a translation axis. It includes noninjective homomorphisms, positive and negative shifts, coordinates mapping to zero and $`M=1`$. For each distinct image value it retains just one lift. It directly checks the injections used in both inequalities of (5), as well as containment of the steps in $`U_M`$ and of the sums in $`U_{2M}`$. For the containment tests it even allows multipliers on every element of $`U_1`$.

The 320 cases give 91,150 checks of residue injections and 65,614 distinct output tests, counting separately across cases. The external covering theorem and the analytical estimates are separate inputs.
