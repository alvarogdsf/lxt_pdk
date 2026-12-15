"""Check that both technologies expose the same set of generic building blocks."""

from __future__ import annotations

import gdsfactory as gf
import pytest

from lxt_pdk import lnoi400, ltoi300

PDK_MODULES = {"lnoi400": lnoi400, "ltoi300": ltoi300}

# Cross-section based blocks that should exist in every technology.
GENERIC_BLOCKS = (
    "straight",
    "bend_euler",
    "bend_s",
    "L_turn_bend",
    "S_bend_vert",
    "U_bend_racetrack",
    "text_rectangular",
    "bend_S_spline",
    "bend_S_spline_varying_width",
    "directional_coupler_balanced",
    "double_linear_inverse_taper",
    "double_linear_inverse_taper_mirror",
    "heater_straight_single",
    "heater_resistor",
    "CPW_pad_linear",
    "uni_cpw_straight",
    "trail_cpw",
    "gc_focusing_1550",
    "die_phix_rf",
    "ring_single",
)


@pytest.mark.parametrize("pdk_name", list(PDK_MODULES))
def test_generic_blocks_present(pdk_name: str) -> None:
    """Every technology exposes the same generic block names."""
    gf.clear_cache()
    mod = PDK_MODULES[pdk_name]
    mod.PDK.activate()
    missing = [name for name in GENERIC_BLOCKS if name not in mod.PDK.cells]
    assert not missing, f"{pdk_name} missing generic blocks: {missing}"
