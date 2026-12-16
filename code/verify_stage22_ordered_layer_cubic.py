"""Check the cubic bond cumulants for independent finite Ising layers exactly."""

from functools import cache
from fractions import Fraction
from itertools import product
from math import prod


def planar_moments(edge_weights, site_fields):
    """Enumerate E[product of spins in mask] for a three-site open chain."""
    partition = 0
    numerators = [0] * 8
    for spin in product((-1, 1), repeat=3):
        weight = prod(1 + h * x for h, x in zip(site_fields, spin))
        weight *= prod(
            1 + t * spin[i] * spin[i + 1] for i, t in enumerate(edge_weights)
        )
        partition += weight
        for mask in range(8):
            numerators[mask] += weight * prod(
                x for i, x in enumerate(spin) if mask & (1 << i)
            )
    return tuple(v / partition for v in numerators)


def check(moments):
    def spin_moment(*sites):
        mask = 0
        for site in sites:
            mask ^= 1 << site
        return moments[mask]

    @cache
    def vertical_moment(bonds, period):
        masks = {}
        for site, base in bonds:
            for z in (base, base + 1):
                plane = z if period is None else z % period
                masks[plane] = masks.get(plane, 0) ^ (1 << site)
        return prod(moments[mask] for mask in masks.values())

    def vertical_cumulant(sites, heights, period=None):
        bonds = tuple(zip(sites, heights))

        def e(*indices):
            return vertical_moment(tuple(bonds[i] for i in indices), period)

        return (
            e(0, 1, 2)
            - e(0) * e(1, 2)
            - e(1) * e(0, 2)
            - e(2) * e(0, 1)
            + 2 * e(0) * e(1) * e(2)
        )

    for sites in product(range(3), repeat=3):
        i, j, k = sites
        mi, mj, mk = (spin_moment(x) for x in sites)
        gij, gik, gjk = (spin_moment(x, y) for x, y in ((i, j), (i, k), (j, k)))
        cij, cik, cjk = gij - mi * mj, gik - mi * mk, gjk - mj * mk
        means = mi * mj * mk
        li, lj, lk = mi * cjk, mj * cik, mk * cij
        tri = spin_moment(i, j, k) - means - li - lj - lk
        assert 0 <= -tri <= min(li + lj, lj + lk, lk + li)

        same = tri**2 + 2 * (means + li + lj + lk) * tri
        same += 2 * (li * lj + li * lk + lj * lk)
        double = mk * gij * tri + mk * cij * (mi * cjk + mj * cik)
        consecutive = mi * mk * cij * cjk
        assert same == vertical_cumulant(sites, (0, 0, 0))
        assert double == vertical_cumulant(sites, (0, 0, 1))
        assert consecutive == vertical_cumulant(sites, (0, 1, 2))

        lift = sum(
            vertical_cumulant(sites, (0, j, k))
            for j, k in product(range(-2, 3), repeat=2)
        )
        cycle = sum(
            vertical_cumulant(sites, (0, j, k), period=6)
            for j, k in product(range(6), repeat=2)
        )
        assert cycle == lift


if __name__ == "__main__":
    F = Fraction
    models = (
        ((F(1, 3), F(2, 7)), (F(1, 7), F(1, 4), F(2, 9))),
        ((F(2, 5), F(1, 6)), (F(0), F(1, 3), F(0))),
    )
    for edges, fields in models:
        check(planar_moments(edges, fields))
    print("Verified 162 local cumulants, 54 GHS/GKS inequalities, 54 six-cycle sums.")

