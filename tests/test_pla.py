import pathlib
import sys

import owlrl
import pytest
from pyshacl import validate
from rdflib import RDFS, SKOS, Graph, Literal, Namespace
from rdflib.compare import isomorphic

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "kg/pla"))
import build_pla as pla  # noqa: E402

C = Namespace("https://w3id.org/cosmo-onto#")
EX = Namespace("https://example.org/cosmo-onto/kg/")
P = Namespace("https://example.org/cosmo-onto/kg/pla/")
GRAPH = Graph().parse(ROOT / "kg/pla/pla-2018.ttl")
SHAPES = [Graph().parse(ROOT / f"kg/shapes/{f}") for f in ("compilation-shapes.ttl", "pla-shapes.ttl")]

PLA_TABLE_TAGS = {"plikHM", "CamSpecHM", "CleanedCamSpecHM", "lowl", "lowE", "lensing", "zre6p5", "reion",
                  "BAO", "Pantheon18", "JLA", "Riess18", "BK15", "theta", "WMAP", "lenspriors", "DESpriors",
                  "DES", "DESlens", "DESwt"}


def test_committed_graph_is_current():
    assert isomorphic(pla.build(), GRAPH), "run python kg/pla/build_pla.py"


def test_glossary_has_every_table_tag():
    tags = {str(t) for t in GRAPH.objects(None, SKOS.notation)
            if (None, SKOS.inScheme, P.datasetTags) in GRAPH}
    in_scheme = {str(GRAPH.value(c, SKOS.notation)) for c in GRAPH.subjects(SKOS.inScheme, P.datasetTags)
                 if GRAPH.value(c, SKOS.notation)}
    assert in_scheme == PLA_TABLE_TAGS and tags >= PLA_TABLE_TAGS
    assert GRAPH.value(P["tag/Riess18"], SKOS.definition) == Literal(
        "Local Hubble parameter measurement from Riess et al.(a), H0 = 73.45 ± 1.66", lang="en")


@pytest.mark.parametrize("name,model,sampled,post", [
    ("base_plikHM_TTTEEE_lowl_lowE_lensing", ["base"], ["plikHM_TTTEEE", "lowl", "lowE", "lensing"], []),
    ("base_w_wa_plikHM_TTTEEE_lowl_lowE_BAO_Riess18_Pantheon18_post_lensing", ["base", "w", "wa"],
     ["plikHM_TTTEEE", "lowl", "lowE", "BAO", "Riess18", "Pantheon18"], ["lensing"]),
    ("base_WMAP_post_BAO", ["base"], ["WMAP"], ["BAO"]),
])
def test_parse_chain_name(name, model, sampled, post):
    assert pla.parse_chain_name(name) == {"model": model, "sampled": sampled, "post": post}


def test_unknown_tag_is_refused():
    with pytest.raises(ValueError):
        pla.parse_chain_name("base_plikHM_TTTEEE_lowl_lowE_SH0ES")


def test_lensing_tag_depends_on_context():
    with_cmb = set(GRAPH.objects(P["chain/base_plikHM_TTTEEE_lowl_lowE_lensing"], C.employsLikelihood))
    alone = set(GRAPH.objects(P["chain/base_lensing_lenspriors_theta"], C.employsLikelihood))
    assert P["likelihood/lensing"] in with_cmb and P["likelihood/lensonly"] in alone
    assert GRAPH.value(P["likelihood/lensing"], C.hasTag) == GRAPH.value(P["likelihood/lensonly"], C.hasTag)


def test_importance_sampling_kept_apart():
    combo = P["combination/base_plikHM_TTTEEE_lowl_lowE_lensing_post_BAO"]
    post = {str(GRAPH.value(x, RDFS.label)) for x in GRAPH.objects(combo, C.addedByImportanceSampling)}
    assert post == {"BAO_DR12", "BAO_MGS", "BAO_6DF"}


def test_graph_conforms():
    for shapes in SHAPES:
        conforms, _, report = validate(GRAPH, shacl_graph=shapes)
        assert conforms, report


@pytest.mark.parametrize("bad", [
    ":combo a cosmo:DataCombination ; cosmo:hasComponent :untagged . "
    ":untagged a cosmo:Likelihood . :d cosmo:productLikelihood :untagged .",
    ":a a cosmo:SurveyDataProduct ; cosmo:subsetOf :b . :b a cosmo:SurveyDataProduct .",
    ":p a cosmo:PriorSpecification .",
    ":l a cosmo:Likelihood .",
    ":t skos:inScheme :s .",
], ids=["untagged-component", "subset-without-overlap", "prior-without-parameter", "likelihood-without-data",
        "tag-without-definition"])
def test_pla_shapes_catch(bad):
    data = ("@prefix cosmo: <https://w3id.org/cosmo-onto#> . @prefix : <https://example.org/t/> . "
            "@prefix skos: <http://www.w3.org/2004/02/skos/core#> . ") + bad
    conforms, _, report = validate(Graph().parse(data=data, format="turtle"), shacl_graph=SHAPES[1])
    assert not conforms


def test_shared_data_answers():
    ov = lambda a, b: (EX[f"data/{a}"], C.overlapsObservationsWith, EX[f"data/{b}"]) in GRAPH  # noqa: E731
    assert ov("planck-plik-hm-ttteee", "planck-camspec-hm-ttteee")
    assert ov("des-y1-shear", "des-y1-ggl-clustering") and ov("pantheon18-sne", "jla-sne")
    assert not ov("riess18-h0", "pantheon18-sne")          # unchecked, kept as an editorial note
    assert not ov("planck-plik-hm-ttteee", "wmap9-tt-pol")  # same sky, different observations


def test_subset_reasoning():
    g = Graph().parse(ROOT / "ontology/cosmo-onto.ttl")
    g.parse(data="""@prefix : <https://w3id.org/cosmo-onto#> .
        :a a :SurveyDataProduct ; :subsetOf :b . :b a :SurveyDataProduct ; :subsetOf :c .
        :c a :SurveyDataProduct .""", format="turtle")
    owlrl.DeductiveClosure(owlrl.OWLRL_Semantics).expand(g)
    assert (C.a, C.subsetOf, C.c) in g
    assert (C.c, C.overlapsObservationsWith, C.a) in g
