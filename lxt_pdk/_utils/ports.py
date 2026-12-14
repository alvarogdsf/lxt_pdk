"""Helpers to place RF ports on the abstract RF layer.

Every technology defines an abstract ``RF_PORT`` layer (100/0). RF components
keep their metal geometry but expose their RF ports on ``RF_PORT`` so the RF
router can connect them to the GS/GSG routing cross-sections.
"""

from __future__ import annotations

from typing import Any

RF_PORT = (100, 0)

# Port names considered RF (signal) in the RF components.
RF_PORT_NAMES = ("e1", "e2")


def add_rf_port(component: Any, name: str, port: Any) -> None:
    """Add ``name`` on the abstract RF layer, keeping the port geometry."""
    component.add_port(
        name=name,
        center=port.dcenter,
        width=port.width,
        orientation=port.orientation,
        layer=RF_PORT,
        port_type=port.port_type,
    )
