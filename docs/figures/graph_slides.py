"""Rebuild with uv run --no-project --with rdflib --with cairosvg python docs/figures/graph_slides.py"""
from html import escape
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

import cairosvg
from rdflib import Graph, Namespace, RDF

OUT = Path(__file__).resolve().parent
g = Graph().parse(OUT.parents[1] / "kg/constraints/h0_w0wa.ttl")
C = Namespace("https://w3id.org/cosmo-onto#")
P = Namespace("http://www.w3.org/ns/prov#")
K = Namespace("https://example.org/cosmo-onto/kg/")
navy, teal, rust, grey, paper = "#142d40", "#007269", "#a4401d", "#456074", "#fafaf7"
parts = []


def text(x, y, s, size=26, color=navy, bold=False, anchor="middle"):
    parts.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" '
                 f'font-weight="{"bold" if bold else "normal"}" fill="{color}">{escape(s)}</text>')


def start(n, section, title):
    parts[:] = ['<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="900" '
                'viewBox="0 0 1600 900" font-family="DejaVu Sans">',
                f'<title>{escape(title)}</title><rect width="1600" height="900" fill="{paper}"/>']
    text(64, 62, f"COSMOONTO    /    {section}", 25, teal, True, "start")
    text(1536, 62, f"0{n}   /   03", 24, grey, anchor="end")
    text(60, 137, title, 53, navy, True, "start")


def node(x, y, label, sub="", color=navy, w=360, size=27):
    parts.append(f'<rect x="{x-w/2}" y="{y-53}" width="{w}" height="106" rx="18" fill="{color}"/>')
    text(x, y-3 if sub else y+9, label, size, "white", True)
    if sub:
        text(x, y+32, sub, 22, "white")


def arrow(x, y, dx, dy, label, color=grey, both=False):
    parts.append(f'<path d="M{x} {y}l{dx} {dy}" stroke="{color}" stroke-width="4"/>')
    angle = 0 if dx else (90 if dy > 0 else -90)
    for X, Y, a in [(x+dx, y+dy, angle)] + ([(x, y, angle+180)] if both else []):
        parts.append(f'<path transform="translate({X} {Y}) rotate({a})" d="M0 0L-17 -9V9Z" fill="{color}"/>')
    if dx:
        text(x+dx/2, y-16, label, 22, color)
    else:
        parts.append(f'<rect x="{x-6}" y="{y+dy/2-16}" width="12" height="32" fill="{paper}"/>')
        text(x, y+dy/2+8, label, 23, color)


def finish(name, caption, ref):
    parts.append('<path d="M64 760H1536" stroke="#bacacc" stroke-width="2"/>')
    text(64, 813, caption, 29, navy, True, "start")
    text(64, 861, ref, 23, grey, anchor="start")
    (OUT / f"graph-{name}.svg").write_text("\n".join(parts) + "\n</svg>\n")


def result(key):
    c = K[f"constraint/{key}-h0"]
    v, up, dn = [float(g.value(c, p)) for p in (C.centralValue, C.uncertaintyPlus, C.uncertaintyMinus)]
    assert up == dn
    return f"{v:.2f} ± {up:.2f}"


planck, desi = "planck2018-base", "desi-dr2-cmb-lcdm"
metric = K[f"tension/{planck}--{desi}-h0"]
sigma = float(g.value(metric, C.tensionSigma))
pr3, pr4 = K["data/planck-2018-ttteee"], K["data/planck-camspec-ttteee"]
assert (pr3, C.overlapsObservationsWith, pr4) in g
assert g.value(metric, K.sharesData).toPython() is False
for key, product in [(planck, pr3), (desi, pr4)]:
    assert (K[f"analysis/{key}"], P.used, product) in g
    assert (metric, C.comparesConstraint, K[f"constraint/{key}-h0"]) in g

# Identical coordinates let the speaker advance from types to individuals in place.
nodes = [
    ("CosmologicalParameter", "parameter/h0", "H₀", "Hubble constant"),
    ("CosmologicalModel", "model/flat-lcdm", "Flat ΛCDM", ""),
    ("DataRelease", "release/planck-npipe-pr4", "Planck PR4", "NPIPE"),
    ("ParameterConstraint", f"constraint/{desi}-h0", result(desi), "km s⁻¹ Mpc⁻¹"),
    ("InferenceProcess", f"analysis/{desi}", "DESI DR2 BAO + CMB", "Flat ΛCDM fit"),
    ("SurveyDataProduct", "data/planck-camspec-ttteee", "Planck TT, TE, EE", "ℓ ≥ 30"),
    ("TensionMetric", str(metric)[len(K):], "vs Planck 2018", "1D Gaussian comparison"),
    ("BoltzmannCode", "code/camb", "CAMB", ""),
    ("Likelihood", "code/camspec", "CamSpec", ""),
]
for i in [1, 2]:
    if i == 1:
        start(i, "CLASSES", "What sits behind a parameter constraint?")
    else:
        start(i, "INSTANCES", "Where does the DESI DR2 value come from?")
    for j, (cls, key, label, sub) in enumerate(nodes):
        assert (K[key], RDF.type, C[cls]) in g
        x, y = 235 + 565*(j % 3), 236 + 218*(j // 3)
        node(x, y, cls if i == 1 else label, "" if i == 1 else sub,
             teal if j in (3, 4, 5) else navy, size=24 if i == 1 else 27)
    for a, b, p, label in [(3, 4, P.wasGeneratedBy, "wasGeneratedBy"), (4, 5, P.used, "used"),
                           (3, 0, C.constrains, "constrains"), (4, 1, C.assumesModel, "assumesModel"),
                           (5, 2, C.fromRelease, "fromRelease"), (6, 3, C.comparesConstraint, "comparesConstraint"),
                           (4, 7, C.usesTheoryCode, "usesTheoryCode"), (5, 8, C.productLikelihood, "productLikelihood")]:
        assert (K[nodes[a][1]], p, K[nodes[b][1]]) in g
        x, y = 235 + 565*(a % 3), 236 + 218*(a // 3)
        if b == a+1:
            arrow(x+180, y, 205, 0, label)
        else:
            sign = 1 if b > a else -1
            arrow(x, y+53*sign, 0, 112*sign, label)
    if i == 1:
        finish("classes", "Follow the middle row: a constraint points to the analysis and the data it used.",
               "Selected classes and relations in the compilation. Arrows follow RDF predicates; namespaces omitted.")
    else:
        finish("desi", "The CMB input can be traced to a specific release, multipole cut and likelihood.",
               "DESI DR2 · arXiv:2503.14738v3, Table V. One of five input products shown; comparison added by CosmoOnto.")

start(3, "OBSERVATIONAL OVERLAP", "Different products can share observations")
for x, key, title, product in [(370, planck, "Planck 2018", "Planck PR3"), (1230, desi, "DESI DR2 BAO + CMB", "Planck PR4 · CamSpec")]:
    node(x, 235, result(key), "H₀  ·  km s⁻¹ Mpc⁻¹", teal, 510, 34)
    arrow(x, 288, 0, 90, "wasGeneratedBy")
    node(x, 431, title, "Flat ΛCDM", navy, 510, 31)
    arrow(x, 484, 0, 90, "used")
    node(x, 627, product, "TT, TE, EE", rust, 510, 31)
arrow(625, 627, 350, 0, "overlapsObservationsWith", rust, True)
text(800, 408, "Identical product IDs", 24, grey)
text(800, 450, "0 shared", 31, navy, True)
text(800, 732, f"ΔH₀ / √(σ₁² + σ₂²) = {sigma:.2f}   assumes zero covariance.", 31, rust, True)
finish("overlap", "The graph flags shared observations. Quantifying the tension needs their covariance.",
       "Planck · arXiv:1807.06209v4, Table 2     /     DESI · arXiv:2503.14738v3, Table V     /     Selected inputs shown.")

with TemporaryDirectory() as tmp:
    pages = []
    for name in ("classes", "desi", "overlap"):
        page = Path(tmp) / f"{name}.pdf"
        cairosvg.svg2pdf(url=str(OUT / f"graph-{name}.svg"), write_to=str(page))
        pages.append(page)
    run(["pdfunite", *pages, OUT / "graph-slides.pdf"], check=True)
