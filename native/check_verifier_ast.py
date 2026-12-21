"""Reject optimization-sensitive checks and inexact or dynamic verifier code."""
import argparse
import ast
from pathlib import Path


def violations(path):
    tree = ast.parse(path.read_bytes(), filename=str(path))
    for node in ast.walk(tree):
        if isinstance(node, ast.Assert):
            yield node.lineno, "assert disappears under -O"
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            yield node.lineno, "binary float literal"
        elif isinstance(node, ast.Call):
            name = getattr(node.func, "id", getattr(node.func, "attr", None))
            if name in {"float", "eval", "exec"}:
                yield node.lineno, f"forbidden {name}()"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", type=Path)
    failed = False
    for path in parser.parse_args().files:
        try:
            for line, reason in sorted(violations(path)):
                print(f"{path}:{line}: {reason}")
                failed = True
        except (SyntaxError, OSError, ValueError) as exc:
            print(f"{path}:{getattr(exc, 'lineno', 1)}: {exc}")
            failed = True
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
