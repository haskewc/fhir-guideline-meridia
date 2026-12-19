"""Meridia figures: Decision 2 (centralised/federated/hybrid) and Decision 4 (adapter/facade/mediator),
redrawn from the FHIR Implementation Guideline's own Figures 1-6 (same layout, same STYLE palette),
renamed for Meridia's fictional facilities (Riverside, Midtown, Hilltop) and legacy system (CareTrack).
Adds two things the guideline's own figures don't need to show but an explainer for non-specialists does:
  1. every arrow is colour-coded by payload type (FHIR / the system's own native format / a registry check)
  2. an explicit registry-check step in each Decision 4 diagram, so DPI-H's registries are seen validating
     facility, identity or codes, not just named in a caption.
Also builds figM5_dpih_map: Meridia's own choices highlighted on the DPI-H Reference Architecture's own
component layout (same shape as RA Figure 3.5 / the guideline's Figure 2 redraw).
usage: build_meridia_figs.py OUTDIR
"""
import os
import sys
sys.path.insert(0, os.path.dirname(__file__))
from fig_base import Fig, FHIR_COLOUR, NATIVE_COLOUR, CHECK_COLOUR, STYLE, FONT
from xml.sax.saxutils import escape
import cairosvg

OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
os.makedirs(OUT, exist_ok=True)


def facilities(f, x, ys, w, h, name_lines):
    for (name, sub), y in zip((('Riverside', 'Clinic'), ('Midtown', 'Hospital'), ('Hilltop', 'Clinic')), ys):
        f.box(x, y, w, h, 'pos', name, (sub,) + name_lines)


# ---------- Decision 2a: centralised ----------
f = Fig(700, 460)
facilities(f, 20, (88, 188, 288), 150, 58, ())
f.box(195, 28, 485, 340, 'dpi', 'National DPI-H layer', ('Hosted by the national authority',), top=True)
f.box(215, 78, 135, 270, 'iol', 'Interoperability\nlayer', ('', 'Checks each record:', '1. structure against', 'the national IG', '2. identity, codes', 'and facility', 'with the registries'), title_size=12)
for i, (t, l) in enumerate((('Client registry', 'who the patient is'), ('Facility registry', 'where care was given'), ('Terminology service', 'what the codes mean'))):
    f.box(485, 78 + i * 66, 180, 52, 'reg', t, (l,))
for i in range(3):
    yy = 104 + i * 66
    f.arrow([(350, yy), (485, yy)], 'check' if i == 0 else None, 417, yy - 5, colour=CHECK_COLOUR)
f.box(385, 290, 280, 58, 'lhr', 'Lifelong health record', ('National FHIR server: stores all records',))
f.arrow([(350, 319), (385, 319)], 'FHIR', 368, 312, colour=FHIR_COLOUR)
for y in (117, 217, 317):
    f.arrow([(170, y), (215, y)], colour=FHIR_COLOUR)
f.text(192, 110, 'FHIR', size=10, anchor='middle')
ly = f.legend(392, ('pos', 'iol', 'reg', 'lhr'), extra_payload=True)
f.caption(ly + 20, ['Riverside, Midtown and Hilltop each hold no records of their own: every record they create is sent to the',
                     'national layer, which checks it against the registries before storing it centrally.'])
f.save(OUT, 'figM2a_central')

# ---------- Decision 2b: federated ----------
f = Fig(700, 470)
facilities(f, 20, (60, 190, 320), 150, 64, ('EMR with local FHIR server', 'holds its own records'))
f.box(215, 28, 465, 360, 'dpi', 'National DPI-H layer', ('No clinical records stored',), top=True)
f.box(245, 168, 150, 104, 'iol', 'Interoperability layer', ('routes queries',))
f.box(495, 70, 165, 62, 'reg', 'Record locator', ('which facility holds', "a patient's records"))
f.box(495, 300, 165, 62, 'reg', 'Client registry', ('who the patient is',))
f.arrow([(170, 84), (495, 96)], '1  Riverside notes it holds a record', 332, 80, colour=CHECK_COLOUR)
f.arrow([(170, 222), (245, 222)], '2  query', 200, 215, colour=FHIR_COLOUR)
f.arrow([(395, 190), (495, 118)], 'find holder', 430, 182, anchor='start', colour=CHECK_COLOUR)
f.arrow([(395, 250), (495, 318)], 'resolve identity', 455, 268, anchor='start', colour=CHECK_COLOUR)
f.arrow([(300, 168), (300, 112), (170, 112)], both=True, colour=FHIR_COLOUR)
f.label(310, 138, '3  query forwarded,', anchor='start')
f.label(310, 150, 'records returned', anchor='start')
ly = f.legend(410, ('pos', 'iol', 'reg'), extra_payload=True)
f.caption(ly + 20, ['Records stay at the facility that created them. The national layer only knows who the patient is and where',
                     'their records are held, and routes each query to the holding facility at the time of the request.'])
f.save(OUT, 'figM2b_federated')

# ---------- Decision 2c: hybrid ----------
f = Fig(700, 470)
facilities(f, 20, (60, 190, 320), 150, 64, ('EMR with local FHIR server', 'holds the full record'))
f.box(215, 28, 465, 360, 'dpi', 'National DPI-H layer', ('Holds summary records',), top=True)
f.box(245, 80, 130, 270, 'iol', 'Interoperability\nlayer', ('', 'checks summaries', 'against the', 'national IG'), title_size=12)
f.box(425, 80, 235, 62, 'lhr', 'Lifelong health record', ('summary of each record', 'with an identifier pointing back'))
f.box(425, 168, 235, 62, 'reg', 'Registries and terminology', ('client, facility, terminology',))
f.box(425, 256, 235, 62, 'use', 'Reporting', ('national indicators (HMIS, e.g. DHIS2)',))
f.arrow([(375, 111), (425, 111)], 'FHIR', 400, 104, colour=FHIR_COLOUR)
f.arrow([(375, 199), (425, 199)], colour=CHECK_COLOUR)
f.arrow([(375, 287), (425, 287)], 'FHIR', 400, 280, colour=FHIR_COLOUR)
f.arrow([(170, 92), (245, 92)], 'summary', 207, 86, colour=FHIR_COLOUR)
f.label(207, 106, '(asynchronous)', size=9)
f.arrow([(170, 222), (245, 222)], '1  query', 207, 215, both=True, colour=FHIR_COLOUR)
f.label(207, 236, 'summary', size=9)
f.arrow([(170, 340), (245, 340)], colour=FHIR_COLOUR)
f.arrow([(95, 190), (95, 124)], '2  full record on request', 104, 160, dashed=True, anchor='start', colour=FHIR_COLOUR)
f.label(104, 172, '(identifier + endpoint)', anchor='start', size=9)
ly = f.legend(410, ('pos', 'iol', 'reg', 'lhr', 'use'), extra_payload=True)
f.caption(ly + 20, ['A defined summary of each record goes to the national layer, which serves reporting and most continuity-of-',
                     'care queries. The full record stays at the facility and is fetched directly, still as FHIR, when it is needed.'])
f.save(OUT, 'figM2c_hybrid')

# ---------- Decision 4a: adapter ----------
f = Fig(700, 460)
f.box(20, 30, 310, 300, 'vendor', 'CareTrack (vendor system)', ('CareTrack’s own team builds and maintains this',), top=True, dashed=True)
f.box(40, 110, 125, 86, 'pos', 'CareTrack EMR', ('ART records,', 'local codes — not FHIR'))
f.box(190, 110, 120, 86, 'trans', 'FHIR adapter', ('converts CareTrack', 'records to FHIR'))
f.arrow([(165, 153), (190, 153)], colour=NATIVE_COLOUR)
f.box(365, 30, 310, 300, 'dpi', 'National DPI-H layer', ('Receives FHIR only',), top=True)
f.box(383, 110, 125, 86, 'iol', 'Interoperability\nlayer', ('validates against', 'the national IG'), title_size=12)
f.box(527, 110, 128, 86, 'lhr', 'Lifelong health\nrecord', ('FHIR server',))
f.arrow([(310, 153), (383, 153)], 'FHIR', 346, 146, colour=FHIR_COLOUR)
f.arrow([(508, 153), (527, 153)], 'FHIR', 517, 146, colour=FHIR_COLOUR)
f.box(383, 228, 125, 78, 'reg', 'Facility registry', ('confirms Riverside is', 'a registered facility'))
f.arrow([(445, 196), (445, 228)], 'check', 468, 216, anchor='start', colour=CHECK_COLOUR)
ly = f.legend(342, ('pos', 'trans', 'iol', 'lhr', 'reg'), extra_payload=True)
f.caption(ly + 20, ['Translation happens inside CareTrack, close to the source; CareTrack’s own data never changes. The',
                     'interoperability layer checks the submitting facility against the registry before the record is stored.'])
f.save(OUT, 'figM4a_adapter')

# ---------- Decision 4b: facade ----------
f = Fig(700, 400)
f.box(20, 30, 310, 270, 'vendor', 'Legacy facility system', ('CareTrack — not due for replacement',), top=True, dashed=True)
f.box(35, 110, 115, 86, 'pos', 'CareTrack EMR', ('data stays here;', 'no copy is made'))
f.box(180, 110, 140, 86, 'trans', 'FHIR facade', ('translates FHIR', 'into CareTrack’s', 'native format'))
f.arrow([(150, 141), (180, 141)], 'native query', 165, 128, colour=NATIVE_COLOUR)
f.arrow([(180, 165), (150, 165)], 'native response', 165, 182, colour=NATIVE_COLOUR)
f.box(365, 30, 310, 270, 'dpi', 'National DPI-H layer', (), top=True)
f.box(400, 110, 235, 86, 'iol', 'Interoperability layer', ('routes queries',))
f.arrow([(320, 141), (400, 141)], 'FHIR query', 353, 128, colour=FHIR_COLOUR)
f.arrow([(400, 165), (320, 165)], 'FHIR response', 353, 182, colour=FHIR_COLOUR)
f.box(400, 212, 235, 66, 'reg', 'Facility registry', ('confirms CareTrack is a registered facility',))
f.arrow([(517, 196), (517, 212)], 'check', 540, 208, anchor='start', colour=CHECK_COLOUR)
ly = f.legend(292, ('pos', 'trans', 'iol', 'reg'), extra_payload=True)
f.caption(ly + 20, ['The facade is bolted onto CareTrack, not hosted centrally: every query is checked against the facility',
                     'registry, translated as it arrives, and no data is copied. Unless cached, every request reaches CareTrack.'])
f.save(OUT, 'figM4b_facade')

# ---------- Decision 4c: mediator ----------
f = Fig(700, 460)
for i, (t, l) in enumerate((('CareTrack', 'ART records, local codes'), ('LabSys', 'lab results, HL7 v2'), ('PharmaLog', 'dispensing, flat-file export'))):
    f.box(20, 80 + i * 92, 150, 60, 'pos', t, (l,))
f.box(200, 28, 480, 360, 'dpi', 'National DPI-H layer', ('Run by the central team',), top=True)
f.box(220, 70, 270, 288, 'iol', 'Interoperability layer', (), top=True)
f.box(245, 100, 220, 190, 'trans', 'FHIR mediator', ('converts each format to FHIR', 'maps legacy codes to the national list', 'checks facility against the registry', 'forwards the record'), line_size=10.5)
f.box(245, 302, 220, 46, 'reg', 'Facility & terminology registries', ())
f.arrow([(355, 290), (355, 302)], 'check', 390, 298, anchor='start', colour=CHECK_COLOUR)
f.box(530, 170, 130, 70, 'lhr', 'Lifelong health\nrecord', ('FHIR server',))
for i in range(3):
    yy = 110 + i * 92
    f.arrow([(170, yy), (245, 140 + i * 60)], colour=NATIVE_COLOUR)
f.arrow([(465, 205), (530, 205)], 'FHIR', 494, 198, colour=FHIR_COLOUR)
ly = f.legend(372, ('pos', 'iol', 'trans', 'lhr', 'reg'), extra_payload=True)
f.caption(ly + 20, ['One mapping per source format, maintained centrally. Mapping errors are silent and interim mediators tend to',
                     'become permanent, so build monitoring and a decommissioning date in before go-live.'])
f.save(OUT, 'figM4c_mediator')
print('figM2/figM4 done')

# ---------- Decision 4 overview: same CareTrack, three mechanisms side by side ----------
# (kept as three separate figures above; a combined strip is assembled in HTML, not here)

# ========================================================================
# figM5: Meridia's choices on the DPI-H Reference Architecture's own shape
# Same component layout as RA Figure 3.5 / the guideline's own Figure 2 redraw
# (scripts/figures_scope.py), recoloured to show what MERIDIA activates
# (Decision 2 + Decision 4), not "what the guideline covers".
# ========================================================================
INK, GREY, FAINT, FAINT_BG = '#2C2C2A', '#5F5E5A', '#A8A69D', '#F4F3EF'
BLUE, BLUE_BG, BLUE_DK = '#185FA5', '#EEF5FC', '#0C447C'
GOLD, GOLD_BG, GOLD_DK = '#A87A12', '#FBF3DF', '#5E4306'
GREEN, GREEN_DK = '#0F6E56', '#04342C'
LIT = '#C00000'
W, H = 700, 480
it = []


def t(x, y, s, size=10, weight='400', col=INK, anchor='start', italic=False):
    st = ' font-style="italic"' if italic else ''
    it.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" fill="{col}"{st}>{escape(s)}</text>')


def box(x, y, w, h, fill, stroke, sw=1.2, rx=6, dash=''):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    it.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')


def tag(x, y, s, col=BLUE_DK):
    w = 7 + len(s) * 5.4
    box(x - w, y - 10, w, 14, col, col, 1, 7)
    t(x - w / 2, y + 0.5, s, 8.5, '700', '#FFFFFF', 'middle')


box(10, 8, 470, 56, FAINT_BG, '#D3D1C7')
t(20, 26, 'POINT-OF-SERVICE AND FUNCTIONAL APPLICATIONS', 9, '700', GREY)
t(20, 42, 'Riverside, Midtown, Hilltop and CareTrack — described in the Reference Architecture', 8.5, '400', GREY, italic=True)

box(10, 74, 470, 34, '#FFFFFF', LIT, 2.2, 8)
t(240, 95, 'Meridia’s systems reach the shared layer only through standards-based APIs', 9.5, '700', INK, 'middle')
tag(466, 112, 'D1–D4', LIT)

box(10, 118, 470, 268, BLUE_BG, '#C9DBEE')
t(20, 136, 'SHARED DATA LAYER', 9, '700', BLUE)
t(130, 136, 'core registries, lifelong health record, terminology, information models', 9, '400', GREY)

regs = [('Client Registry', 'for Health', True, 'D2'), ('Lifelong Health', 'Record', True, 'D2'),
        ('Health Workforce', 'Registry', False, None), ('Facility', 'Registry', True, 'D4'),
        ('Product', 'Registry', False, None)]
for i, (a, b, lit, d) in enumerate(regs):
    x = 20 + i * 90
    if lit:
        box(x - 3, 144, 86, 50, '#FFFFFF', LIT, 2, 7)
        box(x, 147, 80, 44, STYLE['reg'][0], STYLE['reg'][1], 1.4, 5)
        t(x + 40, 165, a, 8.5, '700', GREEN_DK, 'middle'); t(x + 40, 177, b, 8.5, '400', GREEN_DK, 'middle')
        tag(x + 78, 187, d, LIT)
    else:
        box(x, 147, 80, 44, '#FFFFFF', '#D3D1C7', 1, 5)
        t(x + 40, 165, a, 8.5, '700', FAINT, 'middle'); t(x + 40, 177, b, 8.5, '400', FAINT, 'middle')
t(240, 206, 'Lit boxes are the registries Meridia’s own choices actually put to work', 8.5, '400', GREY, 'middle', True)


def comp(x, y, w, h, kicker, title, lines, lit, dtag):
    if lit:
        box(x - 4, y - 4, w + 8, h + 8, 'none', LIT, 2.2, 9)
        box(x, y, w, h, '#FFFFFF', GREEN, 1.4, 6)
        t(x + 10, y + 16, kicker, 8.5, '700', GREEN)
        t(x + 10, y + 32, title, 11, '700', GREEN_DK)
        for j, ln in enumerate(lines):
            t(x + 10, y + 50 + j * 14, ln, 9.5, '400', INK)
        tag(x + w - 6, y + 16, dtag, LIT)
    else:
        box(x, y, w, h, '#FFFFFF', '#D3D1C7', 1.2, 6)
        t(x + 10, y + 16, kicker, 8.5, '700', FAINT)
        t(x + 10, y + 32, title, 11, '700', FAINT)
        for j, ln in enumerate(lines):
            t(x + 10, y + 50 + j * 14, ln, 9.5, '400', FAINT)


comp(20, 222, 224, 150, 'SEMANTICS: MEANING', 'Terminology service',
     ['Local ART drug and lab codes mapped', 'to SNOMED CT, ICD-11, LOINC', 'so every system means the same thing',
      'by the same code'], True, 'D4')
comp(256, 222, 224, 150, 'SYNTAX: STRUCTURE', 'Logical information models',
     ['Meridia’s national FHIR IG:', 'profiles for the HIV use case', 'reused from WHO SMART Guidelines',
      'where it is not Meridia-specific'], True, 'D1,D2')

box(10, 396, 470, 40, FAINT_BG, '#D3D1C7')
t(20, 412, 'FOUNDATIONAL DPI (WHOLE OF GOVERNMENT)', 9, '700', FAINT)
t(20, 427, 'Identity, trust services, payments, civil registration: out of scope for these four decisions', 8.5, '400', GREY, italic=True)

X0, CW = 490, 196
box(X0 - 4, 70, CW + 8, 326, 'none', LIT, 2.2, 10)
box(X0, 74, CW, 318, GOLD_BG, GOLD, 1.4, 8, '5 3')
t(X0 + CW / 2, 92, 'INTEROPERABILITY', 10, '700', GOLD_DK, 'middle')
t(X0 + CW / 2, 105, 'cross-cutting: every layer', 8.5, '400', GOLD_DK, 'middle', True)
box(X0 + 8, 114, CW - 16, 100, '#17324F', '#17324F', 1, 6)
t(X0 + 16, 130, 'INFORMATION MEDIATOR', 9.5, '700', '#FFFFFF')
t(X0 + 16, 143, 'Meridia’s FHIR mediator', 8.5, '400', '#BFD6EE')
for j, ln in enumerate(['Converts CareTrack, LabSys', 'and PharmaLog to FHIR,', 'checks the registries,', 'forwards the record']):
    t(X0 + 16, 160 + j * 12.5, ln, 9, '400', '#FFFFFF')
tag(X0 + CW - 12, 222, 'D4', LIT)
t(X0 + 10, 250, 'NOT YET ACTIVATED BY MERIDIA', 8.5, '700', FAINT)
for i, s in enumerate(['Event streams', 'Documents (IHE)', 'Federated query', 'Bulk data ($export)', 'Cross-border (IHR, IPS)']):
    yy = 262 + i * 20
    box(X0 + 10, yy, CW - 20, 16, '#FFFFFF', '#D3D1C7', 1, 8)
    t(X0 + CW / 2, yy + 11.5, s, 8.5, '400', FAINT, 'middle')

ly = 452
box(10, ly - 10, 22, 13, 'none', LIT, 2.2, 4)
t(38, ly, 'Meridia activates this (which decision)', 9.5)
box(272, ly - 10, 22, 13, '#FFFFFF', '#D3D1C7', 1, 3)
t(300, ly, 'Part of DPI-H, out of scope for these four decisions', 9.5)

defs = ('<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
        'orient="auto"><path d="M1 1 L9 5 L1 9 z" fill="#2C2C2A"/></marker></defs>')
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{defs}'
       f'<rect width="{W}" height="{H}" fill="#FFFFFF"/>' + ''.join(it) + '</svg>')
open(os.path.join(OUT, 'figM5_dpih_map.svg'), 'w').write(svg)
cairosvg.svg2png(bytestring=svg.encode(), write_to=os.path.join(OUT, 'figM5_dpih_map.png'), scale=2.5)
print('figM5 done')
