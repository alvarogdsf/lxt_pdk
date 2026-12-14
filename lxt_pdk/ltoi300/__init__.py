from functools import lru_cache

from gdsfactory.config import CONF
from gdsfactory.cross_section import get_cross_sections
from gdsfactory.get_factories import get_cells
from gdsfactory.pdk import Pdk

from lxt_pdk._utils.models import get_models
from lxt_pdk.ltoi300 import cells, config, models, tech
from lxt_pdk.ltoi300.config import PATH
from lxt_pdk.ltoi300.tech import LAYER, LAYER_STACK, LAYER_VIEWS

_models = get_models(models)
_cells = get_cells(cells)
_cross_sections = get_cross_sections(tech)

CONF.pdk = "lxt_pdk.ltoi300"

_routing_strategies = dict(
    route_bundle_rwg700=tech.route_bundle_rwg700,
    route_bundle_rwg900=tech.route_bundle_rwg900,
    route_bundle_gs=tech.route_bundle_gs,
    route_bundle_gsg=tech.route_bundle_gsg,
    route_bundle_metal=tech.route_bundle_metal,
)

# Width tapers so route_bundle never warns about mismatched widths.
_layer_transitions = {
    LAYER.RF_PORT: "taper_rf",
    LAYER.M2: "taper_metal",
}


@lru_cache
def get_pdk() -> Pdk:
    """Return LXT ltoi300 PDK."""
    return Pdk(
        name="lxt_pdk.ltoi300",
        cells=_cells,
        cross_sections=_cross_sections,
        layers=LAYER,
        layer_stack=LAYER_STACK,
        layer_views=LAYER_VIEWS,
        models=_models,
        routing_strategies=_routing_strategies,
        layer_transitions=_layer_transitions,
    )


def activate_pdk() -> None:
    pdk = get_pdk()
    pdk.activate()


PDK = get_pdk()

__all__ = [
    "LAYER",
    "LAYER_STACK",
    "LAYER_VIEWS",
    "PATH",
    "cells",
    "config",
    "tech",
    "PDK",
]
__version__ = "0.1.0"
