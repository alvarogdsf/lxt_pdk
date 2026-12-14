"""LXT PDK test chip: 10 x 10 mm.

Layout intent:

- all optical inputs/outputs on the **left** edge (edge couplers),
- RF (GSG) on the **right** edge,
- DC on the **top** edge,
- one MZM and several ring resonators of different radii.

Run from the project folder::

    uv run python -m mylxt.test_chip
"""

from __future__ import annotations

import gdsfactory as gf

import lxt_pdk.ltoi300 as ltoi300
from lxt_pdk.ltoi300.tech import LAYER

DIE_WIDTH = 10_000.0
DIE_HEIGHT = 10_000.0
RING_RADII = (50.0, 80.0, 120.0, 160.0)


def _place_port(instance, port_name: str, x: float, y: float) -> None:
    """Move an instance so that ``port_name`` lands on (x, y)."""
    port = instance.ports[port_name]
    instance.dmove((x - port.dcenter[0], y - port.dcenter[1]))


@gf.cell
def lxt_test_chip(
    die_width: float = DIE_WIDTH,
    die_height: float = DIE_HEIGHT,
    ring_radii: tuple[float, ...] = RING_RADII,
) -> gf.Component:
    """Return the 10 x 10 mm LXT test chip."""
    ltoi300.PDK.activate()
    strategies = ltoi300.PDK.routing_strategies

    c = gf.Component("lxt_test_chip")
    c.add_polygon(
        [(0, 0), (die_width, 0), (die_width, die_height), (0, die_height)],
        layer=LAYER.CHIP_CONTOUR,
    )

    optical_ports: list[tuple[str, object]] = []

    # ------------------------------------------------------------------
    # Optical: alignment loops at the ends + ring resonators (horizontal bus,
    # stacked in a column). All fiber outputs on the left edge at a continuous
    # 127 um standard fiber-array pitch; the routing goes around each ring.
    # ------------------------------------------------------------------
    fiber_pitch = 127.0
    y_top = die_height - 400.0
    n_fibers = 2 + 2 * len(ring_radii) + 2
    fiber_y = [y_top - i * fiber_pitch for i in range(n_fibers)]

    def _coupler(index: int):
        ec = c << gf.get_component("edge_coupler_cband")
        _place_port(ec, "o1", 0.0, fiber_y[index])
        return ec

    def _loop(index_in: int, index_out: int, tag: str) -> None:
        ec_in = _coupler(index_in)
        ec_out = _coupler(index_out)
        strategies["route_bundle_rwg900"](
            component=c, ports1=[ec_in.ports["o2"]], ports2=[ec_out.ports["o2"]]
        )
        optical_ports.append((f"o_{tag}_in", ec_in.ports["o1"]))
        optical_ports.append((f"o_{tag}_out", ec_out.ports["o1"]))

    _loop(0, 1, "align_top")

    for index, radius in enumerate(ring_radii):
        i = 2 + 2 * index
        ec_in = _coupler(i)
        ec_out = _coupler(i + 1)

        ring = c << gf.get_component(
            "ring_resonator_single_mode_point_coupler_cband",
            ring_radius=radius,
            bus_length=127.0,
        )
        ring.rotate(90)  # horizontal bus
        _place_port(ring, "o2", 2800.0, fiber_y[i])

        strategies["route_bundle_rwg900"](
            component=c, ports1=[ec_in.ports["o2"]], ports2=[ring.ports["o2"]]
        )
        strategies["route_bundle_rwg900"](
            component=c, ports1=[ring.ports["o1"]], ports2=[ec_out.ports["o2"]]
        )

        optical_ports.append((f"o_ring{index}_in", ec_in.ports["o1"]))
        optical_ports.append((f"o_ring{index}_out", ec_out.ports["o1"]))

    _loop(n_fibers - 2, n_fibers - 1, "align_bot")

    # ------------------------------------------------------------------
    # MZM: optical to the left, RF (GSG) to the right
    # ------------------------------------------------------------------
    mzm = c << gf.get_component(
        "unterminated_mzm_1x2mmi_cband", modulation_length=3000.0
    )
    mzm.dmove((2600.0, 1500.0))

    ec_mzm_in = c << gf.get_component("edge_coupler_cband")
    _place_port(ec_mzm_in, "o1", 0.0, 1500.0)
    strategies["route_bundle_rwg900"](
        component=c, ports1=[ec_mzm_in.ports["o2"]], ports2=[mzm.ports["o1"]]
    )
    optical_ports.append(("o_mzm_in", ec_mzm_in.ports["o1"]))

    ec_mzm_out = c << gf.get_component("edge_coupler_cband")
    _place_port(ec_mzm_out, "o1", 0.0, 1500.0 - 127.0)
    strategies["route_bundle_rwg900"](
        component=c, ports1=[mzm.ports["o2"]], ports2=[ec_mzm_out.ports["o2"]]
    )
    optical_ports.append(("o_mzm_out", ec_mzm_out.ports["o1"]))

    # RF: GSG pads on the right edge, connected to both MZM RF ports.
    for index, (port_name, pad_y) in enumerate(zip(("e1", "e2"), (3200.0, 2600.0))):
        pad = c << gf.get_component("pad_gsg", length=400.0)
        _place_port(pad, "e2", die_width, pad_y)
        strategies["route_bundle_gsg"](
            component=c, ports1=[mzm.ports[port_name]], ports2=[pad.ports["e1"]]
        )
        c.add_port(f"rf{index}", port=pad.ports["e2"])

    # ------------------------------------------------------------------
    # DC: pads on the top edge directly above the MZM DC ports (e3/e4)
    # ------------------------------------------------------------------
    for index, mzm_port in enumerate(("e3", "e4")):
        port = mzm.ports[mzm_port]
        # Snap the pad to a 150 um probe grid.
        x = round(port.dcenter[0] / 150.0) * 150.0
        pad = c << gf.get_component("pad", size=(120.0, 120.0))
        _place_port(pad, "e2", x, die_height)
        strategies["route_bundle_metal"](
            component=c,
            ports1=[pad.ports["e4"]],
            ports2=[port],
        )
        c.add_port(f"dc{index}", port=pad.ports["e2"])

    # chip optical ports
    for name, port in optical_ports:
        c.add_port(name, port=port)

    return c


if __name__ == "__main__":
    component = lxt_test_chip()
    component.write_gds("build/test_chip.gds")
    print(f"wrote build/test_chip.gds ({component.name})")
