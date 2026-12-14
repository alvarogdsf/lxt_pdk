"""Analytic CPW / GSG impedance helpers.

Used to check that the GS/GSG routing cross-sections keep a target impedance
along the line. These are conformal-mapping estimates (zero metal thickness,
quasi-TEM); they are for design guidance, not sign-off. Real values must be
confirmed with LXT and/or EM simulation.
"""

from __future__ import annotations

import numpy as np
from scipy.special import ellipk

# Effective permittivity used for the top-metal CPW over the SiO2 cladding
# (proposal; to be confirmed with LXT).
DEFAULT_EPS_EFF = 2.45
DEFAULT_TARGET_IMPEDANCE = 50.0


def cpw_impedance(
    signal_width: float,
    gap: float,
    eps_eff: float = DEFAULT_EPS_EFF,
    ground_width: float | None = None,
) -> float:
    """Return the characteristic impedance (ohm) of a coplanar waveguide.

    Args:
        signal_width: center conductor width (um).
        gap: slot gap between signal and ground (um).
        eps_eff: effective relative permittivity of the stack.
        ground_width: finite ground-plane width (um). When given, applies the
            standard finite-ground correction; otherwise grounds are treated as
            infinite.
    """
    a = signal_width / 2.0
    b = a + gap
    k = a / b
    m = k * k
    ratio = ellipk(1.0 - m) / ellipk(m)
    z0 = 30.0 * np.pi / np.sqrt(eps_eff) * ratio

    if ground_width is not None:
        c = a + gap + ground_width
        k3 = a / c
        k3p = b / c
        m3 = k3 * k3
        m3p = k3p * k3p
        ratio3 = (ellipk(m3) / ellipk(1.0 - m3)) * (ellipk(1.0 - m3p) / ellipk(m3p))
        denominator = 1.0 + ratio3
        z0 = z0 / denominator
    return float(z0)


def gsg_gap_for_impedance(
    signal_width: float,
    target: float = DEFAULT_TARGET_IMPEDANCE,
    eps_eff: float = DEFAULT_EPS_EFF,
    ground_width: float | None = None,
) -> float:
    """Return the gap (um) that achieves ``target`` impedance for a width."""
    from scipy.optimize import brentq

    def f(gap: float) -> float:
        return cpw_impedance(signal_width, gap, eps_eff, ground_width) - target

    return float(brentq(f, 0.1, 10.0 * signal_width))


if __name__ == "__main__":
    print("signal_width  gap   ground  Z0 (ohm)")
    for width, gap, gw in [
        (100.0, 50.0, None),
        (100.0, 50.0, 100.0),
        (20.0, 12.0, 20.0),
        (10.0, 7.0, 10.0),
    ]:
        z = cpw_impedance(width, gap, ground_width=gw)
        print(f"{width:>12}  {gap:>4}  {str(gw):>6}  {z:6.1f}")
    print(
        "gap for 50 ohm at 100 um signal:",
        round(gsg_gap_for_impedance(100.0), 2),
    )
