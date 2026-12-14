"""Run the PDK sample test chip.

The design lives in the PDK as
:func:`lxt_pdk.ltoi300.samples.sample_lxt_chip.sample_lxt_chip`.

    uv run python -m mylxt.test_chip
"""

from __future__ import annotations

from lxt_pdk.ltoi300 import PDK
from lxt_pdk.ltoi300.samples.sample_lxt_chip import sample_lxt_chip

__all__ = ["sample_lxt_chip"]

if __name__ == "__main__":
    PDK.activate()
    component = sample_lxt_chip()
    component.write_gds("build/test_chip.gds")
    print(f"wrote build/test_chip.gds ({component.name})")
