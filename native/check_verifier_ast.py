"""Reject optimization-sensitive checks and inexact or dynamic verifier code.

Every file: no assert, float or complex literal, float(), eval() or exec(). No import of
numpy, scipy, statistics or cmath. From math only the integer-exact names in EXACT_MATH.
No true division of two integers (literals, len(), int(), math.gcd(), ...) and no integer
raised to a negative literal, since both return a binary float.

Strict files (--strict, or a replay in wave51 or later): also, every true division needs an
operand that is visibly a Fraction. Fraction/Fraction and Fraction/int pass. A name counts
if each binding of it in the file is a Fraction expression or is annotated as Fraction.

--replays scans every script in native/replays. Those files are frozen by manifest hashes,
so LEGACY records the old exceptions. The division, import and math rules have none.
"""
import argparse
import ast
import re
from pathlib import Path

REPLAYS = Path(__file__).resolve().parent / "replays"
STRICT_FROM = 51
EXACT_MATH = {"ceil", "comb", "factorial", "floor", "gcd", "isqrt", "lcm", "perm", "prod", "trunc"}
INEXACT_MODULES = {"cmath", "numpy", "scipy", "statistics"}
INT_CALLS = (EXACT_MATH - {"prod"}) | {"int", "len", "ord"}
ARITHMETIC = (ast.Add, ast.Sub, ast.Mult)

ASSERT = "assert disappears under -O"
FLOAT_LITERAL = "binary float literal"
FLOAT_CALL = "forbidden float()"
LEGACY = {
    # Checks written as assert. All of these run without -O except wave10a, whose
    # reproduce.sh uses -OB for the two assert-based scripts and so skips their checks.
    ASSERT: {"wave8a", "wave9b", "wave9d", "wave10a", "wave11a", "wave11d", "wave11e"},
    # A trial-division bound n ** 0.5, then two inputs that the oracle must reject.
    FLOAT_LITERAL: {"wave10a/verify_wave10a.py", "wave22b_fable/verify_phase2.py",
                    "wave24b_fable/verify.py"},
    # Text of one failure message.
    FLOAT_CALL: {"wave29a/verify.py"},
}


def name_of(node):
    return getattr(node, "id", getattr(node, "attr", None))


def is_int(node):
    """True if the expression is certainly an int."""
    if isinstance(node, ast.Constant):
        return isinstance(node.value, int)
    if isinstance(node, ast.UnaryOp):
        return is_int(node.operand)
    if isinstance(node, ast.BinOp):
        return (isinstance(node.op, ARITHMETIC + (ast.FloorDiv, ast.Mod, ast.Pow))
                and is_int(node.left) and is_int(node.right))
    if isinstance(node, ast.Attribute):
        return node.attr in {"numerator", "denominator"}
    return isinstance(node, ast.Call) and name_of(node.func) in INT_CALLS


class Fractions:
    """Names and expressions of one file that are visibly Fraction-valued."""

    def __init__(self, tree):
        self.types, self.names = {"Fraction"}, set()
        bindings, opaque = {}, set()
        nodes = list(ast.walk(tree))
        for node in nodes:
            if isinstance(node, ast.ImportFrom) and node.module == "fractions":
                self.types |= {a.asname or a.name for a in node.names}
        for node in nodes:
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                if name_of(node.returns) in self.types:
                    self.names.add(node.name)
            elif isinstance(node, ast.arg):
                if name_of(node.annotation) in self.types:
                    bindings.setdefault(node.arg, [])
                else:
                    opaque.add(node.arg)
            elif isinstance(node, (ast.Assign, ast.AnnAssign, ast.NamedExpr)):
                for target in getattr(node, "targets", None) or [node.target]:
                    if isinstance(target, ast.Name):
                        bindings.setdefault(target.id, []).append(node.value)
                        target.is_bound = True
            elif isinstance(node, ast.AugAssign):
                # The original binding decides. Fraction op= number stays a Fraction.
                node.target.is_bound = isinstance(node.op, ARITHMETIC + (ast.Div,))
        opaque |= {n.id for n in nodes if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store)
                   and not getattr(n, "is_bound", False)}
        grown = True
        while grown:
            grown = {n for n, values in bindings.items() if n not in opaque | self.names
                     and all(v is not None and self.has(v) for v in values)}
            self.names |= grown

    def has(self, node):
        if isinstance(node, ast.Call):
            return name_of(node.func) in self.types | self.names
        if isinstance(node, ast.UnaryOp):
            return self.has(node.operand)
        if isinstance(node, ast.BinOp):
            if isinstance(node.op, ast.Pow):
                return self.has(node.left)
            return isinstance(node.op, ARITHMETIC + (ast.Div,)) and (self.has(node.left) or self.has(node.right))
        return isinstance(node, ast.Name) and node.id in self.names


def is_text(node):
    """A path join such as HERE / "claims.jsonl"."""
    return isinstance(node, ast.JoinedStr) or isinstance(node, ast.Constant) and isinstance(node.value, str)


def strict_path(path):
    match = re.match(r"wave(\d+)", path.resolve().parent.name)
    return bool(match) and int(match[1]) >= STRICT_FROM


def violations(path, strict=False):
    tree = ast.parse(path.read_bytes(), filename=str(path))
    fractions = Fractions(tree) if strict or strict_path(path) else None
    modules = {"math"} | {a.asname for n in ast.walk(tree) if isinstance(n, ast.Import)
                          for a in n.names if a.name == "math" and a.asname}
    for node in ast.walk(tree):
        if isinstance(node, ast.Assert):
            yield node.lineno, ASSERT
        elif isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            yield node.lineno, FLOAT_LITERAL
        elif isinstance(node, ast.Call) and name_of(node.func) in {"float", "eval", "exec"}:
            yield node.lineno, f"forbidden {name_of(node.func)}()"
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in INEXACT_MODULES:
                    yield node.lineno, f"inexact module {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            if (node.module or "").split(".")[0] in INEXACT_MODULES:
                yield node.lineno, f"inexact module {node.module}"
            elif node.module == "math":
                for alias in node.names:
                    if alias.name not in EXACT_MATH:
                        yield node.lineno, f"inexact math.{alias.name}"
        elif isinstance(node, ast.Attribute):
            if name_of(node.value) in modules and node.attr not in EXACT_MATH:
                yield node.lineno, f"inexact math.{node.attr}"
        elif isinstance(node, (ast.BinOp, ast.AugAssign)):
            left, right = ((node.left, node.right) if isinstance(node, ast.BinOp)
                           else (node.target, node.value))
            if isinstance(node.op, ast.Pow):
                if is_int(left) and isinstance(right, ast.UnaryOp) and isinstance(right.op, ast.USub) and is_int(right):
                    yield node.lineno, "integer to a negative power is a binary float"
            elif isinstance(node.op, ast.Div):
                if is_int(left) and is_int(right):
                    yield node.lineno, "integer / integer is a binary float, use Fraction(a, b)"
                elif fractions and not any(fractions.has(n) or is_text(n) for n in (left, right)):
                    yield node.lineno, "division without a visible Fraction operand"


def exempt(path, reason):
    wave = path.relative_to(REPLAYS).parts[0]
    return bool({wave, path.relative_to(REPLAYS).as_posix()} & LEGACY.get(reason, set()))


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("files", nargs="*", type=Path)
    parser.add_argument("--strict", action="store_true", help="apply the strict division rule to every file")
    parser.add_argument("--replays", action="store_true", help="also scan native/replays, less LEGACY")
    args = parser.parse_args()
    replays = sorted(REPLAYS.rglob("*.py")) if args.replays else []
    if args.replays and not replays:
        parser.error("No replay scripts found")
    if not args.files + replays:
        parser.error("Give files or --replays")
    failed = False
    for path in args.files + replays:
        try:
            for line, reason in sorted(violations(path, args.strict)):
                if path in replays and exempt(path, reason):
                    continue
                print(f"{path}:{line}: {reason}")
                failed = True
        except (SyntaxError, OSError, ValueError) as exc:
            print(f"{path}:{getattr(exc, 'lineno', 1)}: {exc}")
            failed = True
    if args.replays and not failed:
        print(f"AST PASS: {len(replays)} replay scripts, "
              f"{sum(p.name == 'verify.py' for p in replays)} named verify.py")
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
