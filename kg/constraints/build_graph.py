"""Convert the hand-transcribed compilation into a knowledge graph (Turtle).

    python kg/constraints/build_graph.py            # writes kg/constraints/h0_w0wa.ttl

Mapping (ontology term <- YAML field)
    cosmo:InferenceProcess      <- one analysis
    prov:used                   <- datasets (cosmo:SurveyDataProduct)
    cosmo:assumesModel          <- model
    cosmo:usesPrior             <- external_priors and model_priors
    cosmo:fromRelease / productLikelihood / multipoleSelection <- products
    cosmo:overlapsObservationsWith <- observation_overlap (distinct products)
    cosmo:usesTheoryCode / usesSampler / employsLikelihood <- codes
    prov:wasInformedBy          <- depends_on (shared upstream analysis)
    cosmo:ParameterConstraint   <- one entry of `constraints`, prov:wasGeneratedBy the analysis
    ex:sourceLine               <- source_lines: cited lines whose quotes contain the
                                   value and errors (any parameter); metadata checks
                                   stay in ex:needsVerification / ex:toVerify
    cosmo:TensionMetric         <- computed here for every pair of constraints on the
                                   same parameter under the same model (1D Gaussian)

No cosmo:inTensionWith triple is asserted. Whether a metric counts as "a tension"
is a threshold decision and belongs in a declared rule, not in the data.
"""
from __future__ import annotations

import itertools
import math
import pathlib
import re
import sys
from decimal import Decimal

import yaml
from rdflib import RDF, RDFS, SKOS, XSD, Graph, Literal, Namespace, URIRef

HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE.parents[1]))
from swarm.tools.validate import matches_review  # noqa: E402

NUMERIC = ("value", "err_stat", "err_sys", "err_plus", "err_minus")
COSMO = Namespace("https://w3id.org/cosmo-onto#")
EX = Namespace("https://example.org/cosmo-onto/kg/")
PROV = Namespace("http://www.w3.org/ns/prov#")
DCT = Namespace("http://purl.org/dc/terms/")

CODE_PROPS = {
    "boltzmann": (COSMO.usesTheoryCode, COSMO.BoltzmannCode),
    "sampler": (COSMO.usesSampler, COSMO.Sampler),
    "likelihood": (COSMO.employsLikelihood, COSMO.Likelihood),
}


def slug(s: str) -> str:
    return "".join(ch if ch.isalnum() else "-" for ch in str(s).lower()).strip("-")


def total_errors(c: dict) -> tuple[float, float]:
    if "err_stat" in c:
        e = math.sqrt(sum(c.get(k, 0.0) ** 2 for k in ("err_stat", "err_sys", "err_other")))
        return e, e
    return c["err_plus"], c["err_minus"]


def n_sigma(a, b) -> float:
    (va, (ap, am)), (vb, (bp, bm)) = a, b
    if va < vb:
        return (vb - va) / math.hypot(ap, bm)
    return (va - vb) / math.hypot(am, bp)


def source_lines(a: dict, c: dict) -> list[str]:
    """The constraint's cited lines, after checking their quotes contain its value, errors and interval."""
    quotes = c.get("source_lines")
    if not quotes:
        return []
    version = f"{a['source']['arxiv']}{a['source'].get('version', '')}"
    excerpt = "\n".join(quote for _, _, quote in quotes)
    row = {"parameter": c["parameter"], **{k: Decimal(str(c[k])) for k in NUMERIC if k in c}}
    cl = a.get("cl", 68)
    if not matches_review(row, excerpt) or (cl not in (None, 68) and not re.search(
            rf"(?<![\d.]){re.escape(str(cl))}\s*\\?%", excerpt)):
        raise ValueError(f"{a['id']}: source_lines do not match {row} (cl={cl})")
    return [f"arXiv:{version} {name} line {line}" for name, line, _ in quotes]


def build(path: pathlib.Path) -> Graph:
    data = yaml.safe_load(path.read_text())
    g = Graph()
    for p, ns in (("cosmo", COSMO), ("ex", EX), ("prov", PROV), ("dcterms", DCT)):
        g.bind(p, ns)

    method = EX["method/gaussian-1d"]
    g.add((method, RDF.type, COSMO.TensionMethod))
    g.add((method, RDFS.label, Literal("1D Gaussian difference, facing errors, no shared-data correction")))

    products = data.get("products", {})
    used = {d for a in data["analyses"] for d in a["datasets"]}
    for name in used:
        ds = EX[f"data/{slug(name)}"]
        g.add((ds, RDF.type, COSMO.SurveyDataProduct))
        g.add((ds, RDFS.label, Literal(name)))
        meta = products.get(name, {})
        if "label" in meta:
            g.add((ds, SKOS.prefLabel, Literal(meta["label"])))
        if "source" in meta:
            g.add((ds, DCT.source, URIRef(f"https://arxiv.org/abs/{meta['source']}")))
        if "release" in meta:
            release = EX[f"release/{slug(meta['release'])}"]
            g.add((release, RDF.type, COSMO.DataRelease))
            g.add((release, RDFS.label, Literal(meta["release"])))
            g.add((ds, COSMO.fromRelease, release))
        if "multipoles" in meta:
            g.add((ds, COSMO.multipoleSelection, Literal(meta["multipoles"])))
        if "likelihood" in meta:
            likelihood = EX[f"code/{slug(meta['likelihood'])}"]
            g.add((likelihood, RDF.type, COSMO.Likelihood))
            g.add((likelihood, RDFS.label, Literal(meta["likelihood"])))
            g.add((ds, COSMO.productLikelihood, likelihood))

    for group in data.get("observation_overlap", []):
        if set(group) - used or len(set(group)) != len(group):
            raise ValueError(f"Unknown or duplicate product in overlap group: {group}")
        # Materialize both directions for clients without an OWL reasoner.
        for left, right in itertools.permutations(group, 2):
            g.add((EX[f"data/{slug(left)}"], COSMO.overlapsObservationsWith,
                   EX[f"data/{slug(right)}"]))

    constraints = []  # (uri, parameter, model, (value, errors), analysis dict)
    for a in data["analyses"]:
        run = EX[f"analysis/{a['id']}"]
        g.add((run, RDF.type, COSMO.InferenceProcess))
        g.add((run, RDFS.label, Literal(a["label"])))
        src = a["source"]
        g.add((run, DCT.source, URIRef(f"https://arxiv.org/abs/{src['arxiv']}{src.get('version', '')}")))
        if "doi" in src:
            g.add((run, DCT.identifier, URIRef(f"https://doi.org/{src['doi']}")))
        g.add((run, EX.needsVerification, Literal(bool(a["to_verify"]))))
        for note in a.get("to_verify") or []:
            g.add((run, EX.toVerify, Literal(str(note))))
        g.add((run, EX.probeClass, Literal(a["probe_class"])))
        if a.get("route"):
            g.add((run, EX.route, Literal(a["route"])))

        model = EX[f"model/{slug(a['model'])}"]
        g.add((model, RDF.type, COSMO.CosmologicalModel))
        g.add((model, RDFS.label, Literal(a["model"])))
        g.add((run, COSMO.assumesModel, model))

        for d in a["datasets"]:
            ds = EX[f"data/{slug(d)}"]
            g.add((run, PROV.used, ds))
            for likelihood in g.objects(ds, COSMO.productLikelihood):
                g.add((run, COSMO.employsLikelihood, likelihood))

        priors = a.get("external_priors", []) + a.get("model_priors", [])
        for i, pr in enumerate(priors):
            prior = EX[f"prior/{a['id']}-{i}"]
            g.add((prior, RDF.type, COSMO.PriorSpecification))
            desc = ", ".join(f"{k}={v}" for k, v in pr.items())
            g.add((prior, RDFS.label, Literal(desc)))
            g.add((run, COSMO.usesPrior, prior))

        for kind, name in (a.get("codes") or {}).items():
            prop, cls = CODE_PROPS[kind]
            code = EX[f"code/{slug(name)}"]
            g.add((code, RDF.type, cls))
            g.add((code, RDFS.label, Literal(name)))
            g.add((run, prop, code))

        for dep in a.get("depends_on", []):
            g.add((run, PROV.wasInformedBy, EX[f"analysis/{dep}"]))

        for c in a["constraints"]:
            if c["value"] is None:
                continue
            par = EX[f"parameter/{slug(c['parameter'])}"]
            g.add((par, RDF.type, COSMO.CosmologicalParameter))
            g.add((par, RDFS.label, Literal(c["parameter"])))
            con = EX[f"constraint/{a['id']}-{slug(c['parameter'])}"]
            ep, em = total_errors(c)
            g.add((con, RDF.type, COSMO.ParameterConstraint))
            g.add((con, RDFS.label, Literal(f"{c['parameter']} from {a['label']}")))
            g.add((con, COSMO.constrains, par))
            g.add((con, COSMO.centralValue, Literal(c["value"], datatype=XSD.double)))
            g.add((con, COSMO.uncertaintyPlus, Literal(round(ep, 4), datatype=XSD.double)))
            g.add((con, COSMO.uncertaintyMinus, Literal(round(em, 4), datatype=XSD.double)))
            g.add((con, PROV.wasGeneratedBy, run))
            if a.get("cl", 68) is None:
                g.add((con, EX.intervalUnconfirmed, Literal(True)))
            g.add((con, DCT.bibliographicCitation, Literal(f"arXiv:{src['arxiv']} {c.get('loc', '')}".strip())))
            for line in source_lines(a, c):
                g.add((con, EX.sourceLine, Literal(line)))
            constraints.append((con, c["parameter"], a["model"], (c["value"], (ep, em)), a))

    # Tension metrics: same parameter, any pair of models (the model pair is recoverable from the graph).
    for (ua, pa, ma, va, aa), (ub, pb, mb, vb, ab) in itertools.combinations(constraints, 2):
        # An explicitly unknown interval cannot serve as a Gaussian sigma.
        if pa != pb or aa.get("cl", 68) is None or ab.get("cl", 68) is None:
            continue
        tm = EX[f"tension/{aa['id']}--{ab['id']}-{slug(pa)}"]
        g.add((tm, RDF.type, COSMO.TensionMetric))
        g.add((tm, COSMO.comparesConstraint, ua))
        g.add((tm, COSMO.comparesConstraint, ub))
        g.add((tm, COSMO.usesTensionMethod, method))
        g.add((tm, COSMO.tensionSigma, Literal(round(n_sigma(va, vb), 2), datatype=XSD.double)))
        shared = set(aa["datasets"]) & set(ab["datasets"])
        g.add((tm, EX.sharesData, Literal(bool(shared))))
        g.add((tm, EX.sameModel, Literal(ma == mb)))
    return g


if __name__ == "__main__":
    graph = build(HERE / "h0_w0wa.yaml")
    out = HERE / "h0_w0wa.ttl"
    graph.serialize(out, format="turtle")
    counts = {}
    for _, _, o in graph.triples((None, RDF.type, None)):
        counts[o.split("#")[-1]] = counts.get(o.split("#")[-1], 0) + 1
    print(f"{len(graph)} triples -> {out}")
    for k, v in sorted(counts.items(), key=lambda kv: -kv[1]):
        print(f"  {v:4d}  {k}")
