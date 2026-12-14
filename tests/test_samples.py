"""Build checks for the PDK sample cells."""

from __future__ import annotations

from lxt_pdk.ltoi300 import PDK
from lxt_pdk.ltoi300.samples.sample_lxt_chip import sample_lxt_chip


def test_sample_lxt_chip_builds() -> None:
    """The LTOI300 sample test chip builds and exposes its edge ports."""
    PDK.activate()
    component = sample_lxt_chip()

    bbox = component.bbox()
    assert bbox.width() == 10_000
    assert bbox.height() == 5_000

    names = {p.name for p in component.ports}
    assert {"rf0", "rf1", "dc0", "dc1"} <= names
    assert {"o_align_top_in", "o_align_bot_out", "o_mzm_in", "o_mzm_out"} <= names
    assert any(name.startswith("o_ring") for name in names)

    # All optical ports are on the left edge.
    for port in component.ports:
        if port.name.startswith("o_"):
            assert port.dcenter[0] == 0, f"{port.name} not on the left edge"
