# Meridia: a FHIR decision story

An illustrated, interactive walkthrough of the architecture and migration decisions in the
*FHIR Implementation Guideline for LMICs*, told through **Meridia** — a fictional country invented
solely for this illustration. No real country's data, systems or decisions are used.

Live site: https://haskewc.github.io/fhir-guideline-meridia/ (enable GitHub Pages on `main` → `/` to activate)

## What it covers

Seven short chapters, each with an animated diagram and (where relevant) a toggle so the reader
compares options directly instead of reading about them in the abstract:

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

- Architecture definitions (centralised / federated / hybrid) follow DPI-H RA §4.3.4 wording, not an
  invented simplification. The guideline's own "hybrid" (summary-central / full-local) is narrower
  than DPI-H's "hybrid" (central registries + decentralised exchange) — this gap is real and
  unresolved in the guideline itself, not papered over here.
- "Adapters and facades translate representation, never meaning" is DPI-H §3.6.2, verbatim in spirit.
- The adapter/facade/mediator framing in Chapter 4 follows the guideline's own plain-language
  convention (a mediator is "one checkpoint," not "a thin adapter").

## Tech

Single static page (`index.html`), inline SVG + CSS/JS, no build step, no external dependencies.
Open the file directly in a browser or serve it with any static file server.

## Disclaimer

This is an independent, unofficial companion illustration. It is not a WHO publication and makes
no claim to be one.
