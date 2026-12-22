# Somsak's record: a FHIR decision story

An interactive companion to the *FHIR Implementation Guideline for LMICs*. It follows one child's vaccine record
between two health facilities, then uses the same story for the guideline's four decisions.

Live site: https://haskewc.github.io/fhir-guideline-meridia/

| Chapter | Reference | What you can do |
|---|---|---|
| The problem | DPI-H section 1.3.1 | Add systems, and compare a link per pair with a shared layer |
| The journey | Guideline sections 3.2 and 3.4 | Play nine scenes in three architectures, use a wrong facility code, take the clinic offline |
| 1. Starting point | Guideline section 3.1 | Compare inventing everything with reusing FHIR R4 and existing guides |
| 2. Architecture | Guideline section 3.2, Figures 1 to 3 | Compare centralised, hybrid and federated, then see each one fail |
| 3. Responsibility | Guideline section 3.3 | See who fixes the rules after an upgrade |
| 4. Migration | Guideline section 3.4, Figures 4 to 6 | Play the adapter, the facade and the mediator |
| Architecture map | DPI-H Figure 3.5 | See which components each scene uses |
| First year | Guideline section 3.5 | Read the order of work |

## Files

- `index.html`: the page and its text
- `js/journey.js`: the nine scenes and their player
- `js/chapters.js`: every other interactive part
- `css/site.css`, `img/`: styles and the two illustrations

There is no build step. Open `index.html` in a browser. The fonts come from Google Fonts, and the page falls back to
system fonts without them.

## Technical notes

- Examples use FHIR R4 (4.0.1). They are illustrations, and have not been validated against a published national guide.
- Codes, identifiers and `example.org` addresses are invented.
- The guideline uses "adapter" for a component on the supplier's side. DPI-H uses the word more broadly.
- The guideline's hybrid model (summary held centrally, full record at the facility) is narrower than the DPI-H one.

## Credits and disclaimer

This is an independent, unofficial companion. It is not a WHO publication. Onesa, its people and its facilities are
fictional. The setting, the Sengmany family and the two illustrations come from
[WorldHealthOrganization/smart-trust-demo](https://github.com/WorldHealthOrganization/smart-trust-demo). The
illustrations have been edited.
