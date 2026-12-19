"""Meridia figures for chapters 0, 1, 3 and 6 (fragmentation, starting point, responsibility, roadmap),
same STYLE palette and Fig helper as build_meridia_figs.py / the guideline's own figures.py, so the
whole site is one visual system, not two.
usage: build_meridia_figs_extra.py OUTDIR
"""
import os
import sys
import math
sys.path.insert(0, os.path.dirname(__file__))
from fig_base import Fig, STYLE

OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
os.makedirs(OUT, exist_ok=True)

LINK_COLOUR = '#9A9890'

# ---------- Chapter 0: fragmentation, one frame per system count ----------
NAMES = ['HIV EMR', 'HMIS', 'LabSys', 'Pharmacy', 'Hosp. EMR', 'Clinic EMR', 'M&E System']
for n in range(3, 8):
    f = Fig(640, 580)
    cx, cy, r = 320, 260, 185
    pts = []
    for i in range(n):
        angle = (2 * math.pi * i) / n - math.pi / 2
        pts.append((cx + r * math.cos(angle), cy + r * math.sin(angle)))
    links = 0
    for a in range(n):
        for b in range(a + 1, n):
            f.items.append(f'<line x1="{pts[a][0]:.1f}" y1="{pts[a][1]:.1f}" x2="{pts[b][0]:.1f}" y2="{pts[b][1]:.1f}" stroke="{LINK_COLOUR}" stroke-width="1.6"/>')
            links += 1
    for i, (x, y) in enumerate(pts):
        f.box(x - 55, y - 27, 110, 54, 'pos', NAMES[i], (), title_size=12)
    f.text(320, 30, 'Meridia before a shared standard', size=15, weight='700', anchor='middle')
    f.text(320, 500, f'{n} systems', size=13, weight='700', anchor='middle')
    f.text(320, 520, f'{links} custom point-to-point links to build and maintain', size=11.5, anchor='middle', colour=STYLE['pos'][2])
    f.caption(540, ['Each new system needs a separate link to every system it already talks to — the DPI-H Reference Architecture',
                     'notes that this cost grows quadratically, far faster than the number of systems.'])
    f.save(OUT, f'fig0_frag_{n}')
print('ch0 done')

# ---------- Chapter 1: Decision 1, build from scratch vs reuse ----------
f = Fig(760, 240)
f.text(0, 24, 'Build from scratch', size=13.5, weight='700', colour=STYLE['vendor'][2])
scratch = ['Design data model', 'Build terminology', 'Build validation', 'Build exchange']
x = 0
for s in scratch:
    f.box(x, 34, 170, 30, 'vendor', s, (), title_size=11, dashed=True)
    x += 176
f.text(0, 100, 'Start from FHIR R4 + reuse IGs', size=13.5, weight='700', colour=STYLE['reg'][2])
reuse = [('Adopt R4, reuse IPS / IHE / SMART IGs', 300), ('Profile for Meridia', 180), ('Pilot', 120)]
x = 0
for s, w in reuse:
    f.box(x, 110, w, 30, 'reg', s, (), title_size=11)
    x += w + 6
f.items.append(f'<line x1="0" y1="160" x2="704" y2="160" stroke="#D3D1C7" stroke-width="1.2"/>')
f.text(0, 176, 'same units of effort on both rows — the reuse row is simply shorter', size=10.5, colour=STYLE['pos'][2], italic=True)
f.caption(196, ['Meridia starts from FHIR R4 and reuses IPS, IHE and SMART Guidelines IGs wherever its own case is not genuinely',
                'novel — so effort goes into what is actually Meridia-specific, not into rebuilding plumbing every implementer already has.'])
f.save(OUT, 'fig1_decision1')
print('ch1 done')

# ---------- Chapter 3: Decision 3, central-led vs vendor-led ----------
f = Fig(700, 280)
f.box(250, 20, 200, 56, 'iol', 'National interoperability team', ('maps every system',), title_size=11.5)
systems = [('CareTrack', 'ART records'), ('LabSys', 'lab results'), ('PharmaLog', 'dispensing')]
xs = [40, 275, 510]
for (name, sub), x in zip(systems, xs):
    f.box(x, 150, 150, 56, 'pos', name, (sub,))
    f.arrow([(350, 76), (x + 75, 150)])
f.caption(240, ['One team, one standard of mapping quality — but it is a bottleneck as systems are added.'][:1])
f.save(OUT, 'figM3a_central_led')

f = Fig(700, 280)
f.box(250, 14, 200, 34, 'vendor', 'TWG sets the rules, not the mapping', (), title_size=10.5, dashed=True)
for (name, sub), x in zip(systems, xs):
    f.box(x, 90, 150, 50, 'pos', name, (sub,))
    f.box(x, 148, 150, 40, 'trans', "vendor's own mapping", (), title_size=10)
    f.arrow([(x + 75, 130), (x + 75, 148)])
f.caption(220, ["Scales as systems are added — but mapping quality now varies by each vendor's own team."][:1])
f.save(OUT, 'figM3b_vendor_led')
print('ch3 done')

# ---------- Chapter 6: twelve-month roadmap ----------
f = Fig(760, 190)
f.items.append('<line x1="20" y1="90" x2="720" y2="90" stroke="#D3D1C7" stroke-width="2"/>')
stops = [
    (80, 'Month 0', STYLE['iol'][1], ('Decisions 1–4', 'agreed with TWG')),
    (280, 'Month 3', STYLE['trans'][1], ('CareTrack adapter live,', 'decommission date set')),
    (480, 'Month 6', STYLE['trans'][1], ('Mediator in production,', 'LabSys & PharmaLog joined')),
    (680, 'Month 12', STYLE['dpi'][1], ('Adapter retired —', 'mediator only')),
]
for x, m, col, lines in stops:
    f.items.append(f'<circle cx="{x}" cy="90" r="7" fill="{col}"/>')
    f.text(x, 70, m, size=11.5, anchor='middle', weight='700')
    for j, ln in enumerate(lines):
        f.text(x, 116 + j * 14, ln, size=10.5, anchor='middle', colour=STYLE['pos'][2])
f.caption(168, ['Nothing interim is permanent by default: Meridia set the adapter’s decommissioning date on day one.'][:1])
f.save(OUT, 'fig6_roadmap')
print('ch6 done')
