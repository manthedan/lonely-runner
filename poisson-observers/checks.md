# Exact finite checks

[Main results and proof index](README.md)

With Python 3.10 or later and assertions enabled run

```sh
python3 -IB check_windows.py
python3 -IB check_colors.py
```

* [Window identities](check_windows.py) checks 86,580 rational time changes at three pairs of coprime levels, including 14,760 accepted marked windows, and 16,380 high-valuation shifts. It also reconstructs the marked cluster at 5,775 centers from a proposed representative, with 3,245 cases having another witness. The calculation verifies the sign and precision of the residue in (12) on three different lifts per center.
* [Color recovery](check_colors.py) uses 26,214 colorings of overlapping sets, including 409 recovering all the given counts. It checks the collision estimate for 30 choices of the two sizes in (10).

These checks test the arithmetic and the combinatorial step, leaving the limiting claims to the proofs.
