.PHONY: help docs pylode graph clean

help:
	@echo "CosmoOnto targets:"
	@echo "  make docs      - generate pyLODE HTML docs"
	@echo "  make pylode    - generate pyLODE HTML docs (same as docs)"
	@echo "  make graph     - generate ontology class hierarchy PNG"
	@echo "  make clean     - remove generated docs"

docs pylode:
	mkdir -p docs/pylode
	python3 -m pylode ontology/cosmo-onto.ttl -o docs/pylode/cosmo-onto.html -p ontpub -c true
	@echo "pyLODE docs: docs/pylode/cosmo-onto.html"

graph:
	mkdir -p docs
	python3 scripts/make_ontology_graph.py --output docs/cosmo-onto-hierarchy.png
	@echo "Graph: docs/cosmo-onto-hierarchy.png"

clean:
	rm -rf docs/pylode docs/*.png ontology.dot
