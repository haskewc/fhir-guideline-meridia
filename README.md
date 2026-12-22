# Somsak's record: a FHIR decision story

An interactive companion to the *FHIR Implementation Guideline for LMICs*. It follows one child's
vaccine record between two health facilities.

Live site: https://haskewc.github.io/fhir-guideline-onesa/

| Chapter | Reference | What you can do |
|---|---|---|
| The journey: what people see | Guideline sections 3.2 and 3.4 | Play eight scenes, from registration to a "what if", then a closing summary. Choose a paper card or a digital wallet at the start |
| The journey: behind the scenes | Guideline sections 3.2 and 3.4 | Turn the card over to see the steps, in three architectures, with a wrong facility code or the clinic offline |

## Files

- `index.html`: the page and its text
- `js/journey.js`: the two sides of the journey card and their player
- `css/site.css`, `img/`: styles and the illustrations
- `fonts/`: Public Sans and IBM Plex Mono, under the SIL Open Font License

There is no build step. Open `index.html` in a browser. It works with no internet
connection, because the fonts are included.

## Technical notes

- Examples use FHIR R4 (4.0.1). They are illustrations, and have not been validated against a published national guide.
- FHIR is shown as the exchange format. DPI-H requires the Lifelong Health Record to accept structured data, including
  FHIR, and to offer FHIR-based APIs. It does not say how records must be stored inside.
- DPI-H places the Lifelong Health Record in the same shared data layer as the registries. It is drawn differently here
  because it does a different job: it keeps clinical records over time. The headings "look up" and "keep" are ours.
- Codes, identifiers and `example.org` addresses are invented.
- The guideline uses "adapter" for a component on the supplier's side. DPI-H uses the word more broadly.
- The guideline's hybrid model (summary held centrally, full record at the facility) is narrower than the DPI-H one.

## Credits and disclaimer

This is an independent, unofficial companion. It is not a WHO publication. Onesa, its people and its facilities are
fictional. The setting, the Sengmany family and two illustrations (`clinic.jpg`, `hospital.jpg`) come from
[WorldHealthOrganization/smart-trust-demo](https://github.com/WorldHealthOrganization/smart-trust-demo). Both
have been edited.

`save.jpg`, `screen.jpg` and `evening.jpg` were made with FLUX.3 [klein], and `goodbye.jpg` with FLUX.1 Kontext [dev],
then edited by hand where needed. Check the model licences before any commercial use.

The `-t` pictures are the same illustrations with their backgrounds extended upward, so speech bubbles sit inside the scene.

`clinic-day.webp` and `clinic-night.webp` are the evening illustration with the sky cut out and, for the day, recoloured.

The last scene, *What if?*, replays the hospital visit with Lomaru offline, in federated, hybrid and centralised versions. The whole story can be watched with a paper card that gets lost, or with a signed copy in a digital wallet on the father's phone. Full screen is a presenting view: less text, and the controls stay hidden until the pointer reaches the top or bottom edge. The first screen introduces the family and asks what they will take home, a paper card or a digital wallet, and the last screen offers the other story. The architecture can be changed only where it changes something: behind the scenes in scenes 3 and 6, and in scene 8, which compares all three. Back returns to the beginning of the scene, then to the scene before. Space plays, pauses and continues; B turns the card; D shows more text. A presentation clicker works in full screen: forward plays, finishes, then moves on.

The address always describes the current view, so it can be copied into a slide. For example, `#scene=8&view=behind&keep=hybrid` opens scene 8 behind the scenes in the hybrid model, and `&carry=wallet` switches to the digital wallet.
