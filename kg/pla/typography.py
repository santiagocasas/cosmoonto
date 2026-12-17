"""Extract label typography from the pinned Planck PDF independently of AI labels."""
import gzip
import hashlib
import json
from collections import Counter
from pathlib import Path

from table_cells import SHA

SOURCE = "https://github.com/cmbant/getdist/blob/adeb561a091af49728ce8279131e493ffd14a3b7/getdist/types.py#L374-L375"
RESULT = Path(__file__).parent / "results"
FONTS = RESULT / "label-fonts.jsonl.gz"


def labels(page, table):
    # Assign glyphs by centre to the same physical cell boxes as the word reader.
    # Only the parameter label is relevant, not the numerical columns.
    spans = [s for b in page.get_text("rawdict")["blocks"]
             for line in b.get("lines", []) for s in line["spans"]]
    glyphs = []
    for s in spans:
        for ch in s["chars"]:
            if not ch["c"].strip():
                continue
            x, y, u, v = ch["bbox"]
            glyphs.append(((x+u)/2, (y+v)/2, ch["c"], s["font"], bool(s["flags"] & 16)))
    result = {}
    for cell in table["rows"]:
        left, top, right, bottom = cell["bbox"]
        symbol = cell.get("symbol") or cell["raw"][0]
        chars = [g for g in glyphs if left <= g[0] < right and top <= g[1] < bottom][:len(symbol)]
        if "".join(c[2] for c in chars) != symbol:
            raise ValueError(f"Unmatched label p.{table['page']} {cell['id']}: {symbol}")
        weights = {c[4] for c in chars}
        style = ("mixed" if len(weights) > 1 else "bold" if True in weights else "regular")
        result[cell["id"]] = [style, sorted({c[3] for c in chars})]
    return result


def extract_fonts(pdf):
    import pymupdf
    if hashlib.sha256(pdf.read_bytes()).hexdigest() != SHA:
        raise ValueError("Wrong baseline PDF")
    counts = Counter()
    records = []
    with pymupdf.open(pdf) as doc, gzip.open(RESULT/"tables.jsonl.gz", "rt") as tables:
        for line in tables:
            t = json.loads(line)
            rows = labels(doc[t["page"]-1], t)
            counts.update(style for style, _ in rows.values())
            records.append(json.dumps(dict(page=t["page"], pdf_sha256=SHA, rows=rows)))
    FONTS.write_bytes(gzip.compress(("\n".join(records)+"\n").encode(), mtime=0))
    print(counts)
