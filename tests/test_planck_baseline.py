import gzip
import json
import sys
from collections import Counter
from pathlib import Path

import pytest
from rdflib import Graph, RDF

HERE = Path(__file__).resolve().parents[1] / "kg/pla"
sys.path.insert(0, str(HERE))
import baseline as b


def test_published_tables():
    with gzip.open(b.CELLS, "rt") as f:
        graph, records = b.assemble(json.loads(line) for line in f)
    assert sum(r["rows"] for r in records) == 31807
    assert len(set(r["parent"] for r in records)) == 72
    assert len(set(r["model"] for r in records)) == 18
    assert len(list(graph.subjects(b.PROV.wasInformedBy))) == 260
    cut = b.pla.prior_iri("zre6p5")
    assert len(list(graph.subjects(b.C.appliedByFiltering, cut))) == 162
    assert not list(graph.subjects(b.C.addedByImportanceSampling, cut))
    bounds = set(graph.subjects(RDF.type, b.EX.OneSidedLimit))
    assert len(bounds & set(graph.subjects(b.EX.limitParameter, b.pla.param_iri("H0")))) == 8
    assert records[245-10]["bounds"]["r"] == ["<", "0.0676", "1.8"]
    assert records[245-10]["bounds"]["r02"] == ["<", "0.0648", "3.15"]
    assert records[286-10]["bounds"]["H0"][:2] == [">", "80.4"]
    assert "H0" not in records[286-10]["values"]
    assert records[26-10]["values"]["H0"] == ["67.36", "0.54", "0.54", "1.28"]
    mass = b.pla.param_iri("mnu")
    assert set(graph.subjects(b.EX.sampledParameter, mass)) == {
        b.PLA["model/base_mnu"], b.PLA["model/base_nnu_mnu"]}
    assert {str(graph.value(s, b.EX.baselineValue)) for s in
            graph.objects(b.PLA["model/base"], b.EX.fixedSetting)
            if graph.value(s, b.EX.parameter) == mass} == {"0.06 eV"}
    assert records[195-10]["roles"]["yhe"] == "extension"
    assert records[27-10]["roles"]["yhe"] == "BBN"
    assert records[27-10]["parent"] == 26
    assert records[106-10]["parent"] == 106
    assert set(graph) == set(Graph().parse(b.RESULT/"baseline.ttl"))


def test_tensor_audit():
    with gzip.open(b.CELLS, "rt") as f, gzip.open(b.ann.ARCHIVE, "rt") as a:
        table, record = next((json.loads(t), json.loads(r)) for t, r in zip(f, a)
                             if json.loads(t)["page"] == 245)
    result = b.ann.audit(table, record)
    assert len(result["expected"]) == 8 and len(result["proposed"]) == 14
    assert [r[0] for r in result["rows"] if r[3] == "sampled" and r[4]] == [
        f"3.{i}" for i in range(15, 21)]
    record["answer"]["rows"].pop("1.8")
    with pytest.raises(ValueError, match="Stale"):
        b.ann.audit(table, record)


def test_label_weight_evidence():
    with gzip.open(b.typography.FONTS, "rt") as f:
        pages = {t["page"]: t["rows"] for t in map(json.loads, f)}
    assert sum(map(len, pages.values())) == 31807
    assert pages[195]["1.6"][0] == "bold"
    assert pages[195]["2.14"][0] == "regular"
    assert pages[245]["1.8"][0] == pages[245]["1.9"][0] == "bold"
    assert all(pages[245][f"3.{i}"][0] == "regular" for i in range(15, 21))


def test_page27_query():
    graph = Graph().parse(b.RESULT/"baseline.ttl")
    rows = list(graph.query((HERE/"page27.rq").read_text()))
    assert Counter((bool(r.postBAO), bool(r.postLens)) for r in rows) == {
        (True, True): 6, (True, False): 4, (False, True): 4, (False, False): 3}
    pairs = [(int(r.parentPage), int(r.page), round(float(r.h)-float(r.parentH), 2))
             for r in rows if r.postBAO and not r.postLens]
    assert pairs == [(26, 27, .30), (62, 63, -.01), (246, 247, .29), (282, 283, .29)]


@pytest.mark.parametrize("name", ["base", "base_post_BAO", "base_lensing_post", "base_lensing_post_BAO_post_DES"])
def test_malformed_stage(name):
    with pytest.raises(ValueError):
        b.pla.parse_chain_name(name)
