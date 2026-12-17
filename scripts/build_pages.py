"""Build the landing page, both explorers and the current ontology reference."""
import argparse
from pathlib import Path
from shutil import copyfile
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path, help="Output directory for the Pages artifact")
    site = parser.parse_args().destination.resolve()
    site.mkdir(parents=True, exist_ok=True)
    for script in ("kg/constraints/build_graph.py", "docs/explorer/export_data.py",
                   "kg/pla/baseline.py"):
        subprocess.run([sys.executable, script], cwd=ROOT, check=True)
    copyfile(ROOT / "docs/pages/index.html", site / "index.html")
    home = '<a href="../index.html" style="display:inline-block;padding:12px 16px">← CosmoOnto</a>'
    reference = site / "ontology/index.html"
    reference.parent.mkdir(exist_ok=True)
    subprocess.run([sys.executable, "-m", "pylode", "ontology/cosmo-onto.ttl",
                    "-o", reference, "-p", "ontpub", "-c", "true"], cwd=ROOT, check=True)
    html = reference.read_text(encoding="utf-8")
    content = '<div id="content">'
    if content not in html:
        raise ValueError("Unexpected pyLODE template")
    reference.write_text(html.replace(content, content + home, 1), encoding="utf-8")
    for slug, source in (("planck", "kg/pla/results/index.html"),
                         ("h0", "docs/explorer/index.html")):
        (site / slug).mkdir(exist_ok=True)
        html = (ROOT / source).read_text(encoding="utf-8")
        # Keep the original standalone explorers usable outside Pages.
        if "<header" not in html or "/*DATA*/[]" in html:
            raise ValueError(f"Unexpected explorer template: {source}")
        (site / slug / "index.html").write_text(
            html.replace("<header", home + "\n<header", 1), encoding="utf-8")


if __name__ == "__main__":
    main()
