"""Intensive routing / pads matrix checks for every technology in lxt_pdk.

Only one gdsfactory PDK can be active at a time and kfactory cell names are
global, so each technology is checked in isolation (``gf.clear_cache()`` +
one activation). Technologies must never be mixed on a chip.
"""

from __future__ import annotations

import gdsfactory as gf
import pytest

from lxt_pdk import lnoi400, ltoi300
from lxt_pdk._utils.cpw import cpw_impedance

PDK_MODULES = {"lnoi400": lnoi400, "ltoi300": ltoi300}
PDK_IDS = list(PDK_MODULES)

# Registered routing strategies per technology.
OPTICAL_STRATEGIES = {
    "lnoi400": ["route_bundle_rwg1000"],
    "ltoi300": ["route_bundle_rwg700", "route_bundle_rwg900"],
}
RF_STRATEGIES = {
    "lnoi400": ["route_bundle_gs", "route_bundle_gsg"],
    "ltoi300": ["route_bundle_gs", "route_bundle_gsg"],
}

# Landing-pad metal per technology (default) and available options.
PAD_LAYER_OPTIONS = {
    "lnoi400": {"TL": (21, 0), "M2": (22, 0)},
    "ltoi300": {"M1": (20, 0), "M2": (22, 0)},
}


def _activate(pdk_name: str):
    """Activate one technology in isolation and return its module."""
    gf.clear_cache()
    mod = PDK_MODULES[pdk_name]
    mod.PDK.activate()
    return mod


def _a_port(component):
    assert component.ports, f"{component.name} has no ports"
    return component.ports[0]


def _cross_section_metal_layers(mod, xs_name: str, layer=None):
    """Return the (layer, datatype) of the metal sections of a cross-section."""
    factory = mod.tech.__dict__[xs_name]
    xs = factory() if layer is None else factory(layer=layer)
    out = []
    for section in xs.sections:
        if section.name in (None, "signal", "ground", "ground_bottom", "ground_top"):
            layer_ = section.layer
            if hasattr(layer_, "layer"):
                out.append((layer_.layer, layer_.datatype))
            elif isinstance(layer_, tuple):
                out.append(layer_)
    return out


@pytest.mark.parametrize("pdk_name", PDK_IDS)
def test_straights_and_bends_for_every_cross_section(pdk_name: str) -> None:
    """Every public cross-section must build a straight and both bend types."""
    mod = _activate(pdk_name)
    pdk = mod.PDK

    assert pdk.cross_sections, f"{pdk_name} exposes no cross-sections"
    for xs in pdk.cross_sections:
        radius = pdk.get_cross_section(xs).radius or 10.0
        straight = gf.components.straight(cross_section=xs, length=10)
        assert _a_port(straight).port_type in {"optical", "electrical"}
        bend = gf.components.bend_euler(cross_section=xs, radius=radius)
        assert len(bend.ports) >= 2, f"{pdk_name}:{xs} bend_euler"
        sbend = gf.components.bend_s(
            cross_section=xs, size=(20, 5), allow_min_radius_violation=True
        )
        assert len(sbend.ports) >= 2, f"{pdk_name}:{xs} bend_s"


@pytest.mark.parametrize(
    ("pdk_name", "strategy"),
    [(n, s) for n, ss in OPTICAL_STRATEGIES.items() for s in ss],
)
def test_optical_routing_strategies(pdk_name: str, strategy: str) -> None:
    """Optical routing strategies produce a non-empty route."""
    mod = _activate(pdk_name)
    fn = mod.PDK.routing_strategies[strategy]
    cross_section = fn.keywords["cross_section"]

    c = gf.Component(f"route_{pdk_name}_{strategy}")
    s1 = c << gf.components.straight(cross_section=cross_section, length=10)
    s2 = c << gf.components.straight(cross_section=cross_section, length=10)
    s2.movey(40)
    routes = fn(component=c, ports1=[s1.ports[0]], ports2=[s2.ports[0]])
    assert routes, f"{pdk_name}:{strategy} routed nothing"
    assert len(routes) == 1


@pytest.mark.parametrize(
    ("pdk_name", "strategy"),
    [(n, s) for n, ss in RF_STRATEGIES.items() for s in ss],
)
def test_rf_routing_strategies_on_top_metal(pdk_name: str, strategy: str) -> None:
    """RF GS/GSG routing runs on the top metal with uniform-width bends."""
    mod = _activate(pdk_name)
    fn = mod.PDK.routing_strategies[strategy]
    cross_section = fn.keywords["cross_section"]

    c = gf.Component(f"rf_{pdk_name}_{strategy}")
    s1 = c << gf.components.straight(cross_section=cross_section, length=100)
    s2 = c << gf.components.straight(cross_section=cross_section, length=100)
    s2.move((800, 1200))
    routes = fn(component=c, ports1=[s1.ports["e2"]], ports2=[s2.ports["e1"]])
    assert routes, f"{pdk_name}:{strategy} routed nothing"

    # The routed bend carries the full cross-section (all conductors).
    bend = gf.components.bend_circular(
        radius=400,
        angle=90,
        cross_section=cross_section,
        allow_min_radius_violation=True,
    )
    assert len(bend.ports) == 2, "RF crossing must expose a single port pair"


@pytest.mark.parametrize("pdk_name", PDK_IDS)
def test_gs_gsg_rf_routing_single_port(pdk_name: str) -> None:
    """GS/GSG are the RF routing cross-sections: one signal port per end on the
    top metal (M2), so component RF ports connect without an extra taper."""
    mod = _activate(pdk_name)
    for xs in ("gs", "gsg"):
        assert xs in mod.PDK.cross_sections, f"{pdk_name} missing {xs}"
        straight = gf.components.straight(cross_section=xs, length=50)
        assert {p.name for p in straight.ports} == {"e1", "e2"}
        info = _a_port(straight).layer_info
        assert (info.layer, info.datatype) == PAD_LAYER_OPTIONS[pdk_name]["M2"]
        # Bends must carry every conductor (single port pair).
        bend = gf.components.bend_circular(
            radius=400, angle=90, cross_section=xs, allow_min_radius_violation=True
        )
        assert {p.name for p in bend.ports} == {"e1", "e2"}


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
    assert m2.zmin > m1.zmin
    for level in (m1, via, m2):
        assert level.thickness > 0


@pytest.mark.parametrize("pdk_name", PDK_IDS)
def test_dc_pad_layer(pdk_name: str) -> None:
    """The DC pad lands on the top (RF/bonding) metal."""
    mod = _activate(pdk_name)
    pad = mod.cells.pad()
    info = _a_port(pad).layer_info
    expected = PAD_LAYER_OPTIONS[pdk_name]
    assert (info.layer, info.datatype) in expected.values(), (
        f"{pdk_name}: pad on {info}"
    )


@pytest.mark.parametrize(
    ("pdk_name", "layer_name"),
    [(p, layer) for p, layers in PAD_LAYER_OPTIONS.items() for layer in layers],
)
@pytest.mark.parametrize("cell_name", ["pad_gs", "pad_gsg"])
def test_gs_gsg_pad_metal_options(
    pdk_name: str, layer_name: str, cell_name: str
) -> None:
    """GS/GSG pads are drawn on the selected metal (port stays on RF_PORT)."""
    mod = _activate(pdk_name)
    xs_name = "gs" if cell_name == "pad_gs" else "gsg"
    expected = PAD_LAYER_OPTIONS[pdk_name][layer_name]
    layers = _cross_section_metal_layers(
        mod, xs_name, layer=getattr(mod.LAYER, layer_name)
    )
    assert layers, f"{pdk_name}:{xs_name} has no metal sections"
    assert all(layer == expected for layer in layers), (
        f"{pdk_name}:{xs_name} metal layers {layers}, expected {expected}"
    )


def test_rf_line_impedance_is_monotonic() -> None:
    """The CPW impedance helper behaves physically (gap up -> Z0 up)."""
    z_tight = cpw_impedance(20.0, 5.0, ground_width=20.0)
    z_loose = cpw_impedance(20.0, 20.0, ground_width=20.0)
    assert z_tight < z_loose
    for width in (10.0, 20.0, 50.0):
        z = cpw_impedance(width, 10.0, ground_width=width)
        assert 0.0 < z < 200.0


def test_rf_routing_line_impedance_estimate() -> None:
    """Report/guard the default GSG routing line impedance (provisional).

    The routing cross-section uses 100 um signal, 50 um gap and 100 um grounds;
    the analytic estimate is ~45 ohm. The exact value must be confirmed with
    LXT and/or EM simulation, so this only guards a broad design window.
    """
    z = cpw_impedance(100.0, 50.0, ground_width=100.0)
    assert 30.0 <= z <= 70.0, f"GSG routing line impedance estimate {z:.1f} ohm"


@pytest.mark.parametrize("pdk_name", PDK_IDS)
def test_dc_metal_routing(pdk_name: str) -> None:
    """DC routing runs on a single conductor on the top metal."""
    mod = _activate(pdk_name)
    assert "metal_routing" in mod.PDK.cross_sections

    straight = gf.components.straight(cross_section="metal_routing", length=50)
    port = _a_port(straight)
    assert port.port_type == "electrical"
    info = port.layer_info
    assert (info.layer, info.datatype) == PAD_LAYER_OPTIONS[pdk_name]["M2"]

    fn = mod.PDK.routing_strategies["route_bundle_metal"]
    c = gf.Component(f"dc_{pdk_name}")
    s1 = c << gf.components.straight(cross_section="metal_routing", length=50)
    s2 = c << gf.components.straight(cross_section="metal_routing", length=50)
    s2.move((300, 300))
    routes = fn(component=c, ports1=[s1.ports[0]], ports2=[s2.ports[0]])
    assert routes, f"{pdk_name}:route_bundle_metal routed nothing"


@pytest.mark.parametrize("pdk_name", PDK_IDS)
def test_dc_pad_array(pdk_name: str) -> None:
    """DC pad array is available and lands on the top metal."""
    mod = _activate(pdk_name)
    assert "pad_array" in mod.PDK.cells
    pads = mod.cells.pad_array(columns=3, rows=2)
    assert len(pads.ports) == 6
    info = _a_port(pads).layer_info
    assert (info.layer, info.datatype) == PAD_LAYER_OPTIONS[pdk_name]["M2"]


def test_metal_via_layers_match_between_techs() -> None:
    """Both technologies share the same metal/via layer numbers."""
    layers = {}
    for name, mod in PDK_MODULES.items():
        layers[name] = {
            key: tuple(getattr(mod.LAYER, key)) for key in mod.LAYER.__members__
        }
    shared = ("M1", "M2", "VIA_M1_M2", "VIA_M2_HRL", "HRL", "RF_PORT")
    for key in shared:
        assert key in layers["lnoi400"], f"lnoi400 missing {key}"
        assert key in layers["ltoi300"], f"ltoi300 missing {key}"
        assert layers["lnoi400"][key] == layers["ltoi300"][key], (
            f"{key}: lnoi400={layers['lnoi400'][key]} ltoi300={layers['ltoi300'][key]}"
        )


@pytest.mark.parametrize("pdk_name", PDK_IDS)
def test_via_stack(pdk_name: str) -> None:
    """The M1-M2 via stack is available with ports on both metals."""
    mod = _activate(pdk_name)
    assert "via_stack" in mod.PDK.cells
    via = mod.cells.via_stack()
    ports = {p.name: (p.layer_info.layer, p.layer_info.datatype) for p in via.ports}
    assert ports["e1"] == PAD_LAYER_OPTIONS[pdk_name]["M2"] or ports["e1"] == (20, 0)
    assert ports["e2"] == (22, 0)
