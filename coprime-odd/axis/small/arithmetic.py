"""Supplementary reciprocal bounds, using ../tail.py."""

from fractions import Fraction as Q
from pathlib import Path
from runpy import run_path


def verify():
    tail = run_path(str(Path(__file__).resolve().parent.parent / "tail.py"))
    F = tail["tails"]()
    for p in (13, 19):
        def R(t, p=p):
            return (6*F(Q(t), p)+F(Q(t)-Q(1, 7), p))/7

        for t, y in [(".27", ".00004"), (".295", ".000001"), (".33", ".00000001")]:
            assert R(t) < Q(y)
    assert (6*F(Q(".096"), 19)+F(Q(".04"), 19))/7 < Q(".019")
    assert (6*F(Q(".145"), 19)+F(Q(".087"), 19))/7 < Q(".002")
    assert 2*(Q(1, 49)+sum(Q(1, p*p) for p in tail["P"] if p != 19)+Q(1, 10000)) < Q(".062")
    for a,b in [(".16", ".024"), (".23", ".001"), (".208", ".0012")]:
        assert (6*F(Q(a), 13)+F(Q(a)-Q(1, 7), 13))/7 < Q(b)
    for a,b in [(".065", ".009"), (".09", ".0008"), (".05", ".06")]:
        assert F(Q(a), 13) < Q(b)
    assert 2*(Q(1, 49)+sum(Q(1, p*p) for p in tail["P"] if p != 13)+Q(1, 10000)) < Q(".055")
    print("Supplementary reciprocal estimates passed.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    verify()
