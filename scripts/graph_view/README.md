# CosmoOnto graph view

Builds `docs/graph/index.html`, a single self-contained page in the style of the OLS4 graph tab:
class tree and search on the left, graph in the middle (is-a edges solid, object properties
dashed from domain to range), term details on the right. "neighbourhood only" shows the selected
class with its ancestors, children and property neighbours. Works offline.

    make graphview
    # or
    uv run --no-project --with rdflib python -I scripts/graph_view/build.py \
        ontology/cosmo-onto.ttl scripts/graph_view/vis-network.min.js docs/graph/index.html

`vis-network.min.js` is vis-network 9.1.9 (`standalone/umd/` in the npm package), MIT / Apache-2.0
dual licensed, vendored so the build needs no network.
