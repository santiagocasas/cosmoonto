"""Package the saved SlideHouse deck and local demos as one offline HTML file."""
import argparse
from base64 import b64encode
import json
import mimetypes
from pathlib import Path
import re
from urllib.parse import unquote

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
DECK = HERE / "slides_cosmogold-2026-12-18"
DEMOS = {
    "planck": "kg/pla/results/index.html",
    "graph": "docs/graph/index.html",
    "h0": "docs/explorer/index.html",
}


def uri(folder, name):
    if name.startswith("data:"):
        return name
    path = (folder / unquote(name.split("?")[0])).resolve()
    if not path.is_relative_to(DECK):
        raise ValueError(f"Expected a local deck asset: {name}")
    mime = mimetypes.guess_type(path)[0] or "application/octet-stream"
    return f"data:{mime};base64," + b64encode(path.read_bytes()).decode()


def css(text, folder):
    def imported(match):
        path = folder / match[1]
        return css(path.read_text(), path.parent)

    def resource(match):
        name = match[1].strip("'\" ")
        # Unused SlideHouse editor icons reference the Slides CDN.
        if name.startswith(("//", "https:", "http:")):
            return "none"
        return 'url("' + uri(folder, name) + '")'

    text = re.sub(r'@import\s+url\(["\']?([^)"\']+)["\']?\);', imported, text)
    return re.sub(r'url\(([^)]+)\)', resource, text)


def package(source):
    # Speaker notes are private and unnecessary on the conference laptop.
    source = re.sub(r'<aside class="notes">.*?</aside>', "", source, flags=re.S)
    source = re.sub(r'(<style\b[^>]*>)(.*?)(</style>)',
                    lambda m: m[1] + css(m[2], DECK) + m[3], source, flags=re.S)
    source = re.sub(r'<link [^>]*href="([^"]+\.css)"[^>]*>',
                    lambda m: "<style>" + css((DECK / m[1]).read_text(),
                                              (DECK / m[1]).parent) + "</style>", source)
    source = re.sub(r'(<img\b[^>]*?\s(?:data-)?src=")([^"]+)"',
                    lambda m: m[1] + uri(DECK, m[2]) + '"', source)
    # offline-v2.css already imports the theme fonts. Prevent the runtime
    # from fetching a second copy relative to the organizer's filesystem.
    source = source.replace("Reveal.initialize({", """
Object.values(SL.fonts.FAMILIES).forEach(font => { font.loaded = true; });
Reveal.initialize({""")
    source = re.sub(r'<script src="([^"]+)"></script>',
                    lambda m: '<script src="' + uri(DECK, m[1]) + '"></script>', source)
    for key in (*DEMOS, "mass", "overlap"):
        if f'data-block-id="demo-{key}"' not in source:
            raise ValueError(f"Missing demo-{key} placeholder; check the saved deck")
    demos = {key: (ROOT / path).read_text() for key, path in DEMOS.items()}
    # Keep nested script end tags invisible to the outer HTML parser.
    payload = json.dumps(demos, ensure_ascii=False).replace("<", r"\u003c")
    controls = (HERE / "demo_overlay.html").read_text().replace("/*DEMOS*/", payload)
    return source.rsplit("</body>", 1)[0] + controls + "\n</body></html>\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    if args.output.suffix.lower() != ".html" or args.output.exists():
        parser.error("Choose a new .html filename; existing exports are never overwritten.")
    html = package((DECK / "index.html").read_text())
    with args.output.open("x", encoding="utf-8") as file:
        file.write(html)
    print(f"{args.output} ({args.output.stat().st_size / 1e6:.1f} MB)")
