#!/usr/bin/env python3
"""Compute tensions between cosmological constraints for CosmoOnto KG.

Usage:
    python3 kg/tensions/compute_tensions.py --constraints kg/constraints-*.ttl --output kg/tensions.ttl
"""

import argparse
from pathlib import Path
import rdflib
from rdflib import Graph, Namespace, URIRef, Literal
from rdflib.namespace import RDF, RDFS, XSD, PROV, DCTERMS
import math

COSMO = Namespace("https://w3id.org/cosmo-onto#")
EX = Namespace("https://example.org/cosmo-onto/kg/")

def parse_constraints(ttl_files):
    g = Graph()
    for f in ttl_files:
        g.parse(f, format="turtle")
    
    constraints = {}
    for s in g.subjects(RDF.type, COSMO.ParameterConstraint):
        param = None
        central = None
        err_plus = None
        err_minus = None
        survey = None
        
        for p, o in g.predicate_objects(s):
            if p == COSMO.constrains:
                param = str(o)
            elif p == COSMO.centralValue:
                central = float(o)
            elif p == COSMO.uncertaintyPlus:
                err_plus = float(o)
            elif p == COSMO.uncertaintyMinus:
                err_minus = float(o)
            elif p == PROV.wasAttributedTo:
                survey = str(o)
        
        if param and central is not None:
            key = (survey, param)
            constraints[key] = {
                "uri": str(s),
                "param": param,
                "central": central,
                "err_plus": err_plus or 0.0,
                "err_minus": err_minus or 0.0,
                "survey": survey
            }
    
    return g, constraints

def gaussian_1d_tension(c1, c2):
    """Gaussian 1D tension in sigma units."""
    diff = abs(c1["central"] - c2["central"])
    # Combined uncertainty: use quadrature
    # For asymmetric errors, use average facing uncertainty
    sigma1 = (c1["err_plus"] + c1["err_minus"]) / 2
    sigma2 = (c2["err_plus"] + c2["err_minus"]) / 2
    sigma_comb = math.sqrt(sigma1**2 + sigma2**2)
    if sigma_comb == 0:
        return 0.0
    return diff / sigma_comb

def build_tensions_graph(g, constraints):
    output_g = Graph()
    output_g.bind("cosmo", COSMO)
    output_g.bind("ex", EX)
    output_g.bind("prov", PROV)
    
    # Group by parameter
    by_param = {}
    for key, c in constraints.items():
        param = c["param"]
        if param not in by_param:
            by_param[param] = []
        by_param[param].append(c)
    
    # Create TensionEstimation activity
    est_uri = URIRef(f"{EX}tension-estimation/2026-09-15")
    output_g.add((est_uri, RDF.type, COSMO.TensionEstimation))
    output_g.add((est_uri, PROV.startedAtTime, Literal("2026-09-15T00:00:00Z", datatype=XSD.dateTime)))
    output_g.add((est_uri, PROV.used, URIRef(f"{EX}software/compute_tensions.py")))
    
    for param, cons_list in by_param.items():
        if len(cons_list) < 2:
            continue
        
        # Compare all pairs
        for i in range(len(cons_list)):
            for j in range(i+1, len(cons_list)):
                c1 = cons_list[i]
                c2 = cons_list[j]
                
                tension_sigma = gaussian_1d_tension(c1, c2)
                
                # Create TensionMetric
                metric_uri = URIRef(f"{EX}tension/{c1['survey'].split('/')[-1]}_{c2['survey'].split('/')[-1]}_{param}")
                output_g.add((metric_uri, RDF.type, COSMO.TensionMetric))
                output_g.add((metric_uri, COSMO.tensionSigma, Literal(round(tension_sigma, 2), datatype=XSD.decimal)))
                output_g.add((metric_uri, COSMO.usesTensionMethod, URIRef(f"{COSMO}gaussian-1d-difference")))
                output_g.add((metric_uri, PROV.wasGeneratedBy, est_uri))
                
                # Link constraints
                output_g.add((metric_uri, COSMO.comparesConstraint, URIRef(c1["uri"])))
                output_g.add((metric_uri, COSMO.comparesConstraint, URIRef(c2["uri"])))
                
                # Create inTensionWith relation (will be derived via property chain in reasoning)
                c1_uri = URIRef(c1["uri"])
                c2_uri = URIRef(c2["uri"])
                output_g.add((c1_uri, COSMO.inTensionWith, c2_uri))
                output_g.add((c1_uri, COSMO.tensionQuantifiedBy, metric_uri))
    
    return output_g

def main():
    parser = argparse.ArgumentParser(description="Compute tensions between constraints")
    parser.add_argument("--constraints", nargs="+", required=True, help="Constraint TTL files")
    parser.add_argument("--output", default="kg/tensions.ttl", help="Output TTL file")
    args = parser.parse_args()
    
    files = [Path(f) for f in args.constraints]
    g, constraints = parse_constraints(files)
    
    tensions_g = build_tensions_graph(g, constraints)
    
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w") as f:
        f.write(tensions_g.serialize(format="turtle"))
    
    print(f"Wrote {output_path}")
    print(f"Tension metrics: {len(list(tensions_g.subjects(RDF.type, COSMO.TensionMetric)))}")
    print(f"In tension pairs: {len(list(tensions_g.objects(None, COSMO.inTensionWith)))}")

if __name__ == "__main__":
    main()
