"""Two extra local inequalities for a half-unit omission bound."""

import sys
from itertools import product
from pathlib import Path

PAIRED = Path(__file__).resolve().parent.parent / "five-paired"
sys.path.insert(0, str(PAIRED))
from digits import direct


def write(path, first, second):
    with Path(path).open("w") as out:
        for i, (p, q) in enumerate(zip(map(int, first), map(int, second))):
            assert (p == q == 5) if i == 4 else 1 <= p == q + 1 <= 3
            for x, y in product(range(11), repeat=2):
                u, d = direct(p, q, x, y)
                # Reversing the two inputs negates each difference.
                d = max(d, direct(p, q, y, x)[1])
                if i != 4 and x % 2 == 0 and y % 2 and y // 2 <= q:
                    u = max(u, x + y - 2 * q - 2)
                print(u, d, file=out)
