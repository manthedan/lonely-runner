"""Wave 69C. Standalone rational certificates for the finite proof steps."""
from fractions import Fraction as F
from itertools import combinations, product
from math import ceil, floor, gcd


def check(ok, message):
    if not ok:
        raise ValueError(message)


def divided_returns():
    # Both extreme shifts, including a numerator not primitive after division.
    D, H, L = 12, 3, 5
    K, rho, eps = D + H * L, F(1, 4), F(1, 256)
    N = 2 * (K + 1) * 256 * 20
    J = floor(eps * N / F(2 * (K + 1)))
    check(J == 20 and eps < rho / F(4 * D), "return parameters")
    reductions = set()
    for j in range(2, J + 1):
        for a in range(1, 2 * j):
            if gcd(a, j) != 1:
                continue
            for d in range(1, D + 1):
                r = gcd(a, d)
                reductions.add(r)
                q = d * j // r
                check(j <= q <= rho * N and gcd(a // r, q) == 1, "reduction")
                for w, u in ((eps, -H), (2 * eps, H)):
                    t = (a + F(w) / N) / j
                    x = (w + F(u * j, N)) / r
                    check(0 < x < rho and (t + F(u, N * N)) / d
                          == (a // r + F(x) / N) / q, "shifted time")
    check(reductions == set(range(1, D + 1)), "missing cancellation")

    # Coincident labels can separate under a division. Elect only afterwards.
    t, M, size = F(1, 3), 30, 31
    labels = (30, 33, 36, 42, 45, 60)
    def packets(time: F, shift, divisor):
        groups = {}
        for v in labels:
            y = F(v, M)
            for num in range(0, v + 1):
                if num % divisor:
                    continue
                pos = (-size * (v * time - num) / y - shift) / divisor
                if abs(pos) <= 2:
                    groups.setdefault(pos, []).append((num // divisor, F(2) / y))
        return groups
    for d in range(1, D + 1):
        for u in (F(-1, 3), F(0), F(5, 7)):
            check(packets(t, u, d) == packets((t + F(u) / (size * M)) / d, 0, 1),
                  "packet projection")
    check(max(a for _, a in packets(t, 0, 3)[0]) == F(5, 3), "new winner")
    print("Divided windows and packet re-election passed")


def contacts(period: F, data, d=1):
    """Find exposed endpoint events on a periodic sample, including overtakes."""
    out = set()
    for i, a in data:
        for j, b in data:
            if i == j:
                continue
            r = (j - i) % period
            for weight in (F(a + b, 2), F(-abs(a - b), 2)):
                if not weight or d * r > abs(weight):
                    continue
                t = F(r) / abs(weight)
                x = (i + (1 if weight > 0 or a > b else -1) * t * a / F(2)) % period
                for k, c in data:
                    gap = min((x - k) % period, (k - x) % period) - t * c / F(2)
                    check((gap == 0) == (k in (i, j)), "endpoint tie")
                    if gap < 0:
                        break
                else:
                    out.add((i, j, t, weight))
    return out


def signed_moments():
    data = [(0, 60), (5, 10), (30, 32), (54, 29), (76, 41)]
    events = contacts(F(100), data)
    check(len(events) == 6 and sum(w < 0 for i, j, t, w in events) == 1, "contact types")
    check(sum(w for i, j, t, w in events) == sum(a for i, a in data), "initial slope")
    check(sum(w * t for i, j, t, w in events) == 100, "covered length")
    for d in (2, 3, 4, 6):
        for r in range(2, len(data) + 1):
            for chosen in combinations(data, r):
                # At projected time t/d distances and lengths both shrink by d.
                image = contacts(F(100, d), [(F(i, d), a) for i, a in chosen], d)
                keep = {i for i, a in chosen}
                for i, j, t, w in events:
                    if i in keep and j in keep:
                        check((F(i, d), F(j, d), F(t) / d, w) in image, "lost contact")
    for R in range(1, 9):
        for i in range(9):
            for j in range(9 - i):
                law = [(F(1), F(i, 8)), (F(R + 1, 2), F(j, 8)), (F(R), F(8-i-j, 8))]
                atoms = [(F(2) / y, y * p) for y, p in law]
                U = sum(p * r * ((a + b) / F(2))**2 for a, p in atoms for b, r in atoms)
                V = sum(p * r * ((a - b) / F(2))**2 for a, p in atoms for b, r in atoms)
                check(U - V == 4 and V <= F((R-1)**2, 2*R), "dispersion")
                if i == 4 and j == 0:
                    check(V == F((R-1)**2, 2*R), "endpoint equality")
    print("Signed contacts, all subconfigurations and dispersion passed")


def positive_area(a, b: F, left: F, right: F):
    """Integral of the positive part of a*x-b for a positive slope."""
    return (max(0, a * right - b)**2 - max(0, a * left - b)**2) * F(1, 2 * a)


def downsets(ds, z: F):
    """Integrate the actual finite maximum by all order ideals and crossings."""
    value = F(0)
    for end, d in enumerate(ds, 1):
        lo = F(1, ds[end]) if end < len(ds) else F(0)
        hi = F(1, d)
        lines = []
        for flags in product((0, 1), repeat=end):
            sub = {j for j, bit in zip(ds, flags) if bit}
            if any(k not in sub and j % k == 0 for j in sub for k in ds[:end]):
                continue
            lines.append((len(sub), z * sum(F(1, j) for j in sub)))
        cuts = {lo, hi}
        for (a, b), (c, e) in combinations(lines, 2):
            if a != c:
                root = (b - e) * F(1, a - c)
                if lo < root < hi:
                    cuts.add(root)
        cuts = sorted(cuts)
        for x, y in zip(cuts, cuts[1:]):
            value += (y - x) * max(a * (x + y) / F(2) - b for a, b in lines)
    return value


def star(z: F, J):
    """Relax divisibility to implications to 1 only. No zeta factor here."""
    cuts = sorted({F(0), F(1)} | {F(z) / d for d in range(2, J+1)}
                  | {F(1, d) for d in range(2, J+1)})
    area = F(0)
    for x, y in zip(cuts, cuts[1:]):
        active = [1] + [d for d in range(2, J+1) if z <= d * x and d * y <= 1]
        area += positive_area(len(active), z * sum(F(1, d) for d in active), x, y)
    return area


def one_base(q, z: F, end):
    total = F(0)
    for j in range(end + 1):
        total += positive_area(j+1, z * sum(F(1, q**i) for i in range(j+1)),
                               F(1, q**(j+1)) if j < end else F(0), F(1, q**j))
    return total


def coefficients(m: F, R: F):
    V = m*m*(R-1)**2 / F(8*R)
    return m*m+V, V


def single_modulus():
    for z in (F(1, 5), F(19, 50), F(41, 100), F(3, 4)):
        for q in (2, 3, 4, 6):
            check(downsets([q**i for i in range(6)], z) == one_base(q, z, 5),
                  "chain maximum")
        check(downsets(list(range(1, 10)), z) <= star(z, 9), "star relaxation")
    m, z = F(3, 2), F(19, 50)
    U, V = coefficients(m, F(2))
    # Beyond j=2 the strip maxima vanish as (j+1)/2**j decreases.
    check(F(4, 8) < z * sum(F(1, 2**i) for i in range(4)), "chain tail")
    # Use j=3 with lower endpoint zero, so the j=2 strip is cut correctly.
    kd = F(3, 4) * one_base(2, z, 3)
    check(m*z+U*kd+V*z*z/F(2) == F(4083267, 4096000) < 1, "dyadic dual")
    z = F(189, 500)
    cells = [(1, z, F(1)), (1, 2*z/F(3), F(1, 3)), (3, 2*z, F(1))]
    check(0 < 2*z/F(3) < F(1, 3) < z and 2*z < 1, "ternary order")
    first = U * F(8, 9) * sum((y-x) / F(d*d) for d, x, y in cells) - V*z
    second = U * F(8, 9) * sum((y*y-x*x) / F(2*d*d) for d, x, y in cells) - V*z*z/F(2)
    check(first == F(431723, 288000) <= m and second == F(288519647, 288000000) > 1,
          "ternary primal")
    z = F(1, 3)
    b = 1-(m+V*z)/(U*F(15, 16))
    check(0 < b < 1 and (m+V*z)*(1+b)/F(2)-V*z*z/F(2) == F(10937, 10880) > 1,
          "all q >= 4")
    print("Single-modulus support and witnesses passed")


def all_divisors():
    z, J = F(41, 100), 200
    gamma = F(6079, 10000)
    H = sum(F(1, d*d) for d in range(1, J+1))
    check(gamma * (H+F(1, J)) < 1, "Euler sum integral tail")
    L, I = (1-z)**2/F(2), star(z, J)
    K = F(1343, 10000)
    check(0 < I < H*L and L-gamma*(H*L-I) < K, "200-shell dual")
    # Principal-shell witness, before the common normalization.
    a = sum(F(1, d*d)-F(1, 5*d) for d in range(1, 6))
    b = sum(F(1, d*d)-F(1, 25) for d in range(1, 6)) / F(2)
    check(F(13, 8)**2*gamma*b > 1 and F(a)/b == F(7250, 4549) < F(13, 8),
          "all-divisor primal")
    for R, theta, target in (
        (F(1), F(4, 5), F(15622, 15625)),
        (F(3, 2), F(79, 100), F(477322819, 480000000)),
        (F(2), F(39, 50), F(199928703, 200000000)),
        (F(5, 2), F(19, 25), F(247560063, 250000000)),
        (F(3), F(1501, 2000), F(119997419483, 120000000000)),
    ):
        U, V = coefficients(2*theta, R)
        bound = 2*z*theta+K*U+V*z*z/F(2)
        check(bound == target < 1, "mixed-band certificate")
        print("Ratio", R, "budget", theta, "dual", bound)


def repair():
    # Enumerate every vertex of the symmetric error box at s=4.
    s = 4
    root = F(1, (4*s)**2)
    delta = root**2
    pairs = list(combinations(range(s), 2))
    coords = pairs + [(i, i) for i in range(s)]
    gain = {ij: F(0) for ij in coords}
    mean = [F(0)]*s
    for i, j in coords:
        p = [(root if i != j else 2*s*root) if k in (i, j) else F(0)
             for k in range(s)]
        check(sum(p) <= 1, "exclusive outcomes")
        mean = [a+b for a, b in zip(mean, p)]
        for k, l in coords:
            gain[k, l] += p[k]*p[l]
    check(min(mean) == max(mean) <= 3*s*root, "common restored intensity")
    for signs in product((-1, 1), repeat=len(coords)):
        A = {ij: gain[ij]+sign*delta for ij, sign in zip(coords, signs)}
        factors = []
        for i, j in pairs:
            factors.append((A[i, j], {i, j}))
        for i in range(s):
            factors.append((A[i, i]-sum(w for w, ids in factors if i in ids), {i}))
        check(all(w >= 0 for w, ids in factors), "negative factor")
        check(all(A[i, j] == sum(w for w, ids in factors if i in ids and j in ids)
                  for i, j in coords), "CP reconstruction")
    print("Word repair passed", 2**len(coords), "error vertices")


def words():
    for n, R in product((4, 5, 8, 13), (F(1), F(11, 8), F(2), F(23, 7))):
        marks = sorted({F(1) + F(i, n) for i in range(floor(n*(R-1))+1)} | {R})
        M = n*n*ceil(R)
        b = len(marks)
        s = 2*M*b
        root = F(1, (n*s)**2)
        delta = root**2
        e = delta / F(100)
        cap = ceil(4*s*s / F(e))
        check(F(2*s*s, cap) <= e/F(2) and 20*e+e <= delta, "cut and replacement")
        check(6*e+3*e+9*e*e+7*e <= 20*e, "second moments")
        check(2*s*s*2*(e/F(4*s*s)) == e, "normalized CP rounding")
        check(2*n*b*R*e <= F(1, n) and 2*s*root <= 1, "padding")
        check(3*n*b*R*s*root+n*R/F(M) <= F(2, n), "overhead")
        radii = [floor((n*a+1)/F(2)) for a in marks]
        for a, r in zip(marks, radii):
            check(2*(r+1) <= (n+3)*a, "jitter")
        # Every possible prefix length. Any site beyond guard range can use
        # every candidate protector in the original word, even of longest type.
        r = max(radii)
        for length in range(1, 2*M):
            if length > 2*r+1:
                left, right = r+1, length-r-1
                check(0 <= left-r <= right+r < length <= 2*M, "prefix seam")
        for off in (0, M//2, M-1, M, M+1, 2*M):
            shared = sum((i+off)//M == 0 for i in range(M))
            joint = F(M-shared, M**3)
            check(F(1, M*M)-joint == F(max(0, M-off), M**3), "guard deficit")
    print("Word truncation, marks, assembly and guard moments passed")


if __name__ == "__main__":
    divided_returns()
    signed_moments()
    single_modulus()
    all_divisors()
    repair()
    words()
