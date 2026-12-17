"""Deterministic Planck cell reader, shared format with the swarm table cache."""
import re
import unicodedata

SHA = "03038805021f2f894e09f4b21b0f20418570e352822f095abcc085942919da70"
NUMBER = r"\d+(?:\.\d+)?"
LIMIT = re.compile(
    rf"(?P<value>-?{NUMBER})(?:±(?P<error>{NUMBER})|\+(?P<plus>{NUMBER})-(?P<minus>{NUMBER}))"
    rf"|(?P<direction>[<>])(?P<bound>-?{NUMBER})"
)


def norm(text):
    return unicodedata.normalize("NFKC", text).replace("−", "-")


def cell(words, best):
    """Split from the right, retaining decimal strings at printed precision."""
    if words[-1] == "—" and len(words) > 1 + int(best):
        if not best or re.fullmatch("-?" + NUMBER, norm(words[-2])):
            return {"symbol": "".join(words[:-1-int(best)]),
                    "best_fit": norm(words[-2]) if best else None, "limits68": None}
    for i in range(len(words)-1, int(best), -1):
        found = LIMIT.fullmatch(norm("".join(words[i:])))
        if not found:
            continue
        if best and not re.fullmatch("-?" + NUMBER, norm(words[i-1])):
            continue
        return {"symbol": "".join(words[:i-int(best)]),
                "best_fit": norm(words[i-1]) if best else None,
                "limits68": {k: v for k, v in found.groupdict().items() if v is not None}}
    return {"issue": "unparsed"}


def extract(page):
    # Each vertical separator consists of one segment per physical table row.
    lines = [d["rect"] for d in page.get_drawings()
             if d["rect"].height > 12 and d["rect"].width < 1]
    cuts = sorted({r.x0 for r in lines})
    if len(cuts) != 2:
        raise ValueError("unexpected column dividers")
    bands = sorted((r.y0, r.y1) for r in lines if r.x0 == cuts[0])
    if len(bands) < 3 or len(bands)*2 != len(lines):
        raise ValueError("unexpected row dividers")
    words = page.get_text("words")
    heading = norm(" ".join(w[4] for w in words if w[1] < bands[0][0]-2))
    match = re.search(r"(\d+\.\d+)\s+(base .+)", heading)
    if not match:
        raise ValueError("missing analysis heading")
    section, tags = match.groups()
    before, _, post = tags.partition(" post ")
    best = any(w[4] == "Best" for w in words if w[1] < bands[1][0])
    rows = []
    for col, (x0, x1) in enumerate(zip([0]+cuts, cuts+[page.rect.width]), 1):
        for r, (top, bottom) in enumerate(bands[1:], 1):
            tokens = [w[4] for w in words if x0 <= (w[0]+w[2])/2 < x1
                      and top <= (w[1]+w[3])/2 < bottom]
            if tokens:
                rows.append({"id": f"{col}.{r}", "bbox": [round(x, 2) for x in (x0, top, x1, bottom)],
                             "raw": tokens, **cell(tokens, best)})
    footer = " ".join(w[4] for w in words if bands[-1][1] <= (w[1]+w[3])/2 < 890)
    convergence = re.search(r"R\s*-\s*1\s*=\s*(" + NUMBER + ")", norm(footer))
    if not rows or not convergence:
        raise ValueError("missing rows or convergence diagnostic")
    return dict(pdf_sha256=SHA, page=page.number+1, section=section, heading=tags,
                primary=before, post=post, best_fit_column=best, rows=rows,
                diagnostics_raw=footer, r_minus_1=convergence[1])
