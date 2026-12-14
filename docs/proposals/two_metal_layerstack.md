# Proposal: two-metal routing layer stack (LNOI400 & LTOI300)

**Status: DRAFT / proposal — to be confirmed with Luxtelligence (LXT).**

The dimensions below are **provisional**. They are deliberately **not attributed
to any source inside the PDK**; they exist only so we can discuss a concrete
two-metal model with LXT. Do not use them for tape-out or sign-off until LXT
confirms the real process values.

## Motivation

Thin-film lithium niobate/tantalate (TFLN) platforms commonly route RF with two
metal levels:

- a **thin lower metal (M1)**, close to the LN/LT waveguide, used for
  electrodes, heaters and short routing;
- a **thick upper metal (M2)**, connected to M1 through **vias** through the
  inter-metal dielectric, used for low-loss RF routing and landing/bonding pads
  so that crossings over optical waveguides do not add loss.

Today the open-source PDK models this only partially:

- **LTOI300** already has `M1` (20/0), `M2` (22/0) and `VIA_M1_M2` (40/0) as
  layers, but its `LayerStack` did **not** include them.
- **LNOI400** only exposes `TL` (21/0) and `HT` (21/1) as a single metal level
  and has no second metal nor vias.

## What this proposal adds

Layer stack levels `metal1`, `via`, `metal2` for **both** technologies.

| Level | Material | Thickness | zmin (LNOI400) | zmin (LTOI300) |
| --- | --- | --- | --- | --- |
| `metal1` | Au | 0.3 µm | 0.5 µm | 0.4 µm |
| `via` | Au | 1.2 µm | 0.8 µm | 0.7 µm |
| `metal2` | Au | 3.0 µm | 2.0 µm | 1.9 µm |

Proposed via lateral size (not encoded in the `LayerLevel`, which only carries
height): **~5 µm square/round**, with enclosure of ~1 µm on M1/M2. To be
confirmed.

New layers for LNOI400 (proposed, pending LXT):

| Layer | GDS |
| --- | --- |
| `M1` | 20/0 |
| `M2` | 22/0 |
| `VIA_M1_M2` | 40/0 |

LTOI300 reuses its existing `M1` / `M2` / `VIA_M1_M2`.

The `tl` / `ht` layer-stack levels of LNOI400 were replaced by `metal1` /
`via` / `metal2`. The `TL` and `HT` **GDS layers** are unchanged, so existing
cells and goldens are unaffected at the layout level.

## Open questions for LXT

1. Does LNOI400 actually have a second metal level, or is it a single-metal
   process? (The public PDK only exposes `TL`/`HT`.)
2. Real thicknesses of M1, M2 and the inter-metal dielectric.
3. Via dimensions: size/diameter, enclosure, pitch and allowed arrays.
4. Metals and dielectrics (Au? Ti/Au? SiO2 IMD?) and their optical/electrical
   material cards.
5. GDS layer numbers for the proposed LNOI400 M1/M2/VIA.
6. Which metal each cross-section (`gsg`, `gs`, `xs_uni_cpw`, electrode CPW)
   should use, and which is the recommended landing metal (M1 vs M2).

## Notes

- Landing pads (`pad`, `pad_gs`, `pad_gsg`) accept a `layer` argument so they
  can be placed on either metal once the stack is confirmed.
- The simulation `LayerStack` is only consumed by 3D models, not by the GDS
  regression tests, so this change is non-breaking.

## RF routing (proposal, pending LXT confirmation)

All RF routing runs on the **top metal (M2)**. The lower metal (M1) is only
used to contact the waveguides and generate the electro-optic effect inside
components (e.g. an MZM); the route only drops to M1 through **vias at the
component inputs**, which the component already provides.

To keep a **uniform impedance through straights and bends**, the GS/GSG
routing cross-sections live on M2 and expose a single signal port on an
abstract `RF_PORT` layer:

- `gs_rf` / `gsg_rf`: routing cross-sections on M2 (single `RF_PORT` port per
  end). Bends extrude every conductor along the same arc, so width/gap (and
  therefore impedance) stay constant.
- The routed line is a GS/GSG bus: signal + ground traces are drawn together,
  not routed individually.
- Registered strategies: `route_bundle_gs`, `route_bundle_gsg`.

The block/pad cross-sections `gs`/`gsg` keep their explicit ground ports for
component and pad connectivity; routing uses the `*_rf` variants. This mirrors
how a dedicated RF routing cross-section is used while the component ports stay
on the actual metal.

Open questions for LXT: target impedance and the exact trace width/gap for the
routing cross-section, and the M2→M1 via geometry at the component interfaces.

### Impedance check (analytic)

Using a conformal-mapping CPW estimate (`lxt_pdk/_utils/cpw.py`) with an
effective permittivity of ~2.45 for the top-metal CPW over SiO2, the current
GSG geometry (100 um signal, 50 um gap, 100 um grounds) gives **~45 ohm**
(finite grounds) / ~77 ohm (infinite grounds). This is a first-order check
only; the target impedance and the final width/gap must be confirmed with LXT
and/or EM simulation. The route keeps a constant cross-section through
straights and bends, so whatever impedance the line has is uniform along it.

### Named routing cells

The schematic router resolves components by name, so the metal routing is
exposed as named cells in each technology: `straight_metal`, `bend_metal`,
`bend_s_metal`, `wire_corner_sections` (all default to the `gsg_rf` routing
cross-section on M2).
