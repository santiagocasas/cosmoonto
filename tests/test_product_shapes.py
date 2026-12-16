from pathlib import Path

import owlrl
import pytest
from pyshacl import validate
from rdflib import Graph, Namespace

ROOT = Path(__file__).resolve().parents[1]
SHAPES = Graph().parse(ROOT / "kg/shapes/compilation-shapes.ttl")
C = Namespace("https://w3id.org/cosmo-onto#")
PREFIX = f"@prefix : <{C}> . @prefix owl: <http://www.w3.org/2002/07/owl#> . "
PRODUCTS = ":a a :SurveyDataProduct . :b a :SurveyDataProduct . "
EDGE = ":a :overlapsObservationsWith :b . "
BOTH = EDGE + ":b :overlapsObservationsWith :a . "
CHAIN = PRODUCTS + BOTH + """:c a :SurveyDataProduct .
    :b :overlapsObservationsWith :c . :c :overlapsObservationsWith :b ."""


@pytest.mark.parametrize("good,bad", [
    (":a :fromRelease :r . :r a :DataRelease .", ":a :fromRelease :r ."),
    (":a :productLikelihood :l . :l a :Likelihood .", ":a :productLikelihood :b ."),
    (':a :multipoleSelection "30–800" .', ":a :multipoleSelection 800 ."),
    (BOTH, BOTH.replace(":b", ":unknown")),
    (BOTH, EDGE),
    (BOTH, ":a :overlapsObservationsWith :a ."),
    (CHAIN, CHAIN + " :overlapsObservationsWith a owl:TransitiveProperty ."),
    (CHAIN, CHAIN + " :overlapsObservationsWith owl:propertyChainAxiom "
                    "(:overlapsObservationsWith :overlapsObservationsWith) ."),
], ids=["release", "likelihood", "selection", "endpoints", "symmetry", "distinct",
        "transitivity", "property-chain"])
def test_product_shapes(good, bad):
    for data, expected in [(good, True), (bad, False)]:
        graph = Graph().parse(data=PREFIX + PRODUCTS + data, format="turtle")
        conforms, _, report = validate(graph, shacl_graph=SHAPES)
        assert conforms == expected, report


def test_overlap_closure():
    graph = Graph().parse(ROOT / "ontology/cosmo-onto.ttl")
    graph.parse(data=PREFIX + CHAIN.replace(BOTH, EDGE), format="turtle")
    owlrl.DeductiveClosure(owlrl.OWLRL_Semantics).expand(graph)
    assert set(graph.objects(C.b, C.overlapsObservationsWith)) == {C.a, C.c}
    assert set(graph.objects(C.a, C.overlapsObservationsWith)) == {C.b}


def test_compilation_conforms():
    graph = Graph().parse(ROOT / "kg/constraints/h0_w0wa.ttl")
    conforms, _, report = validate(graph, shacl_graph=SHAPES)
    assert conforms, report
