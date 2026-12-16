"""Outward rational certificate for the odd-moment amplitude bound in (15a)."""

from fractions import Fraction as F
from itertools import product
from math import factorial, isqrt
from pathlib import Path
from runpy import run_path


def upper_sqrt(value):
    scale = 10**10
    upper = F(1 + isqrt(value.numerator * scale**2 // value.denominator), scale)
    assert upper**2 > value
    return upper


def verify_finite_tile():
    # Four sites on a square, each with two exterior plus neighbours.
    spins = list(product((-1, 1), repeat=4))
    edges = ((0, 1), (1, 2), (2, 3), (3, 0))
    weights = {v: 2**(sum(v[i] == v[j] for i, j in edges) + 2*v.count(1))
               for v in spins}
    normalizer = sum(weights.values())
    S = sum(F(sum(weights[v]*v[i]*v[j] for v in spins), normalizer)**2
            for i, j in product(range(4), repeat=2))
    first = sum(F(sum(weights[v]*v[i] for v in spins), normalizer)**2
                for i in range(4))
    moments = [F(0)]*12
    for v, tau in product(spins, repeat=2):
        overlap = sum(v[i]*tau[i] for i in range(4))
        weight = F(weights[v]*weights[tau], normalizer**2)
        for degree in range(len(moments)):
            moments[degree] += weight*overlap**degree
    assert moments[1] == first and first**2 < S
    for n in range(1, 6):
        lower_even = factorial(2*n) // (2**n*factorial(n))
        upper_even = (2*n+1)*lower_even
        assert moments[2*n+1]**2 <= (lower_even*upper_even)**2 * S**(2*n+1)
    print("Exact four-site plus tile: linear term and odd powers 3 through 11 passed")


def verify():
    earlier = Path(__file__).resolve().parents[2] / "critical_slab_pressure_20261118"
    planar = run_path(str(earlier / "verify_amplitude_bounds.py"))
    _, q = planar["spin_constant"]()
    sqrt_two = upper_sqrt(F(2))
    # Repeat the lower Riemann sum of the removed circular segment from (14).
    n, grid = 256, 10**6
    total = sum(
        max(0, isqrt(isqrt(4 * n*n * grid**4 // (i*i + j*j))) - grid)
        for i in range(n+1, 2*n+1) for j in range(1, 2*n+1)
    )
    cap_lower = F(2*total, n*n*grid)
    assert cap_lower == F(4832140629, 16384000000)
    S_upper = 2*q*q*sqrt_two*(F(8, 3) + F(8*22, 105*7) - 2*cap_lower/35)

    # c_j=(1/4)_j/j! decreases from one. Sum c_j*2^-j/(j+3/4).
    series = F(0)
    coefficient = F(1)
    terms = 24
    for j in range(terms):
        series += coefficient / (2**j * (j + F(3, 4)))
        coefficient *= (j + F(1, 4)) / (j+1)
    tail = coefficient / (2**(terms-1) * (terms + F(3, 4)))
    T_upper = F(8, 7)*sqrt_two*q*(series+tail)
    length_power = F(4, 25)  # side L raised to 7/4
    w = length_power * upper_sqrt(S_upper)
    assert 0 < w < 1
    mgf = upper_sqrt((1+w)/(1-w)) - w + length_power*T_upper
    log_upper = planar["log_bounds"](mgf)[1]
    seventh = 2 * log_upper**7 / length_power**8
    endpoint = F(258, 100)
    assert T_upper < F(162, 100)
    assert seventh < endpoint**7
    print("cap lower =", cap_lower)
    print("T < 1.620; S <", float(S_upper), "(display only)")
    print("floor(10^9*(endpoint^7 / certified_upper^7 - 1)) =",
          (10**9*(endpoint**7/seventh-1)) // 1)
    print("PASS: A_iso < 2.580")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    verify_finite_tile()
    verify()
