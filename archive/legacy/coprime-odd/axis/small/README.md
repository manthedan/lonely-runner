# Thirteen and nineteen

[Main results and proof index](../../README.md)

**Supplement to [the prime-direction theorem](../).**

Both theorems in §1 there extend to $`p=13`$ and $`p=19`$.

The full power of the chosen prime dividing $`n`$ must still divide the order of the Fourier character. In the sequential application the only lower bound on its coefficient magnitude is the same limiting $`.14`$ as in the main statement.

The [profile](../profile.md), [progression estimate](../marker.md) and [common direction](../orientation.md) through §2 apply unchanged. For either repeated prime the [short argument](repeated.md) gives the required angular conclusion. A simple prime nineteen uses [the geometric estimate](geometry.md) and [the lift calculation](nineteen.md). A simple thirteen uses [the same geometry](geometry.md), followed by [its own lift estimates](thirteen.md).

Apply the [common vacancy argument](../../all-primes/vacancy.md) with the angular bounds just obtained.

## Additional checks

Run these from the supplement folder, in addition to the main checks.

`python3 -IB arithmetic.py`

`python3 -IB rank2.py`

`python3 -IB lift19.py`

`c++ -std=c++17 -O2 geometry.cpp -o geometry`

`./geometry`

`c++ -std=c++17 -O2 check13.cpp -o check13`

`./check13`

The arithmetic script uses the [tail routines](../tail.py) from the parent directory. The sign checks use [rank2.dat](rank2.dat). The thirteen checks use [check13.dat](check13.dat).
