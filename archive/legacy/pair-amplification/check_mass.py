"""Integrate the source and target on all endpoint cells of two finite examples."""

from collections import Counter
from fractions import Fraction
from itertools import pairwise
from math import lcm
from pathlib import Path
from runpy import run_path

functions = run_path(str(Path(__file__).with_name("check_transport.py")))
describe, read, source = (functions[key] for key in ("describe", "read", "source"))


def add_arc(events, left, right, size, weight=1):
    assert 0 < right - left < size
    width = right - left
    left %= size
    right = left + width
    events[left] += weight
    if right > size:
        events[size] -= weight
        events[0] += weight
        right -= size
    events[right] -= weight


def slow(speeds, n, size):
    hit = Counter()
    for v in speeds:
        width = size // (v * n)
        assert v * n * width == size
        for c in range(0, size, size // v):
            add_arc(hit, c - width, c + width, size)
    return hit


def cells(counters, size):
    levels = [0] * len(counters)
    points = sorted(set.union({0, size}, *map(set, counters)))
    for start, end in pairwise(points):
        for i, parts in enumerate(counters):
            levels[i] += parts[start]
            assert levels[i] >= 0
        yield end - start, levels


def totals(count, hit, size):
    total = vacant = under = 0
    for width, (x, y) in cells([count, hit], size):
        total += width * x
        if not y:
            vacant += width
            under += width * x
    return total, vacant, under


def boxes(speeds, p, j, step, size, target):
    points = sorted({z for v in speeds for z in range(0, size, size // v)})
    marks = {
        z: (
            describe(Fraction(z, size), speeds, p, j)
            if target
            else source(Fraction(z, size), speeds, p)
        )
        for z in points
    }
    count = Counter()
    successful = 0
    for z1 in points:
        for z2 in points:
            gap = (z1 - z2) % size
            if not 4 * step < gap < 6 * step:
                continue
            a, b = marks[z1], marks[z2]
            if target:
                valid = read(a, b, p, j)
            else:
                valid = a is not None and b is not None and b >= a and b - a != j
            if valid:
                left = max(z1 - 3 * step, z1 - gap + 2 * step)
                right = min(z1 - 2 * step, z1 - gap + 3 * step)
                add_arc(count, left, right, size)
                successful += 1
    return count, successful


def main():
    for p in (2, 3):
        a = p**3
        n = 13
        fast = [a * v * w for v in (1, 5, 7) for w in (1, p)]
        slow_list = [p**6, 2 * p**6]
        size = lcm(*fast, *(n * p * h for h in slow_list), n * a)
        step = size // (n * a)
        all_targets = [h // p**j for h in slow_list for j in (1, 2)]
        event = slow(all_targets, n, size)
        square = Counter()
        width = 6 * p**2 * step
        for z in {z for v in fast for z in range(0, size, size // v)}:
            add_arc(square, z, z + width, size)
        packed = Counter()
        copies = 0
        records = []
        for j in (1, 2):
            q = p**j
            phi = q - q // p
            source_event = slow([q * h for h in all_targets], n, size)
            x, in_pairs = boxes(fast, p, j, step, size, False)
            y, out_pairs = boxes(fast, p, j, q * step, size, True)
            mass0, miss0, both0 = totals(x, source_event, size)
            mass, miss, both = totals(y, event, size)
            assert miss == miss0 > 0
            assert mass == phi * mass0 > 0
            assert both == phi * both0 > 0
            records.append((in_pairs, out_pairs, mass, miss, both))
            for k in range(p**2 // q):
                shift = (2 * k + 1) * 3 * q * step
                position = shift
                for arc, (value,) in cells([y], size):
                    if value:
                        add_arc(packed, position, position + arc, size, value)
                    position += arc
                copies += phi
        assert copies == 2 * (p**2 - p)
        wanted = sum((p**2 // p**j) * record[2] for j, record in enumerate(records, 1))
        checked = under = value = second = first = 0
        for width_cell, (x, y, h) in cells([square, packed, event], size):
            assert y <= x * (x - 1)
            checked += 1
            value += y * width_cell
            if not h:
                first += x * width_cell
                second += x * (x - 1) * width_cell
                under += y * width_cell
        assert value == wanted
        assert second * miss >= first * (first - miss)
        assert under <= second
        print("p", p, "period mesh", size, "cells", checked, "copies", copies)
        print("pairs and masses", records)


if __name__ == "__main__":
    main()
