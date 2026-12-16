"""Export the H0 part of the knowledge graph for the talk explorer.

    python docs/explorer/export_data.py      # writes docs/explorer/index.html
    bash docs/explorer/sync-site.sh          # copy existing snapshot to local website
    bash docs/explorer/sync-site.sh --rebuild  # regenerate and copy in one step

Every number shown in the explorer comes out of `kg/constraints/h0_w0wa.ttl`
through the SPARQL query below, not from the YAML file directly. The page
then filters and recomputes tensions in the browser with the same 1D Gaussian
method as `build_graph.py` (facing errors, no shared-data correction).
"""
from __future__ import annotations

import json
import pathlib
from collections import defaultdict

from rdflib import Graph

HERE = pathlib.Path(__file__).parent
TTL = HERE.parent.parent / "kg" / "constraints" / "h0_w0wa.ttl"

QUERY = """
PREFIX cosmo: <https://w3id.org/cosmo-onto#>
PREFIX ex:    <https://example.org/cosmo-onto/kg/>
PREFIX prov:  <http://www.w3.org/ns/prov#>
PREFIX rdfs:  <http://www.w3.org/2000/01/rdf-schema#>
PREFIX dcterms: <http://purl.org/dc/terms/>

SELECT ?run ?label ?model ?value ?up ?dn ?cite ?src ?unverified ?probe ?route
       ?data ?prior ?code ?informedBy ?note ?sourceLine ?intervalUnconfirmed
WHERE {
  FILTER (STR(?model) IN ("flat-LCDM", "EDE"))
  ?c a cosmo:ParameterConstraint ;
     cosmo:constrains <https://example.org/cosmo-onto/kg/parameter/h0> ;
     cosmo:centralValue ?value ; cosmo:uncertaintyPlus ?up ; cosmo:uncertaintyMinus ?dn ;
     dcterms:bibliographicCitation ?cite ;
     prov:wasGeneratedBy ?run .
  ?run rdfs:label ?label ; cosmo:assumesModel/rdfs:label ?model ;
       dcterms:source ?src ; ex:needsVerification ?unverified ; ex:probeClass ?probe .
  OPTIONAL { ?run ex:route ?route }
  OPTIONAL { ?c ex:intervalUnconfirmed ?intervalUnconfirmed }
  OPTIONAL { ?run prov:used ?product . ?product a cosmo:SurveyDataProduct ; rdfs:label ?data }
  OPTIONAL { ?run cosmo:usesPrior/rdfs:label ?prior }
  OPTIONAL { ?run (cosmo:usesTheoryCode|cosmo:usesSampler|cosmo:employsLikelihood)/rdfs:label ?code }
  OPTIONAL { ?run prov:wasInformedBy ?informedBy }
  OPTIONAL { ?run ex:toVerify ?note }
  OPTIONAL { ?c ex:sourceLine ?sourceLine }
}
"""


PRODUCT_QUERY = """
PREFIX cosmo: <https://w3id.org/cosmo-onto#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>
SELECT ?id ?title ?release ?cuts ?likelihood ?other WHERE {
  ?p a cosmo:SurveyDataProduct ; rdfs:label ?id .
  OPTIONAL { ?p skos:prefLabel ?title }
  OPTIONAL { ?p cosmo:fromRelease/rdfs:label ?release }
  OPTIONAL { ?p cosmo:multipoleSelection ?cuts }
  OPTIONAL { ?p cosmo:productLikelihood/rdfs:label ?likelihood }
  OPTIONAL { ?p cosmo:overlapsObservationsWith/rdfs:label ?other }
}
"""


def product_metadata(g, visible):
    products = {}
    for r in g.query(PRODUCT_QUERY):
        if str(r.id) not in visible:
            continue
        meta = products.setdefault(str(r.id), {k: str(r[k]) for k in
            ("title", "release", "cuts", "likelihood") if r[k] is not None})
        if r.other and str(r.other) in visible:
            meta.setdefault("overlaps", []).append(str(r.other))
    for meta in products.values():
        if "overlaps" in meta:
            meta["overlaps"].sort()
    return products


def export(g=None) -> list[dict]:
    if g is None:
        g = Graph().parse(TTL)
    rows: dict[str, dict] = {}
    sets = defaultdict(lambda: defaultdict(set))
    for r in g.query(QUERY):
        rid = str(r.run).rsplit("/", 1)[-1]
        rows.setdefault(rid, {
            "id": rid, "label": str(r.label), "model": str(r.model),
            "value": float(r.value), "up": float(r.up), "dn": float(r.dn),
            "intervalUnconfirmed": bool(r.intervalUnconfirmed),
            "cite": str(r.cite), "src": str(r.src), "verified": not r.unverified.toPython(),
            "probe": str(r.probe), "route": str(r.route) if r.route else "",
        })
        for key in ("data", "prior", "code", "note", "sourceLine"):
            if r[key] is not None:
                sets[rid][key].add(str(r[key]))
        if r.informedBy is not None:
            sets[rid]["informedBy"].add(str(r.informedBy).rsplit("/", 1)[-1])
    for rid, row in rows.items():
        for key in ("data", "prior", "code", "note", "sourceLine", "informedBy"):
            row[key] = sorted(sets[rid][key])
    return sorted(rows.values(), key=lambda r: (r["probe"], r["value"]))


if __name__ == "__main__":
    graph = Graph().parse(TTL)
    data = export(graph)
    products = product_metadata(graph, {d for row in data for d in row["data"]})
    template = (HERE / "template.html").read_text()
    query = QUERY.strip() + "\n\n# Product details and overlap\n" + PRODUCT_QUERY.strip()
    template = template.replace("/*PRODUCTS*/{}", json.dumps(products, sort_keys=True))
    html = template.replace("/*DATA*/[]", json.dumps(data, indent=1)).replace("%%QUERY%%", query.replace("<", "&lt;"))
    (HERE / "index.html").write_text(html)
    print(f"{len(data)} H0 constraints -> {HERE / 'index.html'}")
