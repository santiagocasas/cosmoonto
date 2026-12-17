"""Build the PLA 2018 worked example graph and its shared-data report.

    python kg/pla/build_pla.py            # writes kg/pla/pla-2018.ttl and kg/pla/results/shared-data.md

Mapping (ontology term <- YAML section of pla_2018.yaml)
    skos:Concept in pla:datasetTags        <- tags (definitions verbatim from the PLA table)
    skos:broader                           <- tags[].group (taxonomy)
    cosmo:Likelihood, cosmo:hasTag         <- likelihoods
    cosmo:SurveyDataProduct                <- products (productLikelihood, fromRelease,
                                              multipoleSelection, spectraSelection)
    cosmo:PriorSpecification, cosmo:priorOn <- priors
    cosmo:overlapsObservationsWith         <- overlap_groups (all pairs, both directions)
    cosmo:subsetOf                         <- subsets (also asserted as overlaps)
    cosmo:InferenceProcess, cosmo:DataCombination,
    cosmo:hasComponent / addedByImportanceSampling <- chains, parsed by parse_chain_name()
"""
from __future__ import annotations

import itertools
import pathlib

import yaml
from rdflib import RDF, RDFS, SKOS, Graph, Literal, Namespace, URIRef

HERE = pathlib.Path(__file__).parent
COSMO = Namespace("https://w3id.org/cosmo-onto#")
EX = Namespace("https://example.org/cosmo-onto/kg/")
PLA = Namespace("https://example.org/cosmo-onto/kg/pla/")
PROV = Namespace("http://www.w3.org/ns/prov#")
DCT = Namespace("http://purl.org/dc/terms/")

SPEC = yaml.safe_load((HERE / "pla_2018.yaml").read_text())
COSMOONTO_NOTE = "Written by CosmoOnto, not taken from the PLA table."
CMB_SPECTRA_GROUPS = {"planck-highl", "planck-lowl"}


def tag_iri(tag: str) -> URIRef:
    return PLA[f"tag/{tag}"]


def like_iri(name: str) -> URIRef:
    return PLA[f"likelihood/{name}"]


def prior_iri(name: str) -> URIRef:
    return PLA[f"prior/{name}"]


def product_iri(name: str) -> URIRef:
    return EX[f"data/{name}"]


def release_iri(name: str) -> URIRef:
    return EX[f"release/{name}"]


def param_iri(name: str) -> URIRef:
    return EX[f"parameter/{name.lower()}"]


def parse_chain_name(name: str, spec: dict = SPEC) -> dict:
    """Split a grid chain name into model tags, sampled components and importance components.

    Grammar (from paramgrid/batchjob.py): <base>[_<param>...]_<data tags>[_post_<data tags>].
    A high-ℓ Planck tag takes the spectra tag that follows it (plikHM_TTTEEE).
    The tag `lensing` stands for two different likelihoods: with CMB power spectra in the
    combination the grid uses lensing.ini, without them lensonly.ini (CMB-marginalised).
    """
    tokens = name.split("_")
    if tokens[0] != "base":
        raise ValueError(f"{name}: chain names start with 'base'")
    model, i = ["base"], 1
    while i < len(tokens) and tokens[i] in spec["model_tags"]:
        model.append(tokens[i])
        i += 1
    sampled, post, current = [], [], None
    current = sampled
    while i < len(tokens):
        t = tokens[i]
        if t == "post":
            if not sampled or current is post or i == len(tokens) - 1:
                raise ValueError(f"{name}: misplaced post")
            current = post
        elif t in spec["tags"]:
            if i + 1 < len(tokens) and tokens[i + 1] in spec["spectra_tags"]:
                t = f"{t}_{tokens[i + 1]}"
                i += 1
            current.append(t)
        else:
            raise ValueError(f"{name}: unknown tag {t!r}")
        i += 1
    if not sampled:
        raise ValueError(f"{name}: no sampled components")
    return {"model": model, "sampled": sampled, "post": post}


def resolve(tag: str, has_cmb_spectra: bool, spec: dict = SPEC) -> list[tuple[str, str]]:
    """Map a (tag or tag_spectra) to [(kind, component id)]."""
    if tag in spec["priors"]:
        return [("prior", tag)]
    if tag == "lensing":
        return [("likelihood", "lensing" if has_cmb_spectra else "lensonly")]
    hits = [k for k, v in spec["likelihoods"].items()
            if k == tag or (v["tag"] == tag and "spectra" not in v and k != "lensonly")]
    if not hits:
        raise ValueError(f"no component for tag {tag!r}")
    return [("likelihood", h) for h in hits]


def base_tag(token: str) -> str:
    return token.split("_")[0]


def build() -> Graph:
    s = SPEC
    g = Graph()
    for p, ns in [("cosmo", COSMO), ("ex", EX), ("pla", PLA), ("prov", PROV), ("dcterms", DCT), ("skos", SKOS)]:
        g.bind(p, ns)
    table = URIRef(s["source"]["table"])
    grid = URIRef(s["source"]["grid"])

    # Glossary and taxonomy
    scheme = PLA["datasetTags"]
    g.add((scheme, RDF.type, SKOS.ConceptScheme))
    g.add((scheme, SKOS.prefLabel, Literal("Planck Legacy Archive 2018 dataset tags", lang="en")))
    g.add((scheme, DCT.source, table))
    for gid, label in s["groups"].items():
        c = PLA[f"group/{gid}"]
        g.add((c, RDF.type, SKOS.Concept))
        g.add((c, SKOS.prefLabel, Literal(label, lang="en")))
        g.add((c, SKOS.definition, Literal(label, lang="en")))
        g.add((c, SKOS.editorialNote, Literal(COSMOONTO_NOTE, lang="en")))
        g.add((c, SKOS.inScheme, scheme))
        g.add((c, SKOS.topConceptOf, scheme))
    for tag, t in s["tags"].items():
        c = tag_iri(tag)
        g.add((c, RDF.type, SKOS.Concept))
        g.add((c, SKOS.prefLabel, Literal(tag)))
        g.add((c, SKOS.notation, Literal(tag)))
        g.add((c, SKOS.definition, Literal(t["definition"], lang="en")))
        g.add((c, SKOS.inScheme, scheme))
        g.add((c, SKOS.broader, PLA[f"group/{t['group']}"]))
        g.add((c, DCT.source, table))
    for sub, label in [("spectraTags", "CMB spectra tags"), ("modelTags", "Model tags")]:
        g.add((PLA[sub], RDF.type, SKOS.ConceptScheme))
        g.add((PLA[sub], SKOS.prefLabel, Literal(label, lang="en")))
    for tag, d in s["spectra_tags"].items():
        c = tag_iri(tag)
        g.add((c, RDF.type, SKOS.Concept))
        for p, o in [(SKOS.prefLabel, Literal(tag)), (SKOS.notation, Literal(tag)),
                     (SKOS.definition, Literal(d, lang="en")), (SKOS.inScheme, PLA.spectraTags),
                     (SKOS.editorialNote, Literal(COSMOONTO_NOTE, lang="en"))]:
            g.add((c, p, o))
    for tag, m in s["model_tags"].items():
        c = tag_iri(tag)
        g.add((c, RDF.type, SKOS.Concept))
        for p, o in [(SKOS.prefLabel, Literal(tag)), (SKOS.notation, Literal(tag)),
                     (SKOS.definition, Literal(m["definition"], lang="en")), (SKOS.inScheme, PLA.modelTags),
                     (SKOS.editorialNote, Literal(COSMOONTO_NOTE, lang="en"))]:
            g.add((c, p, o))
    for pid, label in s["parameters"].items():
        g.add((param_iri(pid), RDF.type, COSMO.CosmologicalParameter))
        g.add((param_iri(pid), RDFS.label, Literal(label, lang="en")))

    # Releases, products, likelihoods, priors
    for rid, label in s["releases"].items():
        g.add((release_iri(rid), RDF.type, COSMO.DataRelease))
        g.add((release_iri(rid), RDFS.label, Literal(label)))
    for pid, p in s["products"].items():
        n = product_iri(pid)
        g.add((n, RDF.type, COSMO.SurveyDataProduct))
        g.add((n, RDFS.label, Literal(p["label"], lang="en")))
        g.add((n, COSMO.fromRelease, release_iri(p["release"])))
        if "multipoles" in p:
            g.add((n, COSMO.multipoleSelection, Literal(p["multipoles"])))
        if "spectra" in p:
            g.add((n, COSMO.spectraSelection, Literal(p["spectra"])))
    for lid, l in s["likelihoods"].items():
        n = like_iri(lid)
        g.add((n, RDF.type, COSMO.Likelihood))
        g.add((n, RDFS.label, Literal(lid)))
        g.add((n, COSMO.hasTag, tag_iri(l["tag"])))
        if "spectra" in l:
            g.add((n, COSMO.hasTag, tag_iri(l["spectra"])))
        g.add((n, RDFS.comment, Literal(f"CosmoMC grid configuration: {l['config']}", lang="en")))
        g.add((n, DCT.source, grid))
        g.add((product_iri(l["product"]), COSMO.productLikelihood, n))
    for pid, p in s["priors"].items():
        n = prior_iri(pid)
        g.add((n, RDF.type, COSMO.PriorSpecification))
        g.add((n, RDFS.label, Literal(pid)))
        g.add((n, COSMO.hasTag, tag_iri(p["tag"])))
        if "scale" in p:
            g.add((n, EX.parameterScale, Literal(p["scale"])))
        g.add((n, RDFS.comment, Literal(f"CosmoMC grid configuration: {p['config']}", lang="en")))
        g.add((n, DCT.source, grid))
        for par in p["params"]:
            g.add((n, COSMO.priorOn, param_iri(par)))

    # Shared observations
    for grp in s["overlap_groups"]:
        for a, b in itertools.permutations(grp["members"], 2):
            g.add((product_iri(a), COSMO.overlapsObservationsWith, product_iri(b)))
    for a, b, why in s["subsets"]:
        g.add((product_iri(a), COSMO.subsetOf, product_iri(b)))
        g.add((product_iri(a), COSMO.overlapsObservationsWith, product_iri(b)))
        g.add((product_iri(b), COSMO.overlapsObservationsWith, product_iri(a)))
    for a, b, why in s["not_asserted"]:
        g.add((product_iri(a), SKOS.editorialNote, Literal(f"Not linked to {b}: {why}", lang="en")))

    # Convention: chains
    for ch in s["chains"]:
        add_chain(g, ch["name"], ch["grid_group"], grid)
    return g


def add_chain(g: Graph, name: str, grid_group: str, grid: URIRef, spec: dict = SPEC) -> URIRef:
    parsed = parse_chain_name(name, spec)
    all_tokens = parsed["sampled"] + parsed["post"]
    has_cmb = any(spec["tags"][base_tag(t)]["group"] in CMB_SPECTRA_GROUPS for t in all_tokens)
    run, combo = PLA[f"chain/{name}"], PLA[f"combination/{name}"]
    model = PLA[f"model/{'_'.join(parsed['model'])}"]

    g.add((model, RDF.type, COSMO.CosmologicalModel))
    g.add((model, RDFS.label, Literal("_".join(parsed["model"]))))
    for m in parsed["model"]:
        g.add((model, COSMO.hasTag, tag_iri(m)))
        if "parameter" in spec["model_tags"][m]:
            g.add((model, COSMO.hasParameter, param_iri(spec["model_tags"][m]["parameter"])))

    g.add((combo, RDF.type, COSMO.DataCombination))
    data_tag = name[len("_".join(parsed["model"])) + 1:]
    g.add((combo, RDFS.label, Literal(data_tag)))
    g.add((run, RDF.type, COSMO.InferenceProcess))
    g.add((run, RDFS.label, Literal(name)))
    if grid_group:
        g.add((run, DCT.source, grid))
        g.add((run, RDFS.comment, Literal(f"Illustrative grid configuration, group '{grid_group}'.", lang="en")))
    g.add((run, COSMO.assumesModel, model))
    g.add((run, COSMO.usesDataCombination, combo))
    for stage, prop in [("sampled", COSMO.hasComponent), ("post", COSMO.addedByImportanceSampling)]:
        for tok in parsed[stage]:
            for kind, cid in resolve(tok, has_cmb, spec):
                if kind == "prior":
                    node = prior_iri(cid)
                    g.add((run, COSMO.usesPrior, node))
                else:
                    node = like_iri(cid)
                    g.add((run, COSMO.employsLikelihood, node))
                    g.add((run, PROV.used, product_iri(spec["likelihoods"][cid]["product"])))
                is_filter = stage == "post" and spec["priors"].get(cid, {}).get("post_filter")
                g.add((combo, COSMO.appliedByFiltering if is_filter else prop, node))
    if not any(g.objects(run, PROV.used)):
        raise ValueError(f"{name}: no data product")
    return run


def short(iri) -> str:
    return str(iri).rsplit("/", 1)[-1]


def sharing(g: Graph, a: URIRef, b: URIRef) -> tuple[set, set]:
    """Products used by both runs, and pairs of distinct products that reuse observations."""
    ua, ub = set(g.objects(a, PROV.used)), set(g.objects(b, PROV.used))
    same = ua & ub
    overlap = {(x, y) for x in ua - same for y in ub - same
               if (x, COSMO.overlapsObservationsWith, y) in g}
    return same, overlap


def report(g: Graph) -> str:
    label = lambda n: str(g.value(n, RDFS.label))  # noqa: E731
    runs = [PLA[f"chain/{c['name']}"] for c in SPEC["chains"]]
    ids = {r: f"C{i + 1}" for i, r in enumerate(runs)}
    out = ["# PLA 2018 grid: shared data between chains", "",
           "Generated by `kg/pla/build_pla.py` from `kg/pla/pla-2018.ttl`.", "",
           "Two chains share data when they use the same data product (S) or distinct products",
           "that reuse observations (O, `cosmo:overlapsObservationsWith`). Such chains are not",
           "independent: a tension between them computed as if they were double counts data.",
           "An empty cell means no shared observations are recorded, which is not proof of",
           "independence (see the editorial notes in `pla_2018.yaml`).", "",
           "## Chains", "", "| id | chain | importance-sampled with |", "|---|---|---|"]
    for r in runs:
        combo = g.value(r, COSMO.usesDataCombination)
        post = sorted(label(x) for x in g.objects(combo, COSMO.addedByImportanceSampling))
        out.append(f"| {ids[r]} | `{short(r)}` | {', '.join(post)} |")
    out += ["", "## Matrix (S same products, O overlapping products)", "",
            "| | " + " | ".join(ids[r] for r in runs) + " |", "|---" * (len(runs) + 1) + "|"]
    for a in runs:
        cells = []
        for b in runs:
            if a == b:
                cells.append("·")
                continue
            same, ov = sharing(g, a, b)
            cells.append(" ".join(x for x in [f"S{len(same)}" if same else "", f"O{len(ov)}" if ov else ""] if x))
        out.append(f"| {ids[a]} | " + " | ".join(cells) + " |")
    out += ["", "## Pairs worth a look", ""]
    for a, b, why in PAIRS_OF_INTEREST:
        ra, rb = PLA[f"chain/{a}"], PLA[f"chain/{b}"]
        same, ov = sharing(g, ra, rb)
        out.append(f"- **{ids[ra]} vs {ids[rb]}**: {why}")
        out.append(f"  same: {', '.join(sorted(label(x) for x in same)) or 'none'};"
                   f" overlapping: {', '.join(sorted(f'{label(x)} ~ {label(y)}' for x, y in ov)) or 'none'}.")
    return "\n".join(out) + "\n"


PAIRS_OF_INTEREST = [
    ("base_plikHM_TTTEEE_lowl_lowE_lensing", "base_CamSpecHM_TTTEEE_lowl_lowE_lensing",
     "plik vs CamSpec. Same maps, different likelihood pipeline: a consistency check, never two measurements."),
    ("base_plikHM_TTTEEE_lowl_lowE_lensing", "base_lensing_lenspriors_theta",
     "Planck baseline vs lensing alone. The tag `lensing` is the same, the likelihood is not (lensing.ini vs CMB-marginalised lensonly.ini), the data product is."),
    ("base_DES_DESpriors_lensing", "base_DESlens_DESpriors",
     "DES 3x2pt vs DES shear only: the shear data vector is a subset of the 3x2pt one."),
    ("base_DESlens_DESpriors", "base_DESwt_DESpriors",
     "DES shear vs DES galaxy-galaxy lensing plus clustering: different data vectors, same source galaxies."),
    ("base_plikHM_TTTEEE_lowl_lowE_lensing", "base_WMAP_post_BAO",
     "Planck vs WMAP: no shared observations recorded, but the same sky and the same CMB realisation, so not independent either. The ontology has no term for this yet."),
    ("base_nnu_plikHM_TTTEEE_lowl_lowE_Riess18_post_BAO", "base_w_wa_plikHM_TTTEEE_lowl_lowE_BAO_Riess18_Pantheon18_post_lensing",
     "Both contain Riess18, so neither can be compared with SH0ES as an independent H0."),
]


def main() -> None:
    g = build()
    g.serialize(HERE / "pla-2018.ttl", format="turtle")
    (HERE / "results").mkdir(exist_ok=True)
    (HERE / "results" / "shared-data.md").write_text(report(g))
    print(f"pla-2018.ttl: {len(g)} triples, {len(SPEC['tags'])} PLA tags, {len(SPEC['chains'])} chains")


if __name__ == "__main__":
    main()
