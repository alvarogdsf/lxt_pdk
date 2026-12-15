
from functools import partial

import gdsfactory as gf
import numpy as np
from gdsfactory.routing import route_quad
from gdsfactory.typings import (
    AngleInDegrees,
    ComponentSpec,
    CrossSectionSpec,
    Float2,
    Ints,
    LayerSpec,
    LayerSpecs,
    Size,
)

from lxt_pdk.ltoi300._builders.edge_couplers import (
    build_cband_ltoi300_edge_coupler as _build_cband_ltoi300_edge_coupler,
)
from lxt_pdk.ltoi300._builders.edge_couplers import (
    build_oband_ltoi300_edge_coupler as _build_oband_ltoi300_edge_coupler,
)
from lxt_pdk.ltoi300._builders.grating_couplers import (
    build_gc_focusing_1550 as _build_gc_focusing_1550,
)
from lxt_pdk.ltoi300._builders.mmis import (
    build_mmi1x2_cband as _build_mmi1x2_cband,
)
from lxt_pdk.ltoi300._builders.mmis import (
    build_mmi1x2_oband as _build_mmi1x2_oband,
)
from lxt_pdk.ltoi300._builders.mmis import (
    build_mmi2x2_cband as _build_mmi2x2_cband,
)
from lxt_pdk.ltoi300._builders.mmis import (
    build_mmi2x2_oband as _build_mmi2x2_oband,
)
from lxt_pdk.ltoi300._builders.mzms import (
    build_terminated_mzm_cband as _build_terminated_mzm_cband,
)
from lxt_pdk.ltoi300._builders.mzms import (
    build_terminated_mzm_oband as _build_terminated_mzm_oband,
)
from lxt_pdk.ltoi300._builders.mzms import (
    build_unterminated_mzm_cband as _build_unterminated_mzm_cband,
)
from lxt_pdk.ltoi300._builders.mzms import (
    build_unterminated_mzm_oband as _build_unterminated_mzm_oband,
)
from lxt_pdk.ltoi300._builders.phase_modulators import (
    build_terminated_eo_phase_shifter_cband as _build_terminated_eo_phase_shifter_cband,
)
from lxt_pdk.ltoi300._builders.phase_modulators import (
    build_terminated_eo_phase_shifter_oband as _build_terminated_eo_phase_shifter_oband,
)
from lxt_pdk.ltoi300._builders.phase_modulators import (
    build_unterminated_eo_phase_shifter_cband as _build_unterminated_eo_phase_shifter_cband,
)
from lxt_pdk.ltoi300._builders.phase_modulators import (
    build_unterminated_eo_phase_shifter_oband as _build_unterminated_eo_phase_shifter_oband,
)
from lxt_pdk.ltoi300._builders.straights import (
    build_straight_rwg700 as _build_straight_rwg700,
)
from lxt_pdk.ltoi300._builders.straights import (
    build_straight_rwg900 as _build_straight_rwg900,
)
from lxt_pdk.ltoi300._builders.straights import (
    build_straight_rwg2500 as _build_straight_rwg2500,
)
from lxt_pdk.ltoi300._utils.bends import (
    L_turn_bend as _L_turn_bend,
)
from lxt_pdk.ltoi300._utils.bends import (
    S_bend_vert as _S_bend_vert,
)
from lxt_pdk.ltoi300._utils.chip_floorplan import chip_frame  # noqa: F401
from lxt_pdk.ltoi300._utils.optical_resonators import ring_resonator as _ring_resonator
from lxt_pdk.ltoi300._utils.spline import (  # noqa: F401
    bend_S_spline,
    bend_S_spline_varying_width,
)
from lxt_pdk.ltoi300.tech import LAYER, gs, gsg, xs_rwg700, xs_rwg900, xs_uni_cpw

############################################
############# O-band cells #################
############################################

################
# Straights
################


@gf.cell(tags=["cells"])
def straight_rwg700_oband(length: float = 10.0, **kwargs) -> gf.Component:
    """Returns a standard straight 700 nm-wide single-mode waveguide for O-band propagation.
    Args:
        length: straight length (um).
    """
    return _build_straight_rwg700(
        length=length,
        **kwargs,
    )


@gf.cell(tags=["cells"])
def straight_rwg2500(length: float = 10.0, **kwargs) -> gf.Component:
    """Returns a straight 2500 nm-wide multi-mode waveguide.
    Args:
        length: straight length (um).
    """
    return _build_straight_rwg2500(
        length=length,
        **kwargs,
    )


##########################
# Edge couplers
##########################


@gf.cell(tags=["cells"])
def edge_coupler_oband(
    input_ext: float = 10.0,
    total_taper_length: float = 160.0,
    upper_taper_length: float = 80.0,
) -> gf.Component:
    """Returns an O-band edge coupler for LTOI300.

    Args:
        input_ext: extension length at the taper tip.
        total_taper_length: total length of the taper.
        upper_taper_length: length of the ridge section taper.
    """
    return _build_oband_ltoi300_edge_coupler(
        input_ext=input_ext,
        total_taper_length=total_taper_length,
        upper_taper_length=upper_taper_length,
    )


@gf.cell(tags=["cells"])
def edge_coupler_cband(
    input_ext: float = 10.0,
    total_taper_length: float = 160.0,
    upper_taper_length: float = 80.0,
) -> gf.Component:
    """Returns a C-band edge coupler for LTOI300.

    Args:
        input_ext: extension length at the taper tip.
        total_taper_length: total length of the taper.
        upper_taper_length: length of the ridge section taper.
    """
    return _build_cband_ltoi300_edge_coupler(
        input_ext=input_ext,
        total_taper_length=total_taper_length,
        upper_taper_length=upper_taper_length,
    )


##########################
# 1x2 and 2x2 O-band MMIs
##########################


@gf.cell(tags=["cells"])
def mmi1x2_oband(**kwargs) -> gf.Component:
    r"""Returns a standard 1x2 MMI optimized for low insertion loss on a 300/120 stack in the O-band (at 1310 nm).

    Use with default parameters for standard designs: `mmi = mmi1x2_oband()`. Parameters can be overridden at the user's risk.

    Args:
        width_mmi: Width of the MMI region in micrometers
        length_mmi: Length of the MMI region in micrometers
        width_taper: Width of the taper at the MMI interface in micrometers
        length_taper: Length of the input/output tapers in micrometers
        port_separation: Center-to-center separation between output ports in micrometers
        cross_section: Cross-section specification for the waveguides
        **kwargs: Additional keyword arguments passed to gdsfactory mmi1x2

    Note:
        Default values for all parameters are defined in ltoi300._builders.mmis.build_mmi1x2_oband
    """
    return _build_mmi1x2_oband(**kwargs)


@gf.cell(tags=["cells"])
def mmi2x2_oband(**kwargs) -> gf.Component:
    r"""Returns a standard 2x2 MMI optimized for 50% splitting on a 300/120 stack in the O-band (at 1310 nm).

    Use with default parameters for standard designs: `mmi = mmi2x2_oband()`. Parameters can be overridden at the user's risk.

    Args:
        width_mmi: Width of the MMI region in micrometers
        length_mmi: Length of the MMI region in micrometers
        width_taper: Width of the taper at the MMI interface in micrometers
        length_taper: Length of the input/output tapers in micrometers
        port_separation: Center-to-center separation between output ports in micrometers
        cross_section: Cross-section specification for the waveguides
        **kwargs: Additional keyword arguments passed to gdsfactory mmi2x2

    Note:
        Default values for all parameters are defined in ltoi300._builders.mmis.build_mmi2x2_oband
    """
    return _build_mmi2x2_oband(**kwargs)


################
# Modulators
################


@gf.cell(tags=["cells"])
def terminated_mzm_1x2mmi_oband(
    modulation_length: float = 5000.0,
    rf_gap: float = 5.5,
    rf_central_conductor_width: float = 20.0,
    gsg_pitch: float = 100.0,
    length_imbalance: float = 100.0,
    bias_tuning_section_length: float = 700.0,
):
    """Returns a terminated MZM with 1x2 MMI splitter with effective index matching
    for O-band operation.

    Args:
        modulation_length: length of the EO modulation section.
        rf_gap: gap between the RF ground planes and the RF central conductor.
        rf_central_conductor_width: width of the RF central conductor.
        gsg_pitch: pitch of the GSGs contact pads.
        length_imbalance: length difference between the MZ branches for spectral bias tuning. If 0, MZ is balanced.
        bias_tuning_section_length: length of the heater bias tuning section. If 0, the heater is disabled.
    """

    mmi_cell = mmi1x2_oband()  # use public cell
    cpw_pad_params = {
        "pitch": gsg_pitch,
    }
    cpw_params = {
        "rf_gap": rf_gap,
        "rf_central_conductor_width": rf_central_conductor_width,
    }
    optical_waveguide_params = {
        "length_imbalance": length_imbalance,
        "heater_section_length": bias_tuning_section_length,
    }
    heater_params = {
        "length": bias_tuning_section_length,
    }

    return _build_terminated_mzm_oband(
        mmi_cell=mmi_cell,
        modulation_length=modulation_length,
        cpw_params=cpw_params,
        cpw_pad_params=cpw_pad_params,
        optical_waveguide_params=optical_waveguide_params,
        heater_params=heater_params,
    )


@gf.cell(tags=["cells"])
def unterminated_mzm_1x2mmi_oband(
    modulation_length: float = 5000.0,
    rf_gap: float = 5.5,
    rf_central_conductor_width: float = 20.0,
    gsg_pitch: float = 100.0,
    length_imbalance: float = 100.0,
    bias_tuning_section_length: float = 700.0,
):
    """Returns a unterminated MZM with 1x2 MMI splitter with effective index matching
    for O-band operation.

    Args:
        modulation_length: length of the EO modulation section.
        rf_gap: gap between the RF ground planes and the RF central conductor.
        rf_central_conductor_width: width of the RF central conductor.
        gsg_pitch: pitch of the GSGs contact pads.
        length_imbalance: length difference between the MZ branches for spectral bias tuning. If 0, MZ is balanced.
        bias_tuning_section_length: length of the heater bias tuning section. If 0, the heater is disabled.
    """

    cpw_params = {
        "rf_gap": rf_gap,
        "rf_central_conductor_width": rf_central_conductor_width,
    }
    cpw_pad_params = {
        "pitch": gsg_pitch,
    }
    optical_waveguide_params = {
        "length_imbalance": length_imbalance,
    }
    heater_params = {
        "length": bias_tuning_section_length,
    }
    return _build_unterminated_mzm_oband(
        mmi_cell=mmi1x2_oband(),
        modulation_length=modulation_length,
        cpw_params=cpw_params,
        cpw_pad_params=cpw_pad_params,
        optical_waveguide_params=optical_waveguide_params,
        heater_params=heater_params,
    )


@gf.cell(tags=["cells"])
def terminated_mzm_2x2mmi_oband(
    modulation_length: float = 5000.0,
    rf_gap: float = 5.5,
    rf_central_conductor_width: float = 20.0,
    gsg_pitch: float = 100.0,
    length_imbalance: float = 100.0,
    bias_tuning_section_length: float = 700.0,
) -> gf.Component:
    """Returns a terminated MZM with 2x2 MMI splitter with effective index matching
    for O-band operation.

    Args:
        modulation_length: length of the EO modulation section.
        rf_gap: gap between the RF ground planes and the RF central conductor.
        rf_central_conductor_width: width of the RF central conductor.
        gsg_pitch: pitch of the GSGs contact pads.
        length_imbalance: length difference between the MZ branches for spectral bias tuning. If 0, MZ is balanced.
        bias_tuning_section_length: length of the heater bias tuning section. If 0, the heater is disabled.
    """

    cpw_params = {
        "rf_gap": rf_gap,
        "rf_central_conductor_width": rf_central_conductor_width,
    }
    cpw_pad_params = {
        "pitch": gsg_pitch,
    }
    optical_waveguide_params = {
        "length_imbalance": length_imbalance,
    }
    heater_params = {
        "length": bias_tuning_section_length,
    }
    return _build_terminated_mzm_oband(
        mmi_cell=mmi2x2_oband(),
        modulation_length=modulation_length,
        cpw_params=cpw_params,
        cpw_pad_params=cpw_pad_params,
        optical_waveguide_params=optical_waveguide_params,
        heater_params=heater_params,
    )


@gf.cell(tags=["cells"])
def unterminated_mzm_2x2mmi_oband(
    modulation_length: float = 5000.0,
    rf_gap: float = 5.5,
    rf_central_conductor_width: float = 20.0,
    gsg_pitch: float = 100.0,
    length_imbalance: float = 100.0,
    bias_tuning_section_length: float = 700.0,
) -> gf.Component:
    """Returns an unterminated MZM with 2x2 MMI splitter with effective index matching
    for O-band operation.

    Args:
        modulation_length: length of the EO modulation section.
        rf_gap: gap between the RF ground planes and the RF central conductor.
        rf_central_conductor_width: width of the RF central conductor.
        gsg_pitch: pitch of the GSGs contact pads.
        length_imbalance: length difference between the MZ branches for spectral bias tuning. If 0, MZ is balanced.
        bias_tuning_section_length: length of the heater bias tuning section. If 0, the heater is disabled.
    """

    cpw_params = {
        "rf_gap": rf_gap,
        "rf_central_conductor_width": rf_central_conductor_width,
    }
    cpw_pad_params = {
        "pitch": gsg_pitch,
    }
    optical_waveguide_params = {
        "length_imbalance": length_imbalance,
    }
    heater_params = {
        "length": bias_tuning_section_length,
    }

    return _build_unterminated_mzm_oband(
        mmi_cell=mmi2x2_oband(),
        modulation_length=modulation_length,
        cpw_params=cpw_params,
        cpw_pad_params=cpw_pad_params,
        optical_waveguide_params=optical_waveguide_params,
        heater_params=heater_params,
    )


@gf.cell
def unterminated_eo_phase_shifter_oband(
    modulation_length: float = 5000.0,
    rf_gap: float = 5.5,
    rf_central_conductor_width: float = 20.0,
    gsg_pitch: float = 100.0,
) -> gf.Component:
    """Returns an unterminated EO phase shifter for O-band operation.

    Optical waveguide routed through the gap of a CPW transmission line with GSG bonding
    pads at both ends.

    Args:
        modulation_length: length of the EO modulation section (µm).
        rf_gap: gap between the RF ground planes and the RF central conductor (µm).
        rf_central_conductor_width: width of the RF central conductor (µm).
        gsg_pitch: pitch of the GSG contact pads (µm).
    """
    cpw_params = {
        "rf_gap": rf_gap,
        "rf_central_conductor_width": rf_central_conductor_width,
    }
    cpw_pad_params = {
        "pitch": gsg_pitch,
    }
    return _build_unterminated_eo_phase_shifter_oband(
        modulation_length=modulation_length,
        cpw_params=cpw_params,
        cpw_pad_params=cpw_pad_params,
    )


@gf.cell
def terminated_eo_phase_shifter_oband(
    modulation_length: float = 5000.0,
    rf_gap: float = 5.5,
    rf_central_conductor_width: float = 20.0,
    gsg_pitch: float = 100.0,
) -> gf.Component:
    """Returns a terminated EO phase shifter for O-band operation.

    One end of the CPW carries a GSG bonding pad; the other end carries a
    matched RF termination (double-layer resistive wire).

    Args:
        modulation_length: length of the EO modulation section (µm).
        rf_gap: gap between the RF ground planes and the RF central conductor (µm).
        rf_central_conductor_width: width of the RF central conductor (µm).
        gsg_pitch: pitch of the GSG contact pads (µm).
    """
    cpw_params = {
        "rf_gap": rf_gap,
        "rf_central_conductor_width": rf_central_conductor_width,
    }
    cpw_pad_params = {
        "pitch": gsg_pitch,
    }
    return _build_terminated_eo_phase_shifter_oband(
        modulation_length=modulation_length,
        cpw_params=cpw_params,
        cpw_pad_params=cpw_pad_params,
    )


#####################
# Optical Resonators
#####################


@gf.cell(tags=["cells"])
def ring_resonator_single_mode_point_coupler_oband(
    ring_radius: float = 200.0,
    ring_width: float = 0.7,
    gap: float = 1.05,
    bus_length: float | None = None,
) -> gf.Component:
    """Returns a ring resonator with an evanescent point coupler for O-band operation.
    The gap is set to 1.05 um to ensure critical coupling.
    Note: the critical coupling condition is loss-specific and
    a different gap may be required for other loss conditions."""
    return _ring_resonator(
        gap=gap,
        ring_radius=ring_radius,
        bus_length=bus_length,
        bus_xs=xs_rwg700(),
        ring_xs=xs_rwg700(width=ring_width),
    )


@gf.cell(tags=["cells"])
def ring_resonator_multimode_point_coupler_oband(
    ring_radius: float = 200.0,
    ring_width: float = 1.5,
    gap: float = 0.75,
    bus_length: float | None = None,
) -> gf.Component:
    """Returns a multimode ring resonator with an evanescent point coupler for O-band operation.
    The gap is set to 0.75 um to ensure critical coupling.
    Note: the critical coupling condition is loss-specific and
    a different gap may be required for other loss conditions."""
    return _ring_resonator(
        gap=gap,
        ring_radius=ring_radius,
        bus_length=bus_length,
        bus_xs=xs_rwg700(),
        ring_xs=xs_rwg700(width=ring_width),
    )


############################################
############# C-band cells #################
############################################


################
# Straights
################


@gf.cell(tags=["cells"])
def straight_rwg900_cband(length: float = 10.0, **kwargs) -> gf.Component:
    """Standard straight single-mode waveguide for C-band propagation."""
    return _build_straight_rwg900(
        length=length,
        **kwargs,
    )


##########
# Bends
##########


#########################
# 1x2 and 2x2 C-band MMIs
#########################


@gf.cell(tags=["cells"])
def mmi1x2_cband(**kwargs) -> gf.Component:
    r"""Returns a standard 1x2 MMI optimized for low insertion loss on a 300/120 stack in the C-band (at 1550 nm).

    Use with default parameters for standard designs: `mmi = mmi1x2_cband()`. Parameters can be overridden at the user's risk.

    Args:
        width_mmi: Width of the MMI region in micrometers
        length_mmi: Length of the MMI region in micrometers
        width_taper: Width of the taper at the MMI interface in micrometers
        length_taper: Length of the input/output tapers in micrometers
        port_separation: Center-to-center separation between output ports in micrometers
        cross_section: Cross-section specification for the waveguides
        **kwargs: Additional keyword arguments passed to gdsfactory mmi1x2

    Note:
        Default values for all parameters are defined in ltoi300._builders.mmis.build_mmi1x2_cband
    """
    return _build_mmi1x2_cband(**kwargs)


@gf.cell(tags=["cells"])
def mmi2x2_cband(**kwargs) -> gf.Component:
    r"""Returns a standard 2x2 MMI optimized for 50% splitting on a 300/120 stack in the C-band (at 1550 nm).

    Use with default parameters for standard designs: `mmi = mmi2x2_cband()`. Parameters can be overridden at the user's risk.

    Args:
        width_mmi: Width of the MMI region in micrometers
        length_mmi: Length of the MMI region in micrometers
        width_taper: Width of the taper at the MMI interface in micrometers
        length_taper: Length of the input/output tapers in micrometers
        port_separation: Center-to-center separation between output ports in micrometers
        cross_section: Cross-section specification for the waveguides
        **kwargs: Additional keyword arguments passed to gdsfactory mmi2x2

    Note:
        Default values for all parameters are defined in ltoi300._builders.mmis.build_mmi2x2_cband
    """
    return _build_mmi2x2_cband(**kwargs)


###############
# Modulators
###############


@gf.cell(tags=["cells"])
def terminated_mzm_1x2mmi_cband(
    modulation_length: float = 5000.0,
    rf_gap: float = 5.5,
    rf_central_conductor_width: float = 16.0,
    gsg_pitch: float = 100.0,
    length_imbalance: float = 100.0,
    bias_tuning_section_length: float = 700.0,
):
    """Returns a terminated MZM with 1x2 MMI splitter with effective index matching
    for C-band operation.

    Args:
        modulation_length: length of the EO modulation section.
        rf_gap: gap between the RF ground planes and the RF central conductor.
        rf_central_conductor_width: width of the RF central conductor.
        gsg_pitch: pitch of the GSGs contact pads.
        length_imbalance: length difference between the MZ branches for spectral bias tuning. If 0, MZ is balanced.
        bias_tuning_section_length: length of the heater bias tuning section. If 0, the heater is disabled.
    """

    cpw_pad_params = {
        "pitch": gsg_pitch,
    }
    cpw_params = {
        "rf_gap": rf_gap,
        "rf_central_conductor_width": rf_central_conductor_width,
    }
    optical_waveguide_params = {
        "length_imbalance": length_imbalance,
    }
    heater_params = {
        "length": bias_tuning_section_length,
    }
    return _build_terminated_mzm_cband(
        mmi_cell=mmi1x2_cband(),
        modulation_length=modulation_length,
        cpw_params=cpw_params,
        cpw_pad_params=cpw_pad_params,
        optical_waveguide_params=optical_waveguide_params,
        heater_params=heater_params,
    )


@gf.cell(tags=["cells"])
def unterminated_mzm_1x2mmi_cband(
    modulation_length: float = 5000.0,
    rf_gap: float = 5.5,
    rf_central_conductor_width: float = 16.0,
    gsg_pitch: float = 100.0,
    length_imbalance: float = 100.0,
    bias_tuning_section_length: float = 700.0,
):
    """Returns a unterminated MZM with 1x2 MMI splitter with effective index matching
    for C-band operation.

    Args:
        modulation_length: length of the EO modulation section.
        rf_gap: gap between the RF ground planes and the RF central conductor.
        rf_central_conductor_width: width of the RF central conductor.
        gsg_pitch: pitch of the GSGs contact pads.
        length_imbalance: length difference between the MZ branches for spectral bias tuning. If 0, MZ is balanced.
        bias_tuning_section_length: length of the heater bias tuning section. If 0, the heater is disabled.
    """

    cpw_pad_params = {
        "pitch": gsg_pitch,
    }
    cpw_params = {
        "rf_gap": rf_gap,
        "rf_central_conductor_width": rf_central_conductor_width,
    }
    optical_waveguide_params = {
        "length_imbalance": length_imbalance,
    }
    heater_params = {
        "length": bias_tuning_section_length,
    }
    return _build_unterminated_mzm_cband(
        mmi_cell=mmi1x2_cband(),
        modulation_length=modulation_length,
        cpw_params=cpw_params,
        cpw_pad_params=cpw_pad_params,
        optical_waveguide_params=optical_waveguide_params,
        heater_params=heater_params,
    )


@gf.cell(tags=["cells"])
def terminated_mzm_2x2mmi_cband(
    modulation_length: float = 5000.0,
    rf_gap: float = 5.5,
    rf_central_conductor_width: float = 16.0,
    gsg_pitch: float = 100.0,
    length_imbalance: float = 100.0,
    bias_tuning_section_length: float = 700.0,
) -> gf.Component:
    """Returns a terminated MZM with 2x2 MMI splitter with effective index matching
    for C-band operation.

    Args:
        modulation_length: length of the EO modulation section.
        rf_gap: gap between the RF ground planes and the RF central conductor.
        rf_central_conductor_width: width of the RF central conductor.
        gsg_pitch: pitch of the GSGs contact pads.
        length_imbalance: length difference between the MZ branches for spectral bias tuning. If 0, MZ is balanced.
        bias_tuning_section_length: length of the heater bias tuning section. If 0, the heater is disabled.
    """

    cpw_pad_params = {
        "pitch": gsg_pitch,
    }
    cpw_params = {
        "rf_gap": rf_gap,
        "rf_central_conductor_width": rf_central_conductor_width,
    }
    optical_waveguide_params = {
        "length_imbalance": length_imbalance,
    }
    heater_params = {
        "length": bias_tuning_section_length,
    }
    return _build_terminated_mzm_cband(
        mmi_cell=mmi2x2_cband(),
        modulation_length=modulation_length,
        cpw_params=cpw_params,
        cpw_pad_params=cpw_pad_params,
        optical_waveguide_params=optical_waveguide_params,
        heater_params=heater_params,
    )


@gf.cell(tags=["cells"])
def unterminated_mzm_2x2mmi_cband(
    modulation_length: float = 5000.0,
    rf_gap: float = 5.5,
    rf_central_conductor_width: float = 16.0,
    gsg_pitch: float = 100.0,
    length_imbalance: float = 100.0,
    bias_tuning_section_length: float = 700.0,
) -> gf.Component:
    """Returns an unterminated MZM with 2x2 MMI splitter with effective index matching
    for C-band operation.

    Args:
        modulation_length: length of the EO modulation section.
        rf_gap: gap between the RF ground planes and the RF central conductor.
        rf_central_conductor_width: width of the RF central conductor.
        gsg_pitch: pitch of the GSGs contact pads.
        length_imbalance: length difference between the MZ branches for spectral bias tuning. If 0, MZ is balanced.
        bias_tuning_section_length: length of the heater bias tuning section. If 0, the heater is disabled.
    """

    cpw_pad_params = {
        "pitch": gsg_pitch,
    }
    cpw_params = {
        "rf_gap": rf_gap,
        "rf_central_conductor_width": rf_central_conductor_width,
    }
    optical_waveguide_params = {
        "length_imbalance": length_imbalance,
    }
    heater_params = {
        "length": bias_tuning_section_length,
    }
    return _build_unterminated_mzm_cband(
        mmi_cell=mmi2x2_cband(),
        modulation_length=modulation_length,
        cpw_params=cpw_params,
        cpw_pad_params=cpw_pad_params,
        optical_waveguide_params=optical_waveguide_params,
        heater_params=heater_params,
    )


@gf.cell
def unterminated_eo_phase_shifter_cband(
    modulation_length: float = 5000.0,
    rf_gap: float = 5.5,
    rf_central_conductor_width: float = 16.0,
    gsg_pitch: float = 100.0,
) -> gf.Component:
    """Returns an unterminated EO phase shifter for C-band operation.

    Optical waveguide routed through the gap of a CPW transmission line with
    GSG bonding pads at both ends.

    Args:
        modulation_length: length of the EO modulation section (µm).
        rf_gap: gap between the RF ground planes and the RF central conductor (µm).
        rf_central_conductor_width: width of the RF central conductor (µm).
        gsg_pitch: pitch of the GSG contact pads (µm).
    """
    cpw_params = {
        "rf_gap": rf_gap,
        "rf_central_conductor_width": rf_central_conductor_width,
    }
    cpw_pad_params = {
        "pitch": gsg_pitch,
    }
    return _build_unterminated_eo_phase_shifter_cband(
        modulation_length=modulation_length,
        cpw_params=cpw_params,
        cpw_pad_params=cpw_pad_params,
    )


@gf.cell
def terminated_eo_phase_shifter_cband(
    modulation_length: float = 5000.0,
    rf_gap: float = 5.5,
    rf_central_conductor_width: float = 16.0,
    gsg_pitch: float = 100.0,
) -> gf.Component:
    """Returns a terminated EO phase shifter for C-band operation.

    One end of the CPW carries a GSG bonding pad; the other end carries a
    matched RF termination (double-layer resistive wire).

    Args:
        modulation_length: length of the EO modulation section (µm).
        rf_gap: gap between the RF ground planes and the RF central conductor (µm).
        rf_central_conductor_width: width of the RF central conductor (µm).
        gsg_pitch: pitch of the GSG contact pads (µm).
    """
    cpw_params = {
        "rf_gap": rf_gap,
        "rf_central_conductor_width": rf_central_conductor_width,
    }
    cpw_pad_params = {
        "pitch": gsg_pitch,
    }
    return _build_terminated_eo_phase_shifter_cband(
        modulation_length=modulation_length,
        cpw_params=cpw_params,
        cpw_pad_params=cpw_pad_params,
    )


#####################
# Optical Resonators
#####################


@gf.cell(tags=["cells"])
def ring_resonator_single_mode_point_coupler_cband(
    ring_radius: float = 200.0,
    ring_width: float = 0.9,
    gap: float = 1.5,
    bus_length: float | None = None,
) -> gf.Component:
    """Returns a single mode ring resonator with an evanescent point coupler for C-band operation.
    The gap is set to 1.5 um to ensure critical coupling.
    Note: the critical coupling condition is loss-specific and
    a different gap may be required for other loss conditions."""
    return _ring_resonator(
        gap=gap,
        ring_radius=ring_radius,
        bus_length=bus_length,
        bus_xs=xs_rwg900(),
        ring_xs=xs_rwg900(width=ring_width),
    )


@gf.cell(tags=["cells"])
def ring_resonator_multimode_point_coupler_cband(
    ring_radius: float = 200.0,
    ring_width: float = 1.5,
    gap: float = 1.2,
    bus_length: float | None = None,
) -> gf.Component:
    """Returns a multimode ring resonator with an evanescent point coupler for C-band operation.
    The gap is set to 1.2 um to ensure critical coupling.
    Note: the critical coupling condition is loss-specific and
    a different gap may be required for other loss conditions."""
    return _ring_resonator(
        gap=gap,
        ring_radius=ring_radius,
        bus_length=bus_length,
        bus_xs=xs_rwg900(),
        ring_xs=xs_rwg900(width=ring_width),
    )


################
# Pads
################


@gf.cell(tags=["die"])
def pad(
    size: Size = (90, 90),
    layer: LayerSpec = LAYER.M2,
    port_orientation: AngleInDegrees | None = 0,
    port_orientations: Ints | None = (180, 90, 0, -90),
) -> gf.Component:
    """Returns a rectangular DC landing pad.

    Args:
        size: x, y size.
        layer: landing metal, ``M2`` (top, default) or ``M1``.
        port_orientation: in degrees for the center port.
        port_orientations: list of port_orientations to add. None does not add ports.
    """
    return gf.c.pad(
        size=size,
        port_orientation=port_orientation,
        port_orientations=port_orientations,
        layer=layer,
        bbox_layers=None,
        bbox_offsets=None,
        port_inclusion=0,
        port_type="pad",
    )


@gf.cell(tags=["die"])
def pad_gs(length: float = 100, layer: LayerSpec = LAYER.M2):
    """Returns a ground-signal (GS) landing pad.

    Args:
        length: length of the GS transmission line, in um.
        layer: landing metal, ``M2`` (top, default) or ``M1``.
    """
    return gf.c.straight(cross_section=gs(layer=layer), length=length)


@gf.cell(tags=["die"])
def pad_gsg(length: float = 100, layer: LayerSpec = LAYER.M2):
    """Returns a ground-signal-ground (GSG) landing pad.

    Args:
        length: length of the GSG transmission line, in um.
        layer: landing metal, ``M2`` (top, default) or ``M1``.
    """
    return gf.c.straight(cross_section=gsg(layer=layer), length=length)


################
# RF metal routing (top metal, named cells for the schematic)
################


@gf.cell(tags=["metal-routing"])
def straight_metal(
    length: float = 10.0,
    cross_section: CrossSectionSpec = "gsg",
    width: float | None = None,
) -> gf.Component:
    """Straight RF metal line carrying the whole GS/GSG cross-section."""
    return gf.c.straight(
        length=length, cross_section=cross_section, width=width, npoints=2
    )


@gf.cell(tags=["metal-routing"])
def bend_metal(
    radius: float = 400.0,
    angle: float = 90.0,
    cross_section: CrossSectionSpec = "gsg",
    width: float | None = None,
) -> gf.Component:
    """Circular RF metal bend carrying every cross-section section."""
    return gf.c.bend_circular(
        radius=radius,
        angle=angle,
        cross_section=cross_section,
        width=width,
        allow_min_radius_violation=True,
    )


@gf.cell(tags=["metal-routing"])
def bend_s_metal(
    size: tuple[float, float] = (11.0, 1.8),
    cross_section: CrossSectionSpec = "gsg",
    width: float | None = None,
) -> gf.Component:
    """S-bend RF metal line carrying every cross-section section."""
    return gf.c.bend_s(
        size=size,
        cross_section=cross_section,
        width=width,
        allow_min_radius_violation=True,
    )


@gf.cell(tags=["metal-routing"])
def wire_corner_sections(
    cross_section: CrossSectionSpec = "gsg",
) -> gf.Component:
    """90 degree mitered metal corner replicating every cross-section section."""
    return gf.c.wire_corner_sections(cross_section=cross_section)


@gf.cell(tags=["die"])
def pad_array(
    columns: int = 6,
    rows: int = 1,
    column_pitch: float = 150.0,
    row_pitch: float = 150.0,
    port_orientation: AngleInDegrees = 0,
    layer: LayerSpec = LAYER.M2,
) -> gf.Component:
    """Returns an array of DC landing pads on the top metal."""
    return gf.c.pad_array(
        columns=columns,
        rows=rows,
        column_pitch=column_pitch,
        row_pitch=row_pitch,
        port_orientation=port_orientation,
        layer=layer,
    )


################
# Vias (M1 - M2 stack)
################


@gf.cell(tags=["vias"])
def via_stack(
    size: float = 5.0,
    enclosure: float = 1.0,
) -> gf.Component:
    """M1-M2 via with landing pads on both metals (proposal dimensions)."""
    c = gf.Component()
    c.add_ref(
        gf.c.rectangle(
            size=(size + 2 * enclosure, size + 2 * enclosure),
            layer=LAYER.M1,
            centered=True,
        )
    )
    c.add_ref(
        gf.c.rectangle(
            size=(size, size),
            layer=LAYER.VIA_M1_M2,
            centered=True,
        )
    )
    c.add_ref(
        gf.c.rectangle(
            size=(size + 2 * enclosure, size + 2 * enclosure),
            layer=LAYER.M2,
            centered=True,
        )
    )
    c.add_port(
        "e1",
        center=(0, 0),
        width=size,
        orientation=180,
        layer=LAYER.M1,
        port_type="electrical",
    )
    c.add_port(
        "e2",
        center=(0, 0),
        width=size,
        orientation=0,
        layer=LAYER.M2,
        port_type="electrical",
    )
    return c


@gf.cell(tags=["metal-routing"])
def taper_metal(
    width1: float = 10.0,
    width2: float = 10.0,
    length: float = 50.0,
) -> gf.Component:
    """Linear width taper on the top metal (M2) for DC/electrical routing."""
    c = gf.Component()
    c.add_polygon(
        [
            (0, -width1 / 2),
            (length, -width2 / 2),
            (length, width2 / 2),
            (0, width1 / 2),
        ],
        layer=LAYER.M2,
    )
    c.add_port(
        "e1",
        center=(0, 0),
        width=width1,
        orientation=180,
        layer=LAYER.M2,
        port_type="electrical",
    )
    c.add_port(
        "e2",
        center=(length, 0),
        width=width2,
        orientation=0,
        layer=LAYER.M2,
        port_type="electrical",
    )
    return c


@gf.cell(tags=["metal-routing"])
def taper_rf(
    width1: float = 74.42,
    gap1: float = 25.58,
    ground1: float = 150.0,
    width2: float = 100.0,
    gap2: float = 50.0,
    ground2: float = 100.0,
    length: float = 100.0,
) -> gf.Component:
    """GSG (G, S, G) taper on M2 between the component pad and the GSG route.

    route_bundle inserts it for the width mismatch; all three conductors are
    drawn so the ground traces stay connected across the union.
    """
    c = gf.Component()
    off1 = 0.5 * (width1 + ground1) + gap1
    off2 = 0.5 * (width2 + ground2) + gap2
    for sign in (1.0, -1.0):
        c.add_polygon(
            [
                (0.0, sign * (off1 - ground1 / 2)),
                (0.0, sign * (off1 + ground1 / 2)),
                (length, sign * (off2 + ground2 / 2)),
                (length, sign * (off2 - ground2 / 2)),
            ],
            layer=LAYER.M2,
        )
    c.add_polygon(
        [
            (0.0, -width1 / 2),
            (length, -width2 / 2),
            (length, width2 / 2),
            (0.0, width1 / 2),
        ],
        layer=LAYER.M2,
    )
    c.add_port(
        "e1",
        center=(0, 0),
        width=width1,
        orientation=180,
        layer=LAYER.RF_PORT,
        port_type="electrical",
    )
    c.add_port(
        "e2",
        center=(length, 0),
        width=width2,
        orientation=0,
        layer=LAYER.RF_PORT,
        port_type="electrical",
    )
    return c


################
# Generic building blocks (same set as LNOI400)
################


@gf.cell(tags=["cells"])
def straight(
    length: float = 10.0,
    cross_section: CrossSectionSpec = "xs_rwg900",
    **kwargs,
) -> gf.Component:
    """Straight waveguide (default C-band)."""
    return gf.components.straight(length=length, cross_section=cross_section, **kwargs)


@gf.cell(tags=["cells"])
def bend_euler(
    radius: float | None = None,
    angle: float = 90.0,
    p: float = 0.5,
    width: float | None = None,
    cross_section: CrossSectionSpec = "xs_rwg900",
    allow_min_radius_violation: bool = False,
    with_arc_floorplan: bool = True,
) -> gf.Component:
    """Euler bend (default C-band)."""
    return gf.components.bend_euler(
        radius=radius,
        angle=angle,
        p=p,
        width=width,
        cross_section=cross_section,
        allow_min_radius_violation=allow_min_radius_violation,
        with_arc_floorplan=with_arc_floorplan,
    )


@gf.cell(tags=["cells"])
def bend_s(
    size: tuple[float, float] = (11.0, 1.8),
    npoints: int = 99,
    cross_section: CrossSectionSpec = "xs_rwg900",
    allow_min_radius_violation: bool = True,
    width: float | None = None,
) -> gf.Component:
    """S-bend (default C-band)."""
    return gf.components.bend_s(
        size=size,
        npoints=npoints,
        cross_section=cross_section,
        allow_min_radius_violation=allow_min_radius_violation,
        width=width,
    )


@gf.cell(tags=["cells"])
def L_turn_bend(
    radius: float = 80.0,
    p: float = 1.0,
    with_arc_floorplan: bool = True,
    cross_section: CrossSectionSpec = "xs_rwg900",
    **kwargs,
) -> gf.Component:
    """90 degree Euler L-turn bend."""
    return _L_turn_bend(
        radius=radius,
        p=p,
        with_arc_floorplan=with_arc_floorplan,
        cross_section=cross_section,
        **kwargs,
    )


@gf.cell(tags=["cells"])
def S_bend_vert(
    v_offset: float = 25.0,
    h_extent: float = 100.0,
    dx_straight: float = 5.0,
    cross_section: CrossSectionSpec = "xs_rwg900",
) -> gf.Component:
    """Spline bend that bridges a vertical offset."""
    return _S_bend_vert(
        v_offset=v_offset,
        h_extent=h_extent,
        dx_straight=dx_straight,
        cross_section=cross_section,
    )


@gf.cell(tags=["cells"])
def U_bend_racetrack(
    v_offset: float = 90.0,
    p: float = 1.0,
    with_arc_floorplan: bool = True,
    cross_section: CrossSectionSpec = "xs_rwg900",
    **kwargs,
) -> gf.Component:
    """180 degree U-bend for racetrack resonators."""
    radius = 0.5 * v_offset
    npoints = int(np.round(600 * radius / 90.0))
    return gf.components.bend_euler(
        radius=radius,
        angle=180.0,
        p=p,
        with_arc_floorplan=with_arc_floorplan,
        npoints=npoints,
        cross_section=cross_section,
        allow_min_radius_violation=True,
        **kwargs,
    )


@gf.cell(tags=["text"])
def text_rectangular(
    text: str = "abc",
    size: float = 3,
    justify: str = "left",
    layer: LayerSpec | None = "LT_RIDGE",
    layers: LayerSpecs | None = None,
) -> gf.Component:
    """Manhattan text."""
    return gf.c.text_rectangular(
        text=text,
        size=size,
        justify=justify,
        position=(0.0, 0.0),
        layer=layer,
        layers=layers,
    )


################
# Optical structures, tapers and heater (same set as LNOI400)
################


@gf.cell(tags=["cells"])
def directional_coupler_balanced(
    io_wg_sep: float = 30.6,
    sbend_length: float = 58.0,
    central_straight_length: float = 16.92,
    coupl_wg_sep: float = 0.8,
    coup_wg_width: float = 0.8,
    cross_section_io: CrossSectionSpec = "xs_rwg900",
) -> gf.Component:
    """50-50 directional coupler (default parameters give ~50/50 at 1550 nm)."""
    s0 = gf.Section(
        width=coup_wg_width,
        offset=0,
        layer="LT_RIDGE",
        name="RIDGE",
        port_names=("o1", "o2"),
    )
    s1 = gf.Section(width=10.0, offset=0, layer="LT_SLAB", name="SLAB", simplify=0.03)
    cross_section_coupling = gf.CrossSection(sections=[s0, s1])
    cross_section_io = gf.get_cross_section(cross_section_io)

    s_height = (io_wg_sep - coupl_wg_sep - coup_wg_width) / 2
    settings_s_bend = {
        "size": (sbend_length, s_height),
        "cross_section1": cross_section_coupling,
        "cross_section2": cross_section_io,
        "npoints": 201,
    }
    dc = gf.Component()
    c_tr = dc << bend_S_spline_varying_width(**settings_s_bend)
    c_tr.dmove(
        c_tr.ports["o1"].dcenter,
        (central_straight_length / 2, 0.5 * (coupl_wg_sep + coup_wg_width)),
    )
    c_br = dc << bend_S_spline_varying_width(**settings_s_bend)
    c_br.dmirror_y()
    c_br.dmove(
        c_br.ports["o1"].dcenter,
        (central_straight_length / 2, -0.5 * (coupl_wg_sep + coup_wg_width)),
    )
    straight_center_up = dc << gf.components.straight(
        length=central_straight_length, cross_section=cross_section_coupling
    )
    straight_center_up.connect("o2", c_tr.ports["o1"])
    straight_center_down = dc << gf.components.straight(
        length=central_straight_length, cross_section=cross_section_coupling
    )
    straight_center_down.connect("o2", c_br.ports["o1"])
    c_tl = dc << bend_S_spline_varying_width(**settings_s_bend)
    c_tl.dmirror_x()
    c_tl.dmove(c_tl.ports["o1"].dcenter, straight_center_up.ports["o1"].dcenter)
    c_bl = dc << bend_S_spline_varying_width(**settings_s_bend)
    c_bl.dmirror_x()
    c_bl.dmirror_y()
    c_bl.dmove(c_bl.ports["o1"].dcenter, straight_center_down.ports["o1"].dcenter)

    for name, port in (
        ("o1", c_bl.ports["o2"]),
        ("o2", c_tl.ports["o2"]),
        ("o3", c_tr.ports["o2"]),
        ("o4", c_br.ports["o2"]),
    ):
        dc.add_port(name=name, port=port)
    return dc


@gf.cell(tags=["cells"])
def double_linear_inverse_taper(
    cross_section_start: CrossSectionSpec = "xs_swg350",
    cross_section_end: CrossSectionSpec = "xs_rwg700",
    lower_taper_length: float = 120.0,
    lower_taper_end_width: float = 2.05,
    upper_taper_start_width: float = 0.35,
    upper_taper_length: float = 240.0,
    slab_removal_width: float = 20.0,
    input_ext: float = 0.0,
) -> gf.Component:
    """Inverse taper from a strip waveguide at the facet to a rib waveguide."""
    lower_taper_start_width = gf.get_cross_section(cross_section_start).width
    upper_taper_end_width = gf.get_cross_section(cross_section_end).width

    xs_taper_lower_end = gf.CrossSection(
        sections=[
            gf.Section(
                width=lower_taper_start_width
                + (lower_taper_end_width - lower_taper_start_width)
                * (1 + upper_taper_length / lower_taper_length),
                offset=0,
                layer="LT_SLAB",
                name="SLAB",
                port_names=("o1", "o2"),
            )
        ]
    )
    xs_taper_upper_start = gf.CrossSection(
        sections=[
            gf.Section(
                width=upper_taper_start_width,
                offset=0,
                layer=LAYER.LT_RIDGE,
                name="RIDGE",
                port_names=("o1", "o2"),
            )
        ]
    )
    xs_taper_upper_end = gf.CrossSection(
        sections=[
            gf.Section(
                width=upper_taper_end_width,
                offset=0,
                layer=LAYER.LT_RIDGE,
                name="RIDGE",
                port_names=("o1", "o2"),
            )
        ]
    )

    taper_lower = gf.components.taper_cross_section(
        cross_section1=cross_section_start,
        cross_section2=xs_taper_lower_end,
        length=lower_taper_length + upper_taper_length,
        linear=True,
    )
    taper_upper = gf.components.taper_cross_section(
        cross_section1=xs_taper_upper_start,
        cross_section2=xs_taper_upper_end,
        length=upper_taper_length,
        linear=True,
    )
    if input_ext:
        straight_ext = gf.components.straight(
            cross_section=cross_section_start,
            length=input_ext,
        )

    double_taper = gf.Component()
    sref = None
    if input_ext:
        sref = double_taper << straight_ext
        sref.dmovex(-input_ext)
    ltref = double_taper << taper_lower
    utref = double_taper << taper_upper
    utref.dmovex(lower_taper_length)

    double_taper.add_port(
        port=sref.ports["o1"] if input_ext else ltref.ports["o1"]
    )
    double_taper.add_port(port=utref.ports["o2"])

    if slab_removal_width:
        bn = gf.components.rectangle(
            size=(
                double_taper.ports["o2"].dcenter[0]
                - double_taper.ports["o1"].dcenter[0],
                slab_removal_width,
            ),
            centered=True,
            layer=LAYER.SLAB_NEGATIVE,
        )
        bnref = double_taper << bn
        bnref.dmovex(origin=bnref.dxmin, destination=-input_ext)
    double_taper.flatten()
    return double_taper


@gf.cell(tags=["cells"])
def double_linear_inverse_taper_mirror(
    cross_section_start: CrossSectionSpec = "xs_swg350",
    cross_section_end: CrossSectionSpec = "xs_rwg700",
    lower_taper_length: float = 120.0,
    lower_taper_end_width: float = 2.05,
    upper_taper_start_width: float = 0.35,
    upper_taper_length: float = 240.0,
    slab_removal_width: float = 20.0,
    input_ext: float = 10.0,
) -> gf.Component:
    """Mirrored double linear inverse taper (narrow end on the right)."""
    c = double_linear_inverse_taper(
        cross_section_start=cross_section_start,
        cross_section_end=cross_section_end,
        lower_taper_length=lower_taper_length,
        lower_taper_end_width=lower_taper_end_width,
        upper_taper_start_width=upper_taper_start_width,
        upper_taper_length=upper_taper_length,
        slab_removal_width=slab_removal_width,
        input_ext=input_ext,
    )
    return gf.functions.mirror(c)


@gf.cell(tags=["cells"])
def heater_resistor(
    path: gf.path.Path | None = None,
    width: float = 0.9,
    offset: float = 0.0,
) -> gf.Component:
    """Resistive heater wire (thermo-optic phase shifter)."""
    if not path:
        path = gf.path.straight(length=150.0)
    xs = gf.get_cross_section("xs_ht_wire", width=width, offset=offset)
    return path.extrude(xs)


@gf.cell(tags=["cells"])
def heater_straight_single(
    length: float = 150.0,
    width: float = 0.9,
    offset: float = 0.0,
    port_contact_width_ratio: float = 3.0,
    pad_size: tuple[float, float] = (100.0, 100.0),
    pad_pitch: float | None = None,
    pad_vert_offset: float = 10.0,
) -> gf.Component:
    """Straight resistive heater terminated by wide pads for probing/bonding."""
    if pad_vert_offset <= 0:
        raise ValueError("pad_vert_offset must be positive.")
    if port_contact_width_ratio <= 0:
        raise ValueError("port_contact_width_ratio must be positive.")
    if not pad_pitch:
        pad_pitch = length

    c = gf.Component()
    bondpads = gf.components.pad_array(
        pad=gf.components.pad,
        size=pad_size,
        column_pitch=pad_pitch,
        row_pitch=pad_pitch,
        columns=2,
        port_orientation=-90.0,
        layer=LAYER.M2,
    )
    bps = c << bondpads
    ht = heater_resistor(path=gf.path.straight(length), width=width, offset=offset)

    for p in ht.ports:
        if p.orientation == 0.0:
            p.dcenter = (p.dcenter[0] - 0.5 * p.dwidth, p.dcenter[1] + 0.5 * width)
        if p.orientation == 180.0:
            p.dcenter = (p.dcenter[0] + 0.5 * p.dwidth, p.dcenter[1] + 0.5 * width)
        p.orientation = 90.0

    ht_ref = c << ht
    bps.dcenter = ht_ref.dcenter
    bps.dymin = ht_ref.dymax + pad_vert_offset

    port_contact_width = port_contact_width_ratio * width
    ht.ports["e1"].dx += 0.5 * (port_contact_width - width)
    ht.ports["e2"].dx -= 0.5 * (port_contact_width - width)

    routing_params = {"width2": port_contact_width, "layer": LAYER.M2}
    route_quad(c, port1=bps.ports["e11"], port2=ht.ports["e1"], **routing_params)
    route_quad(c, port1=bps.ports["e12"], port2=ht.ports["e2"], **routing_params)
    c.add_port(name="ht_start", port=ht.ports["e1"])
    c.add_port(name="ht_end", port=ht.ports["e2"])
    c.add_port(name="e1", port=bps.ports["e11"])
    c.add_port(name="e2", port=bps.ports["e12"])
    return c


@gf.cell(tags=["cells"])
def CPW_pad_linear(
    start_width: float = 80.0,
    length_straight: float = 10.0,
    length_tapered: float = 190.0,
    cross_section: CrossSectionSpec = "xs_uni_cpw",
) -> gf.Component:
    """RF access line for high-frequency GSG probes. The probe pad maintains a
    fixed gap/central conductor ratio across its length, to achieve a good

    @tags lnoi400-gsg

    Args:
        start_width: 80.0.
        length_straight: 10.0.
        length_tapered: 190.0.
        cross_section: "xs_uni_cpw".
    impedance matching."""

    xs_cpw = (
        gf.get_cross_section(cross_section, ground_planes_width=250.0)
        if isinstance(cross_section, str)
        else gf.get_cross_section(cross_section)
    )

    # Extract the CPW cross sectional parameters

    sections = xs_cpw.sections
    signal_section = [s for s in sections if s.name == "signal"][0]
    ground_section = [s for s in sections if s.name == "ground_top"][0]
    end_width = signal_section.width
    ground_planes_width = ground_section.width
    end_gap = ground_section.offset - 0.5 * (end_width + ground_planes_width)
    aspect_ratio = end_width / (end_width + 2 * end_gap)

    # Pad elements generation

    pad = gf.Component()

    start_gap = 0.5 * (aspect_ratio ** (-1) - 1) * start_width

    central_conductor_shape = [
        (0.0, start_width / 2.0),
        (length_straight, start_width / 2.0),
        (length_straight + length_tapered, end_width / 2.0),
        (length_straight + length_tapered, -end_width / 2.0),
        (length_straight, -start_width / 2.0),
        (0.0, -start_width / 2.0),
    ]

    ground_plane_shape = [
        (0.0, start_width / 2.0 + start_gap),
        (length_straight, start_width / 2.0 + start_gap),
        (length_straight + length_tapered, end_width / 2.0 + end_gap),
        (
            length_straight + length_tapered,
            end_width / 2.0 + end_gap + ground_planes_width,
        ),
        (0.0, end_width / 2.0 + end_gap + ground_planes_width),
    ]

    bottom_ground_shape = [(p[0], -p[1]) for p in ground_plane_shape]

    pad.add_polygon(central_conductor_shape, layer=LAYER.M1)
    pad.add_polygon(ground_plane_shape, layer=LAYER.M1)
    pad.add_polygon(bottom_ground_shape, layer=LAYER.M1)

    # Ports definition

    pad.add_port(
        name="e1",
        center=(length_straight, 0.0),
        width=start_width,
        orientation=180.0,
        port_type="electrical",
        layer=LAYER.M1,
    )

    pad.add_port(
        name="e2",
        center=(length_straight + length_tapered, 0.0),
        width=end_width,
        orientation=0.0,
        port_type="electrical",
        layer=LAYER.M1,
    )

    # GSG ports at the wide (e1) end
    gnd_inner = start_width / 2.0 + start_gap
    gnd_outer = end_width / 2.0 + end_gap + ground_planes_width
    dbu = 0.001
    gnd_width = round((gnd_outer - gnd_inner) / (2 * dbu)) * (2 * dbu)
    gnd_center_y = (gnd_inner + gnd_outer) / 2.0

    pad.add_port(
        name="S",
        center=(length_straight, 0.0),
        width=start_width,
        orientation=180.0,
        port_type="electrical",
        layer=LAYER.M1,
    )
    pad.add_port(
        name="G_top",
        center=(length_straight, gnd_center_y),
        width=gnd_width,
        orientation=180.0,
        port_type="electrical",
        layer=LAYER.M1,
    )
    pad.add_port(
        name="G_bot",
        center=(length_straight, -gnd_center_y),
        width=gnd_width,
        orientation=180.0,
        port_type="electrical",
        layer=LAYER.M1,
    )

    return pad


####################


@gf.cell(tags=["cells"])
def uni_cpw_straight(
    length: float = 1000.0,
    cross_section: CrossSectionSpec = "xs_uni_cpw",
    signal_width: float = 10.0,
    gap_width: float = 4.0,
    ground_planes_width: float = 250.0,
    bondpad: ComponentSpec = "CPW_pad_linear",
) -> gf.Component:
    """A CPW transmission line for microwaves, with a uniform cross section.

    @tags lnoi400-gsg

    Args:
        length: 1000.0.
        cross_section: "xs_uni_cpw".
        signal_width: 10.0.
        gap_width: 4.0.
        ground_planes_width: 250.0.
        bondpad: "CPW_pad_linear".
    """

    cpw_xs = gf.get_cross_section(
        cross_section,
        central_conductor_width=signal_width,
        gap=gap_width,
        ground_planes_width=ground_planes_width,
    )
    cpw = gf.Component()
    bp = gf.get_component(bondpad, cross_section=cpw_xs)

    tl = cpw << gf.components.straight(length=length, cross_section=cpw_xs)
    bp1 = cpw << bp
    bp2 = cpw << bp

    bp1.connect("e2", tl.ports["e1"])
    bp2.dmirror()
    bp2.connect("e2", tl.ports["e2"])

    cpw.add_ports(tl.ports)
    cpw.add_port(
        name="bp1",
        port=bp1.ports["e1"],
    )
    cpw.add_port(
        name="bp2",
        port=bp2.ports["e1"],
    )
    for suffix in ("S", "G_top", "G_bot"):
        cpw.add_port(name=f"bp1_{suffix}", port=bp1.ports[suffix])
        cpw.add_port(name=f"bp2_{suffix}", port=bp2.ports[suffix])
    cpw.flatten()

    return cpw


@gf.cell(tags=["cells"])
def trail_cpw(
    length: float = 1000.0,
    signal_width: float = 21,
    gap_width: float = 4,
    th: float = 1.5,
    tl: float = 44.7,
    tw: float = 7.0,
    tt: float = 1.5,
    tc: float = 5.0,
    ground_planes_width: float = 180.0,
    rounding_radius: float = 0.5,
    bondpad: ComponentSpec = "CPW_pad_linear",
    cross_section: CrossSectionSpec = xs_uni_cpw,
) -> gf.Component:
    """A CPW transmission line with periodic T-rails on all electrodes.

    @tags lnoi400-gsg

    Args:
        length: 1000.0.
        signal_width: 21.
        gap_width: 4.
        th: 1.5.
        tl: 44.7.
        tw: 7.0.
        tt: 1.5.
        tc: 5.0.
        ground_planes_width: 180.0.
        rounding_radius: 0.5.
        bondpad: "CPW_pad_linear".
        cross_section: xs_uni_cpw.
    """

    num_cells = np.floor(length / (tl + tc))
    gap_width_corrected = gap_width + 2 * th + 2 * tt  # total gap width with T-rails

    # redefine cross section to include T-rails
    xs_cpw_trail = partial(
        cross_section,
        central_conductor_width=signal_width,
        gap=gap_width_corrected,
        ground_planes_width=ground_planes_width,
    )

    cpw = gf.Component()
    bp = gf.get_component(bondpad, cross_section=xs_cpw_trail)
    strght = cpw << gf.components.straight(length=length, cross_section=xs_cpw_trail)
    bp1 = cpw << bp
    bp2 = cpw << bp
    bp1.connect("e2", strght.ports["e1"])
    bp2.dmirror()
    bp2.connect("e2", strght.ports["e2"])
    cpw.add_ports(strght.ports)

    cpw.add_port(
        name="bp1",
        port=bp1.ports["e1"],
    )
    cpw.add_port(
        name="bp2",
        port=bp2.ports["e1"],
    )
    for suffix in ("S", "G_top", "G_bot"):
        cpw.add_port(name=f"bp1_{suffix}", port=bp1.ports[suffix])
        cpw.add_port(name=f"bp2_{suffix}", port=bp2.ports[suffix])

    # Initiate T-rail polygon element. Create a bit more to ensure round corners close to electrodes
    trailpol = gf.kdb.DPolygon(
        [
            (tl, signal_width / 2),
            (tl, signal_width / 2 - tt),
            (0, signal_width / 2 - tt),
            (0, signal_width / 2),
            (tl / 2 - tw / 2, signal_width / 2),
            (tl / 2 - tw / 2, signal_width / 2 + th),
            (0, signal_width / 2 + th),
            (0, signal_width / 2 + th + tt),
            (tl, signal_width / 2 + th + tt),
            (tl, signal_width / 2 + th),
            (tl / 2 + tw / 2, signal_width / 2 + th),
            (tl / 2 + tw / 2, signal_width / 2),
        ]
    )

    # Create T-rail component
    trailcomp = gf.Component()
    _ = trailcomp.add_polygon(trailpol, layer=cross_section().layer)

    # Apply roc to the T-rail corners
    trailround = gf.Component()
    rinner = rounding_radius * 1000  # 	The circle radius of inner corners (in nm).
    router = rounding_radius * 1000  # 	The circle radius of outer corners (in nm).
    n = 30  # 	The number of points per full circle.

    for layer, polygons in trailcomp.get_polygons().items():
        for p in polygons:
            p_round = p.round_corners(rinner, router, n)
            trailround.add_polygon(p_round, layer=layer)

    # Create T-rail unit cell
    trail_uc = gf.Component()
    inc_t1 = trail_uc << trailround
    inc_t2 = trail_uc << trailround
    inc_t2.dmovey(gap_width_corrected - th)
    inc_t3 = trail_uc << trailround
    inc_t3.dmovey(-signal_width - th)
    inc_t4 = trail_uc << trailround
    inc_t4.dmovey(-signal_width - gap_width_corrected)

    # Place T-rails symmetrically w/r to bondpads

    dl_tr = 0.5 * (length - num_cells * tl - (num_cells - 1) * tc)

    [ref.dmovex(dl_tr) for ref in (inc_t1, inc_t2, inc_t3, inc_t4)]

    # Duplicate cell
    cpw.add_ref(
        trail_uc,
        columns=num_cells,
        rows=1,
        column_pitch=tl + tc,
    )

    cpw.flatten()

    return cpw


###################


@gf.cell(tags=["die"])
def die_phix_rf(
    xsize: float = 10e3,
    ysize: float = 5e3,
    nfibers: int = 16,
    npads: int | None = 57,
    npads_rf: int = 6,
    fiber_pitch: float = 127.0,
    pad_pitch: float = 150.0,
    pad_pitch_gsg: float = 720.0,
    edge_coupler: ComponentSpec | None = partial(
        double_linear_inverse_taper_mirror, input_ext=30.0
    ),
    grating_coupler: ComponentSpec | None = None,
    cross_section: CrossSectionSpec = "xs_rwg900",
    pad: ComponentSpec = "pad",
    pad_gsg: ComponentSpec = "pad_gsg",
    edge_to_pad_distance: float = 200.0,
    edge_coupler_keepout: float = 1200.0,
    pad_port_name_top: str = "e4",
    pad_port_name_bot: str = "e2",
    layer_fiducial: LayerSpec = "LT_RIDGE",
    layer_ruler: LayerSpec = "LT_RIDGE",
    ruler_yoffset: float = 0,
    ruler_xoffset: float = 0,
    fiber_coupler_xoffset: float = 5.0,
    with_right_fiber_coupler: bool = True,
    with_left_fiber_coupler: bool = False,
    text_offset: Float2 = (-40, 20),
    text: ComponentSpec | None = "text_rectangular",
    xoffset_dc_pads: float = -100,
    xoffset_rf_pads: float = 50.0,
    exclusion_zone_width: float = 50.0,
) -> gf.Component:
    """Die with east west edge couplers and RF pads on north and south.

    @tags lnoi400-chip-edge

    The physical chip edge is the outside of CHIP_EXCLUSION_ZONE (6/1),
    not CHIP_CONTOUR (6/0). The default facet overhang is 5 um regardless
    of the coupler's straight tip length. This PHIX ADK assumes polishing,
    so its default mirrored coupler uses 30 um of straight tip. There are
    57 DC pads on each of the north and south sides.

    Args:
        xsize: Nominal die x size in um, subject to chip_frame size snapping.
        ysize: Nominal die y size in um, subject to chip_frame size snapping.
        nfibers: number of fibers.
        npads: Number of DC pads per north/south side, default 57. Pass None
            to compute from xsize, edge_coupler_keepout, and pad_pitch.
        npads_rf: number of RF pads.
        fiber_pitch: of the edge couplers in um.
        pad_pitch: pitch between pads.
        pad_pitch_gsg: pitch between gsg pads.
        edge_coupler: edge coupler component.
        grating_coupler: grating coupler component.
        cross_section: waveguide cross_section.
        pad: pad component.
        pad_gsg: gsg pad component.
        edge_to_pad_distance: distance from edge to first pad.
        edge_coupler_keepout: keepout zone (in um) on each side of the die for the edge coupler / fiducials / routing margins. Used to compute npads.
        pad_port_name_top: name of the pad port name at the top facing south.
        pad_port_name_bot: name of the pad port name at the bottom facing north.
        layer_fiducial: layer for fiducials.
        layer_ruler: layer for ruler.
        ruler_yoffset: y offset for ruler.
        ruler_xoffset: x offset for ruler.
        fiber_coupler_xoffset: Outward facet offset from layer 6/1, in um.
            Keep at 5 for the standard singulation geometry, including polishing.
        with_right_fiber_coupler: if True adds right fiber coupler.
        with_left_fiber_coupler: if True adds left fiber coupler.
        text_offset: offset for the text label.
        text: text component.
        xoffset_dc_pads: x offset for dc pads.
        xoffset_rf_pads: RF pad x offset from the left chip contour, in um.
        exclusion_zone_width: Border between layer 6/0 and physical edge 6/1,
            in um. Pads retain their offsets relative to layer 6/0.
    """
    if npads is None:
        npads = max(0, min(int((xsize - 2 * edge_coupler_keepout) / pad_pitch) - 1, 60))
    pad_side_distance = (
        xsize / 2
        - npads * pad_pitch / 2
        + edge_to_pad_distance
        - pad_pitch / 2
        + xoffset_dc_pads
    )
    d = chip_frame(size=(xsize, ysize), exclusion_zone_width=exclusion_zone_width)
    # The frame bbox includes the border; preserve pad offsets from layer 6/0.
    pad_side_distance += exclusion_zone_width
    edge_to_pad_distance += exclusion_zone_width
    xoffset_rf_pads += exclusion_zone_width
    return gf.c.die_frame_phix_rf(
        die_frame=d,
        nfibers=nfibers,
        npads=npads,
        npads_rf=npads_rf,
        fiber_pitch=fiber_pitch,
        pad_pitch=pad_pitch,
        pad_pitch_gsg=pad_pitch_gsg,
        edge_coupler=edge_coupler,
        grating_coupler=grating_coupler,
        cross_section=cross_section,
        pad=pad,
        pad_gsg=pad_gsg,
        edge_to_pad_distance=edge_to_pad_distance,
        pad_port_name_top=pad_port_name_top,
        pad_port_name_bot=pad_port_name_bot,
        layer_ruler=layer_ruler,
        layer_fiducial=layer_fiducial,
        ruler_yoffset=ruler_yoffset,
        ruler_xoffset=ruler_xoffset,
        fiber_coupler_xoffset=fiber_coupler_xoffset,
        with_right_fiber_coupler=with_right_fiber_coupler,
        with_left_fiber_coupler=with_left_fiber_coupler,
        text_offset=text_offset,
        text=text,
        pad_side_distance=pad_side_distance,
        xoffset_rf_pads=xoffset_rf_pads,
    )


################


###################
# Grating Couplers
###################


@gf.cell(tags=["cells"])
def gc_focusing_1550(
    sleeve_width: float = 4.5,
    cross_section: CrossSectionSpec = "xs_rwg900",
    waveguide_length: float = 10.0,
) -> gf.Component:
    """Focusing grating coupler for 1550 nm (C-band), TE polarization.

    @tags ltoi300-gc

    NOTE: geometry inherited from LNOI400; to be reviewed for the LTOI300
    process.
    """
    return _build_gc_focusing_1550(
        sleeve_width=sleeve_width,
        cross_section=cross_section,
        waveguide_length=waveguide_length,
    )


@gf.cell(tags=["cells"])
def ring_single(
    gap: float = 0.2,
    radius: float | None = None,
    length_x: float = 4.0,
    length_y: float = 0.6,
    cross_section: CrossSectionSpec = "xs_rwg900",
    **kwargs,
) -> gf.Component:
    """Single ring resonator with a bus waveguide."""
    return gf.components.ring_single(
        gap=gap,
        radius=radius,
        length_x=length_x,
        length_y=length_y,
        cross_section=cross_section,
        coupler_ring=gf.components.coupler_ring,
        **kwargs,
    )
