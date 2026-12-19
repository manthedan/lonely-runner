"""Integer-grid checks of the inequalities in prime.md and products.md."""

U = 12000
step = 100


def grid(a, b):
    if a > b:
        return ()
    return sorted(set(range(a, b + 1, step)) | {a, b})


def run():
    settings = divisors = forced = small = triples = kinds = 0
    for margin in (1, 3, 7, 10):
        cap = U - 100 * margin
        for nu in sorted(set(grid(U // 2 - margin, U)) | {U // 2}):
            assert U // 2 - margin <= nu <= U
            for alpha in grid(nu, cap):
                if 2 * alpha < U + nu:
                    # At d = 1 the paired height lies in [2 nu, 2 alpha].
                    assert cap < 2 * nu <= 2 * alpha < U + nu
                    continue
                A = U + nu - alpha
                L = 2 * alpha - U - nu
                gap = A - L
                assert 0 <= L <= U // 2 - 199 * margin
                assert A >= U // 2 + 99 * margin
                assert nu - L >= 198 * margin
                assert gap >= 298 * margin
                assert 3 * alpha - 2 * U - L + 200 * margin > L
                assert gap - (U - alpha) + 100 * margin > 0
                assert alpha - L - (U - alpha) + 100 * margin > L
                settings += 1
                for tau in grid(0, alpha - 1):
                    rho = alpha - tau
                    for f in grid(0, alpha - nu):
                        e = alpha - f
                        beta = rho + e
                        if cap < beta < U + nu:
                            continue
                        if e < A:
                            # The reverse pairing with omission of size e is forbidden.
                            assert cap < e + nu <= e + alpha < U + nu
                            continue
                        assert f <= L
                        assert rho < nu or rho >= A
                        if tau <= L:
                            assert beta >= U + nu and f <= L - tau
                            small += 1
                        else:
                            assert f >= 2 * alpha - U - tau + 100 * margin
                            assert tau > nu
                            # Apply the divisor test to tau itself.
                            if tau < A:
                                assert cap < tau + nu <= tau + alpha < U + nu
                                continue
                            forced += 1
                        divisors += 1
                if alpha <= 3 * L:
                    # u = alpha/3 in the equal case, avoiding division.
                    assert 5 * alpha >= 3 * (U + nu)
                    assert 7 * alpha > 6 * U
                    assert 3 * alpha < 2 * (U + nu)
                    assert 3 * U < 4 * alpha < 3 * (U + nu)
                    triples += 1
                # Product comparison on both branches.
                assert 3 * (U + nu) >= 2 * (U + 2 * nu + 100 * margin)
                for pi in grid(A, alpha):
                    if 2 * pi < U + nu and 2 * alpha - pi > cap:
                        continue
                    assert 3 * pi >= U + 2 * nu + 100 * margin
                    assert 3 * pi > 2 * U + 96 * margin
                    kinds += 1
    assert min(settings, divisors, small, forced, triples, kinds) > 0
    print(
        "settings, allowed divisor tests, small and large tags",
        settings,
        divisors,
        small,
        forced,
    )
    print("three-prime ranges, product lower bounds", triples, kinds)


if __name__ == "__main__":
    run()
