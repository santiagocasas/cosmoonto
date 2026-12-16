import sys
from pathlib import Path

import pytest
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from swarm.tools import validate  # noqa: E402


@pytest.mark.parametrize("value,status", [
    ("-0.84", "matched"),
    ("-0.840", "VALUE_MISMATCH"),
    ("0.84", "VALUE_MISMATCH"),
    ("-0.62", "VALUE_MISMATCH"),
])
def test_review_precision_and_paired_errors(tmp_path, monkeypatch, capsys, value, status):
    monkeypatch.setattr(validate, "SWARM", tmp_path)
    corpus = tmp_path / "corpus" / "1234.56789"
    corpus.mkdir(parents=True)
    quote = r"-0.838\pm 0.055 & -0.62^{+0.22}_{-0.19}"
    (corpus / "text.txt").write_text(f"0.84 ± 0.055\n{quote}\n")
    (tmp_path / "out").mkdir()
    path = tmp_path / "out" / "sample-review.yaml"
    review = f"""status: accepted
items:
  fit:
    source: {{arxiv: '1234.56789'}}
    proposed: {{value: {value}, err_plus: 0.055, err_minus: 0.055}}
    evidence: [[2, '{quote}']]
  draft:
    status: pending
"""
    path.write_text(review)
    assert validate.main("reviews") == int(status != "matched")
    assert status in capsys.readouterr().out
    assert path.read_text() == review
    (corpus / "text.txt").write_text(f"{quote}\nother text\n")
    assert validate.main("reviews") == 1
    assert "LINE_MISMATCH" in capsys.readouterr().out


def test_range_checks_signed_errors_only_within_citation(tmp_path, monkeypatch):
    monkeypatch.setattr(validate, "SWARM", tmp_path)
    corpus = tmp_path / "corpus" / "1234.56789"
    corpus.mkdir(parents=True)
    (tmp_path / "out").mkdir()
    (tmp_path / "out" / "sample-review.yaml").write_text("""status: accepted
sources:
  sample:
    loc: swarm/corpus/1234.56789/text.txt lines 2–3
    rows:
      - {datasets: ACT, value: 67.5, err_plus: 0.9, err_minus: 1.7}
""")
    text = corpus / "text.txt"
    text.write_text("header\n67.5\n^{+0.9}_{-1.7}\n")
    assert validate.main("reviews") == 0
    text.write_text("67.5^{+0.9}_{-1.7}\n67.5\n^{+1.7}_{-0.9}\n")
    assert validate.main("reviews") == 1


def test_imported_table_uses_csv_not_tex(tmp_path, monkeypatch):
    monkeypatch.setattr(validate, "SWARM", tmp_path)
    corpus = tmp_path / "corpus" / "2107.10291"
    sheets = corpus / "src" / "sheets"
    sheets.mkdir(parents=True)
    (tmp_path / "out").mkdir()
    (tmp_path / "out" / "sample-review.yaml").write_text("""status: accepted
sources:
  sample:
    rows:
      - datasets: BAO
        loc: Table 2, swarm/corpus/2107.10291/src/sheets/H0Table_nohalofit.csv line 2
        value: 68.51
        err_plus: 0.55
        err_minus: 0.55
""")
    table = sheets / "H0Table_nohalofit.csv"
    table.write_text("model,n,H0\nEDE,3,68.51 \\pm 0.55\n")
    assert validate.main("reviews") == 0
    (corpus / "text.txt").write_text(table.read_text())
    table.write_text("model,n,H0\nEDE,3,68.51 \\pm 0.54\n")
    assert validate.main("reviews") == 1


def test_dimensionless_h():
    row = yaml.load("{parameter: H0, value: 68.3, err_plus: 0.3, err_minus: 0.2}",
                    Loader=validate.ReviewLoader)
    assert validate.matches_review(row, "$h = 0.683^{+0.003}_{-0.002}$")
    assert not validate.matches_review(row, "$x = 0.683^{+0.003}_{-0.002}$")
