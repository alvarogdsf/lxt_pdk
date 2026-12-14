"""LXT PDK — unified package for Luxtelligence photonic technologies.

This is an unofficial fork. It bundles multiple process technologies as
subpackages, each exposing its own gdsfactory :class:`~gdsfactory.pdk.Pdk`:

- :mod:`lxt_pdk.lnoi400` — LNOI 400 nm
- :mod:`lxt_pdk.ltoi300` — LTOI 300 nm

Importing this package does **not** import or activate any technology.
Import the technology you need explicitly, for example::

    from lxt_pdk import lxt_pdk.lnoi400 as lnoi400
    lnoi400.activate_pdk()
"""

__version__ = "0.1.0"

__all__ = ["__version__"]
