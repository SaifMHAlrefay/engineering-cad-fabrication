# Engineering CAD, Visualisation and Fabrication

**CAD to Blender, kinematically correct mechanism animation (gears, crank-sliders), exploded views, technical explainers and 3D-print fits and splitting.**

A [Claude Agent Skill](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview)
(Engineering visualisation). Built from current primary sources — standards bodies, official documentation,
peer-reviewed research and recognised practitioners — and checked in December 2026.
Time-sensitive facts are dated inside the files; re-verify anything you rely on.

Scripts tested against Blender 5.2 LTS. Print tolerances are heuristics — test on your printer.

## What's inside

```
engineering-cad-fabrication/
├── SKILL.md        # when to use it, method, rules (loaded first)
├── scripts/        # small standard-library Python calculators (run with --help)
└── references/     # detailed reference files, loaded only when needed
```

| File | Contents |
|---|---|
| `references/cad-to-viz.md` | CAD to visualisation |
| `references/fabrication-rules.md` | Fabrication rules of thumb (heuristics — confirm against your machine and material) |
| `references/mechanisms.md` | Mechanisms |
| `references/sources.md` | Sources |
| `references/technical-explainer.md` | Technical explainer style |

| Script | What it does |
|---|---|
| `scripts/crank_slider.py` | Exact crank-slider kinematics. Piston position x(θ) = r·cosθ + sqrt(l² − r²·sin²θ) along the |
| `scripts/exploded_view.py` | Exploded-view animation: parts move away from the assembly centre (radial) or along an axis, |
| `scripts/gear_driver.py` | Gear drivers: the driven gear's rotation follows the driver gear by tooth ratio, |
| `scripts/print_tolerance_calc.py` | Fit clearances for printed/cut parts (rules of thumb — print a test coupon on YOUR machine). |
| `scripts/split_for_print.py` | Split a mesh for printing: two filled halves cut by a plane, with matching dowel holes on the |

Every script uses only the Python standard library, makes no network calls and has a `--selftest` flag.

## Install

**Claude Code (all projects)**
```bash
git clone https://github.com/SaifMHAlrefay/engineering-cad-fabrication ~/.claude/skills/engineering-cad-fabrication
```

**Claude Code (one project)**
```bash
git clone https://github.com/SaifMHAlrefay/engineering-cad-fabrication .claude/skills/engineering-cad-fabrication
```

**Claude.ai / Claude desktop app**: download [`dist/engineering-cad-fabrication.skill`](dist/engineering-cad-fabrication.skill) (a ready-made
skill package) and upload it under Settings → Capabilities → Skills (the exact menu may change).

## Example prompts

> Animate a piston with the correct crank-slider motion.

> Drive a 40-tooth gear from a 20-tooth gear.

> Make an exploded view of this assembly.

> What hole size for an 8 mm shaft to slide in an FDM print?

## Sources

Every claim traces to `references/sources.md`. Corrections and updates are welcome via issues
or pull requests.

## License

MIT © 2026 Saif Alrefay
