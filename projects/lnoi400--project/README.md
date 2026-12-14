# LNOI400 project template

Sample project pinned to the **LNOI400** layerstack of `lxt_pdk`.

## One layerstack per project

LNOI400 and LTOI300 use **different layer stacks and cross-sections** and
cannot be fabricated on the same die. This project is pinned to LNOI400 via
`[tool.gdsfactoryplus] pdk.name = "lxt_pdk.lnoi400"`.

If you need LTOI300, create a **separate project** (see
`../ltoi300--project`). Do not import both technologies into one project.

## Usage

```bash
# from this folder, using the lxt_pdk checkout as editable dependency
uv add --editable ../..
uv run python -c "import lxt_pdk.lnoi400 as lnoi400; lnoi400.PDK.activate(); print(lnoi400.PDK.name)"
```

In GDSFactory+ v2, open this folder in its own window and select the
`lxt_pdk.lnoi400` PDK.

Cross-sections and routing defaults for this project:

| Setting | Value |
| --- | --- |
| `livewire.default_cross_section` | `xs_rwg1000` |
| `livewire.default_bend` | `bend_euler` |
| `livewire.default_bend_radius` | `60.0` |
| Routing strategy | `route_bundle_rwg1000` |

## Sample

```bash
uv run python -m mylxt.sample
```

Builds a routed circuit (optical + RF GSG + DC) and writes
`build/sample_lnoi400.gds`.
