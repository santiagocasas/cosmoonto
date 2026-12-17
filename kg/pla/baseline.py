#!/usr/bin/env python3
# /// script
# dependencies = ["rdflib", "pyyaml", "pymupdf>=1.25"]
# ///
"""Join the published table index to CosmoMC components and local PDF cells."""
import argparse
import csv
import gzip
import hashlib
import json
from pathlib import Path

from rdflib import Literal, RDF, URIRef
import build_pla as pla
import annotations as ann
import typography
from build_pla import COSMO as C, DCT, EX, HERE, PLA, PROV
from table_cells import SHA, extract

PDF = "https://wiki.cosmos.esa.int/planck-legacy-archive/images/4/43/Baseline_params_table_2018_68pc_v2.pdf"
RESULT = HERE / "results"
CELLS = RESULT / "tables.jsonl.gz"
# Conservative exact symbol allowlist. No inference from PDF row position or agent labels.
PARAMS = ann.SYMBOLS

# These model tags have no unambiguous entry in the numerical plot allowlist.
EXTRA = {"yhe": "Yₚ", "alpha1": "α₋₁", "nrunrun": "d²nₛ/d ln k²"}


def model_roles(model):
    """Roles belong to a parameter in a model, never to its symbol globally."""
    extensions = set(model.split("_")[1:])
    roles = {}
    for key, (_, _, _, rule, default) in ann.PARAMETERS.items():
        if rule == "derived":
            continue
        if rule == "sampled":
            roles[key] = "baseline"
        elif rule in extensions:
            roles[key] = "extension"
        elif default is not None:
            roles[key] = "fixed"
    for key in EXTRA:
        if key in extensions:
            roles[key] = "extension"
    if "yhe" not in extensions:
        roles["yhe"] = "BBN"
    if {k for k, v in roles.items() if v == "extension"} != extensions:
        raise ValueError(f"Unmapped model extension: {model}")
    return roles


def add_roles(g, model, roles):
    subject = PLA[f"model/{model}"]
    for key, role in roles.items():
        param = pla.param_iri(key)
        if role == "fixed":
            setting = PLA[f"model/{model}/fixed/{key}"]
            g.add((subject, EX.fixedSetting, setting))
            g.add((setting, EX.parameter, param))
            g.add((setting, EX.baselineValue, Literal(ann.PARAMETERS[key][4])))
        elif role == "BBN":
            g.add((subject, EX.determinedByBBN, param))
        else:
            g.add((subject, EX.sampledParameter, param))


def index():
    with (HERE / "analyses.csv").open() as f:
        rows = list(csv.DictReader(f))
    if [int(r["pdf_page"]) for r in rows] != list(range(10, 342)):
        raise ValueError("Missing or repeated PDF page")
    return rows


def load(cache, pdf):
    """Prefer worker tables. A PDF fallback is opt-in. Never write into a worker folder."""
    doc = None
    for r in index():
        n = int(r["pdf_page"])
        path = cache / f"{n:03}" / "table.json"
        if path.exists():
            yield json.loads(path.read_text())
        elif pdf:
            if doc is None:
                import pymupdf
                if hashlib.sha256(pdf.read_bytes()).hexdigest() != SHA:
                    raise ValueError("Wrong baseline PDF")
                doc = pymupdf.open(pdf)
            yield extract(doc[n-1])
        else:
            raise FileNotFoundError(path)


def assemble(tables):
    g = pla.build()
    pdf = URIRef(PDF)
    g.add((pdf, EX.sha256, Literal(SHA)))
    published = {}
    records = []
    for r, t in zip(index(), tables, strict=True):
        n = int(r["pdf_page"])
        if (t["pdf_sha256"], t["page"], t["heading"], t["section"], t["best_fit_column"]) != (
                SHA, n, r["heading"], r["section"], r["best_fit_column"] == "True"):
            raise ValueError(f"Stale table on page {n}")
        name = "_".join(t["heading"].split())
        parts = pla.parse_chain_name(name)
        if (t["primary"] != r["before_post"] or t["post"] != r["importance_sampled_tags"]
                or "_".join(parts["post"]) != t["post"].replace(" ", "_")):
            raise ValueError(f"Stage mismatch on page {n}")
        run = pla.add_chain(g, name, "", URIRef(pla.SPEC["source"]["grid"]))
        if name in published:
            raise ValueError(f"Duplicate chain: {name}")
        published[name] = n
        g.add((run, DCT.source, pdf))
        g.add((run, EX.pdfPage, Literal(n)))
        g.add((run, EX.tableSection, Literal(t["section"])))
        g.add((run, EX.tableRowCount, Literal(len(t["rows"]))))
        parent = name.split("_post_")[0]
        if parent != name:
            g.add((run, PROV.wasInformedBy, PLA[f"chain/{parent}"]))
        data = dict(page=n, model="_".join(parts["model"]), chain=name,
                    primary=parts["sampled"], post=parts["post"], parent=published[parent],
                    rows=len(t["rows"]), values={}, bounds={})
        data["roles"] = model_roles(data["model"])
        add_roles(g, data["model"], data["roles"])
        for cell in t["rows"]:
            param = PARAMS.get(cell.get("symbol"))
            limits = cell.get("limits68")
            if not param or not limits:
                continue
            if ann.PARAMETERS[param][3] == "derived":
                data["roles"][param] = "derived"
                g.add((run, EX.reportsDerivedParameter, pla.param_iri(param)))
            if param in data["values"] or param in data["bounds"]:
                raise ValueError(f"Ambiguous {param} on page {n}")
            node = PLA[f"table/{n}/{cell['id']}"]
            g.add((node, PROV.wasGeneratedBy, run))
            g.add((node, PROV.wasDerivedFrom, URIRef(f"{PDF}#page={n}")))
            g.add((node, EX.printedTokens, Literal(" ".join(cell["raw"]))))
            g.add((node, EX.sourceLine, Literal(f"Planck 2018 68% v2 p.{n} cell {cell['id']}")))
            if "bound" in limits:
                data["bounds"][param] = [limits["direction"], limits["bound"], cell["id"]]
                g.add((node, RDF.type, EX.OneSidedLimit))
                g.add((node, EX.limitParameter, pla.param_iri(param)))
                predicate = EX.lowerBound if limits["direction"] == ">" else EX.upperBound
                g.add((node, predicate, Literal(float(limits["bound"]))))
                continue
            up = limits.get("error") or limits["plus"]
            down = limits.get("error") or limits["minus"]
            if min(float(up), float(down)) <= 0:
                raise ValueError(f"Non-positive error on page {n}")
            data["values"][param] = [limits["value"], up, down, cell["id"]]
            for predicate, value in [
                (RDF.type, C.ParameterConstraint),
                (C.constrains, pla.param_iri(param)), (C.centralValue, Literal(float(limits["value"]))),
                (C.uncertaintyPlus, Literal(float(up))), (C.uncertaintyMinus, Literal(float(down))),
            ]:
                g.add((node, predicate, value))
        records.append(data)
    return g, records


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path)
    parser.add_argument("--annotations", type=Path, help="Import a complete candidate cache")
    parser.add_argument("--fonts", type=Path, help="Refresh label font evidence from the original PDF")
    parser.add_argument("--pdf", type=Path, help="Fill missing cached pages only")
    args = parser.parse_args()
    if args.cache or args.pdf:
        tables = list(load(args.cache or HERE.parents[1]/"swarm/out/planck2018", args.pdf))
    else:
        with gzip.open(CELLS, "rt") as f:
            tables = [json.loads(line) for line in f]
    graph, data = assemble(tables)
    if args.annotations:
        ann.consolidate(args.annotations, tables)
    if args.fonts:
        typography.extract_fonts(args.fonts)
    with gzip.open(ann.ARCHIVE, "rt") as f, gzip.open(typography.FONTS, "rt") as fonts:
        for t, d, line, font in zip(tables, data, f, fonts, strict=True):
            d["audit"] = ann.audit(t, json.loads(line))
            evidence = json.loads(font)
            if (evidence["page"] != t["page"] or evidence["pdf_sha256"] != SHA
                    or set(evidence["rows"]) != {x["id"] for x in t["rows"]}):
                raise ValueError(f"Stale font evidence p. {t['page']}")
            for row, cell in zip(d["audit"]["rows"], t["rows"], strict=True):
                row.extend(evidence["rows"][row[0]])
                row.append(cell.get("symbol"))
                if cell.get("symbol") == "YP":
                    limits = cell["limits68"]
                    d.setdefault("helium", {})[row[6]] = [
                        limits["value"], limits.get("error") or limits["plus"],
                        limits.get("error") or limits["minus"], row[0]]
    if args.cache or args.pdf:
        raw = "".join(json.dumps(t, ensure_ascii=False, separators=(",", ":"))+"\n" for t in tables)
        CELLS.write_bytes(gzip.compress(raw.encode(), mtime=0))
    graph.serialize(RESULT/"baseline.ttl", format="turtle")
    template = (HERE/"explorer.html").read_text().replace("%%GETDIST%%", typography.SOURCE)
    template = template.replace("%%PDF%%", PDF).replace("/*GLOSSARY*/{}", json.dumps(ann.PARAMETERS))
    template = template.replace("/*EXTRA*/{}", json.dumps(EXTRA))
    (RESULT/"index.html").write_text(template.replace("/*DATA*/[]", json.dumps(data).replace("<", "\\u003c")))
    print(len(data), "tables;", sum(r["rows"] for r in data), "rows;",
          sum(len(r["values"]) for r in data), "mapped intervals;", len(graph), "triples")


if __name__ == "__main__":
    main()
