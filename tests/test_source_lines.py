import importlib.util
import pathlib
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from swarm.tools import validate  # noqa: E402

spec = importlib.util.spec_from_file_location("build_graph", ROOT / "kg/constraints/build_graph.py")
build_graph = importlib.util.module_from_spec(spec)
spec.loader.exec_module(build_graph)

ANALYSIS = {"id": "demo", "source": {"arxiv": "2503.14738", "version": "v3"}}
LINE = ["text.txt", 747, "DESI+BBN & $0.2977\\pm 0.0086$ & $68.51\\pm 0.58$"]
CONSTRAINT = {"parameter": "H0", "value": 68.51, "err_plus": 0.58, "err_minus": 0.58, "source_lines": [LINE]}


def test_matching_quote_names_its_line():
    assert build_graph.source_lines(ANALYSIS, CONSTRAINT) == ["arXiv:2503.14738v3 text.txt line 747"]


def test_any_parameter_can_be_traced():
    om = {"parameter": "Omega_m", "value": 0.2977, "err_plus": 0.0086, "err_minus": 0.0086, "source_lines": [LINE]}
    assert build_graph.source_lines(ANALYSIS, om) == ["arXiv:2503.14738v3 text.txt line 747"]


def test_no_source_lines_is_untraced():
    assert build_graph.source_lines(ANALYSIS, {k: v for k, v in CONSTRAINT.items() if k != "source_lines"}) == []


@pytest.mark.parametrize("analysis, constraint", [
    (ANALYSIS, {**CONSTRAINT, "value": 68.45}),
    (ANALYSIS, {**CONSTRAINT, "err_minus": 0.47}),
    ({**ANALYSIS, "cl": 95}, CONSTRAINT),
])
def test_mismatch_stops_the_build(analysis, constraint):
    with pytest.raises(ValueError):
        build_graph.source_lines(analysis, constraint)


def test_every_displayed_h0_value_is_traced():
    g = build_graph.build(ROOT / "kg/constraints/h0_w0wa.yaml")
    traced = {str(s).rsplit("/", 1)[-1] for s, _, _ in g.triples((None, build_graph.EX.sourceLine, None))}
    displayed = {f"{a['id']}-h0" for a in build_graph.yaml.safe_load(
        (ROOT / "kg/constraints/h0_w0wa.yaml").read_text())["analyses"]
        if a["model"] in ("flat-LCDM", "EDE") and any(c["parameter"] == "H0" for c in a["constraints"])}
    assert displayed <= traced


def test_quote_must_sit_on_cited_line(tmp_path, monkeypatch, capsys):
    paper = tmp_path / "corpus/2503.14738"
    paper.mkdir(parents=True)
    (paper / "text.txt").write_text("intro\nDESI+BBN & $68.51\\pm 0.58$\n")
    (paper / "meta.json").write_text('{"version": "v3"}')
    monkeypatch.setattr(validate, "SWARM", tmp_path)

    def compilation(version, line):
        path = tmp_path / f"{version}-{line}.yaml"
        path.write_text(f"analyses:\n  - id: demo\n    source: {{arxiv: '2503.14738', version: {version}}}\n"
                        f"    constraints:\n      - {{parameter: H0, source_lines: [[text.txt, {line}, 'DESI+BBN & $68.51']]}}\n")
        return path

    assert validate.check_source_lines(compilation("v3", 2)) == 0
    assert validate.check_source_lines(compilation("v3", 1)) == 1
    assert validate.check_source_lines(compilation("v2", 2)) == 1
    assert "VERSION_MISMATCH" in capsys.readouterr().out
