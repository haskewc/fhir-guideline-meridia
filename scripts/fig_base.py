"""Shared drawing helper for Meridia figures. Copied from the FHIR Implementation Guideline's own
figures.py (same STYLE palette, same Fig class) so Meridia's diagrams are visually identical to the
guideline's Figures 1-6 and the DPI-H RA Figure 3.5 redraw, not a separate invented style.
Extends the original with: per-arrow colour-coded payload type (FHIR / native / registry-check),
and optional element ids for later interactivity."""
import os
from xml.sax.saxutils import escape
import cairosvg

FONT = 'Arial, Helvetica, sans-serif'
INK = '#2C2C2A'
STYLE = {
    'pos':    ('#F1EFE8', '#5F5E5A', '#2C2C2A'),
    'dpi':    ('#EEF5FC', '#185FA5', '#0C447C'),
    'iol':    ('#FAEEDA', '#BA7517', '#633806'),
    'reg':    ('#E1F5EE', '#0F6E56', '#04342C'),
    'lhr':    ('#EEEDFE', '#534AB7', '#26215C'),
    'trans':  ('#FBEAF0', '#993556', '#4B1528'),
    'use':    ('#EAF3DE', '#3B6D11', '#173404'),
    'vendor': ('#FFFFFF', '#888780', '#444441'),
}
LEGEND = [('pos', 'Point-of-service system'), ('iol', 'Interoperability layer'),
          ('reg', 'Registry / terminology service'), ('lhr', 'Record store (FHIR server)'),
          ('trans', 'Translation component'), ('use', 'Reporting')]

# payload-type arrow colours: FHIR data vs the system's own native format vs an internal registry check
FHIR_COLOUR = '#185FA5'
NATIVE_COLOUR = '#8A6D00'
CHECK_COLOUR = '#0F6E56'
PAYLOAD_LEGEND = [(FHIR_COLOUR, 'FHIR message'), (NATIVE_COLOUR, "system's own format — not FHIR"),
                  (CHECK_COLOUR, 'registry check')]


class Fig:
    def __init__(self, w, h):
        self.w, self.h, self.items = w, h, []
        self._markers = {}

    def _marker_id(self, colour):
        if colour not in self._markers:
            self._markers[colour] = f'ah{len(self._markers)}'
        return self._markers[colour]

    def box(self, x, y, w, h, kind, title, lines=(), title_size=12.5, line_size=10.5, dashed=False,
            rx=8, bold_last=False, top=False, eid=None):
        f, s, t = STYLE[kind]
        da = ' stroke-dasharray="5 4"' if dashed else ''
        idattr = f' id="{eid}"' if eid else ''
        self.items.append(f'<rect{idattr} x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" stroke="{s}" stroke-width="1.2"{da}/>')
        tl = title.split('\n')
        n = len(lines)
        block = title_size * len(tl) + (len(tl) - 1) * 2 + n * (line_size + 3)
        cy = y + 18 if top else y + (h - block) / 2 + title_size - 1
        for j, tt in enumerate(tl):
            self.items.append(f'<text x="{x + w / 2}" y="{cy + j * (title_size + 2)}" text-anchor="middle" font-family="{FONT}" font-size="{title_size}" font-weight="700" fill="{t}">{escape(tt)}</text>')
        cy += (len(tl) - 1) * (title_size + 2)
        for i, ln in enumerate(lines):
            wt = '700' if (bold_last and i == n - 1) else '400'
            self.items.append(f'<text x="{x + w / 2}" y="{cy + (i + 1) * (line_size + 3) + 1}" text-anchor="middle" font-family="{FONT}" font-size="{line_size}" font-weight="{wt}" fill="{t}">{escape(ln)}</text>')

    def arrow(self, pts, label=None, lx=None, ly=None, dashed=False, both=False, anchor='middle',
              colour='#444441', width=1.4, eid=None):
        d = 'M' + ' L'.join(f'{x} {y}' for x, y in pts)
        da = ' stroke-dasharray="5 4"' if dashed else ''
        mid = self._marker_id(colour)
        ms = f' marker-start="url(#{mid})"' if both else ''
        idattr = f' id="{eid}"' if eid else ''
        self.items.append(f'<path{idattr} d="{d}" fill="none" stroke="{colour}" stroke-width="{width}"{da} marker-end="url(#{mid})"{ms}/>')
        if label:
            for i, part in enumerate(label.split('\n')):
                self.label(lx, ly + i * 12, part, anchor=anchor)

    def label(self, x, y, s, anchor='middle', size=10, colour=INK, weight='400'):
        w = len(s) * size * 0.5 + 4
        x0 = x - w / 2 if anchor == 'middle' else (x - w if anchor == 'end' else x - 3)
        self.items.append(f'<rect x="{x0}" y="{y - size + 1}" width="{w}" height="{size + 3}" fill="#FFFFFF" opacity="0.92"/>')
        self.items.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" fill="{colour}">{escape(s)}</text>')

    def text(self, x, y, s, size=10.5, anchor='start', weight='400', colour=INK, italic=False):
        st = ' font-style="italic"' if italic else ''
        self.items.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" fill="{colour}"{st}>{escape(s)}</text>')

    def legend(self, y, kinds, extra_payload=False):
        x = 20
        for k, label in LEGEND:
            if k not in kinds:
                continue
            if x + 15 + len(label) * 4.45 > self.w - 10:
                x, y = 20, y + 16
            f, s, _ = STYLE[k]
            self.items.append(f'<rect x="{x}" y="{y - 8}" width="11" height="11" rx="2" fill="{f}" stroke="{s}"/>')
            self.text(x + 15, y + 1, label, size=8.5)
            x += 15 + len(label) * 4.45 + 12
        if extra_payload:
            x, y = 20, y + 18
            for colour, label in PAYLOAD_LEGEND:
                if x + 24 + len(label) * 4.45 > self.w - 10:
                    x, y = 20, y + 16
                self.items.append(f'<line x1="{x}" y1="{y - 3}" x2="{x + 18}" y2="{y - 3}" stroke="{colour}" stroke-width="2.2"/>')
                self.text(x + 24, y + 1, label, size=8.5)
                x += 24 + len(label) * 4.45 + 14
        return y

    def caption(self, y, lines):
        for i, ln in enumerate(lines):
            self.text(20, y + i * 14, ln, size=10.5)

    def svg(self):
        defs = '<defs>'
        for colour, mid in self._markers.items():
            defs += (f'<marker id="{mid}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
                      f'orient="auto-start-reverse"><path d="M1 1 L9 5 L1 9 z" fill="{colour}"/></marker>')
        defs += '</defs>'
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}">'
                f'<rect width="{self.w}" height="{self.h}" fill="#FFFFFF"/>' + defs + ''.join(self.items) + '</svg>')

    def save(self, out_dir, name):
        s = self.svg()
        open(os.path.join(out_dir, name + '.svg'), 'w').write(s)
        cairosvg.svg2png(bytestring=s.encode(), write_to=os.path.join(out_dir, name + '.png'), scale=2)
