import gdsfactory as gf
import klayout.db as kdb

from lxt_pdk.lnoi400 import PDK


def test_mzm_ports_are_gsg_heater_and_optical():
    """@tags lnoi400-gsg

    The MZM exposes two GSG RF ports, the heater DC ports and the optical I/O,
    without the individual GSG conductor ports.
    """
    PDK.activate()

    component = gf.get_component("mzm_unbalanced_high_speed")

    names = set(component.ports.get_all_named().keys())
    assert {"e1", "e2", "e3", "e4", "o1", "o2"} <= names
    assert not {"G1_top", "S1", "G1_bot", "G2_top", "S2", "G2_bot"} & names


def test_mzm_with_pads_is_registered_and_builds():
    """@tags lnoi400-gsg

    The wrapper is registered in the lnoi400 PDK and exposes its public ports.
    """
    PDK.activate()

    assert "mzm_with_pads" in PDK.cells
    component = gf.get_component("mzm_with_pads")

    assert {"o1", "o2", "e1", "e2"} <= set(component.ports.get_all_named().keys())
    assert component.ports["e1"].port_type == "electrical"
    assert component.ports["e2"].port_type == "electrical"


def test_mzm_with_pads_ports_touch_three_m2_conductors():
    """@tags lnoi400-gsg

    The public pad ports remain on the actual top metal (M2) after the taper.
    """
    PDK.activate()
    component = gf.get_component("mzm_with_pads")
    metal = kdb.Region(component.begin_shapes_rec(gf.get_layer("M2"))).merged()

    # Two GSG pads -> six M2 conductors in total (three per pad).
    assert metal.size() == 6
    for name in ("e1", "e2"):
        port = component.ports[name]
        x = round(port.dcenter[0] / component.kcl.dbu)
        slice_region = kdb.Region(kdb.Box(x - 1, -10_000_000, x + 1, 10_000_000))
        assert (metal & slice_region).size() == 3
