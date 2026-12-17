.PHONY: help docs site pylode graph graphview clean

help:
	@echo "CosmoOnto targets:"
	@echo "  make docs      - rebuild and open the CosmoOnto website"
	@echo "  make site      - rebuild the website without opening a browser"
	@echo "  make pylode    - generate pyLODE HTML docs"
	@echo "  make graph     - generate ontology class hierarchy PNG"
	@echo "  make graphview - build the interactive OLS-style graph page docs/graph/index.html"
	@echo "  make clean     - remove generated docs"

docs: site
	xdg-open "$(CURDIR)/docs/_site/index.html"

site:
	uv run -q --no-project --with 'rdflib>=7,<8' --with 'PyYAML>=6,<7' --with pylode==3.6.1 python scripts/build_pages.py docs/_site

pylode:
	mkdir -p docs/pylode
	uv run -q --no-project --with pylode==3.6.1 python -m pylode ontology/cosmo-onto.ttl -o docs/pylode/cosmo-onto.html -p ontpub -c true
	@echo "pyLODE docs: docs/pylode/cosmo-onto.html"

graph:
	mkdir -p docs
	python3 scripts/make_ontology_graph.py --output docs/cosmo-onto-hierarchy.png
	@echo "Graph: docs/cosmo-onto-hierarchy.png"

graphview:
	mkdir -p docs/graph
	uv run --no-project --with rdflib python -I scripts/graph_view/build.py ontology/cosmo-onto.ttl scripts/graph_view/vis-network.min.js docs/graph/index.html
	@echo "Graph view: docs/graph/index.html"

clean:
	rm -rf docs/pylode docs/*.png ontology.dot
