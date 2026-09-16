#!/usr/bin/env python3
"""Extract cosmological constraints from getdist chains for CosmoOnto KG.

Usage:
    python3 kg/tensions/extract_constraints.py --chain data/chains/planck_2018.hdf5 --survey planck_2018 --param Ωm,S8 --model flat_LCDM --doi 10.1103/PhysRevD.102.023509
"""

import argparse
import json
from pathlib import Path
from datetime import date
import rdflib
from rdflib import Graph, Namespace, URIRef, Literal
from rdflib.namespace import RDF, RDFS, XSD, DCTERMS, PROV

COSMO = Namespace("https://w3id.org/cosmo-onto#")
EX = Namespace("https://example.org/cosmo-onto/kg/")

def parse_args():
    p = argparse.ArgumentParser(description="Extract constraints from getdist chain")
    p.add_argument("--chain", required=True, help="Path to getdist HDF5 chain")
    p.add_argument("--survey", required=True, help="Survey identifier")
    p.add_argument("--params", required=True, help="Comma-separated parameter names")
    p.add_argument("--model", required=True, help="Cosmological model identifier")
    p.add_argument("--doi", required=True, help="DOI of the source paper")
    p.add_argument("--arxiv", default="", help="arXiv identifier")
    p.add_argument("--data-release", default="", help="Data release name")
    p.add_argument("--likelihood", default="", help="Likelihood name")
    p.add_argument("--sampler", default="MultiNest", help="Sampler name")
    p.add_argument("--theory-code", default="CAMB", help="Theory code name")
    p.add_argument("--output", help="Output TTL file (default: kg/constraints-<survey>.ttl)")
    return p.parse_args()

def mock_extract(chain_path: Path, params):
    """Mock extraction — replace with real getdist logic.
    
    Returns dict: {param: {"mean": float, "err_plus": float, "err_minus": float}}
    and 2x2 covariance for first two params.
    """
    # TODO: Replace with real getdist extraction
    # from getdist import loadMCSamples
    # samples = loadMCSamples(str(chain_path))
    # ...
    # For now, return plausible mock values
    mock = {
        "Ωm": {"mean": 0.315, "err_plus": 0.007, "err_minus": 0.007},
        "S8": {"mean": 0.832, "err_plus": 0.013, "err_minus": 0.013},
    }
    # Mock 2x2 covariance for Ωm-S8
    cov = [[0.000049, -0.00007], [-0.00007, 0.000169]]
    return mock, cov

def build_graph(survey, params, model, doi, arxiv, data_release, likelihood, sampler, theory_code, constraints, cov):
    g = Graph()
    g.bind("cosmo", COSMO)
    g.bind("ex", EX)
    g.bind("prov", PROV)
    g.bind("dcterms", DCTERMS)

    survey_uri = URIRef(f"{EX}{survey}")
    g.add((survey_uri, RDF.type, COSMO.Survey))
    g.add((survey_uri, RDFS.label, Literal(survey)))

    if data_release:
        dr_uri = URIRef(f"{EX}{survey}/release/{data_release}")
        g.add((dr_uri, RDF.type, COSMO.DataRelease))
        g.add((dr_uri, RDFS.label, Literal(data_release)))
        g.add((survey_uri, PROV.wasAssociatedWith, dr_uri))

    for i, param_name in enumerate(params.split(",")):
        param_uri = URIRef(f"{COSMO}param/{param_name}")
        g.add((param_uri, RDF.type, COSMO.CosmologicalParameter))
        g.add((param_uri, RDFS.label, Literal(param_name)))

        constraint_uri = URIRef(f"{EX}{survey}/constraint/{param_name}")
        g.add((constraint_uri, RDF.type, COSMO.ParameterConstraint))
        g.add((constraint_uri, COSMO.constrains, param_uri))
        g.add((constraint_uri, PROV.wasAttributedTo, survey_uri))

        # Provenance
        inf_uri = URIRef(f"{EX}{survey}/inference/{model}")
        g.add((inf_uri, RDF.type, COSMO.InferenceProcess))
        g.add((inf_uri, COSMO.assumesModel, URIRef(f"{COSMO}model/{model}")))
        g.add((constraint_uri, PROV.wasGeneratedBy, inf_uri))

        # Values
        vals = constraints.get(param_name, {})
        if vals:
            g.add((constraint_uri, COSMO.centralValue, Literal(vals["mean"], datatype=XSD.decimal)))
            g.add((constraint_uri, COSMO.uncertaintyPlus, Literal(vals["err_plus"], datatype=XSD.decimal)))
            g.add((constraint_uri, COSMO.uncertaintyMinus, Literal(vals["err_minus"], datatype=XSD.decimal)))
            g.add((constraint_uri, COSMO.confidenceLevel, Literal(0.68, datatype=XSD.decimal)))

        # Bibliographic provenance
        if doi:
            g.add((inf_uri, DCTERMS.source, URIRef(f"https://doi.org/{doi}")))
        if arxiv:
            g.add((inf_uri, DCTERMS.identifier, Literal(f"arXiv:{arxiv}")))
        if likelihood:
            g.add((inf_uri, COSMO.employsLikelihood, URIRef(f"{EX}likelihood/{likelihood}")))
        if sampler:
            g.add((inf_uri, COSMO.usesSampler, URIRef(f"{EX}sampler/{sampler}")))
        if theory_code:
            g.add((inf_uri, COSMO.usesTheoryCode, URIRef(f"{EX}theory/{theory_code}")))

    # Parameter correlation for first two params
    if len(params.split(",")) >= 2:
        p1, p2 = params.split(",")[:2]
        corr_uri = URIRef(f"{EX}{survey}/correlation/{p1}_{p2}")
        g.add((corr_uri, RDF.type, COSMO.ParameterCorrelation))
        g.add((corr_uri, COSMO.correlates, URIRef(f"{COSMO}param/{p1}")))
        g.add((corr_uri, COSMO.correlates, URIRef(f"{COSMO}param/{p2}")))
        # Compute correlation coefficient from covariance
        var1 = cov[0][0]
        var2 = cov[1][1]
        corr = cov[0][1] / ((var1 * var2) ** 0.5)
        g.add((corr_uri, URIRef(f"{COSMO}correlationCoefficient"), Literal(round(corr, 3), datatype=XSD.decimal)))

    return g

def main():
    args = parse_args()
    chain_path = Path(args.chain)
    if not chain_path.exists():
        print(f"WARNING: Chain file {chain_path} not found. Using mock data.")
    
    params = args.params
    constraints, cov = mock_extract(chain_path, params)

    g = build_graph(
        args.survey, params, args.model, args.doi, args.arxiv,
        args.data_release, args.likelihood, args.sampler, args.theory_code,
        constraints, cov
    )

    output_path = Path(args.output) if args.output else Path(f"kg/constraints-{args.survey}.ttl")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    with open(output_path, "w") as f:
        f.write(g.serialize(format="turtle"))
    
    print(f"Wrote {output_path}")
    print(f"Triples: {len(g)}")

if __name__ == "__main__":
    main()
