# Project templates

Each subfolder is a **standalone project pinned to exactly one layerstack** of
`lxt_pdk`, following the Cornerstone (`cspdk`) model.

## Rule: one layerstack per project

LNOI400 and LTOI300 cannot be fabricated on the same die, so they must not be
mixed in one project or one schematic. Two technologies ⇒ two projects.

This also avoids a real gdsfactory limitation: only **one PDK can be active at
a time**, and the two technologies share cross-section names with different
geometry (`xs_rwg2500`, `xs_uni_cpw`, `xs_ht_wire`).

| Project | Layerstack | PDK name | Default routing cross-section |
| --- | --- | --- | --- |
| `lnoi400--project` | LNOI400 | `lxt_pdk.lnoi400` | `xs_rwg1000` |
| `ltoi300--project` | LTOI300 | `lxt_pdk.ltoi300` | `xs_rwg900` |

Each project pins its PDK in its own `pyproject.toml`:

```toml
[tool.gdsfactoryplus]
pdk.name = "lxt_pdk.lnoi400"          # or lxt_pdk.ltoi300
pdk.options = ["lxt_pdk.lnoi400"]
livewire.default_cross_section = "xs_rwg1000"
```

Open **one project per window** in GDSFactory+ v2.
