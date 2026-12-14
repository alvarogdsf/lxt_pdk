"""Intensive routing / pads matrix checks for every technology in lxt_pdk.

The same gdsfactory process can only hold one active PDK, and cell names are
global in kfactory, so each technology is checked in isolation
(``gf.clear_cache()`` + one activation). They must never be mixed in a chip.
"""

from __future__ import annotations

import gdsfactory as gf
import pytest

from lxt_pdk import lnoi400, ltoi300

PDK_MODULES = {"lnoi400": lnoi400, "ltoi300": ltoi300}
PDK_IDS = list(PDK_MODULES)

# Registered routing strategies per technology.
ROUTING_STRATEGIES = {
    "lnoi400": ["route_bundle_rwg1000"],
    "ltoi300": ["route_bundle_rwg700", "route_bundle_rwg900"],
}

# Expected pad layer per technology (the default RF/probe metal).
PAD_LAYER = {
    "lnoi400": (21, 0),  # TL
    "ltoi300": (22, 0),  # M2
}

# Landing-pad layer options per technology.
PAD_LAYER_OPTIONS = {
    "lnoi400": {"TL": (21, 0)},
    "ltoi300": {"M1": (20, 0), "M2": (22, 0)},
}


def _activate(pdk_name: str):
    """Activate one technology in isolation and return its Pdk."""
    gf.clear_cache()
    mod = PDK_MODULES[pdk_name]
    mod.PDK.activate()
    return mod


def _a_port(component):
    """Return the first port of a component (any port type)."""
    assert component.ports, f"{component.name} has no ports"
    return component.ports[0]


@pytest.mark.parametrize("pdk_name", PDK_IDS)
def test_straights_and_bends_for_every_cross_section(pdk_name: str) -> None:
    """Every public cross-section must build a straight and both bend types."""
    mod = _activate(pdk_name)
    pdk = mod.PDK

    assert pdk.cross_sections, f"{pdk_name} exposes no cross-sections"
    for xs in pdk.cross_sections:
        radius = pdk.get_cross_section(xs).radius or 10.0

        straight = gf.components.straight(cross_section=xs, length=10)
        p = _a_port(straight)
        assert p.port_type in {"optical", "electrical"}, f"{pdk_name}:{xs}"

        bend = gf.components.bend_euler(cross_section=xs, radius=radius)
        assert len(bend.ports) >= 2, f"{pdk_name}:{xs} bend_euler"

        sbend = gf.components.bend_s(
            cross_section=xs,
            size=(20, 5),
            allow_min_radius_violation=True,
        )
        assert len(sbend.ports) >= 2, f"{pdk_name}:{xs} bend_s"


@pytest.mark.parametrize(
    ("pdk_name", "strategy"),
    [(name, s) for name, strategies in ROUTING_STRATEGIES.items() for s in strategies],
)
def test_registered_routing_strategies(pdk_name: str, strategy: str) -> None:
    """Each registered routing strategy must produce a non-empty route.

    ``route_bundle`` silently returns an empty result when it cannot resolve the
    per-technology ``straight`` cell, so assert the bundle is actually routed.
    """
    mod = _activate(pdk_name)
    pdk = mod.PDK
    assert strategy in pdk.routing_strategies, f"{pdk_name} missing {strategy}"

    fn = pdk.routing_strategies[strategy]
    cross_section = fn.keywords["cross_section"]

    c = gf.Component(f"route_{pdk_name}_{strategy}")
    s1 = c << gf.components.straight(cross_section=cross_section, length=10)
    s2 = c << gf.components.straight(cross_section=cross_section, length=10)
    s2.movey(40)

    routes = fn(component=c, ports1=[s1.ports[0]], ports2=[s2.ports[0]])
    assert routes, f"{pdk_name}:{strategy} routed nothing"
    assert len(routes) == 1, f"{pdk_name}:{strategy} expected 1 route"


@pytest.mark.parametrize("pdk_name", PDK_IDS)
@pytest.mark.parametrize("cell_name", ["pad", "pad_gs", "pad_gsg"])
def test_dc_gs_gsg_pads(pdk_name: str, cell_name: str) -> None:
    """DC, GS and GSG pads exist, have ports and land on the RF metal."""
    mod = _activate(pdk_name)
    assert hasattr(mod.cells, cell_name), f"{pdk_name} has no {cell_name} cell"

    pad = getattr(mod.cells, cell_name)()
    port = _a_port(pad)
    info = port.layer_info
    assert (info.layer, info.datatype) == PAD_LAYER[pdk_name], (
        f"{pdk_name}:{cell_name} on {info}, expected {PAD_LAYER[pdk_name]}"
    )


@pytest.mark.parametrize("pdk_name", PDK_IDS)
@pytest.mark.parametrize("cell_name", ["pad_gs", "pad_gsg"])
def test_generic_gs_gsg_pads_resolve(pdk_name: str, cell_name: str) -> None:
    """Generic gdsfactory GS/GSG pads resolve against each technology."""
    _activate(pdk_name)
    pad = getattr(gf.components, cell_name)()
    port = _a_port(pad)
    info = port.layer_info
    assert (info.layer, info.datatype) == PAD_LAYER[pdk_name], (
        f"{pdk_name}:generic {cell_name} on {info}"
    )


@pytest.mark.parametrize("pdk_name", PDK_IDS)
def test_gs_gsg_ports(pdk_name: str) -> None:
    """GS/GSG cross-sections expose both signal and ground ports."""
    _activate(pdk_name)
    gs = gf.components.straight(cross_section="gs", length=50)
    assert {p.name for p in gs.ports} == {"e1", "e2", "g1", "g2"}
    gsg = gf.components.straight(cross_section="gsg", length=50)
    assert {p.name for p in gsg.ports} == {"e1", "e2", "g1", "g2", "g3", "g4"}


@pytest.mark.parametrize("pdk_name", PDK_IDS)
def test_two_metal_layerstack(pdk_name: str) -> None:
    """The layer stack models two stacked metals with vias between them."""
    mod = _activate(pdk_name)
    layers = mod.LAYER_STACK.layers
    for name in ("metal1", "via", "metal2"):
        assert name in layers, f"{pdk_name} layer stack missing {name}"

    m1, via, m2 = layers["metal1"], layers["via"], layers["metal2"]
    assert m1.zmin + m1.thickness <= via.zmin + 1e-9
    assert via.zmin + via.thickness <= m2.zmin + 1e-9
    assert m2.zmin > m1.zmin, f"{pdk_name}: M2 must sit above M1"
    for level in (m1, via, m2):
        assert level.thickness > 0


@pytest.mark.parametrize(
    ("pdk_name", "layer_name"),
    [(p, layer) for p, layers in PAD_LAYER_OPTIONS.items() for layer in layers],
)
@pytest.mark.parametrize("cell_name", ["pad", "pad_gs", "pad_gsg"])
def test_landing_pad_layer_options(
    pdk_name: str, layer_name: str, cell_name: str
) -> None:
    """Landing pads must be placeable on every available metal."""
    mod = _activate(pdk_name)
    layer = getattr(mod.LAYER, layer_name)
    pad = getattr(mod.cells, cell_name)(layer=layer)
    port = _a_port(pad)
    info = port.layer_info
    assert (info.layer, info.datatype) == PAD_LAYER_OPTIONS[pdk_name][layer_name], (
        f"{pdk_name}:{cell_name}(layer={layer_name}) on {info}"
    )
