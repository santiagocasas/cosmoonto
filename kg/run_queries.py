#!/usr/bin/env python3
"""Run the CosmoOnto SPARQL demonstration queries.

The first four queries target kg/prototype-kg.ttl. The fifth query targets
ro-crate-metadata.json so the RO-Crate metadata itself is also queryable.
Markdown result tables are written to kg/results/.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

from rdflib import Graph, URIRef


ROOT = Path(__file__).resolve().parents[1]
QUERY_DIR = ROOT / "kg" / "queries"
RESULT_DIR = ROOT / "kg" / "results"
KG_ONTOLOGY_URI = (ROOT / "ontology" / "cosmo-onto.ttl").resolve().as_uri() + "#"
CRATE_ONTOLOGY_URI = "https://w3id.org/cosmo-onto#"

QUERY_TARGETS = [
    ("q1-s8-constraints.sparql", "prototype-kg.ttl"),
    ("q2-degenerate-parameters.sparql", "prototype-kg.ttl"),
    ("q3-tensions-over-2sigma.sparql", "prototype-kg.ttl"),
    ("q4-posterior-provenance.sparql", "prototype-kg.ttl"),
    ("q5-crate-provenance.sparql", "ro-crate-metadata.json"),
]


def load_graph(target: str) -> Graph:
    graph = Graph()

    if target == "prototype-kg.ttl":
        graph.bind("cosmo", URIRef(KG_ONTOLOGY_URI))
        graph.parse(ROOT / "kg" / "prototype-kg.ttl", format="turtle")
    elif target == "ro-crate-metadata.json":
        graph.bind("cosmo", URIRef(CRATE_ONTOLOGY_URI))
        graph.parse(ROOT / "ro-crate-metadata.json", format="json-ld")
    else:
        raise ValueError(f"Unknown query target: {target}")

    return graph


def read_query(path: Path, target: str) -> str:
    query = path.read_text(encoding="utf-8")
    # Query files use paths that are meaningful inside the crate. Normalize for
    # execution from any working directory.
    ontology_uri = KG_ONTOLOGY_URI if target == "prototype-kg.ttl" else CRATE_ONTOLOGY_URI
    return re.sub(
        r"PREFIX\s+cosmo:\s+<[^>]+>",
        f"PREFIX cosmo: <{ontology_uri}>",
        query,
        count=1,
    )


def term_to_text(value: object) -> str:
    if value is None:
        return ""
    text = str(value)
    if text.startswith(ROOT.as_uri() + "/"):
        return text.replace(ROOT.as_uri() + "/", "", 1)
    return text


def markdown_table(headers: list[str], rows: list[list[object]]) -> str:
    def escape(value: object) -> str:
        return term_to_text(value).replace("|", "\\|").replace("\n", " ")

    lines = ["| " + " | ".join(headers) + " |"]
    lines.append("| " + " | ".join(["---"] * len(headers)) + " |")
    for row in rows:
        lines.append("| " + " | ".join(escape(value) for value in row) + " |")
    return "\n".join(lines) + "\n"


def result_filename(query_name: str) -> str:
    return query_name.removesuffix(".sparql") + ".md"


def main() -> int:
    RESULT_DIR.mkdir(parents=True, exist_ok=True)
    graphs: dict[str, Graph] = {}
    failures: list[str] = []

    for query_name, target in QUERY_TARGETS:
        graphs.setdefault(target, load_graph(target))
        graph = graphs[target]
        query_path = QUERY_DIR / query_name
        query = read_query(query_path, target)
        result = graph.query(query)
        headers = [str(var) for var in result.vars]
        rows = [list(row) for row in result]

        title = query_name.removesuffix(".sparql")
        output = [f"# {title}", "", f"Target graph: `{target}`", "", f"Rows: {len(rows)}", ""]
        output.append(markdown_table(headers, rows) if rows else "_No rows returned._\n")
        (RESULT_DIR / result_filename(query_name)).write_text("\n".join(output), encoding="utf-8")

        print(f"{query_name}: {len(rows)} row(s) from {target}")
        if not rows:
            failures.append(query_name)

    if failures:
        print("Queries with no rows: " + ", ".join(failures), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
