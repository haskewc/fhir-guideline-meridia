# Meridia: a FHIR decision story

An illustrated, interactive walkthrough of the architecture and migration decisions in the
*FHIR Implementation Guideline for LMICs*, told through **Meridia** — a fictional country invented
solely for this illustration. No real country's data, systems or decisions are used.

Live site: https://haskewc.github.io/fhir-guideline-meridia/ (enable GitHub Pages on `main` → `/` to activate)

## What it covers

Seven short chapters, each with a guideline-style diagram and (where relevant) a toggle so the
reader compares options directly instead of reading about them in the abstract:

| Chapter | Guideline / DPI-H reference | What you see |
|---|---|---|
| 0. The problem | DPI-H §1.3.1 | Point-to-point links growing quadratically as systems are added |
| 1. Starting point | Guideline §3.1 | Build-from-scratch vs. FHIR R4 + reuse of existing IGs |
| 2. Architecture | Guideline §3.2, Figs 1–3; DPI-H §4.3.4 | Centralised / federated / hybrid, same three facilities redrawn each way |
| 3. Responsibility | Guideline §3.3 | Central-led vs. vendor-led mapping |
| 4. Migration | Guideline §3.4, Figs 4–6; DPI-H §3.6.2 | Adapter / facade / mediator, same legacy system ("CareTrack") migrated three ways |
| 5. DPI-H map | DPI-H RA Figure 3.5 | Where Meridia's Decision 2 and 4 choices land on DPI-H's own reference architecture |
| 6. Roadmap | Guideline §3.5 | A twelve-month sequence with decommissioning triggers from day one |

## Alignment notes

- Every diagram is drawn with the guideline's own figure-generation code and colour palette
  (`scripts/fig_base.py`, copied from the guideline's `figures.py`), not a separate invented style.
  Decision 2's three architecture diagrams and Decision 4's three migration diagrams are Meridia
  reskins of the guideline's own Figures 1–6 (same layout, same component boxes), and the DPI-H map
  in Chapter 5 is drawn on DPI-H RA Figure 3.5's own component layout.
- Architecture definitions (centralised / federated / hybrid) follow DPI-H RA §4.3.4 wording, not an
  invented simplification. The guideline's own "hybrid" (summary-central / full-local) is narrower
  than DPI-H's "hybrid" (central registries + decentralised exchange) — this gap is real and
  unresolved in the guideline itself, not papered over here. The federated diagram is the guideline's
  actual mechanism (query routing through a record locator + client registry, no clinical data
  stored centrally) — not a facility-to-facility mesh.
- "Adapters and facades translate representation, never meaning" is DPI-H §3.6.2, verbatim in spirit.
  Every arrow in the Decision 4 diagrams is colour-coded by payload type (FHIR message / the
  system's own native format / a registry check), and each migration diagram shows an explicit
  Facility registry check, so DPI-H's registries are seen validating data, not just named.
- The adapter/facade/mediator framing in Chapter 4 follows the guideline's own plain-language
  convention (a mediator is "one checkpoint," not "a thin adapter").

## Tech

Single static page (`index.html`), CSS/JS, no build step, no external dependencies. The diagrams are
pre-rendered SVGs in `figures/`, built from `scripts/build_meridia_figs.py` and
`scripts/build_meridia_figs_extra.py` (both depend on `scripts/fig_base.py`). Regenerate with:

```
python3 scripts/build_meridia_figs.py figures
python3 scripts/build_meridia_figs_extra.py figures
```

(needs `cairosvg`: `pip install cairosvg`). Open `index.html` directly in a browser or serve it with
any static file server — no other build step.

## Disclaimer

This is an independent, unofficial companion illustration. It is not a WHO publication and makes
no claim to be one.
