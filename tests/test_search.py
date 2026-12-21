"""Cross-check both C++ searches with exhaustive small oracles."""
import math
import os
import re
import subprocess
import tempfile
import unittest

from test_arithmetic import FULL, LEGACY, ROOT


class Search(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.extrema = tmp.name + "/extrema"
        cls.stress = tmp.name + "/stress"
        flags = [os.environ.get("CXX", "g++"), "-std=c++20", "-O2",
                 "-fsanitize=undefined", "-fno-sanitize-recover=all"]
        subprocess.run([*flags, LEGACY / "coprime-thirds/extrema.cpp", "-o", cls.extrema],
                       check=True)
        # Call the real matcher for individual E as well as the published sweep.
        driver = """
        #define main sweep
        #include "archive/legacy/primitive-matching/stress_exchange.cpp"
        #undef main
        int main(int argc, char**) {
            if (argc == 2) return sweep();
            for (int n : {3,5,6,7}) {
                Test t(n);
                for (unsigned e=0; e<(1u<<n); ++e)
                    std::cout << t.deficiency(e) << '\\n';
                t.run();
            }
        }
        """
        subprocess.run([*flags, "-I", ROOT, "-x", "c++", "-", "-o", cls.stress],
                       input=driver, text=True, check=True)

    def test_orders(self):
        hi = 127 if FULL else 15
        out = subprocess.check_output([self.extrema, "2", str(hi)], text=True)
        rows = [tuple(map(int, row)) for row in re.findall(
            r"n=(\d+) maximum=(\d+) examples=(\d+)", out)]
        self.assertEqual([n for n, _, _ in rows],
                         [n for n in range(2, hi+1) if n%2 == 0 or n%3 == 0])
        if FULL:
            self.assertEqual(sum(k for _, _, k in rows), 104)
        for n, maximum, count in rows:
            if n > 15:
                break
            edges = {(1<<x) | (1<<y) | (1<<((x+y)%n)) for x in range(n)
                     for y in range(n) if math.gcd(n,x,y) == 1}
            sizes = [s.bit_count() for s in range(1<<n) if all(s&e != e for e in edges)]
            self.assertEqual((maximum, count), (max(sizes), sizes.count(max(sizes))))

    def test_limits(self):
        for lo, hi in [(1,2), (5,5), (4,3), (126,128)]:
            self.assertEqual(subprocess.run([self.extrema, str(lo), str(hi)],
                                            capture_output=True, check=False).returncode, 2)

    def test_hall(self):
        proc = subprocess.run([self.stress], text=True, capture_output=True, check=False)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        got = [int(s) for s in proc.stdout.splitlines() if s.isdigit()]
        expected = []
        for n in (3,5,6,7):
            for e in range(1<<n):
                # Hall deficiency = max over every left subset of |S| - |N(S)|.
                pairs = [(i,j) for i in range(n) for j in range(n)
                         if math.gcd(n,i,j) == 1 and (e >> ((j-i)%n)) & 1]
                expected.append(max(s.bit_count() - len({j for i,j in pairs if s >> i & 1})
                                    for s in range(1<<n)))
        self.assertEqual(got, expected)

    @unittest.skipUnless(FULL, "all translations through modulus 22")
    def test_stress(self):
        proc = subprocess.run([self.stress, "all"], text=True, capture_output=True, check=False)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        rows = re.findall(r"modulus (\d+) nontrivial translations (\d+) positive deficiencies (\d+) equalities (\d+)", proc.stdout)
        self.assertEqual([tuple(map(int, row)) for row in rows],
                         [(n, (1<<n)-2, cases, 2 if n == 6 else 1)
                          for n, cases in zip((3,5,6,7,10,15,21,22), (1,1,15,1,63,127,511,4095))])
