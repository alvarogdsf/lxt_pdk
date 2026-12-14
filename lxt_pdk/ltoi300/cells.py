
import gdsfactory as gf
import numpy as np
from gdsfactory.routing import route_quad
from gdsfactory.typings import (
    AngleInDegrees,
    CrossSectionSpec,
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
from lxt_pdk.ltoi300.tech import LAYER, gs, gsg, xs_rwg700, xs_rwg900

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
