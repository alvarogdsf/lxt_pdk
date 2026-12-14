from functools import partial

import gdsfactory as gf
from gdsfactory import typings
from gdsfactory.cross_section import (
    CrossSection,
    Section,
    port_names_electrical,
    port_types_electrical,
)
from gdsfactory.technology import (
    LayerLevel,
    LayerMap,
    LayerStack,
    LogicalLayer,
)
from gdsfactory.typings import Layer, LayerSpec

from lxt_pdk._utils.cross_section import (
    ridge_wg as _ridge_wg,
)
from lxt_pdk._utils.cross_section import (
    slab_etch_cross_section as _slab_etch_cross_section,
)
from lxt_pdk.ltoi300.config import PATH

nm = 1e-3
ridge_thickness = 180 * nm
slab_thickness = 120 * nm
box_thickness = 7000 * nm
thickness_clad = 2000 * nm
substrate_thickness = 10_000 * nm

# Two-metal routing stack (proposal, pending LXT confirmation).
# Dimensions are provisional and intentionally not traced to any source here.
m1_thickness = 0.3  # thin lower metal (electrodes / routing)
m2_thickness = 3.0  # thick upper metal (RF / bonding)
via_height = 1.2  # inter-metal dielectric between M1 and M2
m1_zmin = slab_thickness + ridge_thickness + 0.1


class LayerMapLTOI300(LayerMap):
    """Layer map for ltoi300 technology."""

    LT_RIDGE: Layer = (2, 10)
    LT_SLAB: Layer = (3, 10)
    SLAB_NEGATIVE: Layer = (3, 11)
    LABELS: Layer = (4, 0)
    M1: Layer = (20, 0)
    M2: Layer = (22, 0)
    VIA_M1_M2: Layer = (40, 0)  # M1-M2 contact layer (VIA_M1_M2)
    RF_PORT: Layer = (100, 0)  # abstract RF routing port layer
    VIA_M2_HRL: Layer = (41, 0)  # M2-HRL contact layer (VIA_M2_HRL)
    HRL: Layer = (23, 0)
    WAFER: Layer = (990, 0)

    # AUX

    CHIP_CONTOUR: Layer = (6, 0)
    CHIP_EXCLUSION_ZONE: Layer = (6, 1)
    DOC: Layer = (201, 0)
    ERROR: Layer = (50, 1)

    # common gdsfactory layers

    LABEL_INSTANCE: Layer = (66, 0)
    DEVREC: Layer = (68, 0)
    PORT: Layer = (99, 10)
    PORTE: Layer = (99, 11)
    TE: Layer = (203, 0)
    TM: Layer = (204, 0)
    TEXT: Layer = (66, 0)


LAYER = LayerMapLTOI300


def get_layer_stack() -> LayerStack:
    """Return ltoi300 LayerStack."""

    lstack = LayerStack(
        layers=dict(
            substrate=LayerLevel(
                layer=LogicalLayer(layer=LAYER.WAFER),
                thickness=substrate_thickness,
                zmin=-substrate_thickness - box_thickness,
                material="si",
                orientation="100",
                mesh_order=101,
            ),
            box=LayerLevel(
                layer=LogicalLayer(layer=LAYER.WAFER),
                thickness=box_thickness,
                zmin=-box_thickness,
                material="sio2",
                mesh_order=100,
            ),
            slab=LayerLevel(
                layer=LogicalLayer(layer=LAYER.LT_SLAB),
                thickness=slab_thickness,
                zmin=0.0,
                sidewall_angle=20.0,
                material="lt",
                mesh_order=1,
            ),
            ridge=LayerLevel(
                layer=LogicalLayer(layer=LAYER.LT_RIDGE),
                thickness=ridge_thickness,
                zmin=slab_thickness,
                sidewall_angle=20.0,
                width_to_z=1,
                material="lt",
                mesh_order=2,
            ),
            clad=LayerLevel(
                layer=LogicalLayer(layer=LAYER.WAFER),
                zmin=0.0,
                material="sio2",
                thickness=thickness_clad,
                mesh_order=99,
            ),
            metal1=LayerLevel(
                layer=LogicalLayer(layer=LAYER.M1),
                thickness=m1_thickness,
                zmin=m1_zmin,
                material="au",
                mesh_order=6,
            ),
            via=LayerLevel(
                layer=LogicalLayer(layer=LAYER.VIA_M1_M2),
                thickness=via_height,
                zmin=m1_zmin + m1_thickness,
                material="au",
                mesh_order=7,
            ),
            metal2=LayerLevel(
                layer=LogicalLayer(layer=LAYER.M2),
                thickness=m2_thickness,
                zmin=m1_zmin + m1_thickness + via_height,
                material="au",
                mesh_order=8,
            ),
        )
    )

    return lstack


LAYER_STACK = get_layer_stack()
LAYER_VIEWS = gf.technology.LayerViews(filepath=PATH.lyp_yaml)

############################
# Cross-section functions
############################

xsection = gf.xsection


@xsection
def xs_rwg700(
    layer: LayerSpec = LAYER.LT_RIDGE,
    width: float = 0.7,
    radius: float = 60.0,
    slab_offset: float = 6.0,
) -> CrossSection:
    """Default routing rib waveguide cross section for O-band"""
    return _ridge_wg(
        width=width,
        layer=layer,
        radius=radius,
        slab_offset=slab_offset,
        slab_layer=LAYER.LT_SLAB,
    )


@xsection
def xs_rwg900(
    layer: LayerSpec = LAYER.LT_RIDGE,
    width: float = 0.9,
    radius: float = 50.0,
    slab_offset: float = 6.0,
) -> CrossSection:
    """Default routing rib waveguide cross section for C-band"""
    return _ridge_wg(
        width=width,
        layer=layer,
        radius=radius,
        slab_offset=slab_offset,
        slab_layer=LAYER.LT_SLAB,
    )


@xsection
def xs_rwg2500(
    layer: LayerSpec = LAYER.LT_RIDGE,
    width: float = 2.5,
    radius: float = 50.0,
    slab_offset: float = 6.0,
) -> CrossSection:
    """Default low-loss multimode rib waveguide cross section for O-band and C-band"""
    return _ridge_wg(
        width=width,
        layer=layer,
        radius=radius,
        slab_offset=slab_offset,
        slab_layer=LAYER.LT_SLAB,
    )


@xsection
def xs_rwg(
    layer: LayerSpec = LAYER.LT_RIDGE,
    width: float = 0.5,
    width_function: typings.WidthFunction | None = None,
    radius: float = 50.0,
    slab_offset: float = 6.0,
) -> CrossSection:
    """Rindge waveguide cross section with arbitrary width value and function"""
    return _ridge_wg(
        width=width,
        layer=layer,
        width_function=width_function,
        radius=radius,
        slab_offset=slab_offset,
        slab_layer=LAYER.LT_SLAB,
    )


@xsection
def xs_swg350(
    layer: LayerSpec = LAYER.LT_SLAB,
    width: float = 0.35,
) -> CrossSection:
    """Narrow strip waveguide in slab layer"""
    return _slab_etch_cross_section(
        width=width,
        layer=layer,
    )


@xsection
def xs_swg(
    layer: LayerSpec = LAYER.LT_SLAB,
    width: float = 0.35,
    width_function: typings.WidthFunction | None = None,
) -> CrossSection:
    """Slab etched strip waveguide cross section with arbitrary width value and function"""
    return _slab_etch_cross_section(
        width=width,
        layer=layer,
        width_function=width_function,
    )


@xsection
def xs_uni_cpw(
    central_conductor_width: float = 15.0,
    ground_planes_width: float = 50.0,
    gap: float = 5.0,
) -> CrossSection:
    """Generate cross-section of a uniform coplanar waveguide."""

    offset = 0.5 * (central_conductor_width + ground_planes_width) + gap

    g1 = gf.Section(
        width=ground_planes_width,
        offset=-offset,
        layer=LAYER.M1,
        simplify=50 * nm,
        name="ground_bottom",
    )

    g2 = gf.Section(
        width=ground_planes_width,
        offset=offset,
        layer=LAYER.M1,
        simplify=50 * nm,
        name="ground_top",
    )

    s = gf.Section(
        width=central_conductor_width,
        offset=0.0,
        layer=LAYER.M1,
        simplify=50 * nm,
        name="signal",
    )

    xs_cpw = gf.cross_section.cross_section(
        width=central_conductor_width,
        offset=0.0,
        layer=LAYER.M1,
        sections=(g1, s, g2),
        port_names=gf.cross_section.port_names_electrical,
        port_types=gf.cross_section.port_types_electrical,
    )

    return xs_cpw


@xsection
def xs_ht_wire(
    width: float = 0.9,
    offset: float = 0.0,
    ht_layer: Layer = LAYER.HRL,
) -> CrossSection:
    """Generate cross-section of a heater wire."""

    return gf.cross_section.cross_section(
        width=width,
        offset=offset,
        layer=ht_layer,
        port_names=gf.cross_section.port_names_electrical,
        port_types=gf.cross_section.port_types_electrical,
    )


@xsection
def gsg(
    trace_width: float = 100,
    layer: LayerSpec = LAYER.M2,
    gap: float = 50,
    radius: float | None = None,
    **kwargs,
) -> CrossSection:
    """Return GSG cross section for the LTOI300 process.

    Uses the M2 (top/bonding) metal by default so that generic gdsfactory
    pads (e.g. ``pad_gsg``) resolve a GSG cross section under this PDK.
    """
    width = trace_width
    sections = [
        Section(
            width=width,
            layer=layer,
            offset=0,
            port_names=port_names_electrical,
            port_types=port_types_electrical,
        ),
        Section(
            width=width,
            layer=layer,
            offset=-gap - width,
            name="ground_bottom",
            port_names=("g1", "g2"),
            port_types=port_types_electrical,
        ),
        Section(
            width=width,
            layer=layer,
            offset=+gap + width,
            name="ground_top",
            port_names=("g3", "g4"),
            port_types=port_types_electrical,
        ),
    ]
    return CrossSection(sections=tuple(sections), radius=radius or 3 * width + 2 * gap)


@xsection
def gs(
    trace_width: float = 100,
    layer: LayerSpec = LAYER.M2,
    gap: float = 50,
    radius: float | None = None,
    **kwargs,
) -> CrossSection:
    """Return GS (ground-signal) cross section for the LTOI300 process (M2)."""
    width = trace_width
    sections = [
        Section(
            width=width,
            layer=layer,
            offset=0,
            port_names=port_names_electrical,
            port_types=port_types_electrical,
        ),
        Section(
            width=width,
            layer=layer,
            offset=gap + width,
            name="ground",
            port_names=("g1", "g2"),
            port_types=port_types_electrical,
        ),
    ]
    return CrossSection(sections=tuple(sections), radius=radius or 3 * width + 2 * gap)


############################
# Routing functions
############################


route_bundle_rwg700 = partial(
    gf.routing.route_bundle,
    cross_section="xs_rwg700",
    straight="straight_rwg700_oband",
    bend=gf.components.bend_euler,
    radius=60.0,
    separation=7.5,
    start_straight_length=5.0,
    end_straight_length=5.0,
    min_straight_taper=100.0,
    on_collision="show_error",
    sbend="bend_s",
)


route_bundle_rwg900 = partial(
    gf.routing.route_bundle,
    cross_section="xs_rwg900",
    straight="straight_rwg900_cband",
    bend=gf.components.bend_euler,
    radius=50.0,
    separation=7.5,
    start_straight_length=5.0,
    end_straight_length=5.0,
    min_straight_taper=100.0,
    on_collision="show_error",
    sbend="bend_s",
)


############################
# RF routing cross-sections (top metal, single RF_PORT port)
############################


@xsection
def gsg_rf(
    trace_width: float = 100,
    layer: LayerSpec = LAYER.M2,
    gap: float = 50,
    radius: float | None = None,
    **kwargs,
) -> CrossSection:
    """GSG RF routing cross section on the top metal (M2).

    Exposes a single signal port on the abstract ``RF_PORT`` layer so that
    bends carry all three conductors with a constant width/gap (uniform
    impedance). The lower metal (M1) is only reached through vias at the
    component inputs.
    """
    width = trace_width
    sections = [
        Section(
            name="signal_port",
            width=width,
            layer=LAYER.RF_PORT,
            offset=0,
            port_names=port_names_electrical,
            port_types=port_types_electrical,
        ),
        Section(name="signal", width=width, layer=layer, offset=0),
        Section(name="ground_bottom", width=width, layer=layer, offset=-gap - width),
        Section(name="ground_top", width=width, layer=layer, offset=+gap + width),
    ]
    return CrossSection(sections=tuple(sections), radius=radius or 3 * width + 2 * gap)


@xsection
def gs_rf(
    trace_width: float = 100,
    layer: LayerSpec = LAYER.M2,
    gap: float = 50,
    radius: float | None = None,
    **kwargs,
) -> CrossSection:
    """GS RF routing cross section on the top metal (M2)."""
    width = trace_width
    sections = [
        Section(
            name="signal_port",
            width=width,
            layer=LAYER.RF_PORT,
            offset=0,
            port_names=port_names_electrical,
            port_types=port_types_electrical,
        ),
        Section(name="signal", width=width, layer=layer, offset=0),
        Section(name="ground", width=width, layer=layer, offset=gap + width),
    ]
    return CrossSection(sections=tuple(sections), radius=radius or 3 * width + 2 * gap)


route_bundle_gs = partial(
    gf.routing.route_bundle,
    cross_section="gs_rf",
    straight=gf.components.straight,
    bend=partial(gf.components.bend_circular, allow_min_radius_violation=True),
    port_type="electrical",
)

route_bundle_gsg = partial(
    gf.routing.route_bundle,
    cross_section="gsg_rf",
    straight=gf.components.straight,
    bend=partial(gf.components.bend_circular, allow_min_radius_violation=True),
    port_type="electrical",
)
