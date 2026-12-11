"""inTensionWith is derived only by kg/rules/in-tension.rq (decision of 11 Dec 2026)."""
import pathlib, sys

import owlrl
from rdflib import OWL, RDF, Graph, Namespace

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "kg/rules"))
from apply_rules import derive_tensions  # noqa: E402

C = Namespace("https://w3id.org/cosmo-onto#")
ONTO = Graph().parse(ROOT / "ontology/cosmo-onto.ttl")
GRAPHS = [ROOT / "kg/prototype-kg.ttl", ROOT / "kg/constraints/h0_w0wa.ttl"]


def test_ontology_has_no_transitivity_or_chain_on_tension():
    assert (C.inTensionWith, RDF.type, OWL.TransitiveProperty) not in ONTO
    assert (C.inTensionWith, RDF.type, OWL.SymmetricProperty) in ONTO
    assert not list(ONTO.objects(C.inTensionWith, OWL.propertyChainAxiom))
    assert not list(ONTO.objects(C.comparesConstraint, OWL.propertyChainAxiom))


def test_source_graphs_do_not_assert_tension():
    for p in GRAPHS:
        assert not list(Graph().parse(p).subject_objects(C.inTensionWith)), p.name


def _closed(p):
    g = Graph().parse(p) + ONTO
    owlrl.DeductiveClosure(owlrl.OWLRL_Semantics).expand(g)
    return g


def test_reasoner_alone_adds_no_tension():
    for p in GRAPHS:
        assert not list(_closed(p).subject_objects(C.inTensionWith)), p.name


def test_rule_edges_are_backed_by_a_metric_above_threshold():
    for p in GRAPHS:
        g = _closed(p)
        derive_tensions(g, 2.0)
        sig = {}
        for tm in g.subjects(RDF.type, C.TensionMetric):
            pair = frozenset(g.objects(tm, C.comparesConstraint))
            sig[pair] = max([float(s) for s in g.objects(tm, C.tensionSigma)] + [sig.get(pair, 0)])
        for a, b in g.subject_objects(C.inTensionWith):
            assert a != b
            assert sig.get(frozenset((a, b)), 0) >= 2.0


def test_prototype_gives_the_two_planck_lensing_pairs_only():
    g = _closed(ROOT / "kg/prototype-kg.ttl")
    derive_tensions(g, 2.0)
    pairs = {frozenset(str(x).rsplit("/", 1)[-1] for x in e) for e in g.subject_objects(C.inTensionWith)}
    assert pairs == {frozenset({"planck-s8", "kids-s8"}), frozenset({"planck-s8", "des-y3-s8"})}
