# LTOI300 project template

Sample project pinned to the **LTOI300** layerstack of `lxt_pdk`.

## One layerstack per project

LNOI400 and LTOI300 use **different layer stacks and cross-sections** and
cannot be fabricated on the same die. This project is pinned to LTOI300 via
`[tool.gdsfactoryplus] pdk.name = "lxt_pdk.ltoi300"`.

If you need LNOI400, create a **separate project** (see
`../lnoi400--project`). Do not import both technologies into one project.

## Why this matters

`xs_rwg2500`, `xs_uni_cpw` and `xs_ht_wire` exist in **both** technologies with
**different geometry**, and LNOI400 defines a `gsg` cross-section that LTOI300
also needs for `pad_gsg`. Only one gdsfactory PDK can be active at a time, so
loading one technology makes the other's cross-sections unresolvable. Pinning
the project to a single layerstack removes that whole class of bug.

## Usage

```bash
# from this folder, using the lxt_pdk checkout as editable dependency
uv add --editable ../..
uv run python -c "import lxt_pdk.ltoi300 as ltoi300; ltoi300.PDK.activate(); print(ltoi300.PDK.name)"
```

In GDSFactory+ v2, open this folder in its own window and select the
`lxt_pdk.ltoi300` PDK.

Cross-sections and routing defaults for this project:

| Setting | Value |
| --- | --- |
| `livewire.default_cross_section` | `xs_rwg900` |
| `livewire.default_bend` | `bend_euler` |
| `livewire.default_bend_radius` | `50.0` |
| Routing strategies | `route_bundle_rwg700`, `route_bundle_rwg900` |

## Sample

```bash
uv run python -m mylxt.sample
```

Builds a routed circuit (optical + RF GSG + DC) and writes
`build/test_chip.gds`.

## Test chip (10 x 10 mm)

```bash
uv run python -m mylxt.test_chip
```

Builds a 10 x 10 mm chip and writes `build/test_chip.gds`:

- **left edge**: all optical inputs/outputs (edge couplers),
- **right edge**: RF GSG pads,
- **top edge**: DC pad array,
- one MZM and four ring resonators of radii 50/80/120/160 um.
