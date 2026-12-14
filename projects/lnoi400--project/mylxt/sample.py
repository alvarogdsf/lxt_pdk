"""Sample LNOI400 project: optical + RF + DC routing on one layerstack.

Run from the project folder:

    uv run python -m mylxt.sample
"""

from __future__ import annotations

import gdsfactory as gf

import lxt_pdk.lnoi400 as lnoi400


def main() -> gf.Component:
    """Build a routed sample circuit on the LNOI400 layerstack."""
    lnoi400.PDK.activate()
    strategies = lnoi400.PDK.routing_strategies

    c = gf.Component("sample_lnoi400")

    # Optical routing (rib waveguide, top metal routing not involved).
    o1 = c << gf.components.straight(cross_section="xs_rwg1000", length=50)
    o2 = c << gf.components.straight(cross_section="xs_rwg1000", length=50)
    o2.move((400, 100))
    routes = strategies["route_bundle_rwg1000"](
        component=c, ports1=[o1.ports["o2"]], ports2=[o2.ports["o1"]]
    )
    print(f"optical routes: {len(routes)}")

    # RF routing (GSG on the top metal M2).
    r1 = c << gf.components.straight(cross_section="gsg", length=100)
    r2 = c << gf.components.straight(cross_section="gsg", length=100)
    r2.move((900, 700))
    routes = strategies["route_bundle_gsg"](
        component=c, ports1=[r1.ports["e2"]], ports2=[r2.ports["e1"]]
    )
    print(f"RF routes: {len(routes)}")

    # DC routing (single conductor on the top metal M2).
    d1 = c << gf.components.straight(cross_section="metal_routing", length=50)
    d2 = c << gf.components.straight(cross_section="metal_routing", length=50)
    d2.move((400, -400))
    routes = strategies["route_bundle_metal"](
        component=c, ports1=[d1.ports["e2"]], ports2=[d2.ports["e1"]]
    )
    print(f"DC routes: {len(routes)}")

    return c


if __name__ == "__main__":
    component = main()
    component.write_gds("build/sample_lnoi400.gds")
    print(f"wrote build/sample_lnoi400.gds ({component.name})")
