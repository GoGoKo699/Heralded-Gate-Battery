"""Verify the qubit-X heralding/error frontiers at 5, 7, and 9 levels.

The only dependencies are the Python standard library. The check compares the
attaining battery and success weights against an independent supporting dual
on both parity paths. All errors are half-diamond errors.
"""

from dataclasses import dataclass
from math import isclose, sqrt


TOL = 2e-11


@dataclass(frozen=True)
class Profile:
    p: tuple
    q: tuple


@dataclass(frozen=True)
class Vertex:
    parity: int
    profile: Profile

    @property
    def failure(self):
        return 1 - sum(self.profile.q)


def close(a, b):
    assert isclose(a, b, abs_tol=TOL, rel_tol=TOL), (a, b)


def uniform(n):
    return Profile((1 / n,) * n, (1 / n,) * (n - 1))


def flat_center(n, ratio):
    a = 1 / (2 + (n - 2) * ratio**2)
    b = a * ratio**2
    return Profile(
        (a,) + (b,) * (n - 2) + (a,),
        (0,) + (b,) * (n - 3) + (0,),
    )


def centered_peak(ratios):
    shape = [1.0]
    for ratio in ratios:
        shape.append(shape[-1] * ratio**2)
    shape.extend(shape[-2::-1])
    total = sum(shape)
    return Profile(tuple(value / total for value in shape), (0,) * (len(shape) - 1))


def positive_quadratic_root(linear, constant):
    """The positive root of x² - linear*x - constant."""
    return (linear + sqrt(linear**2 + 4 * constant)) / 2


def finite_path_dual(n, c, slope):
    """Return one primal path profile and independently check its dual."""
    r = positive_quadratic_root(slope + 2, -1)
    full_plateau_threshold = positive_quadratic_root((n - 2) * (c - 1), n - 1)
    if r >= full_plateau_threshold:
        mu = (2 * c - (n - 1) * slope) / n
        plateau = n
        profile = uniform(n)
    elif n == 3:
        t = sqrt(2) if c == 1 else 2
        mu = 1 + c - t
        plateau = 1
        profile = centered_peak((t,))
    elif n == 4:
        t = positive_quadratic_root(c + slope / 2, 1)
        mu = 1 + c - t
        plateau = 2
        profile = flat_center(n, t)
    elif n == 5 and c == 2 and r >= sqrt(5) - 1:
        t = positive_quadratic_root((7 + 2 * slope) / 3, 2 / 3)
        mu = 3 - t
        plateau = 3
        profile = flat_center(n, t)
    else:
        assert (n, c) == (5, 2)
        t = (3 + sqrt(5)) / 2
        mu = 3 - t
        plateau = 1
        profile = centered_peak((t, sqrt(5) - 1))

    p, q = profile.p, profile.q
    first = (n - plateau) // 2
    last = first + plateau - 1
    coefficient = [0.0] * n
    coefficient[0] = coefficient[-1] = c
    for i in range(n - 1):
        if first <= i < last:
            # Convex combination of the two optimal edge certificates for an
            # equal pair of occupations. The recurrence enforces stationarity.
            left = mu - coefficient[i]
            right = -slope - left
            assert 1 - r - TOL <= left <= 1 - 1 / r + TOL
            close(q[i], p[i])
            close(p[i], p[i + 1])
        else:
            t = sqrt(p[i + 1] / p[i])
            assert t >= r - TOL or t <= 1 / r + TOL
            left, right = 1 - t, 1 - 1 / t
            close(q[i], 0)
        coefficient[i] += left
        coefficient[i + 1] += right
    for value in coefficient:
        close(value, mu)
    close(path_objective(profile, c) - slope * sum(q), mu)
    return mu


def path_objective(profile, c):
    p, q = profile.p, profile.q
    result = c * (p[0] + p[-1])
    for i, weight in enumerate(q):
        assert -TOL <= weight <= min(p[i], p[i + 1]) + TOL
        left = sqrt(max(0, p[i] - weight))
        right = sqrt(max(0, p[i + 1] - weight))
        result += (left - right)**2
    return result


def finite_vertices(levels):
    if levels not in (5, 7, 9):
        raise ValueError("available level counts are 5, 7, and 9")
    m = (levels - 1) // 2
    long = Vertex(0, uniform(m + 1))
    short = Vertex(1, uniform(m))
    if levels == 5:
        return [long, short], [2.0]
    if levels == 7:
        tangent = (1 + sqrt(17)) / 2
        vertices = [
            long,
            short,
            Vertex(0, flat_center(4, tangent)),
            Vertex(0, flat_center(4, 1 + sqrt(2))),
        ]
        return vertices, [4.0, (3 * sqrt(17) - 11) / 4, None]
    low, high = 1.6, 1.7
    for _ in range(60):
        mid = (low + high) / 2
        if mid**3 + mid**2 - 2 * mid - 4 > 0:
            high = mid
        else:
            low = mid
    tangent = (low + high) / 2
    vertices = [
        long,
        short,
        Vertex(0, flat_center(5, 3)),
        Vertex(0, flat_center(5, tangent + 1)),
        Vertex(1, flat_center(4, tangent)),
        Vertex(1, flat_center(4, (1 + sqrt(5)) / 2)),
    ]
    return vertices, [6.0, 2 / 3, None, 2 * (tangent - 1 / tangent - 1), None]


def batteries(levels, weighted_vertices):
    """Embed parity paths in one physical battery and success profile."""
    p = [0.0] * levels
    q = [0.0] * levels
    for weight, vertex in weighted_vertices:
        for i, occupation in enumerate(vertex.profile.p):
            p[2 * i + vertex.parity] += weight * occupation
        for i, occupation in enumerate(vertex.profile.q):
            q[2 * i + vertex.parity + 1] += weight * occupation
    return tuple(p), tuple(q)


def optimal_profiles(levels, failure):
    vertices, slopes = finite_vertices(levels)
    if not vertices[0].failure - TOL <= failure <= 1 + TOL:
        raise ValueError("failure outside the attainable interval")
    failure = min(1.0, max(vertices[0].failure, failure))
    if failure >= vertices[-1].failure:
        last = vertices[-1]
        p = last.profile.p
        scale = (1 - failure) / (1 - last.failure)
        q = tuple(weight * scale for weight in last.profile.q)
        return batteries(levels, [(1, Vertex(last.parity, Profile(p, q)))]), 0.0

    for a, b, slope in zip(vertices, vertices[1:], slopes):
        if failure <= b.failure:
            if slope is not None:
                weight = (b.failure - failure) / (b.failure - a.failure)
                return batteries(levels, [(weight, a), (1 - weight, b)]), slope
            n = len(a.profile.p)
            c = 2 - a.parity
            center = (1 - failure) / (n - 3)
            ratio = sqrt(2 * center / (1 - (n - 2) * center))
            if n == 4:
                slope = 2 * (ratio - 1 / ratio - c)
            else:
                slope = (3 * ratio - 7 - 2 / ratio) / 2
            return batteries(levels, [(1, Vertex(a.parity, flat_center(n, ratio)))]), slope
    raise AssertionError(failure)


def verify_battery(p, q, failure):
    """Check sectorwise isometries and the resulting Pauli error formula."""
    close(sum(p), 1)
    close(sum(q), 1 - failure)
    close(q[0], 0)
    close(q[-1], 0)
    residual = []
    for j, weight in enumerate(q):
        left_input = p[j - 1] if j > 0 else 0
        right_input = p[j + 1] if j < len(p) - 1 else 0
        assert -TOL <= weight <= min(left_input, right_input) + TOL
        for occupation in (left_input, right_input):
            if occupation > TOL:
                success_amplitude = sqrt(max(0, weight / occupation))
                failure_amplitude = sqrt(max(0, 1 - weight / occupation))
                close(success_amplitude**2 + failure_amplitude**2, 1)
        residual.append((
            sqrt(max(0, left_input - weight)),
            sqrt(max(0, right_input - weight)),
        ))

    x = p[0]
    close(x, p[-1])
    overlap = sum(left * right for left, right in residual)
    probabilities = (1 - x - (failure - x - overlap) / 2,
                     x / 2, x / 2, (failure - x - overlap) / 2)
    assert min(probabilities) >= -TOL
    close(sum(probabilities), 1)
    error = 1 - probabilities[0]
    residual_cost = sum((left - right)**2 for left, right in residual)
    close(4 * error, 2 * (p[0] + p[-1]) + residual_cost)
    return error


def verify(levels):
    m = (levels - 1) // 2
    vertices, slopes = finite_vertices(levels)
    failures = [vertex.failure for vertex in vertices] + [1.0]
    for low, high in zip(failures, failures[1:]):
        for i in range(201):
            failure = low + (high - low) * i / 200
            (p, q), slope = optimal_profiles(levels, failure)
            error = verify_battery(p, q, failure)
            mu = min(finite_path_dual(m + 1, 2, slope), finite_path_dual(m, 1, slope))
            close(4 * error + slope * failure, slope + mu)

    # Independent scan of both parity paths at slopes beyond the useful faces,
    # including the local changes in the number of flat occupations.
    maximum_slope = 1 + max(value for value in slopes if value is not None)
    for i in range(1001):
        slope = i * maximum_slope / 1000
        mu_long = finite_path_dual(m + 1, 2, slope)
        mu_short = finite_path_dual(m, 1, slope)
        if levels == 5:
            expected = 0 if slope > 2 else 1
        elif levels == 7:
            expected = 1 if slopes[1] < slope < slopes[0] else 0
        else:
            expected = 0 if slopes[3] < slope < slopes[1] or slope > slopes[0] else 1
        winner, other = (mu_long, mu_short) if expected == 0 else (mu_short, mu_long)
        assert winner <= other + TOL, (levels, slope, winner, other)

    print(f"L={levels}")
    for vertex in vertices:
        p, q = batteries(levels, [(1, vertex)])
        error = verify_battery(p, q, vertex.failure)
        print(f"  f={vertex.failure:.12f}  error={error:.12f}")


if __name__ == "__main__":
    for levels in (5, 7, 9):
        verify(levels)
    print("Primal, dual, parity, and Pauli-channel checks passed.")
