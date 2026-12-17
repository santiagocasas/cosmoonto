#!/usr/bin/env python3
# /// script
# dependencies = ["pymupdf>=1.25"]
# ///
"""Render the two pairs of original Planck labels and the GetDist source rule."""
import base64
import hashlib
import sys
from pathlib import Path

import pymupdf

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "kg/pla"))
from typography import SHA, SOURCE

PDF = "https://wiki.cosmos.esa.int/planck-legacy-archive/images/4/43/Baseline_params_table_2018_68pc_v2.pdf"


def build(path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != SHA:
        raise ValueError("Expected the Planck 2018 68% v2 PDF")
    svg = ['''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"
      width="1160" height="438" viewBox="0 0 1160 438">
      <title>GetDist encodes derived status in the parameter label</title>
      <rect width="1160" height="438" fill="white"/>
      <g font-family="DejaVu Sans,sans-serif" fill="#252b29">
      <text x="30" y="46" font-weight="bold" font-size="24">Helium · p. 195</text>
      <text x="638" y="46" font-weight="bold" font-size="24">Tensor ratio · p. 245</text>
      <path d="M602 22V260" stroke="#d5c7b6" stroke-width="2"/>
      <g font-size="20" fill="#a64e2f" font-weight="bold">
      <text x="30" y="87">Bold · varied</text><text x="638" y="87">Bold · varied at 0.05 Mpc⁻¹</text>
      <text x="30" y="185">Regular · derived</text><text x="638" y="185">Regular · derived at 0.002 Mpc⁻¹</text></g>''']
    with pymupdf.open(path) as doc:
        for page, left, top, width, x, y in [
            (195, 62, 185.31, 182, 30, 94), (195, 265, 328.77, 182, 30, 192),
            (245, 62, 221.18, 130, 638, 94), (245, 382, 346.71, 130, 638, 192),
        ]:
            crop = pymupdf.Rect(left, top, left+width, top+17.9)
            pix = doc[page-1].get_pixmap(matrix=pymupdf.Matrix(7, 7), clip=crop)
            png = base64.b64encode(pix.tobytes("png")).decode()
            svg.append(f'<a xlink:href="{PDF}#page={page}"><image x="{x}" y="{y}" width="{width*2.9}" height="52" xlink:href="data:image/png;base64,{png}"/></a>')
    svg.append(f'''<a xlink:href="{SOURCE}">
      <rect x="14" y="278" width="1132" height="144" rx="8" fill="#162f42"/>
      <text x="38" y="317" font-size="19" fill="#ffffff">GetDist · types.py · paramLabelColumn · lines 374–375 · 17 Jan 2019 · adeb561</text>
      <text x="38" y="382" font-family="DejaVu Sans Mono,monospace" font-size="34" fill="#ffffff">bold=<tspan fill="#ffb88a">not param.isDerived</tspan></text>
      </a></g></svg>''')
    (HERE/"getdist-types.svg").write_text("".join(svg))


if __name__ == "__main__":
    build(Path(sys.argv[1]))
