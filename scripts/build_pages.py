"""Build the landing page, explorers, ontology graph and versioned reference."""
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
    graph = ROOT / "docs/graph/index.html"
    graph.parent.mkdir(exist_ok=True)
    subprocess.run([sys.executable, "-I", "scripts/graph_view/build.py",
                    "ontology/cosmo-onto.ttl", "scripts/graph_view/vis-network.min.js",
                    graph], cwd=ROOT, check=True)
    (site / "graph").mkdir(exist_ok=True)
    copyfile(graph, site / "graph/index.html")
    home = '<a href="../index.html" style="display:inline-block;padding:12px 16px">← CosmoOnto</a>'
    reference = site / "ontology/index.html"
    subprocess.run(["bash", "publish/build_site.sh", "--out", reference.parent,
                    "--python", sys.executable], cwd=ROOT, check=True)
    html = reference.read_text(encoding="utf-8")
    content = '<div id="content">'
    if content not in html:
        raise ValueError("Unexpected pyLODE template")
    graph_link = '<a href="../graph/index.html">Explore the interactive graph →</a>'
    reference.write_text(html.replace(content, content + home + graph_link, 1), encoding="utf-8")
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
